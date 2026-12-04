#!/usr/bin/env python3


from functools import lru_cache
from math import comb


def rank(mask):
    return bin(mask).count('1')


def optimize_empty_target(n, b):
    layers = [[x for x in range(1 << n) if rank(x) == r] for r in range(n+1)]
    down = {}
    for r in range(1, n+1):
        for y in layers[r]:
            down[y] = sum(1 << x for x in layers[r-1] if x & y == x)

    @lru_cache(None)
    def best(k, current):
        if k == min(b, n):
            return 0, (current,)
        possible = [y for y in layers[k+1] if down[y] & current]
        optimum, choice = 0, ()
        for option in range(1 << len(possible)):
            chosen, covered = 0, 0
            for i,y in enumerate(possible):
                if option & (1 << i):
                    chosen |= 1 << y
                    covered |= down[y]
            future, witness = best(k+1, chosen)
            value = rank(covered & ~current) + future
            if value >= optimum:
                optimum, choice = value, witness
        return optimum, (current,) + choice

    extras, layer_masks = best(0, 1)
    selected = sum(layer_masks)
    return 1+extras, {x for x in range(1 << n) if selected & (1 << x)}


def nonempty_target_capacity(n, b):
    return max(1 + k * sum(comb(n-k, j) for j in range(min(b, n-k)+1))
               for k in range(1, n+1))


def replay(n, b, peaks):
    states = range(1 << n)
    parent = {x: next(y for y in sorted(peaks) if y & x == y and rank(x^y) == 1)
              for x in peaks if x}
    additions = {}
    for x in states:
        if x not in peaks:
            options = [y for y in peaks if x & y == x and rank(x^y) == 1]
            if options:
                additions[x] = min(options)
    assert 0 in peaks
    assert all(rank(p) <= b for p in peaks)
    scale = n+1
    height = 9*scale
    span = 20*scale

    def threshold(x, y, rising):
        
        if additions.get(x) == y:
            upper = 6*scale + rank(x)
        elif parent.get(y) == x:
            upper = span + scale + rank(y)
        else:
            upper = 15*scale
        return upper if rising else upper-span

    def stable(x, drive):
        for i in range(n):
            bit = 1 << i
            if x & bit:
                assert threshold(x^bit, x, False) < drive
            else:
                assert drive < threshold(x, x^bit, True)

    for initial in sorted(set(additions) | {0}):
        x, drive = initial, 0
        up = down = 0
        stable(x, drive)
        while True:
            cand = sorted((threshold(x, x | (1 << i), True), x | (1 << i))
                          for i in range(n) if not x & (1 << i))
            if not cand or cand[0][0] > height:
                break
            (field, y), *others = cand
            assert drive < field < height and all(score > field for score,_ in others)
            x, drive = y, field
            stable(x, drive)
            up += 1
        drive = height
        stable(x, drive)
        while True:
            cand = sorted(((threshold(x ^ (1 << i), x, False), x ^ (1 << i))
                           for i in range(n) if x & (1 << i)), reverse=True)
            if not cand or cand[0][0] < 0:
                break
            (field, y), *others = cand
            assert 0 < field < drive and all(score < field for score,_ in others)
            x, drive = y, field
            stable(x, drive)
            down += 1
        stable(x, 0)
        assert x == 0 and up <= 1 and down <= b
    return sorted(set(additions) | {0})


if __name__ == '__main__':
    for n in range(1, 6):
        for b in range(1, n+1):
            empty, peaks = optimize_empty_target(n, b)
            assert len(replay(n, b, peaks)) == empty
            nonempty = nonempty_target_capacity(n, b)
            print(f'n={n}, b={b}: empty={empty}, nonempty={nonempty}, global={max(empty, nonempty)}')
    peaks = {0, 1, 2, 4, 12, 13, 14, 17, 19, 23, 27, 28, 31}
    encoded = replay(5, 5, peaks)
    assert len(encoded) == optimize_empty_target(5, 5)[0] == 20
    print('Five-switch witness, peak-family masks:', sorted(peaks))
    print('Five-switch witness, baseline masks:', encoded)
