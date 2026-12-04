#!/usr/bin/env python3
"""Independently check finite spin-enumerator exclusions with exact arithmetic."""

import argparse
from fractions import Fraction
import json
from math import comb, factorial, lcm
from pathlib import Path


HERE = Path(__file__).resolve().parent
EXPECTED = {
    3: (31, 32), 4: (50, 51), 5: (73, 74), 6: (101,), 7: (133,), 8: (169, 170),
}


def demand(condition, message):
    if not condition:
        raise ValueError(message)


def basis(rank, k):
    """Newton polynomial coefficient at the integer spin rank."""
    return comb(rank, k)*comb(rank+k, k)


def denominator(n, k):
    return (n+k+1)*comb(n+k, k)*comb(n, k)


def wigner_transform(n, r, u, factorials):
    """Single independent Wigner-6j factorial sum in the spin normalization."""
    f = factorials
    triangle = Fraction(f[n-r]*f[r]**2*f[n-u]*f[u]**2, f[n+r+1]*f[n+u+1])
    total = Fraction(0)
    for z in range(n+max(r, u), min(2*n, n+r+u)+1):
        total += Fraction((-1)**z*f[z+1],
                          f[z-n-r]**2*f[z-n-u]**2*f[2*n-z]*f[n+r+u-z]**2)
    return (-1)**(n+r+u)*(2*r+1)*triangle*total


def binomial_transform(n, r, u):
    return (2*r+1)*sum(
        (Fraction((-1)**k*basis(r, k)*basis(u, k), denominator(n, k))
         for k in range(min(r, u)+1)),
        Fraction(0),
    )


def read_certificate(path):
    document = json.loads(path.read_text())
    n, t = document["n"], document["t"]
    equality, inequalities = document["eq"], document["nonnegative"]
    demand(type(n) is int and type(t) is int and 1 <= t and 2*t < n,
           "expected physical integers with 1 <= 2t < n")
    demand(len(equality) == 2*t+2 and all(type(w) is int for w in equality),
           "wrong equality weights or detection order")
    demand(path.name == f"n{n}_t{t}.json", "filename has mismatched radius or length")
    seen = set()
    count = 2*n-2*t+1
    for i, value in inequalities:
        demand(type(i) is int and 0 <= i < count and i not in seen,
               "invalid or doubled inequality row")
        demand(type(value) is int and value > 0, "nonnegative multiplier must be a positive integer")
        seen.add(i)
    return n, t, equality, inequalities


def combined_columns(n, t, equality, inequalities):
    """Return one common denominator and an integer numerator for every coefficient."""
    difference = [0]+equality[2:]+[0]*(n-2*t)
    shadow = [0]*(n+1)
    split = n-2*t
    for index, value in inequalities:
        if index < split:
            difference[index+2*t+1] = value
        else:
            shadow[index-split] = value
    active = [r for r in range(n+1) if difference[r] or shadow[r]]
    top = max(active, default=0)
    common = lcm(*(denominator(n, k) for k in range(top+1)))
    ordinary_coefficients = [0]*(top+1)
    shadow_coefficients = [0]*(top+1)
    for r in active:
        for k in range(r+1):
            value = (2*r+1)*basis(r, k)
            ordinary_coefficients[k] += 2*difference[r]*value
            shadow_coefficients[k] += shadow[r]*value
    scaled = [(-1)**k*(common//denominator(n, k)) for k in range(top+1)]
    for u in range(n+1):
        value = common*(equality[1]+(equality[0] if u == 0 else 0)-difference[u])
        value += sum(basis(u, k)*scaled[k]
                     *(ordinary_coefficients[k]+(-1)**u*shadow_coefficients[k])
                     for k in range(min(u, top)+1))
        yield value, common


def direct_column(n, t, equality, inequalities, u, factorials):
    """Independent aggregate on selected columns without Newton-basis contraction."""
    def coefficient(r):
        wigner = wigner_transform(n, r, u, factorials)
        demand(wigner == binomial_transform(n, r, u), f"spin formula mismatch at {(n, r, u)}")
        return wigner

    total = Fraction(equality[1]+(equality[0] if u == 0 else 0))
    for r, multiplier in enumerate(equality[2:], 1):
        if multiplier:
            total += multiplier*(2*coefficient(r)-(r == u))
    for index, multiplier in inequalities:
        if index < n-2*t:
            r = index+2*t+1
            total += multiplier*(2*coefficient(r)-(r == u))
        else:
            r = index-(n-2*t)
            total += multiplier*(-1)**u*coefficient(r)
    return total


def verify_certificate(path):
    n, t, equality, inequalities = read_certificate(path)
    columns = [Fraction(value, common)
               for value, common in combined_columns(n, t, equality, inequalities)]
    highest = max(columns)
    maximum_ranks = [u for u, value in enumerate(columns) if value == highest]
    fact = [factorial(k) for k in range(2*n+2)]
    samples = sorted({0, 1, n//2, n, *maximum_ranks})
    for u in samples:
        direct = direct_column(n, t, equality, inequalities, u, fact)
        demand(direct == columns[u], f"independent Wigner aggregate mismatch at n={n}, column {u}")
    mass = Fraction(n+1, 2)
    constant = equality[0]+mass*equality[1]
    gap = constant-mass*highest
    demand(gap > 0, f"nonpositive separation margin for {path.name}")
    return {
        "n": n, "t": t, "distance_target": 2*t+1, "columns_checked": n+1,
        "positive_inequality_weights": len(inequalities),
        "maximum_column_ranks": maximum_ranks, "direct_wigner_columns": samples,
        "gap_exact": str(gap), "gap_per_1e8_display": format(float(gap/10**8), ".12f"),
    }


def contiguous_floors(records):
    tests = sorted({row["t"] for row in records})
    checked = {(row["t"], row["n"]) for row in records}
    windows = []
    for t in tests:
        # Prior strict GAP_BOUND inequality: 1813801*n > 1e6*(2t+1)*(2t+2).
        prior = 1+1_000_000*(2*t+1)*(2*t+2)//1_813_801
        first_possible = prior
        while (t, first_possible) in checked:
            first_possible += 1
        windows.append({"t": t, "prior_analytic_floor": prior,
                        "contiguous_exclusions": list(range(prior, first_possible)),
                        "combined_floor": first_possible})
    return windows


def verify_prior_boundaries(windows):
    """Re-evaluate both ordinary-spin polynomial signs at prior critical lengths."""
    ledger = json.loads((HERE/"finite_rows.json").read_text())
    previous = {row["t"]: row["c"] for row in ledger["critical"]}
    results = []
    for window in windows:
        t = window["t"]
        n = window["prior_analytic_floor"]-1
        coefficients = previous[t]
        primal, dual = [], []
        for rank in range(n+1):
            newton = [Fraction(basis(rank, h), comb(n, h)) for h in range(len(coefficients))]
            basis_values = [sum((-2)**h*comb(j, h)*newton[h] for h in range(j+1))
                            for j in range(len(coefficients))]
            products = [a*b for a, b in zip(coefficients, basis_values)]
            dual.append(sum((1-2*(-1)**j)*v for j, v in enumerate(products)))
            if rank >= 2*t+1:
                primal.append(sum(products))
        demand(min(primal) > 0 and min(dual) > 0, f"prior boundary failed at {(n, t)}")
        results.append({"n": n, "t": t, "logical_minimum": str(min(primal)),
                        "physical_dual_minimum": str(min(dual))})
    return results


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("certificates", type=Path, nargs="*", help="optionally check selected files")
    parser.add_argument("--check-prior", action="store_true",
                        help="also re-evaluate the prior critical-length polynomials")
    args = parser.parse_args()
    files = args.certificates or sorted((HERE/"finite").glob("*.json"))
    records = sorted((verify_certificate(path) for path in files), key=lambda r: (r["t"], r["n"]))
    keys = {(row["t"], row["n"]) for row in records}
    demand(len(keys) == len(records), "duplicate exclusion files")
    windows = contiguous_floors(records)
    if not args.certificates:
        demand(keys == {(t, n) for t, lengths in EXPECTED.items() for n in lengths},
               "default certificate set does not match the expected exclusion windows")
        demand(all(tuple(row["contiguous_exclusions"]) == EXPECTED[row["t"]] for row in windows),
               "the claimed windows do not start at the prior floors")
    result = {"status": "PASS", "exclusions": records, "windows": windows}
    if args.check_prior:
        result["prior_boundary_polynomials"] = verify_prior_boundaries(windows)
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
