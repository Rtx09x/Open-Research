#!/usr/bin/env python3
"""Verify the 37-qubit construction directly from its explicit coefficient table."""
from fractions import Fraction as Q
from math import comb

# For a weight divisible by four, the first number multiplies sqrt(5).
# For the other even weights, the second number multiplies sqrt(5).
FREE_AMPLITUDES = [
    ("-5670/221", "-537/221"),
    ("105/221", "-76/1105"),
    ("1064/18785", "217/18785"),
    ("17437/413270", "-967/2066350"),
    ("-263452/96085275", "-132133/96085275"),
    ("643134/185764865", "-48429/928824325"),
    ("75254/219540295", "2841/219540295"),
    ("-60851/506631450", "-11313/844385750"),
    ("826546/4272591895", "-479261/12817775685"),
    ("-332931/1256644675", "64166/6283223375"),
    ("125428/753986805", "12123/251328935"),
    ("1043/1575730", "-33/7878650"),
    ("328/993395", "317/2980185"),
    ("-32/13485", "-1/22475"),
    ("-4074/4202825", "-101/4202825"),
    ("-371/57970", "-59/289850"),
    ("2/2805", "23/2805"),
    ("1", "0"),
    ("0", "1"),
]
ZERO = (Q(0),)*4
ALPHA = Q(1744,667545)
BETA = Q(169722475,17824653081)
assert BETA > 0


def multiply(x,y):
    """Coordinates on 1, sqrt(5), J, sqrt(5) J, with J^2=-BETA."""
    value=list(ZERO)
    for i,a in enumerate(x):
        if not a:
            continue
        for j,b in enumerate(y):
            if not b:
                continue
            repeated=i&j
            factor=(5 if repeated&1 else 1) * (-BETA if repeated&2 else 1)
            value[i^j]+=factor*a*b
    return value


def conjugate(w):
    return (w[0],w[1],-w[2],-w[3])


def add_weighted(left,right,k):
    n=37
    result={}
    for u in range(k+1):
        for v in range(k+1):
            total=list(ZERO)
            for r in range(n-k+1):
                if not any(left[u+r]) or not any(right[v+r]):
                    continue
                product=multiply(left[u+r],conjugate(right[v+r]))
                factor=comb(n-k,r)
                for j,p in enumerate(product):
                    total[j]+=factor*p
            result[u,v]=tuple(total)
    return result


def verify():
    logical_zero=[ZERO]*38
    for j,(a,b) in enumerate(FREE_AMPLITUDES):
        a,b=Q(a),Q(b)
        logical_zero[2*j]=(
            (b+5*a*ALPHA,Q(0),Q(0),a) if j%2==0
            else (Q(0),b+a*ALPHA,a,Q(0))
        )
    logical_one=logical_zero[::-1]
    norm=add_weighted(logical_zero,logical_zero,0)[0,0]
    assert norm[0]>0 and norm[1:]==ZERO[1:]
    assert add_weighted(logical_zero,logical_zero,6)==add_weighted(logical_one,logical_one,6)
    assert all(w==ZERO for w in add_weighted(logical_zero,logical_one,6).values())
    row0=add_weighted(logical_zero,logical_zero,7)[0,0]
    row1=add_weighted(logical_one,logical_one,7)[0,0]
    assert row0[0]!=row1[0] and row0[1:]==row1[1:]==ZERO[1:]
    print("Explicit 37-qubit pair passed exact per-string Gram checks at six qubits.")
    print("Distance seven verified by an exact nonzero seven-qubit diagonal difference.")


if __name__=="__main__":
    verify()
