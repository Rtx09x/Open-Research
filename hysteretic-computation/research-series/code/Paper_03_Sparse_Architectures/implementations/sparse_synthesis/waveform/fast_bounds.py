

from functools import lru_cache
from fractions import Fraction
from itertools import combinations


class BoundLimit(Exception):
    pass


def bits(mask):
    while mask:
        least = mask & -mask
        yield least.bit_length()-1
        mask ^= least


def forced_distinctions(layers, roots, transitions):
    edges = [(start, label, end) for (start, label), end in transitions.items()]
    baseline_pairs = {tuple(sorted(pair)) for pair in combinations(roots, 2)}
    conflicts = set(baseline_pairs)
    count = len(layers)

    def contradiction(u, v):
        parent = list(range(count))

        def find(node):
            while parent[node] != node:
                parent[node] = parent[parent[node]]
                node = parent[node]
            return node

        def join(a, b):
            a, b = find(a), find(b)
            if a == b:
                return False
            parent[max(a, b)] = min(a, b)
            return True

        join(u, v)
        while True:
            groups = [find(i) for i in range(count)]
            if len({groups[root] for root in roots}) < len(roots):
                return True
            bounds = {}
            for i, g in enumerate(groups):
                lower, higher = bounds.get(g, (layers[i], layers[i]))
                bounds[g] = min(lower, layers[i]), max(higher, layers[i])
            equalities = []
            routes = {}
            for start, label, end in edges:
                g = groups[start]
                low, high = bounds[g]
                if low <= layers[end] <= high and g != groups[end]:
                    equalities.append((start, end))
                key = g, label
                if key in routes:
                    if groups[routes[key]] != groups[end]:
                        equalities.append((routes[key], end))
                else:
                    routes[key] = end
            if not equalities:
                return False
            for a, b in equalities:
                join(a, b)

    for pair in combinations(range(count), 2):
        if pair not in baseline_pairs and contradiction(*pair):
            conflicts.add(pair)
    return conflicts


def measured_pairs(raw, levels, layers, roots, transitions):
    index = {level: i for i, level in enumerate(levels)}
    pairs = set()
    for root in roots:
        for wave in raw:
            node = root
            for first, last in zip(wave, wave[1:]):
                if first == last:
                    continue
                low, high = index[first], index[last]
                direction = 1 if low < high else -1
                start = node
                for i in range(low, high, direction):
                    node = transitions[node, (i, i+direction)]
                assert layers[start] == low and layers[node] == high
                pairs.add((start, node) if direction == 1 else (node, start))
    return tuple(sorted(pairs))


def oriented_successors(layers, transitions):
    outgoing = [0]*len(layers)
    for (start, _), end in transitions.items():
        if layers[start] > layers[end]:
            start, end = end, start
        assert layers[start] < layers[end]
        outgoing[start] |= 1 << end
    return outgoing


def rank_bounds(layers, outgoing, conflicts, measured):
    order = sorted(range(len(layers)), key=lambda i: (layers[i], i))
    reachable = outgoing.copy()
    for v in reversed(order):
        for w in bits(outgoing[v]):
            reachable[v] |= reachable[w]

    strongest = [0]*len(layers)
    for v in order:
        for w in bits(reachable[v]):
            indicator = tuple(sorted((v, w))) in conflicts
            strongest[w] = max(strongest[w], strongest[v]+indicator)

    @lru_cache(maxsize=None)
    def from_vertex(start):
        weight = [-1]*len(layers)
        weight[start] = 0
        for v in order:
            if weight[v] < 0:
                continue
            for w in bits(reachable[v]):
                indicator = tuple(sorted((v, w))) in conflicts
                weight[w] = max(weight[w], weight[v]+indicator)
        return weight

    return max(strongest, default=0), max((from_vertex(u)[v] for u, v in measured), default=0)


def columns(layers, outgoing, conflicts, measured, profile_limit, observe=None):
    order = sorted(range(len(layers)), key=lambda i: (layers[i], i), reverse=True)
    choices = set()
    seen = 0

    def differing(mask, pairs):
        return sum(1 << i for i, (a, b) in enumerate(pairs) if (mask >> a ^ mask >> b) & 1)

    def enumerate_columns(position, mask):
        nonlocal seen
        if position == len(order):
            seen += 1
            if seen > profile_limit:
                raise BoundLimit()
            covers = differing(mask, conflicts)
            if covers:
                choices.add((covers, differing(mask, measured)))
                if observe is not None:
                    observe(mask, covers)
            return
        v = order[position]
        enumerate_columns(position+1, mask)
        if outgoing[v] & mask == outgoing[v]:
            enumerate_columns(position+1, mask | (1 << v))

    enumerate_columns(0, 0)
    return sorted(choices), seen


def autonomous_spans(mask, fields, transitions):
    lower_max = min(field for v, field in enumerate(fields) if mask & (1 << v))
    upper_min = max(field for v, field in enumerate(fields) if not mask & (1 << v))
    lower_min = upper_max = None
    for (a, _), b in transitions.items():
        left, right = (mask >> a) & 1, (mask >> b) & 1
        if left < right:
            upper_max = fields[b] if upper_max is None else min(upper_max, fields[b])
        elif right < left:
            lower_min = fields[b] if lower_min is None else max(lower_min, fields[b])
    if lower_min is not None and lower_min >= lower_max:
        return None
    if upper_max is not None and upper_max <= upper_min:
        return None
    minimum = max(Fraction(0), upper_min-lower_max)
    maximum = None if upper_max is None or lower_min is None else upper_max-lower_min
    if maximum is not None and maximum <= minimum:
        return None
    return minimum, maximum


def interaction_floor(intervals, choices, required):
    ends = {Fraction(0)}
    for minimum, maximum in intervals:
        ends.add(minimum)
        if maximum is not None:
            ends.add(maximum)
    cuts = sorted(ends)
    samples = cuts[1:]+[(a+b)/2 for a, b in zip(cuts, cuts[1:])]+[cuts[-1]+1]
    signatures = {cover for cover, _ in choices}
    full = (1 << required)-1
    result = required
    for span in samples:
        autonomous = 0
        for (low, high), cover in intervals.items():
            if low < span and (high is None or span <= high):
                autonomous |= cover
        remaining = full & ~autonomous
        if not remaining:
            return 0
        gain = max((remaining & cover).bit_count() for cover in signatures)
        assert gain > 0
        result = min(result, (remaining.bit_count()+gain-1)//gain)
    return result


def relaxed_cover(choices, required, measured, cap, branch_limit):
    covering = [[] for _ in range(required)]
    for cover, active in choices:
        for pair in bits(cover):
            covering[pair].append((cover, tuple(bits(active))))
    calls = 0

    @lru_cache(maxsize=None)
    def solve(todo, room):
        nonlocal calls
        calls += 1
        if calls > branch_limit:
            raise BoundLimit()
        if todo == 0:
            return 0
        if room:
            groups = ([entry for entry in covering[pair]
                       if all(room[i] for i in entry[1])] for pair in bits(todo))
            feasible = min(groups, key=len)
        else:
            feasible = min((covering[pair] for pair in bits(todo)), key=len)
        optimum = None
        for cover, active in feasible:
            remaining = list(room)
            for i in active:
                remaining[i] -= 1
            branch = solve(todo & ~cover, tuple(remaining))
            if branch is not None:
                optimum = branch+1 if optimum is None else min(optimum, branch+1)
        return optimum

    remainder = () if cap is None else (min(cap, required),)*measured
    minimum = solve((1 << required)-1, remainder)
    return minimum, calls


def fast_lower_bounds(layers, roots, transitions, raw, levels, flips=None, *, terms=None,
                      pair_limit=40, column_vertex_limit=18, profile_limit=4096,
                      branch_limit=6000):
    storage = (len(roots)-1).bit_length()
    report = {
        "minimum_switches": storage,
        "minimum_flips": 0,
        "minimum_terms": 0,
        "impossible_under_flip_cap": False,
        "relaxation": "storage",
    }
    if len(layers) > pair_limit or len(roots) < 2:
        return report
    outgoing = oriented_successors(layers, transitions)
    conflicts = sorted(forced_distinctions(layers, roots, transitions))
    endpoints = measured_pairs(raw, levels, layers, roots, transitions)
    switches, events = rank_bounds(layers, outgoing, set(conflicts), endpoints)
    report.update(
        minimum_switches=max(storage, switches), minimum_flips=events,
        impossible_under_flip_cap=flips is not None and events > flips,
        forced_distinctions=len(conflicts), relaxation="inclusion ranks",
    )
    if report["impossible_under_flip_cap"] or len(layers) > column_vertex_limit:
        return report
    span_intervals = {}
    fields = [levels[layer] for layer in layers]

    def observe(mask, cover):
        allowed = autonomous_spans(mask, fields, transitions)
        if allowed is not None:
            span_intervals[allowed] = span_intervals.get(allowed, 0) | cover

    try:
        options, count = columns(layers, outgoing, conflicts,
                                 endpoints if flips is not None else (), profile_limit,
                                 observe if terms is not None else None)
    except (BoundLimit, RecursionError):
        return report
    if terms is not None:
        report["minimum_terms"] = interaction_floor(span_intervals, options, len(conflicts))
        report["span_envelope_intervals"] = len(span_intervals)
    if terms is not None and report["minimum_terms"] > terms:
        return report
    try:
        cover, visited = relaxed_cover(options, len(conflicts), len(endpoints),
                                       flips, branch_limit)
    except (BoundLimit, RecursionError):
        return report
    report.update(relaxation="exact Boolean cover", admissible_columns=count,
                  coverage_signatures=len(options), cover_subproblems=visited)
    if cover is None:
        assert flips is not None
        report["impossible_under_flip_cap"] = True
    else:
        report["minimum_switches"] = max(report["minimum_switches"], cover)
    return report
