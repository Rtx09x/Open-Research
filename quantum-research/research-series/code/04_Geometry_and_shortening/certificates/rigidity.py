"""Exact transvectant, local-order, physical and scalar controls for rigidity."""
from fractions import Fraction as Q
from math import comb, prod
from pathlib import Path
import json
import sys

HERE = Path(__file__).resolve().parent


from scalar import rows, transform
from flat_control import check_seven


def falling(x,r):
    return prod(x-j for j in range(r))


def transvectant(f, g, order):
    n,m=len(f)-1,len(g)-1
    out=[0]*(n+m-2*order+1)
    for i,a in enumerate(f):
        if not a:
            continue
        for j,b in enumerate(g):
            if not b or not 0<=i+j-order<len(out):
                continue
            c=sum((-1)**h*comb(order,h)*falling(n-i,order-h)*falling(i,h)
                  *falling(m-j,h)*falling(j,order-h) for h in range(order+1))
            out[i+j-order]+=c*a*b
    return out


def ode_residual(w, f):
    n=len(f)-1
    c=Q(n,4*n-6)
    out=[0]*(len(w)+len(f)-3)
    for i,x in enumerate(w):
        for j,y in enumerate(f):
            if i+j>=2:
                out[i+j-2]+=x*y*(j*(j-1)-i*j+c*i*(i-1))
    return out


def dot(xs,ys):
    return sum(x*y for x,y in zip(xs,ys))


def main():
    check_seven()
    f=[1,0,0,0,0,7,0,0]
    g=[0,0,7,0,0,0,0,-1]
    w=[Q(x,98) for x in transvectant(f,g,1)]
    assert w==[int(i==1)-11*int(i==6)-int(i==11) for i in range(13)]
    assert not any(transvectant(f,g,3)) and not any(transvectant(f,g,5))
    assert not any(transvectant(w,w,4))
    assert not any(ode_residual(w,f)) and not any(ode_residual(w,g))
    a=[1,0,0,0,0,0,3,0]
    shadow=[dot(a,row) for row in transform(7)]  # Nonzero a have even rank.
    assert shadow[2]==shadow[4]==0

    four_f, four_g = [1,0,0,0,1], [0,0,1,0,0]
    four_w = [Q(x,8) for x in transvectant(four_f,four_g,1)]
    assert four_w == [int(i==1)-int(i==5) for i in range(7)]
    assert not any(transvectant(four_f,four_g,3)) and not any(transvectant(four_w,four_w,4))
    assert not any(ode_residual(four_w,four_f)) and not any(ode_residual(four_w,four_g))
    four_a = [1,0,0,0,Q(3,2)]
    assert dot(four_a,transform(4)[1]) == 0

    for degree in (6,12,68,70,88):
        for m in range(2,degree+1):
            mono=[int(i==m) for i in range(degree+1)]
            val=transvectant(mono,mono,4)
            expected=Q(6*m*(m-1)*(degree-m)*(degree-m-1),degree*(degree-1))
            # The unrestricted covariant is 2*(D)_4 times the displayed ODE.
            actual=(Q(val[2*m-4],2*falling(degree,4)) if 2*m-4<len(val) else 0)
            assert actual==expected
        for j in range(3,degree+1):
            i1=[int(i==1) for i in range(degree+1)]
            ij=[int(i==j) for i in range(degree+1)]
            coeff=Q(transvectant(i1,ij,4)[j-3],falling(degree,4))
            assert coeff==falling(j,3)*(j-7+Q(12,degree))
    points=json.loads((HERE/"combinant_scalar_faces.json").read_text())
    for nstr,raw in points.items():
        n=int(nstr)
        a=list(map(Q,raw))
        e,b,g=rows(n,3)
        assert min(a)>=0 and [dot(a,r) for r in e]==b and min(dot(a,r) for r in g)>=0
        shadows=[dot(a,[u*(-1)**i for i,u in enumerate(row)]) for row in transform(n)]
        assert shadows[n-3]==0
        if n==45:
            assert shadows[n-5]==0
        else:
            assert shadows[n-5]>0
            cap={35:11,36:14}[n]
            orders=[(x,y) for x in range(cap+1) for y in range(x+1,cap+1)
                    if (4*n-6)*x*y==n*(x+y-1)*(x+y-2)]
            assert orders==[(0,1),(0,2)]
    print("Four- and seven-qubit reference Wronskians, transvectants and ODEs passed.")
    print("Root multiplicity and recurrence coefficients verified at D=6,12,68,70,88.")
    print("Exact scalar faces passed at n=35,36,45; n=45 violates two-channel rigidity.")


if __name__ == "__main__":
    main()
