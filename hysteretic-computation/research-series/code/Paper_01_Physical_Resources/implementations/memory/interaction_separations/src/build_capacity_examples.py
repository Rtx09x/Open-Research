#!/usr/bin/env python3


from __future__ import annotations
import json
from pathlib import Path
import numpy as np
from scipy.optimize import Bounds, LinearConstraint, milp
from scipy.sparse import csr_matrix

ROOT = Path(__file__).resolve().parents[1]


def find_cycle(n: int, k: int, seed: int = 8102026) -> list[int]:
    lows = [s for s in range(1 << n) if s.bit_count() == k]
    highs = [s for s in range(1 << n) if s.bit_count() == k + 1]
    assert len(lows) <= len(highs)
    edges = [(a, a | (1 << i)) for a in lows for i in range(n) if not (a >> i) & 1]
    ne, nv = len(edges), len(edges) + len(highs)
    rows, lb, ub = [], [], []
    for a in lows:
        row = np.zeros(nv)
        for e, (s, t) in enumerate(edges):
            if s == a:
                row[e] = 1
        rows.append(row); lb.append(2); ub.append(2)
    for j, b in enumerate(highs):
        row = np.zeros(nv)
        for e, (s, t) in enumerate(edges):
            if t == b:
                row[e] = 1
        row[ne + j] = -2
        rows.append(row); lb.append(0); ub.append(0)
    rng = np.random.default_rng(seed + n)
    objective = rng.uniform(size=nv)
    for iteration in range(200):
        sol = milp(objective, integrality=np.ones(nv), bounds=Bounds(0, 1),
                   constraints=LinearConstraint(csr_matrix(np.array(rows)), lb, ub),
                   options={'time_limit': 20})
        if sol.x is None:
            raise RuntimeError(f'No MILP witness: {sol.message}')
        selected = [edges[e] for e in range(ne) if sol.x[e] > .5]
        adj = {}
        for a, b in selected:
            adj.setdefault(a, []).append(b)
            adj.setdefault(b, []).append(a)
        assert all(len(v) == 2 for v in adj.values())
        todo = set(adj); components = []
        while todo:
            s = min(todo); comp = {s}; stack = [s]; todo.remove(s)
            while stack:
                for v in adj[stack.pop()]:
                    if v in todo:
                        todo.remove(v); comp.add(v); stack.append(v)
            components.append(comp)
        if len(components) == 1:
            start = min(lows); previous = None; current = start; path = []
            while not path or current != start:
                path.append(current)
                nxt = next(v for v in sorted(adj[current]) if v != previous)
                previous, current = current, nxt
            assert len(path) == 2 * len(lows)
            print(f'n={n}, k={k}: certified cycle candidate of length {len(path)}, MILP rounds {iteration+1}')
            return path
        for comp in components:
            
            
            row = np.zeros(nv)
            for e, (a, b) in enumerate(edges):
                if (a in comp) != (b in comp):
                    row[e] = 1
            rows.append(row); lb.append(2); ub.append(np.inf)
    raise RuntimeError('Subtour cut limit exceeded')


def main() -> None:
    for n, k in ((6, 2), (7, 3)):
        path = find_cycle(n, k)
        result = {'n': n, 'k': k, 'period': len(path)//2, 'path': path,
                  'method': 'optional numerical discovery; independently exact-verified by verify.py'}
        (ROOT / 'results' / f'capacity_cycle_n{n}.json').write_text(json.dumps(result, indent=2)+'\n')

if __name__ == '__main__':
    main()
