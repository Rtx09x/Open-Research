#!/usr/bin/env python3
"""Exact transverse Jacobian and stabilizer checks at the specified 37-qubit code."""

from fractions import Fraction as Q
from math import comb
from pathlib import Path
import json
import sys
from zipfile import ZipFile


N = 37
DETECTED = 6
DENOMINATOR = 10**25
ROWS = (35,3,7,11,77,9,25,26,2,36,51,70,61,52,53,24,22,60,64,49,79,80,69,73,48,
        62,75,44,23,27,65,66,63,78,76,28,13,43,56,68,67,30,39,29,21,74,40,8,72,42,
        71,31,14,58,0,59,32,50,12,10,55,17,33,34,57,1,47,41,54,20,19,38)


def main():
    folder = Path(__file__).resolve().parent


    from check_normal_rank import Ball, check_rank, check_simple_quadrupole, pad
    from check_nineteen_moduli import invert
    from check_thirty_seven_moduli import CENTER_NUM, RADIUS

    center = (Q(1),) + tuple(Q(q,DENOMINATOR) for q in CENTER_NUM)
    bound = check_rank(center,RADIUS,invert,N,DETECTED,ROWS)
    assert bound<Q(24,10**8)
    print("Certified normal rank 72. Inverse perturbation bound, displayed",float(bound))
    quad = check_simple_quadrupole(center,RADIUS,N,((151,152),(116,117),(93,94)))
    print("Certified simple quadrupole, displayed",quad)

    word = pad([Ball(center[0])] + [Ball(q,RADIUS) for q in center[1:]],N)
    moment = sum(comb(N,w)*(2*w-N)**7*a*a for w,a in enumerate(word))
    assert moment.center+moment.radius < -38_000_000_000
    print("Certified rank-at-most-seven observable with nonzero logical leakage.")


if __name__ == "__main__":
    main()
