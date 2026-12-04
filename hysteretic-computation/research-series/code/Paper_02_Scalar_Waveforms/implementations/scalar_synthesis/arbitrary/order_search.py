


import argparse
import itertools
import json
from collections import defaultdict
from graphlib import TopologicalSorter, CycleError
from pathlib import Path

ZERO = -1


def peak_symbol(s):
    return -2-s


def bits(mask):
    while mask:
        bit = mask & -mask
        yield bit.bit_length()-1
        mask ^= bit


def edge(n, state, j):
    return n*(state & ~(1<<j)) + j


def rows_for_source(n, table_row, encoding, source, rise_cap, fall_cap):
    whole = (1<<n)-1
    start = encoding[source]
    off_bits = tuple(bits(whole ^ start))
    q = len(table_row)
    for steps in range(min(rise_cap, len(off_bits))+1):
        for sequence in itertools.permutations(off_bits, steps):
            prefixes = [start]
            for j in sequence:
                prefixes.append(prefixes[-1] | (1<<j))
            for early in itertools.combinations_with_replacement(range(steps+1),q-1):
                cuts = (*early,steps)
                remove = []
                for k,target in zip(cuts, table_row):
                    p, dest = prefixes[k], encoding[target]
                    if (p & dest) != dest or (p ^ dest).bit_count() > fall_cap:
                        break
                    remove.append(tuple(bits(p ^ dest)))
                if len(remove) == q:
                    choices = [itertools.permutations(items) for items in remove]
                    for downs in itertools.product(*choices):
                        yield tuple((sequence[:k],fall) for k,fall in zip(cuts,downs))


def constraints(n, encoding, source, traces, strict, common_span):
    whole = (1<<n)-1
    def label(state,j,fall):
        key=edge(n,state,j)
        return key if common_span else 2*key+int(fall)
    for s,(up,down) in enumerate(traces):
        state=encoding[source]
        previous=None
        for j in up:
            chosen=label(state,j,False)
            yield chosen,peak_symbol(s)
            if strict and previous is not None:
                yield previous,chosen
            for k in bits(whole ^ state):
                if k!=j:
                    yield chosen,label(state,k,False)
            state |= (1<<j)
            previous=chosen
        for k in bits(whole ^ state):
            yield peak_symbol(s),label(state,k,False)
        previous=None
        for j in down:
            chosen=label(state,j,True)
            yield ZERO,chosen
            if strict and previous is not None:
                yield chosen,previous
            for k in bits(state):
                if k!=j:
                    yield label(state,k,True),chosen
            state ^= (1<<j)
            previous=chosen
        for k in bits(state):
            yield label(state,k,True),ZERO


def ordinals(comparisons):
    precedes=defaultdict(set)
    precedes[ZERO]
    for low, high in sorted(comparisons):
        precedes[high].add(low)
    try:
        ordered=tuple(TopologicalSorter(precedes).static_order())
    except CycleError:
        return None
    origin=ordered.index(ZERO)
    return {v:k-origin for k,v in enumerate(ordered)}


def validate_table(table):
    if not table or not table[0]:
        raise ValueError("a nonempty state set and at least one height are required")
    if any(len(row)!=len(table[0]) for row in table):
        raise ValueError("each source needs an output at each height")
    if any(type(x) is not int or not 0<=x<len(table) for row in table for x in row):
        raise ValueError("outputs must index the logical states")


def find(n, table, rise_cap, fall_cap, strict=True, common_span=True, *, candidate=None):
    q=len(table[0])
    if (1<<n)<len(table):
        return None
    seed={(peak_symbol(s),peak_symbol(s+1)) for s in range(q-1)}
    
    def extend(encoding, source, previous, chosen):
        if source==len(encoding):
            if candidate is not None:
                return candidate(encoding, chosen, previous)
            ranks=ordinals(previous)
            if ranks is None:
                return None
            for s in range(q):
                if peak_symbol(s) not in ranks:
                    assert q==1
                    ranks[peak_symbol(s)]=0
            amp=max(abs(v) for v in ranks.values())
            shift=3*amp+2
            
            threshold_rows=[]
            for state in range(1<<n):
                for j in bits(((1<<n)-1)^state):
                    i=edge(n,state,j)
                    lo=ranks.get(i if common_span else 2*i+1,0)
                    hi=ranks.get(i if common_span else 2*i,0)+shift
                    threshold_rows.append([state,j,lo,hi])
            return dict(n=n, rises=rise_cap, falls=fall_cap, strict=strict,
                        common_span=common_span, table=table, encoding=list(encoding),
                        heights=[ranks[peak_symbol(s)]+shift for s in range(q)],
                        thresholds=threshold_rows, traces=chosen)
        for rows in rows_for_source(n,table[source],encoding,source,rise_cap,fall_cap):
            extra=set(constraints(n,encoding,source,rows,strict,common_span))
            proposed=previous|extra
            if ordinals(proposed) is None:
                continue
            result=extend(encoding,source+1,proposed,chosen+[rows])
            if result is not None:
                return result
        return None
    for enc in itertools.permutations(range(1<<n),len(table)):
        base=set(seed)
        for x in enc:
            for k in bits(x):
                key=edge(n,x,k)
                base.add((key if common_span else 2*key+1,ZERO))
        result=extend(enc,0,base,[])
        if result is not None:
            return result
    return None


def components(table):
    groups=[{i} for i in range(len(table))]
    for i,row in enumerate(table):
        for j in row:
            if groups[i] != groups[j]:
                union=groups[i]|groups[j]
                for k in union:
                    groups[k]=union
    return len({frozenset(g) for g in groups})


def solve(table,rise_cap=None,fall_cap=None,strict=True,common_span=True,max_n=None):
    validate_table(table)
    m,q=len(table),len(table[0])
    if (rise_cap is None)!=(fall_cap is None):
        raise ValueError("supply both per-leg caps, or leave both unbounded")
    if rise_cap is not None and min(rise_cap,fall_cap)<0:
        raise ValueError("caps must be nonnegative")
    if rise_cap is None:
        bound=min(m*(q+2),2*(m-1).bit_length()+q+1)
    else:
        c=components(table)
        tags=(c-1).bit_length()+1 if c>1 else 0
        bound=m*rise_cap+m*q*fall_cap+tags
    limit=bound if max_n is None else min(max_n,bound)
    for n in range((m-1).bit_length(),limit+1):
        result=find(n,table,n if rise_cap is None else min(n,rise_cap),
                    n if fall_cap is None else min(n,fall_cap),strict,common_span)
        if result is not None:
            return dict(status="minimum",minimum=n,search_ceiling=bound,witness=result)
    return dict(status="infeasible" if limit==bound else "no solution through cap",
                checked_through=limit,search_ceiling=bound)


def simulate(w):
    n=w["n"]; all_on=(1<<n)-1
    levels={(low,j):(a,b) for low,j,a,b in w["thresholds"]}
    def at(mask,j,up):
        return levels[mask & ~(1<<j),j][int(up)]
    def stable(mask,h):
        return all(at(mask,j,False)<h for j in bits(mask)) and all(
            h<at(mask,j,True) for j in bits(all_on^mask))
    for i,base in enumerate(w["encoding"]):
        assert stable(base,0)
        for s,peak in enumerate(w["heights"]):
            state=base; field=0; up=[];down=[]
            while state!=all_on:
                next_levels=sorted((at(state,j,True),j) for j in bits(all_on^state))
                val,j=next_levels[0]
                if val>=peak:
                    assert val>peak
                    break
                assert len(next_levels)==1 or val<next_levels[1][0]
                if w["strict"]:
                    assert field<val
                field=max(field,val)
                state |= 1<<j
                up.append(j)
                assert all(at(state,k,False)<field for k in bits(state))
            assert stable(state,peak)
            field=peak
            while state:
                next_levels=sorted(((at(state,j,False),j) for j in bits(state)),reverse=True)
                val,j=next_levels[0]
                if val<=0:
                    assert val<0
                    break
                assert len(next_levels)==1 or val>next_levels[1][0]
                if w["strict"]:
                    assert field>val
                field=min(field,val)
                state ^= 1<<j
                down.append(j)
                assert all(at(state,k,True)>field for k in bits(all_on^state))
            assert stable(state,0)
            assert state==w["encoding"][w["table"][i][s]]
            got=w["traces"][i][s]
            assert (up,down)==(list(got[0]),list(got[1]))
            assert len(up)<=w["rises"] and len(down)<=w["falls"]
    return True


if __name__=="__main__":
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument("table",help="JSON rows by source, columns by increasing pulse height")
    cli.add_argument("--rise",type=int); cli.add_argument("--fall",type=int)
    cli.add_argument("--max-n",type=int,help="explicitly cap an exploratory run")
    cli.add_argument("--allow-aligned-avalanches",action="store_true")
    cli.add_argument("--independent-spans",action="store_true")
    cli.add_argument("--out",type=Path)
    opts=cli.parse_args()
    result=solve(json.loads(opts.table),opts.rise,opts.fall,not opts.allow_aligned_avalanches,
                 not opts.independent_spans,opts.max_n)
    if "witness" in result:
        assert simulate(result["witness"])
    output=json.dumps(result,indent=2)
    if opts.out:
        opts.out.write_text(output+"\n")
    print(json.dumps({k:v for k,v in result.items() if k!="witness"}))
