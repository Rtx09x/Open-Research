#!/usr/bin/env python3


from itertools import islice
from math import comb
from random import Random


def weight(word):
    return bin(word).count('1')


def bits(word):
    while word:
        least = word & -word
        yield least
        word ^= least


def scratch_size(m,q):
    length = q-1
    while comb(length,(length-q+1)//2) < m:
        length += 1
    return length


def symmetric_chains(n,max_start):
    if not n:
        yield (0,)
        return
    bit = 1<<(n-1)
    for chain in symmetric_chains(n-1,max_start):
        yield chain+(chain[-1]|bit,)
        if len(chain)>1 and weight(chain[0]) < max_start:
            yield tuple(word|bit for word in chain[:-1])


def compile_table(table):
    m,q = len(table),len(table[0])
    assert m>=2 and q>=1 and all(len(row)==q and all(0<=y<m for y in row) for row in table)
    k = (m-1).bit_length()
    scratch = scratch_size(m,q)
    a = (scratch-q+1)//2
    n = k+scratch+2
    marker, latch = 1<<(n-2),1<<(n-1)
    full_data = (1<<k)-1
    first_height = a+k+6
    heights = [first_height+2*s for s in range(q)]
    span = heights[-1]+3
    up,down = {},{}
    used_words = set()

    def prescribe(rules, source, target):
        assert source not in rules or rules[source] == target
        rules[source] = target

    for i,chain in enumerate(islice(symmetric_chains(scratch,a),m)):
        offset = a-weight(chain[0])
        selected = chain[offset:offset+q]
        assert len(selected)==q and all(weight(word)==a+s for s,word in enumerate(selected))
        assert not used_words.intersection(selected)
        used_words.update(selected)
        peaks = []
        current = i
        additions = [(3,marker)]
        additions.extend((4+j,bit<<k) for j,bit in enumerate(bits(selected[0])))
        additions.append((4+a,latch))
        additions.extend((5+a+j,bit) for j,bit in enumerate(bits(full_data&~i)))
        for level, bit in additions:
            assert not current & bit
            prescribe(up,current,(current|bit,level))
            current |= bit
        peaks.append(current)
        for s in range(1,q):
            added = selected[s]^selected[s-1]
            assert selected[s-1]&selected[s] == selected[s-1] and weight(added)==1
            reached = current | (added<<k)
            prescribe(up,current,(reached,heights[s-1]+1))
            current = reached
            peaks.append(current)
        for s, peak in enumerate(peaks):
            current = peak
            target = table[i][s]
            sequence = [marker,*bits(full_data&~target),latch,*bits(selected[s]<<k)]
            for bit in sequence:
                assert current&bit
                prescribe(down,current,current^bit)
                current ^= bit
            assert current == target
    assert len(used_words)==m*q
    assert all(down.get(y)!=x for x,(y,_) in up.items())
    return n,heights,span,up,down


def verify(table):
    n, heights, span, up, down = compile_table(table)
    scale = n+1
    margins = []

    def thresholds(current):
        rising,falling = [],[]
        for bit in range(n):
            mask = 1<<bit
            low,high = (current^mask,current) if current&mask else (current,current|mask)
            if up.get(low,(None,None))[0] == high:
                upper = scale*up[low][1]
            elif down.get(high) == low:
                upper = scale*(span+1)+weight(high)
            else:
                upper = scale*(heights[-1]+1)
            if current&mask:
                falling.append((upper-scale*span,low))
            else:
                rising.append((upper,high))
        return sorted(rising),sorted(falling,reverse=True)

    def stable(current,h):
        rising,falling = thresholds(current)
        if rising:
            margins.append(rising[0][0]-h)
        if falling:
            margins.append(h-falling[0][0])
        return rising,falling

    traces = 0
    for i,row in enumerate(table):
        for index,level in enumerate(heights):
            peak,config,field = scale*level,i,0
            rising,_ = stable(config,field)
            while rising and rising[0][0] < peak:
                (chosen,config),*others = rising
                margins.append(chosen-field)
                if others:
                    margins.append(others[0][0]-chosen)
                field = chosen
                rising,_ = stable(config,field)
            field = peak
            _,falling = stable(config,field)
            while falling and falling[0][0] > 0:
                (chosen,config),*others = falling
                margins.append(field-chosen)
                if others:
                    margins.append(chosen-others[0][0])
                field = chosen
                _,falling = stable(config,field)
            stable(config,0)
            assert config==row[index]
            traces += 1
    assert min(margins)>0
    k = (len(table)-1).bit_length()
    return n,n-k-2,traces,min(margins)


def check_rational_constants():
    
    assert 2*8<17 and 7**5>2**14
    assert 19**38 < 2**23*17**34
    assert 15**750*17**850 < 2**6432
    
    assert 257**2 < 2**24 and 258**64 < 8*257**64
    
    assert 1+2+2**2//2 > 3


if __name__ == '__main__':
    check_rational_constants()
    for n in range(9):
        chains = list(symmetric_chains(n,n))
        words = [x for chain in chains for x in chain]
        assert sorted(words)==list(range(1<<n))
        assert all(weight(chain[0])+weight(chain[-1])==n for chain in chains)
        assert all(a&b==a and weight(a^b)==1 for chain in chains for a,b in zip(chain,chain[1:]))
    rng = Random(28591)
    for m,q in ((2,1),(3,2),(10,5),(13,8),(3,50),(64,9)):
        arbitrary = [[rng.randrange(m) for _ in range(q)] for _ in range(m)]
        permutations = []
        for _ in range(q):
            order = list(range(m))
            rng.shuffle(order)
            permutations.append(order)
        permutation_table = [[f[i] for f in permutations] for i in range(m)]
        results = [verify(table) for table in (arbitrary,permutation_table)]
        n,L,_,_ = results[0]
        print(f'm={m:2} q={q:2} switches={n:2} scratch={L:2} '
              f'pulses={sum(item[2] for item in results):4} min integer margin={min(item[3] for item in results)}')
    print('Exact entropy constants, symmetric-chain partitions, and threshold replays passed.')
