#!/usr/bin/env python3


from __future__ import annotations
from fractions import Fraction
from functools import reduce
from math import gcd, lcm
import json
import numpy as np
from scipy.optimize import linprog
from verify import RESULTS, require, all_cycles, winner_matrix


def main() -> None:
    certs = []
    for index, path in enumerate(all_cycles()):
        matrix, labels = winner_matrix(path)
        a = np.asarray(matrix, dtype=float)
        
        eq = np.vstack([a.T, np.ones((1, len(a)))])
        result = linprog(np.zeros(len(a)), A_eq=eq,
                         b_eq=np.r_[np.zeros(a.shape[1]), 1.0],
                         bounds=(0, None), method='highs')
        require(result.success, f'No dual found for cycle {index}')
        fractions = [Fraction(float(v)).limit_denominator(1_000_000) for v in result.x]
        denominator = lcm(*(v.denominator for v in fractions))
        y = [int(v*denominator) for v in fractions]
        factor = reduce(gcd, y)
        require(factor > 0 and all(v >= 0 for v in y), 'Invalid normalized dual')
        y = [v//factor for v in y]
        residual = [sum(y[r]*matrix[r][j] for r in range(len(y)))
                    for j in range(len(matrix[0]))]
        require(not any(residual), 'Rationalized dual residual is not exactly zero')
        certs.append({'id': index, 'path': list(path), 'weights': y,
                      'matrix': matrix, 'labels': labels})
    require(len(certs) == 16, 'Incomplete cycle enumeration')
    (RESULTS/'regenerated_dual_certificates.json').write_text(json.dumps(certs, indent=2)+'\n')
    print('PASS: regenerated all 16 nonnegative integer duals; every residual is exactly zero.')


if __name__ == '__main__':
    main()
