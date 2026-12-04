#!/usr/bin/env python3


from itertools import permutations, product
from random import Random


def check_dynamics(n, codes, heights, destinations, lower, span):
    def choices(s, rising):
        for i in range(n):
            bit = 1 << i
            if rising and not s & bit:
                yield lower(i, s) + span, s | bit
            if not rising and s & bit:
                yield lower(i, s ^ bit), s ^ bit

    def stable(s, h):
        assert all(v > h for v,_ in choices(s, True))
        assert all(v < h for v,_ in choices(s, False))

    counts = []
    for i,s in enumerate(codes):
        row = []
        for j,height in enumerate(heights):
            x, h, up, down = s, 0, 0, 0
            stable(x, h)
            while True:
                available = sorted(choices(x, True))
                if not available or available[0][0] > height:
                    break
                (level, x), *others = available
                assert h < level < height and all(v > level for v,_ in others)
                h = level
                up += 1
                stable(x, h)
            h = height
            stable(x, h)
            while True:
                available = sorted(choices(x, False), reverse=True)
                if not available or available[0][0] < 0:
                    break
                (level, x), *others = available
                assert 0 < level < h and all(v < level for v,_ in others)
                h = level
                down += 1
                stable(x, h)
            assert x == codes[destinations[i][j]]
            stable(x, 0)
            row.append((up,down))
        counts.append(row)
    return counts


def check_reversal(m):
    codes = [1 << i for i in range(m)]
    upper = {}

    def assign(x, y, value):
        assert (x,y) not in upper
        upper[x,y] = value

    destinations = []
    for i,x in enumerate(codes):
        a, b = (i+1) % m, (i-1) % m
        p, d = x | codes[a], codes[a] | codes[b]
        q = x | d
        assign(x, p, 4)
        assign(p, q, 7)
        assign(codes[a], p, 21)
        assign(d, q, 22)
        assign(codes[b], d, 21)
        destinations.append((a,b))

    def lower(j, s):
        return upper.get((s, s | (1 << j)),15) - 20

    assert check_dynamics(m,codes,(5,9),destinations,lower,20) == [[(1,1),(2,2)]]*m


def check_one_change(final, onset, q):
    m = len(final)
    scale = 2*(q+1)
    a = [2*scale+2*s-1 for s in onset]
    heights = [2*scale+2*s for s in range(1,q+1)]
    table = [[i if s < onset[i] else final[i] for s in range(1,q+1)] for i in range(m)]

    def lower(j,s):
        value = scale
        for i in range(m):
            if s & (1 << i):
                upper = a[i] if final[i] == j else (11 if final[j] == i else 20)*scale
                value += upper-scale
        return value-10*scale

    observed = check_dynamics(m,[1 << i for i in range(m)],heights,table,lower,10*scale)
    assert observed == [[(0,0) if j == i else (1,1) for j in row] for i,row in enumerate(table)]


def possible_budget_two(codes):
    def weight(s):
        return bin(s).count('1')

    m, k = len(codes), weight(codes[0])
    peaks = [codes[i] | codes[(i+1)%m] for i in range(m)]
    if len(set(peaks)) != m or any(weight(p) != k+1 for p in peaks):
        return False
    
    
    long = [peaks[i] | codes[(i-1)%m] for i in range(m)]
    if any(weight(q) > k+2 for q in long):
        return False
    assert all(weight(q) == k+2 for q in long)
    if len(set(long)) != m:
        return False
    outputs = dict((p,codes[(i+1)%m]) for i,p in enumerate(peaks))
    options = []
    for i,q in enumerate(long):
        goal = codes[(i-1)%m]
        options.append([(q ^ (1 << j), goal) for j in range(q.bit_length()) if q & ~goal & (1 << j)
                        and (q ^ (1 << j) not in outputs or outputs[q ^ (1 << j)] == goal)])
    return any(all(len({output for middle,output in assignment if middle == x}) == 1
                   for x,_ in assignment) for assignment in product(*options))


if __name__ == '__main__':
    for m in range(5,41):
        check_reversal(m)
    for n in range(2,8):
        for k in range(1,n):
            start = (1 << k)-1
            rest = [s for s in range(start+1,1<<n) if bin(s).count('1') == k]
            for size in (3,4):
                assert all(not possible_budget_two((start,)+enc) for enc in permutations(rest,size-1))
    rng = Random(30795)
    for m in range(2,7):
        for final in product(range(m),repeat=m) if m <= 4 else [tuple(rng.randrange(m) for _ in range(m)) for _ in range(40)]:
            if any(i != j and final[j] == i for i,j in enumerate(final)):
                continue
            check_one_change(final,[rng.randrange(1,6) for _ in range(m)],5)
    print('Pairwise one-change schedules, exact reversal recurrences, and small Johnson layers passed.')
