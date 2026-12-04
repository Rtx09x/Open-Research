#!/usr/bin/env python3


from itertools import product
from math import lcm
from random import Random


def compile_table(table):
    m, q = len(table), len(table[0])
    assert m and q and all(len(row) == q and all(0 <= y < m for y in row) for row in table)
    n = m*(q+2)
    scale = lcm(2*(q+1), n+1, 2)
    codes = [1 << i for i in range(m)]
    rise, fall = {}, {}

    for i, row in enumerate(table):
        current, tag = codes[i], 1 << (m+i)
        rise[(current, current | tag)] = scale
        current |= tag
        for stage, value in enumerate(row, 1):
            target = codes[value]
            new = (1 << (2*m+i*q+stage-1)) if current & target else target
            rise[(current, current | new)] = scale + stage*(scale//(q+1))
            current |= new
            dc = current
            remove = dc & ~(tag | target | new)
            trajectory = [1 << i for i in range(n) if remove & (1 << i)]
            if new != target:
                trajectory.append(new)
            trajectory.append(tag)
            for bit in trajectory:
                shortened = dc ^ bit
                assert dc not in fall or fall[dc] == shortened
                fall[dc] = shortened
                dc = shortened
            assert dc == target

    weights = dict(rise)
    rising_states = {x for x,_ in rise} | {y for _,y in rise}
    for y,x in fall.items():
        if (x,y) in rise:
            for i in range(n):
                other = y ^ (1 << i)
                if y & (1 << i) and other != x:
                    assert other not in rising_states
                    assert (other, y) not in weights
                    weights[(other,y)] = -scale
        else:
            rank = bin(y).count('1')
            weights[(x,y)] = 3*scale + rank*(scale//(n+1))
    for code in codes:
        weights[(0,code)] = -scale
    heights = [11*scale + (2*j+1)*(scale//(2*(q+1))) for j in range(1,q+1)]
    return n, codes, weights, 10*scale, 5*scale//2, heights


def check(table):
    n, codes, weights, span, default, heights = compile_table(table)

    def neighbors(x, high):
        for i in range(n):
            bit = 1 << i
            if bool(x & bit) != high:
                y = x ^ bit
                yield (weights.get((x,y),default)+span if high else weights.get((y,x),default), y)

    def stable(x, h):
        return all(field > h for field,_ in neighbors(x, True)) and all(field < h for field,_ in neighbors(x, False))

    for i, start in enumerate(codes):
        for j, height in enumerate(heights):
            x, h, up, down = start, 0, 0, 0
            assert stable(x, h)
            while True:
                rising = sorted(neighbors(x, True))
                if not rising or rising[0][0] > height:
                    break
                (level, x), *others = rising
                assert h < level < height and all(score > level for score,_ in others)
                h = level
                assert stable(x, h)
                up += 1
            h = height
            assert stable(x, h)
            while True:
                falling = sorted(neighbors(x, False), reverse=True)
                if not falling or falling[0][0] < 0:
                    break
                (level, x), *others = falling
                assert 0 < level < h and all(score < level for score,_ in others)
                h = level
                assert stable(x, h)
                down += 1
            assert stable(x, 0) and x == codes[table[i][j]] and up == down == j+2


if __name__ == '__main__':
    for q in range(1,5):
        for a in product(range(2), repeat=q):
            for b in product(range(2), repeat=q):
                check([a,b])
    rng = Random(48295)
    for m,q in [(3,3),(5,5),(8,5)]:
        for _ in range(10):
            check([[rng.randrange(m) for _ in range(q)] for _ in range(m)])
    print('All 340 two-state tables with one to four commands and 30 larger tables replayed exactly.')
