"""Check the all-radius spin moment lower bound using only rational arithmetic."""
from fractions import Fraction
from math import comb, factorial
from pathlib import Path
import json

HERE = Path(__file__).resolve().parent
GAP = Fraction(1_813_801, 1_000_000)
CUTOFF = 5000


def newton_coordinates(coefficients):
    """Coordinates for the factorial polynomials U_h, including (-2)^h."""
    return [
        (-2) ** h * sum(comb(j, h) * coefficients[j] for j in range(h, len(coefficients)))
        for h in range(len(coefficients))
    ]


def compactified_coefficients(constant, slope, logical):
    """Direct product in the unnormalized tensor-product Bernstein basis.

    Any two such basis elements multiply by adding both degrees and both indices.
    No point sampling, interpolation or floating point enters.
    """
    degree = len(constant) - 1
    scale = GAP.denominator * CUTOFF
    offset = int(GAP * scale) if logical else 0
    transform = [1 if logical else 1 - 2 * (-1) ** j for j in range(degree + 1)]
    start = newton_coordinates([v * s for v, s in zip(constant, transform)])
    end = newton_coordinates([(v + w) * s for v, w, s in zip(constant, slope, transform)])
    out = [[0] * (degree + 1) for _ in range(degree + 2)]
    for h in range(degree + 1):
        coeffs = [[start[h]], [end[h]]]
        for r in range(degree):
            if r < h:
                corners = ((offset, scale), (offset - r * (r + 1) * (scale // CUTOFF), scale))
            else:
                corners = ((scale, 0), (scale - r * (scale // CUTOFF), 0))
            product = [[0] * (r + 2) for _ in range(r + 3)]
            for i, row in enumerate(coeffs):
                for j, value in enumerate(row):
                    for di, edge in enumerate(corners):
                        product[i + di][j] += value * edge[0]
                        product[i + di][j + 1] += value * edge[1]
            coeffs = product
        multiplier = factorial(degree) // factorial(h)
        for i, row in enumerate(coeffs):
            for j, value in enumerate(row):
                out[i][j] += multiplier * value
    return [
        [Fraction(value, comb(degree + 1, i) * comb(degree, j)) for j, value in enumerate(row)]
        for i, row in enumerate(out)
    ]


def bisect(coefficients):
    """De Casteljau split of an ordinary Bernstein coefficient row at one half."""
    left, right = [], []
    while coefficients:
        left.append(coefficients[0])
        right.append(coefficients[-1])
        coefficients = [(a + b) / 2 for a, b in zip(coefficients, coefficients[1:])]
    return left, list(reversed(right))


def prove_positive(rows, depth=0):
    if all(min(row) > 0 for row in rows):
        return 1, depth
    if depth >= 20:
        raise ValueError("rectangle positivity unproved")
    halves = [bisect(row) for row in rows]
    left = prove_positive([pair[0] for pair in halves], depth + 1)
    right = prove_positive([pair[1] for pair in halves], depth + 1)
    return left[0] + right[0], max(left[1], right[1])


def positive_on_ranks(n, t, coefficients):
    """Integer binomial test, scaled by a common denominator at this n."""
    degree = len(coefficients) - 1
    if degree > n:
        return False
    p = newton_coordinates(coefficients)
    q = newton_coordinates([(1 - 2 * (-1) ** j) * v for j, v in enumerate(coefficients)])
    denominator = factorial(degree)
    for i in range(degree):
        denominator *= n - i
    # U_h(ell) = binom(ell,h) binom(ell+h,h) / binom(n,h).
    factors = [denominator // comb(n, h) for h in range(degree + 1)]
    for ell in range(n + 1):
        weights = [comb(ell, h) * comb(ell + h, h) * factors[h] for h in range(degree + 1)]
        if sum(a * b for a, b in zip(weights, q)) <= 0:
            return False
        if ell >= 2*t + 1 and sum(a * b for a, b in zip(weights, p)) <= 0:
            return False
    return True


def main():
    cert = json.loads((HERE / 'coefficients.json').read_text())
    for logical in (True, False):
        block = compactified_coefficients(cert['constant'], cert['slope'], logical)
        leaves, depth = prove_positive(block)
        print(f'All n >= {CUTOFF}, {"logical" if logical else "dual"}: {leaves} positive rectangles, max depth {depth}.')
    previous = json.loads((HERE / 'finite_rows.json').read_text())
    previous = {row['t']: row['c'] for row in previous['critical']}
    t = 1
    n = 0
    while True:
        d = 2*t + 1
        n = d * (d + 1) * GAP.denominator // GAP.numerator
        if n >= CUTOFF:
            break
        witnesses = [previous[t]] + cert['small_witnesses']
        if not any(positive_on_ranks(n, t, c) for c in witnesses):
            raise ValueError(f'No finite certificate at t={t}, n={n}')
        t += 1
    print(f'Exact signs at all {t-1} finite critical lengths, first uniform case t={t}, n={n}.')
    # At every smaller n take its least newly excluded t. The older direct proof
    # treats all except 48 lengths. This replay avoids any length transport.
    direct_t = 1
    count = 0
    for length in range(1, CUTOFF):
        while (2*direct_t + 1)*(2*direct_t + 2)*GAP.denominator < GAP.numerator*length:
            direct_t += 1
        gap_product = (2*direct_t + 1)*(2*direct_t + 2)
        if 200*gap_product >= 363*length:
            continue
        if not any(positive_on_ranks(length, direct_t, c) for c in cert['small_witnesses']):
            raise ValueError(f'Missing direct witness at n={length}, t={direct_t}')
        count += 1
    print(f'Exact direct signs at all {count} short lengths newly excluded beyond the previous direct proof.')
    d = 401
    print(f'At t=200, n_min >= {1 + d*(d+1)*GAP.denominator//GAP.numerator:,}.')


if __name__ == '__main__':
    main()
