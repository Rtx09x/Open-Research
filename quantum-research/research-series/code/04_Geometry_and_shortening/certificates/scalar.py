"""Rational spin transform and scalar necessary rows for a symmetric qubit code."""
from fractions import Fraction as Q
from functools import lru_cache


@lru_cache(maxsize=2)
def transform(n):
    size=n+1
    # Normalized Racah polynomials R_r(u), equal to one at u=0.
    old=[Q(0)]*size
    current=[Q(1)]*size
    rows=[]
    for r in range(size):
        rows.append([x*Q(2*r+1,size) for x in current])
        if r==n: break
        B=Q(-(r+1)*(size**2-(r+1)**2), 2*(2*r+1))
        D=Q(-r*(size**2-r**2), 2*(2*r+1))
        next_row=[x+(u*(u+1)*x-D*(y-x))/B for u,(x,y) in enumerate(zip(current, old))]
        old,current=current,next_row
    return rows


def rows(n,t):
    m=transform(n)
    size=len(m)
    eye=[[Q(int(i==j)) for j in range(size)] for i in range(size)]
    difference=[[2*x-y for x,y in zip(row,irow)] for row,irow in zip(m,eye)]
    shadow=[[(-1)**j*x for j,x in enumerate(row)] for row in m]
    equalities=[eye[0], [Q(1)]*size, *difference[1:2*t+1]]
    return equalities,[Q(1),Q(size,2)]+[Q(0)]*(2*t), [*difference[2*t+1:], *shadow]
