#!/usr/bin/env python3


import argparse
import json
from replay import replay


def witness(m):
    if m < 6:
        raise ValueError('The uniform cyclic construction starts at six logical states.')
    if m == 7:
        bias, span, low, high = -3, 11, 6, 9
        coupling = [0, -3, 5, 0, 0, -1, 4]
    else:
        bias, span, low, high = -1, 4, 4, 7
        coupling = [3]*m
        coupling[1], coupling[2], coupling[3] = 0, 3, 1
        coupling[-3], coupling[-2], coupling[-1] = 1, 1, 2
    parameters = []
    for i in range(m):
        parameters.append(bias)
        parameters.extend(coupling[(i-j)%m] for j in range(m) if j != i)
    parameters.extend((span,low,high))
    encoding = [1 << i for i in range(m)]
    table = [[(i+1)%m,(i-1)%m] for i in range(m)]
    paths = [[[[a], [i]], [[(i-2)%m,b], [i,a,(i-2)%m]]] for i,(a,b) in enumerate(table)]
    return dict(n=m,encoding=encoding,table=table,parameters=parameters,paths=paths,
                minimum_integer_slack=1,name=f'counter_reverse_{m}')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('states', type=int, nargs='?')
    args = parser.parse_args()
    if args.states is not None:
        data = witness(args.states)
        assert replay(data) == ([(1,1),(3,3)],1)
        print(json.dumps(data, indent=2))
    else:
        for m in list(range(6,41)) + [64,100]:
            assert replay(witness(m)) == ([(1,1),(3,3)],1)
        print('Cyclic pairwise reversal replay passed for m=6 through 40, 64 and 100.')
