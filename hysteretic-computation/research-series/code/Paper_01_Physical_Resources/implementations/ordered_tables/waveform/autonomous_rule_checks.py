#!/usr/bin/env python3


from collections import Counter, defaultdict
from fractions import Fraction
from itertools import permutations, product
from math import factorial, prod


def span_samples(waves):
    levels = {h for wave in waves for h in wave}|{Fraction(0)}
    cuts = sorted({a-b for a in levels for b in levels if a>b})
    ends = [Fraction(0),*cuts]
    return [(a+b)/2 for a,b in zip(ends,ends[1:])]+[ends[-1]+1]


def cells(waves,span):
    levels = {h for wave in waves for h in wave}
    cuts = {Fraction(0),span}|{cut for h in levels for cut in (h,h+span) if 0<cut<span}
    ordered = sorted(cuts)
    return list(zip(ordered,ordered[1:]))


def relay_trace(wave,upper,lower,bit):
    steps = []
    for a,b in zip(wave,wave[1:]):
        flip = (not bit and a<upper<b) or (bit and b<lower<a)
        steps.append(int(bool(flip)))
        bit ^= int(bool(flip))
        assert lower<b if bit else b<upper
    return bit,tuple(steps)


def partitions(m):
    if m==0:
        yield ()
        return
    for previous in partitions(m-1):
        yield previous+((m-1,),)
        for i,block in enumerate(previous):
            yield previous[:i]+(block+(m-1,),)+previous[i+1:]


def multiply(P,Q):
    result = Counter()
    for a,x in P.items():
        for b,y in Q.items():
            result[tuple(i+j for i,j in zip(a,b))] += x*y
    return result


def count_embeddings(waves,table,span,n):
    m,q = len(table),len(waves)
    lengths = [len(wave)-1 for wave in waves]
    total = sum(lengths)
    offsets = [sum(lengths[:s]) for s in range(q)]
    zero = (0,)*(m*total)
    types = []
    for a,b in cells(waves,span):
        upper = (a+b)/2
        traces = [[relay_trace(wave,upper,upper-span,v) for v in (0,1)] for wave in waves]
        types.append(traces)
    result = Counter()
    for partition in partitions(m):
        P = Counter()
        for traces in types:
            parent = list(range(m))
            def find(i):
                while i!=parent[i]:
                    i=parent[i]
                return i
            def union(i,j):
                parent[find(i)] = find(j)

            for block in partition:
                for i in block[1:]:
                    union(block[0],i)
            force = []
            for s, outcomes in enumerate(traces):
                f0,f1 = [term[0] for term in outcomes]
                assert (f0,f1) in ((0,0),(0,1),(1,1))
                for i in range(m):
                    j = table[i][s]
                    if f0!=f1:
                        union(i,j)
                    else:
                        force.append((j,f0))
            groups = defaultdict(list)
            for i in range(m):
                groups[find(i)].append(i)
            options = {root:{0,1} for root in groups}
            for j,v in force:
                options[find(j)] &= {v}
            contribution = Counter({zero:1})
            for root, members in groups.items():
                one_group = Counter()
                for v in options[root]:
                    counts = list(zero)
                    for i in members:
                        for s in range(q):
                            where = i*total+offsets[s]
                            counts[where:where+lengths[s]] = traces[s][v][1]
                    one_group[tuple(counts)] += 1
                contribution = multiply(contribution,one_group)
            P.update(contribution)
        power = Counter({zero:1})
        for _ in range(n):
            power = multiply(power,P)
        mobius = prod((-1)**(len(block)-1)*factorial(len(block)-1) for block in partition)
        for exponent,coeff in power.items():
            result[exponent] += mobius*coeff
    assert all(x>=0 for x in result.values())
    return +result


def pulse_device(wave,start,uppers,span):
    current = start
    counts = []
    lowers = [u-span for u in uppers]

    def stable(field):
        assert all(lowers[i]<field if current&(1<<i) else field<u for i,u in enumerate(uppers))

    for a,b in zip(wave,wave[1:]):
        stable(a)
        drive,count = a,0
        if a<b:
            available = sorted((u,i) for i,u in enumerate(uppers) if not current&(1<<i) and u<b)
            for u,i in available:
                assert drive<u
                current |= 1<<i
                drive,count = u,count+1
                stable(drive)
        if b<a:
            available = sorted(((l,i) for i,l in enumerate(lowers) if current&(1<<i) and l>b),reverse=True)
            for l,i in available:
                assert l<drive
                current ^= 1<<i
                drive,count = l,count+1
                stable(drive)
        stable(b)
        counts.append(count)
    return current,tuple(counts)


def brute_numeric(waves,m,span,n):
    intervals = cells(waves,span)
    actual = defaultdict(Counter)
    for picked in product(intervals,repeat=n):
        uppers = [a+(b-a)*Fraction(i+1,n+1) for i,(a,b) in enumerate(picked)]
        assert len(set(uppers))==n
        traces = [[pulse_device(w,x,uppers,span) for w in waves] for x in range(1<<n)]
        for encoding in permutations(range(1<<n),m):
            decode = {x:i for i,x in enumerate(encoding)}
            if any(y not in decode for x in encoding for y,_ in traces[x]):
                continue
            table = tuple(tuple(decode[y] for y,_ in traces[x]) for x in encoding)
            exponent = tuple(flip for x in encoding for _,events in traces[x] for flip in events)
            actual[table][exponent] += 1
    return actual


def frontier(waves,table):
    values = []
    for n in range(len(table)):
        for span in span_samples(waves):
            counts = count_embeddings(waves,table,span,n)
            values.extend((n,max(exponent,default=0)) for exponent in counts)
    return [pair for pair in sorted(set(values))
            if not any(other!=pair and other[0]<=pair[0] and other[1]<=pair[1] for other in values)]


if __name__ == '__main__':
    cases = [([(0,1,0)],4), ([(0,1,0),(0,2,0)],2),
             ([(0,2,-1,1,0),(0,-2,1,-1,0)],3),
             ([(0,-1,3,-2,0),(0,3,0,-2,0),(0,0)],2), ([(0,0)],1)]
    checks,coefficient_sets = 0,0
    for raw,m in cases:
        waves = [tuple(map(Fraction,wave)) for wave in raw]
        q = len(waves)
        for span in span_samples(waves):
            for n in range(m):
                actual = brute_numeric(waves,m,span,n)
                
                
                if m<=2 or q==1:
                    expected = {tuple(flat[i*q:(i+1)*q] for i in range(m))
                                for flat in product(range(m),repeat=m*q)}
                else:
                    probes = range(12)
                    expected = set(actual)|{tuple(tuple((u+2*i+s)%m for s in range(q)) for i in range(m))
                                           for u in probes}
                for table in expected:
                    assert count_embeddings(waves,table,span,n) == actual.get(table,Counter()), (waves,table,span,n)
                    checks += 1
                coefficient_sets += len(actual)
    reset_wave = [tuple(map(Fraction,(0,1,0)))]
    reset4 = ((0,),(0,),(0,),(0,))
    assert frontier(reset_wave,reset4) == [(2,2),(3,1)]
    assert frontier(reset_wave,((1,),(0,))) == []
    print(f'Exact Möbius/numeric agreement: {checks} table-span-size tests, {coefficient_sets} nonempty count polynomials.')
    print('Four-state reset frontier [(2,2),(3,1)]; autonomous swap infeasible.')
