#!/usr/bin/env python3
"""Exact arithmetic replay for the seven-qubit scalar constraints in the seven-qubit model."""

from fractions import Fraction as Q
from math import comb


def krawtchouk(n, j, w):
    """Coefficient of z**j in (1+3*z)**(n-w)*(1-z)**w."""
    lower = max(0, j - n + w)
    upper = min(w, j)
    return sum(
        (-1)**i * 3**(j-i) * comb(w, i) * comb(n-w, j-i)
        for i in range(lower, upper + 1)
    )


def transform(a, spin_flip=False):
    n = len(a) - 1
    return tuple(
        sum((-1)**(w * spin_flip) * krawtchouk(n, j, w) * a[w]
            for w in range(n + 1))
        for j in range(n + 1)
    )


def check_scalar(a, rank):
    dimension = 2**(len(a) - 1)
    assert a[0] == 1 and all(v >= 0 for v in a)
    assert sum(a) == Q(dimension, rank)
    b = tuple(Q(rank, dimension) * v for v in transform(a))
    shadow = transform(a, spin_flip=True)
    assert all(bi >= ai for ai, bi in zip(a, b))
    assert all(si >= 0 for si in shadow)
    return b, shadow


def puncture(a, rank, child_rank):
    # The support and complement have opposite traces for nonidentity Paulis.
    return (Q(1), *(Q(4 * rank**2 * (7 - w), 7 * child_rank**2) * a[w]
                    for w in range(1, 7)))


def verify():
    c = Q(64, 13)
    rank = 26
    # All coefficients of the claimed identity are checked on a basis. The
    # expression uses a0 (rather than 1) to homogenize the identity.
    for w in range(8):
        a = [int(i == w) for i in range(8)]
        s = sum((-1)**i * v for i, v in enumerate(a))
        lhs = 5 * sum(a) - 24 * a[0]
        rhs = ((24 - c) * a[1] + 16 * (a[2] + a[3])
               + 8 * (a[4] + a[5]) + 2 * s)
        assert lhs - rhs == -krawtchouk(7, 1, w) + c * a[1]

    c5 = Q(16, 3)
    for w in range(6):
        a = [int(i == w) for i in range(6)]
        s = sum((-1)**i * v for i, v in enumerate(a))
        lhs = 3 * sum(a) - 16 * a[0]
        rhs = (16 - c5) * a[1] + 8 * (a[2] + a[3]) + 2 * s
        assert lhs - rhs == -krawtchouk(5, 1, w) + c5 * a[1]
    for w in (0, 4, 5):
        constant_term = 3 / Q(3, 16) if w == 0 else 0
        assert krawtchouk(5, 1, w) == constant_term - 3 + 2 * (-1)**w

    defects = []
    witnesses = (
        (Q(1), 0, Q(1, 26), 0, 0, 0, Q(37, 26), Q(32, 13)),
        (Q(1), 0, Q(6, 169), 0, Q(1, 169), 0, Q(240, 169), Q(32, 13)),
        (Q(1), 0, Q(87, 2366), Q(1, 2366), 0, Q(6, 2366),
         Q(3371, 2366), Q(5817, 2366)),
    )
    spin_distances = []
    for a in witnesses:
        b, shadow = check_scalar(a, rank)
        assert b[1] == a[1]
        for child_rank in (12, 52):
            check_scalar(puncture(a, rank, child_rank), child_rank)
        aq = puncture(a, rank, 12)
        f = 7 * Q(12**2, 64) * transform(aq)[1]
        sf = 7 * Q(12**2, 64) * transform(aq, spin_flip=True)[1]
        s = shadow[0]
        assert f == 4 - Q(169, 4) * (32*a[3] + 16*a[4] + 32*a[5] + 10*s)
        assert sf == 4 - Q(169, 4) * (80*a[3] + 16*a[4] + 24*a[5] + 10*s)
        defects.append((f, sf))
        spin_distances.append(7 * (12 - Q(12**2, 64) * transform(aq, True)[0]))
        if f == 0:
            double_puncture = (Q(1), *(Q(169 * comb(7 - w, 2), 21) * a[w]
                                       for w in range(1, 6)))
            check_scalar(double_puncture, 8)
    assert defects == [(4, 4), (0, 0), (0, 0)]
    assert spin_distances == [0, 0, Q(4, 7)]

    # The seven-qubit scalar relaxation alone admits a2=0.
    a = (Q(1), 0, 0, Q(1, 26), 0, 0, Q(19, 13), Q(63, 26))
    b, _ = check_scalar(a, rank)
    assert b[1] == a[1]
    assert 7 * Q(12**2, 64) * transform(puncture(a, rank, 12))[1] == -48

    # General polarization and time-reversal overlap bounds.
    for k, polarization, overlap in ((25, Q(5, 59), Q(125, 32)),
                                     (26, Q(1, 31), Q(13, 8))):
        c = Q(128, k)
        slack = 5*c - 24
        assert slack / (24 - c) == polarization
        assert Q(k*k, 128) * slack / 2 == overlap

    print("A49 exact replay passed: three joint rank-26 scalar witnesses,")
    print("both punctured defect identities, both zero-defect double punctures,")
    print("separation from the seven-qubit LP, and the spin-flip constants.")


if __name__ == "__main__":
    verify()
