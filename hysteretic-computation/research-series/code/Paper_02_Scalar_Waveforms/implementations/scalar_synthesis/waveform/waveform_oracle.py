#!/usr/bin/env python3


import argparse
import itertools
import json
import math
import sys
from functools import lru_cache
from fractions import Fraction
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent / "arbitrary")]
from fast_bounds import fast_lower_bounds
from order_search import components
from waveform_compiler import Incompatible, quotient
from sparse_oracle import homogeneous_witness, monomials


def bits(mask):
    while mask:
        bit = mask & -mask
        yield bit
        mask ^= bit


def validate(waveforms, table):
    if not table or any(len(row) != len(waveforms) for row in table):
        raise ValueError("provide one logical-output row per state and one column per waveform")
    if any(type(target) is not int or not 0 <= target < len(table)
           for row in table for target in row):
        raise ValueError("outputs must be zero-based logical state indices")
    raw = []
    for wave in waveforms:
        if not wave:
            raise ValueError("every waveform must contain at least one drive value")
        if any(type(value) not in (int, str, Fraction) for value in wave):
            raise ValueError("use integer drives or exact strings like '1/3' or '0.25'")
        converted = tuple(map(Fraction, wave))
        if converted[0] != 0 or converted[-1] != 0:
            raise ValueError("every waveform must start and end at zero")
        raw.append(converted)
    return raw


def prepare(waveforms, table, *, with_quotient=False):
    raw = validate(waveforms, table)
    _, levels, layers, roots, transitions = quotient(raw, table)
    measured = [tuple((a, b) for a, b in zip(w, w[1:]) if a != b) for w in raw]
    result = measured, levels, len(layers)
    return result+((layers,roots,transitions,raw,levels),) if with_quotient else result


def dimension_ceiling(m, legs, vertices, bands, table, switches, flips, degree, terms):
    
    n0 = vertices + 10*bands
    h0 = max(1, n0*(n0-1))
    c = components(table)
    frozen = 2*((1 << c)-2)
    bounds = {
        "pareto": max(n0, (m+2)*h0+m-1, m*legs*n0+frozen),
    }
    if switches is not None:
        bounds["requested_switches"] = switches
    if flips is not None:
        bounds["flip_compression"] = m*legs*flips+frozen
    if terms is not None:
        bounds["term_compression"] = (m+2)*terms+m-1
        if degree is not None:
            bounds["factor_compression"] = (degree+1)*terms+m-1
    if degree == 0:
        bounds["autonomous_compression"] = m-1
    if (flips is None or flips >= n0) and (degree is None or degree >= 1) and (
            terms is None or terms >= h0):
        bounds["pairwise_compiler"] = n0
    if flips is None and degree is None and terms is None:
        bounds["unrestricted_compiler"] = 2*vertices
    return min(bounds.values()), bounds


def encodings(n, states):
    def extend(prefix, groups):
        if len(prefix) == states:
            yield prefix
            return
        choices = []
        for group in groups:
            on = 0
            splits = [(0, group)]
            for bit in bits(group):
                on |= bit
                splits.append((on, group ^ on))
            choices.append(splits)
        for arrangement in itertools.product(*choices):
            code = sum(on for on, _ in arrangement)
            if code in prefix:
                continue
            subgroups = tuple(block for split in arrangement for block in split if block)
            yield from extend(prefix+(code,), subgroups)

    yield from extend((), (((1 << n)-1),) if n else ())


def candidate_paths(start, end, legs, n, cap):
    full = (1 << n)-1
    directions = [first < second for first, second in legs]
    remaining_up = [0]*(len(legs)+1)
    for i in range(len(legs)-1, -1, -1):
        remaining_up[i] = remaining_up[i+1] + directions[i]

    def possible(state, i):
        rises = remaining_up[i]
        falls = len(legs)-i-rises
        return ((end & ~state).bit_count() <= cap*rises and
                (state & ~end).bit_count() <= cap*falls)

    def recurse(state, i):
        if not possible(state, i):
            return
        if i == len(legs):
            assert state == end
            yield ()
            return
        eligible = full ^ state if directions[i] else state
        if i == len(legs)-1:
            difference = state ^ end
            groups = [tuple(bits(difference))] if difference & eligible == difference else []
        else:
            available = tuple(bits(eligible))
            groups = (group for size in range(min(cap, len(available))+1)
                      for group in itertools.combinations(available, size))
        for group in groups:
            if len(group) > cap:
                continue
            next_state = state ^ sum(group)
            for tail in recurse(next_state, i+1):
                for path in itertools.permutations(group):
                    yield (path,)+tail

    yield from recurse(start, 0)


def trace_constraints(start, legs, paths, n):
    full = (1 << n)-1
    rows = []
    winners = []
    state = start

    def threshold(state, bit, upper):
        return state & ~bit, bit.bit_length()-1, upper

    def stable(state, point):
        for bit in bits(state):
            rows.append((threshold(state, bit, False), point))
        for bit in bits(full ^ state):
            rows.append((point, threshold(state, bit, True)))

    for (first, last), path in zip(legs, paths):
        rising = first < last
        previous = first
        stable(state, first)
        for bit in path:
            level = threshold(state, bit, rising)
            chosen = (state, rising)
            winners.append((chosen, bit))
            if rising:
                rows.extend(((previous, level), (level, last)))
                for competitor in bits((full ^ state) ^ bit):
                    rows.append((level, threshold(state, competitor, True)))
            else:
                rows.extend(((level, previous), (last, level)))
                for competitor in bits(state ^ bit):
                    rows.append((threshold(state, competitor, False), level))
            state ^= bit
            stable(state, level)
            previous = level
        stable(state, last)
    return rows, winners


def matching_paths(start, end, legs, n, cap, recorded, winners, stats):
    full = (1 << n)-1
    up_after = [0]*(len(legs)+1)
    for i in range(len(legs)-1,-1,-1):
        up_after[i] = up_after[i+1]+(legs[i][0]<legs[i][1])

    def legs_from(state, leg):
        if leg==len(legs):
            if state==end:
                yield ()
            return
        first,last = legs[leg]
        rising = first<last
        direction = 1 if rising else -1
        key = state,first,rising
        shorter,longer = (),None
        previous = recorded.get(key,())
        if previous:
            stats['matched_leg_contexts'] += 1
        for stop,path in previous:
            if direction*(last-stop)>=0 and len(path)>len(shorter):
                shorter = path
            if direction*(last-stop)<=0 and (longer is None or len(path)<len(longer)):
                longer = path
        if longer is not None and longer[:len(shorter)]!=shorter:
            return
        rises = up_after[leg]
        falls = len(legs)-leg-rises
        actions = []

        def events_from(current):
            length = len(actions)
            required_additions = (end&~current).bit_count()
            required_deletions = (current&~end).bit_count()
            if (required_additions>cap*rises-(length if rising else 0) or
                    required_deletions>cap*falls-(0 if rising else length)):
                return
            if length>=len(shorter) and (leg<len(legs)-1 or current==end):
                yield tuple(actions),current
            if length==cap or (longer is not None and length>=len(longer)):
                return
            eligible = full^current if rising else current
            if leg==len(legs)-1:
                eligible &= current^end
            required = winners.get((current,rising))
            if required is not None:
                eligible &= required
            if length<len(shorter):
                eligible &= shorter[length]
            elif longer is not None:
                eligible &= longer[length]
            for bit in bits(eligible):
                actions.append(bit)
                yield from events_from(current^bit)
                actions.pop()

        for path,current in events_from(state):
            entries = recorded.setdefault(key,[])
            entries.append((last,path))
            try:
                for tail in legs_from(current,leg+1):
                    yield (path,)+tail
            finally:
                entries.pop()
                if not entries:
                    del recorded[key]

    yield from legs_from(start,0)


def strict_order(relation, comparisons, size):
    descendants, ancestors = relation
    descendants = descendants+[0]*(size-len(descendants))
    ancestors = ancestors+[0]*(size-len(ancestors))
    for low, high in comparisons:
        a, b = 1 << low, 1 << high
        if low == high or descendants[high] & a:
            return None
        if descendants[low] & b:
            continue
        predecessors = ancestors[low] | a
        successors = descendants[high] | b
        for bit in bits(predecessors):
            descendants[bit.bit_length()-1] |= successors
        for bit in bits(successors):
            ancestors[bit.bit_length()-1] |= predecessors
    return descendants, ancestors


class StrictOrder:

    def __init__(self, levels):
        self.symbols = {h:i for i,h in enumerate(levels)}
        self.initial = strict_order(([], []), zip(range(len(levels)-1),range(1,len(levels))), len(levels))

    def extend(self, order, comparisons):
        edges = []
        span = set()
        for low, high in comparisons:
            for symbol in (low, high):
                if isinstance(symbol, tuple):
                    lower = (*symbol[:-1], False)
                    upper = (*symbol[:-1], True)
                    if lower not in self.symbols:
                        index = len(self.symbols)
                        self.symbols[lower],self.symbols[upper] = index,index+1
                    span.add((self.symbols[lower],self.symbols[upper]))
            edges.append((self.symbols[low],self.symbols[high]))
        edges.extend(span)
        return strict_order(order, edges, len(self.symbols))


def residual_predecessors(encoding, n):
    first_used = {}
    before = {}
    for j in range(n):
        bit = 1 << j
        column = tuple(bool(code & bit) for code in encoding)
        before[bit] = first_used.get(column, 0)
        first_used[column] = before[bit] | bit
    return before


def candidate_traces(encoding, measured, table, n, cap, orderer=None, stats=None, constraint_cache=None, command_events=None):
    traces = [(i, command) for i in range(len(table)) for command in range(len(measured))]
    selected = {}
    assigned = []
    recorded = {}
    before = residual_predecessors(encoding,n) if orderer is not None else None

    def recurse(position, inequalities, relation, seen):
        if position == len(traces):
            yield tuple(assigned), inequalities
            return
        i, command = traces[position]
        start, end = encoding[i], encoding[table[i][command]]
        legs = measured[command]
        if orderer is None:
            choices = candidate_paths(start,end,legs,n,cap)
        else:
            choices = matching_paths(start,end,legs,n,cap,recorded,selected,stats)
        for path in choices:
            if command_events is not None and sum(map(len,path)) > command_events[command]:
                continue
            rows,prescribed = (trace_constraints(start,legs,path,n) if constraint_cache is None
                               else constraint_cache(start,command,path))
            new_seen = seen
            if before is not None:
                for bit in itertools.chain.from_iterable(path):
                    if before[bit] & ~new_seen:
                        stats['symmetry_pruned'] += 1
                        break
                    new_seen |= bit
                else:
                    bit = None
                if bit is not None:
                    continue
            fresh = []
            conflict = False
            for key, bit in prescribed:
                if key not in selected:
                    selected[key] = bit
                    fresh.append(key)
                elif selected[key] != bit:
                    conflict = True
                    break
            if not conflict:
                new_order = orderer.extend(relation, rows) if orderer is not None else None
                if orderer is None or new_order is not None:
                    assigned.append(path)
                    yield from recurse(position+1, inequalities | set(rows), new_order, new_seen)
                    assigned.pop()
                else:
                    stats['trace_order_pruned'] += 1
            elif stats is not None:
                stats['winner_conflicts'] += 1
            for key in fresh:
                del selected[key]

    yield from recurse(0, set(), orderer.initial if orderer is not None else None, 0)


def support_order_impossible(comparisons, support, n, levels):
    sources = [tuple(mask for target,mask in support if target==i) for i in range(n)]
    aliases = {}

    def signature(symbol):
        if symbol not in aliases:
            if isinstance(symbol, Fraction):
                aliases[symbol] = symbol
            else:
                state,bit,upper = symbol
                active = sum(1<<j for j,mask in enumerate(sources[bit]) if state&mask==mask)
                aliases[symbol] = active,bit,upper
        return aliases[symbol]

    graph = StrictOrder(levels)
    projected = tuple((signature(low),signature(high)) for low,high in comparisons)
    return graph.extend(graph.initial, projected) is None


def fit_support(n, comparisons, support, field_scale):
    
    dimension = n+len(support)+2
    span_index, scale_index = dimension-2, dimension-1
    symbols = {}

    def vector(symbol):
        if symbol not in symbols:
            result = [0]*dimension
            if isinstance(symbol, Fraction):
                result[scale_index] = int(symbol*field_scale)
            else:
                state, bit, upper = symbol
                result[bit] = field_scale
                result[span_index] = field_scale*upper
                for i, (target, mask) in enumerate(support):
                    if target == bit and state & mask == mask:
                        result[n+i] = field_scale
            symbols[symbol] = result
        return symbols[symbol]

    rows = [tuple(b-a for a, b in zip(vector(low), vector(high)))
            for low, high in comparisons]
    rows.append(tuple(int(i == span_index) for i in range(dimension)))
    rows.append(tuple(int(i == scale_index) for i in range(dimension)))
    solution = homogeneous_witness(sorted(rows), dimension)
    if solution is None:
        return None
    assert solution[scale_index] > 0
    return [Fraction(x, solution[scale_index]) for x in solution[:-1]]


def replay(n, encoding, measured, table, biases, interactions, span):
    assert span > 0 and len(set(encoding)) == len(table)
    full = (1 << n)-1
    all_terms = [[] for _ in range(n)]
    for target, mask, coefficient in interactions:
        assert mask and not mask & (1 << target)
        all_terms[target].append((mask, coefficient))

    def threshold(state, bit):
        index = bit.bit_length()-1
        low = biases[index]+sum(value for mask, value in all_terms[index]
                                if state & mask == mask)
        return low

    def stable(state, field):
        rises = sorted((threshold(state, bit)+span, bit) for bit in bits(full ^ state))
        falls = sorted(((threshold(state, bit), bit) for bit in bits(state)), reverse=True)
        assert not rises or field < rises[0][0]
        assert not falls or falls[0][0] < field
        return rises, falls

    all_traces = []
    highest_activity = 0
    for state in encoding:
        stable(state, Fraction(0))
    for i, code in enumerate(encoding):
        for command, legs in enumerate(measured):
            state = code
            trace = []
            for first, last in legs:
                rising = first < last
                direction = 1 if rising else -1
                index = 0 if rising else 1
                field, moves = first, []
                while True:
                    candidates = stable(state, field)[index]
                    if not candidates or direction*(candidates[0][0]-last) >= 0:
                        break
                    level, bit = candidates[0]
                    assert direction*(level-field) > 0
                    if len(candidates) > 1:
                        assert direction*(candidates[1][0]-level) > 0
                    field, state = level, state ^ bit
                    moves.append([bit.bit_length()-1, str(level)])
                    assert len(moves) <= n
                stable(state, last)
                highest_activity = max(highest_activity, len(moves))
                trace.append(moves)
            assert state == encoding[table[i][command]]
            all_traces.append(trace)
    return all_traces, highest_activity


def make_witness(n, encoding, measured, table, biases, interactions, span, requested_paths=None):
    events, activity = replay(n, encoding, measured, table, biases, interactions, span)
    if requested_paths is not None:
        paths = tuple(tuple(tuple(1 << j for j, _ in leg) for leg in trace) for trace in events)
        assert paths == requested_paths
    return {
        "n": n,
        "encoding": list(encoding),
        "span": str(span),
        "biases": list(map(str, biases)),
        "terms": [[j, mask, str(value)] for j, mask, value in interactions],
        "resources": [n, activity, max((mask.bit_count() for _, mask, _ in interactions), default=0),
                      len(interactions)],
        "traces": events,
    }


def solve(waveforms, table, switches=None, flips=None, degree=None, terms=None, max_systems=None,
          *, optimize=True, command_events=None):
    budgets = [switches, flips, degree, terms, max_systems]
    if any(value is not None and (type(value) is not int or value < 0) for value in budgets):
        raise ValueError("resource and system caps must be nonnegative integers")
    try:
        measured, levels, vertices, quotient_data = prepare(waveforms, table, with_quotient=True)
    except Incompatible as error:
        return {"status": "incompatible waveforms", "reason": str(error)}

    m = len(table)
    initial = (m-1).bit_length()
    limit, bounds = dimension_ceiling(m, sum(map(len, measured)), vertices, len(levels)-1, table,
                                      switches, flips, degree, terms)
    if command_events is not None:
        if len(command_events) != len(measured) or any(
                type(count) is not int or count < 0 for count in command_events):
            raise ValueError("provide a nonnegative total event cap for each command")
        
        
        bounds = {key:value for key,value in bounds.items()
                  if key in ("requested_switches", "flip_compression", "term_compression",
                             "factor_compression", "autonomous_compression")}
        frozen = 2*((1 << components(table))-2)
        bounds["command_event_compression"] = m*sum(command_events)+frozen
        limit = min(bounds.values())
    report = {"linear_systems": 0, "dimension_ceiling": limit, "ceiling_sources": bounds,
              "quotient_vertices": vertices,
              "exact_eliminations": 0, "trace_order_pruned": 0,
              "support_order_pruned": 0, "winner_conflicts": 0,
              "symmetry_pruned": 0, "matched_leg_contexts": 0}
    if limit >= initial and all(target == i for i, row in enumerate(table) for target in row):
        span = levels[-1]-levels[0]+2
        witness = make_witness(initial, tuple(range(m)), measured, table,
                               [levels[0]-1]*initial, [], span)
        return dict(report, status="feasible", minimum_switches=initial, witness=witness)

    if optimize:
        effective_terms = 0 if degree == 0 else terms
        
        
        cover_budget = 128 if limit<=4 else 1200
        lower = fast_lower_bounds(*quotient_data, flips, terms=effective_terms,
                                  branch_limit=cover_budget)
        report["lower_bounds"] = lower
        initial = max(initial, lower["minimum_switches"])
        if lower["impossible_under_flip_cap"]:
            return dict(report, status="infeasible within requested caps", searched_through=limit,
                        reason="the waveform inclusion relaxation exceeds the flip cap")
        if effective_terms is not None and lower.get("minimum_terms",0) > effective_terms:
            return dict(report, status="infeasible within requested caps", searched_through=limit,
                        reason="the waveform interaction lower bound exceeds the term cap")
    field_scale = math.lcm(*(level.denominator for level in levels))
    for n in range(initial, limit+1):
        cap = n if flips is None else min(n, flips)
        order = max(0, n-1) if degree is None else degree
        pool = tuple(monomials(n, 0 if terms == 0 else order))
        support_size = len(pool) if terms is None else min(terms, len(pool))
        orderer = StrictOrder(levels) if optimize else None

        @lru_cache(maxsize=512)
        def cached_constraints(start,command,path):
            return trace_constraints(start,measured[command],path,n)

        for encoding in encodings(n, m):
            for paths, comparisons in candidate_traces(encoding, measured, table, n, cap,
                                                         orderer,report,cached_constraints if optimize else None,
                                                         command_events):
                for support in itertools.combinations(pool, support_size):
                    if max_systems is not None and report["linear_systems"] >= max_systems:
                        return dict(report, status="inconclusive", stopped_at_switches=n,
                                    reason="linear system limit reached")
                    report["linear_systems"] += 1
                    if optimize and support_order_impossible(comparisons, support, n, levels):
                        report["support_order_pruned"] += 1
                        continue
                    report["exact_eliminations"] += 1
                    solution = fit_support(n, comparisons, support, field_scale)
                    if solution is None:
                        continue
                    nonzero = [(j, mask, value) for (j, mask), value in zip(support, solution[n:-1])
                               if value]
                    witness = make_witness(n, encoding, measured, table, solution[:n], nonzero,
                                           solution[-1], paths)
                    assert witness["resources"][1] <= cap
                    return dict(report, status="feasible", minimum_switches=n, witness=witness)
    return dict(report, status="infeasible within requested caps", searched_through=limit)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="JSON with waveforms and logical table rows")
    parser.add_argument("--switches", type=int)
    parser.add_argument("--flips", type=int, help="maximum events per measured monotone leg")
    parser.add_argument("--degree", type=int, help="maximum degree of a nonconstant term")
    parser.add_argument("--terms", type=int, help="maximum total nonconstant term count")
    parser.add_argument("--max-systems", type=int, help="optional incomplete-search limit")
    parser.add_argument("--out", type=Path, help="write the result and exact witness here")
    parser.add_argument("--baseline", action="store_true", help="disable new pruning for comparison")
    args = parser.parse_args()
    data = json.loads(args.input.read_text())
    result = solve(data["waveforms"], data["table"], args.switches, args.flips, args.degree,
                   args.terms, args.max_systems, optimize=not args.baseline)
    rendered = json.dumps(result, indent=2)+"\n"
    if args.out is None:
        print(rendered, end="")
    else:
        args.out.write_text(rendered)
        print(json.dumps({key: value for key, value in result.items() if key != "witness"}))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    main()
