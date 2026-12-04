"""Independent exact verification of the spin-Laguerre polynomial signs."""

from collections import defaultdict
from fractions import Fraction as Q
import json
from math import comb, factorial, lcm
from pathlib import Path


COEFFICIENTS = [-1000000, -355947, -26123, 25549, 8140, -9380, -7494, -2034]
D = Q(363, 200)
CAP = Q(1, 5000)
TABLE=Path(__file__).with_name("finite_rows.json")


def negative_transform_coefficients(coefs):
    return [(1 - 2*(-1)**j)*value for j, value in enumerate(coefs)]


def basis_coefficients(coefs):
    return [(-2)**h * sum(coefs[j]*comb(j,h) for j in range(h, len(coefs)))
            for h in range(len(coefs))]


def multiply(a, b):
    result = defaultdict(Q)
    for (i, j), av in a.items():
        for (k, l), bv in b.items():
            result[i+k,j+l] += av*bv
    return {key: value for key, value in result.items() if value}


def shifted_numerator(coefs, shift):
    """Clear the positive denominator of p(u, x+shift)."""
    degree = len(coefs) - 1
    result = defaultdict(Q)
    for h, value in enumerate(basis_coefficients(coefs)):
        term = {(0,0): Q(value, factorial(h))}
        for i in range(h):
            term = multiply(term, {(0,0): shift, (0,1): 1, (1,0): -i*(i+1)})
        for i in range(h, degree):
            term = multiply(term, {(0,0): 1, (1,0): -i})
        for key, coefficient in term.items():
            result[key] += coefficient
    return result


def lower_envelope(poly, left, right, degree):
    """Return a coefficientwise lower polynomial on this u interval."""
    width = right - left
    lower = []
    for k in range(degree + 1):
        shifted = [sum(comb(j,h)*poly[j,k]*left**(j-h) for j in range(h,degree+1))
                   for h in range(degree+1)]
        lower.append(shifted[0] + sum(min(Q(0),value)*width**h
                                      for h,value in enumerate(shifted[1:],1)))
    return lower


def trim(poly):
    while len(poly) > 1 and not poly[-1]:
        poly.pop()


def remainder(a, b):
    current = list(a)
    while len(current) >= len(b) and any(current):
        shift = len(current) - len(b)
        ratio = current[-1] / b[-1]
        for i, value in enumerate(b):
            current[i+shift] -= ratio*value
        trim(current)
    return current


def variations(values):
    signs = [value > 0 for value in values if value]
    return sum(x != y for x, y in zip(signs, signs[1:]))


def sturm_on_positive_ray(poly):
    seq = [poly]
    if len(poly) > 1:
        seq.append([j*poly[j] for j in range(1, len(poly))])
        while any(next_poly := [-v for v in remainder(seq[-2],seq[-1])]):
            seq.append(next_poly)
    return variations([p[0] for p in seq]), variations([p[-1] for p in seq])


def verify_uniform(coefs, shift):
    degree = len(coefs) - 1
    poly = shifted_numerator(coefs, shift)
    limit = [poly[0,h] for h in range(degree+1)]
    roots = sturm_on_positive_ray(limit)
    assert limit[0] > 0 and limit[-1] > 0 and roots[0] == roots[1]
    pending = [(Q(0), CAP, 0)]
    counts = defaultdict(int)
    while pending:
        left, right, depth = pending.pop()
        bound = lower_envelope(poly, left, right, degree)
        if bound[0] > 0 and bound[-1] > 0:
            v0, vinfty = sturm_on_positive_ray(bound)
            if v0 == vinfty:
                counts[depth] += 1
                continue
        assert depth < 14, (shift, left, right)
        midpoint = (left + right)/2
        pending.extend([(left, midpoint, depth+1), (midpoint, right, depth+1)])
    assert sum(Q(count, 2**depth) for depth,count in counts.items()) == 1
    return limit[0], roots, dict(sorted(counts.items()))


def verify_critical():
    rows = json.loads(TABLE.read_text())["critical"]
    assert [row["t"] for row in rows] == list(range(1,49))
    counts = [0,0]
    for row in rows:
        n,t,coefs = row["n"],row["t"],row["c"]
        d = 2*t+1
        assert n == 200*d*(d+1)//363 and len(coefs) <= n+1
        denominators = [comb(n,h) for h in range(len(coefs))]
        scale = lcm(*denominators)
        tests = [[value*(scale//den) for value,den in zip(basis_coefficients(values),denominators)]
                 for values in (coefs,negative_transform_coefficients(coefs))]
        for ell in range(n+1):
            binomials = [comb(ell,h)*comb(ell+h,h) for h in range(len(coefs))]
            for i,coefficients in enumerate(tests):
                if i == 1 or ell >= d:
                    assert sum(a*b for a,b in zip(coefficients,binomials)) > 0, (t,n,ell,i)
                    counts[i] += 1
    return counts


if __name__ == "__main__":
    print("p, n >= 5000:", verify_uniform(COEFFICIENTS, D))
    print("q, n >= 5000:", verify_uniform(negative_transform_coefficients(COEFFICIENTS), Q(0)))
    print("critical p and q signs:", verify_critical())
