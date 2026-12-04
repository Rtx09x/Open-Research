"""Check the physical power channels, local error span, and exact ladder norm."""

from fractions import Fraction
from itertools import combinations, product
from math import comb, factorial, sqrt

import numpy as np


def kron_all(matrices):
    out = np.ones((1, 1), dtype=complex)
    for matrix in matrices:
        out = np.kron(out, matrix)
    return out


def spin_check(n):
    identity = np.eye(2**n)
    one = np.eye(2)
    plus = np.array([[0, 0], [1, 0]], dtype=complex)
    z = np.diag([-1, 1])
    x = plus + plus.T
    y = 1j * (plus - plus.T)
    local = lambda op, i: kron_all([op if h == i else one for h in range(n)])
    raises = [local(plus, i) for i in range(n)]
    jz = sum(local(z / 2, i) for i in range(n))
    singlets = []
    for i, j in combinations(range(n), 2):
        pair = sum(local(p, i) @ local(p, j) for p in (x, y, z))
        singlets.append(sqrt(8) / (4 * (n + 1)) * (identity - pair))
    paulis = [(sum(v != 0 for v in label),
               kron_all([(one, x, y, z)[v] for v in label]))
              for label in product(range(4), repeat=n)]
    for sign in (1, -1):
        directions = raises if sign == 1 else [op.T for op in raises]
        q = sum(directions) * (2 / (n + 1))
        b = (2 * jz + sign * identity) / (n + 1)
        assert np.allclose(q.T @ q + b.T @ b + sum(d.T @ d for d in singlets), identity)
        finals = [np.exp(2j * np.pi * h * np.arange(n) / n) for h in range(n)]
        finish = [sum(coef * op for coef, op in zip(row, directions)) / n for row in finals]
        finish += [op.T / sqrt(n) for op in directions]
        for r in range(1, min(3, n) + 1):
            paths = []
            for h in range(r - 1):
                paths.extend(f @ np.linalg.matrix_power(q, h) for f in [b, *singlets])
            end = [f @ np.linalg.matrix_power(q, r - 1) for f in finish]
            paths.extend(end)
            assert np.allclose(end[0], (n + 1) / (2 * n) * np.linalg.matrix_power(q, r))
            assert np.allclose(sum(e.conj().T @ e for e in paths), identity)
            for weight, pauli in paulis:
                if weight > r:
                    assert all(abs(np.vdot(pauli, e)) < 1e-10 for e in paths)


def ladder_check(n, ell):
    scale = Fraction(2, n + 1) ** (2 * ell)
    direct = scale * sum(factorial(w + ell) // factorial(w)
                         * (factorial(n - w) // factorial(n - w - ell))
                         for w in range(n - ell + 1))
    vandermonde = scale * factorial(ell) ** 2 * comb(n + ell + 1, 2 * ell + 1)
    closed = Fraction((n + 1) * 4**ell, (2 * ell + 1) * comb(2 * ell, ell))
    for index in range(1, ell + 1):
        closed *= 1 - Fraction(index**2, (n + 1)**2)
    assert direct == vandermonde == closed


if __name__ == "__main__":
    for n in range(1, 6):
        spin_check(n)
    for n in range(1, 51):
        for ell in range(n + 1):
            ladder_check(n, ell)
    print("Physical witnesses pass for n=1..5, both signs and orders up to three.")
    print("The three ladder formulas agree exactly in all 1325 cases for n=1..50.")
