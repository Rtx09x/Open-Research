

import argparse
from itertools import product
import json
from pathlib import Path
import random


def compile_pairwise(table):
    m = len(table)
    if m == 0 or not table[0]:
        raise ValueError('require at least one state and one command')
    q = len(table[0])
    if any(len(row) != q or any(type(j) is not int or not 0 <= j < m for j in row)
           for row in table):
        raise ValueError('require a rectangular table of zero-based state indices')
    n = m*(q+2)
    B = m+q+1
    K = q*(6*B+m+1)+1
    span = 4*K+20*B
    heights = [2*(span+2*s)+1 for s in range(1,q+1)]
    biases = [-K]*m+[-K-2]*m+[0]*(m*q)
    couplings = [{} for _ in range(n)]
    paths = []
    for source,row in enumerate(table):
        tag = m+source
        markers = list(range(2*m+source*q,2*m+(source+1)*q))
        couplings[tag][source] = -1
        couplings[tag][markers[0]] = K+3+4*B
        for other in range(m,2*m):
            if other != tag:
                couplings[tag][other] = K+3+2*B
        for k,marker in enumerate(markers,1):
            biases[marker] = 2*B+k
            couplings[marker][tag] = 2*k-(2*B+k)
        seen = {source}
        ascent = [tag]
        previous = None
        source_paths = []
        for k in range(q+1):
            target = row[k-1] if k else None
            if k:
                if target != source and target not in seen:
                    ascent.append(target)
                ascent.append(markers[k-1])
                seen.add(target)
                descent = sorted(seen-{target},reverse=True)+[tag]+markers[:k][::-1]
                source_paths.append([ascent.copy(),descent])
            pending = row[k] if k < q and row[k] not in seen else None
            stage = [-1 if j == target else 2*k+1 if j == pending else 6*B+j+1
                     for j in range(m)]
            for j,value in enumerate(stage):
                if k:
                    change = value-previous[j]
                    if change:
                        couplings[j][markers[k-1]] = change
                else:
                    couplings[j][tag] = K+value
            previous = stage
        paths.append(source_paths)
    
    return dict(n=n, table=table, encoding=list(range(m)), span=2*span, heights=heights,
                biases=[2*b for b in biases],
                couplings=[{k:2*v for k,v in row.items()} for row in couplings], paths=paths)


def replay(device):
    n = device['n']
    span = device['span']
    heights = device['heights']
    biases = device['biases']
    couplings = [{int(key):value for key,value in row.items()} for row in device['couplings']]
    margins = [span, heights[0]]
    margins.extend(b-a for a,b in zip(heights,heights[1:]))

    def lower(bit,state):
        return biases[bit]+sum(value for other,value in couplings[bit].items() if other in state)

    def stable(state,drive):
        margins.extend(drive-lower(bit,state) if bit in state else lower(bit,state)+span-drive
                       for bit in range(n))

    for source,row in enumerate(device['table']):
        for command,(height,target) in enumerate(zip(heights,row)):
            state = {source}
            drive = 0
            up = []
            down = []
            stable(state,drive)
            while True:
                candidates = sorted((lower(bit,state)+span,bit)
                                    for bit in range(n) if bit not in state)
                if not candidates or candidates[0][0] > height:
                    break
                level,bit = candidates[0]
                margins.extend((level-drive,height-level))
                margins.extend(other-level for other,_ in candidates[1:])
                state.add(bit)
                drive = level
                up.append(bit)
                stable(state,drive)
            drive = height
            stable(state,drive)
            while True:
                candidates = sorted(((lower(bit,state),bit) for bit in state),reverse=True)
                if not candidates or candidates[0][0] < 0:
                    break
                level,bit = candidates[0]
                margins.extend((drive-level,level))
                margins.extend(level-other for other,_ in candidates[1:])
                state.remove(bit)
                drive = level
                down.append(bit)
                stable(state,drive)
            stable(state,0)
            assert state == {target}, (source,command,target,state)
            assert [up,down] == device['paths'][source][command], (source,command,up,down)
            expected = command+2+len(set(row[:command+1])-{source})
            assert len(up) == len(down) == expected
    margin = min(margins)
    assert margin > 0, margin
    return margin


def controls():
    tested = 0
    smallest = None
    for m,q in ((1,5),(2,4),(3,2)):
        for flat in product(range(m),repeat=m*q):
            table = [list(flat[i*q:(i+1)*q]) for i in range(m)]
            result = replay(compile_pairwise(table))
            smallest = result if smallest is None else min(smallest,result)
            tested += 1
    rng = random.Random(651970)
    for m,q in ((4,7),(8,5),(12,3)):
        for _ in range(12):
            table = [[rng.randrange(m) for _ in range(q)] for _ in range(m)]
            smallest = min(smallest,replay(compile_pairwise(table)))
            tested += 1
    print(json.dumps(dict(status='PASS',tables=tested,minimum_integer_margin=smallest),indent=2))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('table',type=Path,nargs='?')
    args = parser.parse_args()
    if not __debug__:
        parser.error('replay requires assertions')
    if args.table is None:
        controls()
    else:
        device = compile_pairwise(json.loads(args.table.read_text()))
        device['minimum_integer_margin'] = replay(device)
        print(json.dumps(device,indent=2))
