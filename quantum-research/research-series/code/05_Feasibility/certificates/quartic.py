"""Exact irrep-block replay for the ungauged frame degree-four moments."""
from fractions import Fraction as Q
from pathlib import Path
import json
import sys

HERE = Path(__file__).resolve().parent
CONTEXT = HERE
sys.path.insert(0, str(CONTEXT))
from spin_transform import dot, macwilliams


def check(n, k, cutoff, a):
    size = n + 1
    transform = macwilliams(n)
    dims = [2*r+1 for r in range(size)]
    signs = [(-1)**(n-r) for r in range(size)]
    b = [k*dot(row, a) for row in transform]
    shadow = [sum((-1)**r*x*y for r, (x, y) in enumerate(zip(row, a)))
              for row in transform]
    assert a[0] == 1 and sum(a) == Q(size, k)
    assert min(a) >= 0 and min(shadow) >= 0
    assert all(x >= y for x, y in zip(b, a))
    assert b[:cutoff+1] == a[:cutoff+1]
    # Projectors resolve the symmetric square of the full vector space.
    logical_dims = [k*(k+p)//2 for p in signs]
    holomorphic = [s / (size*d*h) for s, d, h in zip(shadow, dims, logical_dims)]
    assert min(holomorphic) >= 0
    assert sum(d*h for d, h in zip(dims, logical_dims)) == size*k*(size*k+1)//2
    assert sum(v*d*h for v, d, h in zip(holomorphic, dims, logical_dims)) == 1
    assert sum(s*p/size for s, p in zip(shadow, signs)) == Q(1, k)
    # Recompute every balanced covariance via the pair-spin block masses
    # (and swap) directly. X_r has eigenvalue (-1)^r M[r][J] on spin J.
    trace_covariance = []
    traceless_covariance = []
    for r, d in enumerate(dims):
        weight = [(-1)**r*x*s/size for x, s in zip(transform[r], shadow)]
        trace_part = sum(weight)/k
        traceless_part = dot(weight, signs) - trace_part
        trace_covariance.append(trace_part/d)
        traceless_covariance.append(traceless_part/(d*(k*k-1)))
        assert trace_part == a[r]/(size*k)
        assert traceless_part == (b[r]-a[r])/(size*k)
    assert min(trace_covariance) >= 0 and min(traceless_covariance) >= 0
    assert all(x == 0 for x in traceless_covariance[:cutoff+1])
    assert trace_covariance[0] == Q(1, size*k)
    assert sum(d*(v+(k*k-1)*w) for d,v,w in
               zip(dims, trace_covariance, traceless_covariance)) == 1
    return len(holomorphic), len(trace_covariance) + len(traceless_covariance)


def main():
    # Full-frame checks at K=3,4,5 also exercise the general logical factors.
    for n in (2,3,4):
        size=n+1
        check(n, size, 0, [Q(1)] + [Q(0)]*n)
    records = json.loads((CONTEXT / 'scalar_points.json').read_text())
    for point in records:
        n = point['n']
        hp, bp = check(n, 2, 6, list(map(Q, point['a'])))
        print(f'n={n}, t=3: feasible all-quadratic-test Gram, {hp} holomorphic '
              f'and {bp} balanced spin blocks, with exact crossing and KL null rows.')


if __name__ == '__main__':
    main()
