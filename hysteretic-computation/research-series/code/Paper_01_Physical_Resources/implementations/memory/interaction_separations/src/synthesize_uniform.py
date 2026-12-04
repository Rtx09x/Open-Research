#!/usr/bin/env python3


from __future__ import annotations
import json
import numpy as np
from scipy.optimize import linprog
from synthesize_six import random_cycles, synth
from verify import RESULTS, require, make_pairwise, model_check


def main() -> None:
    n = 6
    for attempt, path in enumerate(random_cycles(n, 2, 10, 400, seed=10102026), 1):
        _, matrix, labels, pairs = synth(path, n)
        nv = matrix.shape[1]
        eq = np.zeros((n-1, nv))
        for i in range(1, n):
            eq[i-1, i] = 1
            eq[i-1, n+i] = -1
            eq[i-1, 0] = -1
            eq[i-1, n] = 1
        obj = np.zeros(nv)
        obj[-2] = 1
        result = linprog(obj, A_ub=-matrix, b_ub=-np.ones(len(matrix)),
                         A_eq=eq, b_eq=np.zeros(n-1),
                         bounds=[(None, None)]*(2*n)+[(0, None)]*(nv-2*n),
                         method='highs')
        if not result.success:
            continue
        
        integer = np.rint(5*result.x).astype(np.int64)
        if np.max(np.abs(integer/5-result.x)) > 1e-7:
            continue  
        require(all(v >= 5 for v in matrix @ integer), 'Integer LP slack check failed')
        require(all(v == 0 for v in eq.astype(np.int64) @ integer), 'Unequal spans')
        j = [[0]*n for _ in range(n)]
        for val, (i, k) in zip(integer[2*n:], pairs):
            j[i][k] = int(val)
        model = make_pairwise(n, integer[:n].tolist(), integer[n:2*n].tolist(),
                              j, int(integer[-2]), list(path), 'resynthesized_uniform_six')
        audit = model_check(model)
        output = {'attempts': attempt, 'seed': 10102026,
                  'model': model, 'exact_audit': audit}
        (RESULTS/'uniform_resynthesis.json').write_text(json.dumps(output, indent=2)+'\n')
        print(f"PASS: exact uniform-span six-element counter found on candidate {attempt}")
        print('Saved results/uniform_resynthesis.json; original witness not overwritten.')
        return
    raise RuntimeError('No exact denominator-five witness found in this finite search')


if __name__ == '__main__':
    main()
