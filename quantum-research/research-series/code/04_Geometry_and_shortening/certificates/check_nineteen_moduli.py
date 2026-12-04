"""Exact interval and Jacobian certificate for the 19-qubit Kramers family."""
from fractions import Fraction as Q
from math import comb, prod
from pathlib import Path
import json
import sys

N = 19
CENTER_NUM = [477572231132977,-267249022936283,-50636731894764,
              33291408252193,52723464253516,-9472226836802,
              152706844579531,88863114681216,3267800512048886]
RADIUS = Q(1,10**12)
COLUMNS_ZERO_BASED = [32,5,11,29,6,24,12,3,20,2,14,23,4,13,22,28,30,
                      21,1,15,19,33,31,7,16,10,34,18,8,0]


def add_term(poly,i,j,coefficient):
    key=min(i,j),max(i,j)
    poly[key]=poly.get(key,0)+coefficient


def polynomial_system(n=N, cutoff=4):
    free=(n-1)//2
    # Each (chart index, power of i) describes a monomial of a per-string amplitude.
    components=[[] for _ in range(n+1)]
    components[0]=[(0,0)]
    for j in range(1,free+1):
        components[2*j]=[(j,0),(free+j,1)]
        components[n-2*j]=[(2*free+j,0),(3*free+j,1)]
    out=[]
    for shift in range(cutoff):
        for power in range(cutoff-shift):
            if (shift+power)%2==0:
                continue
            for imag in range(1+int(shift>0)):
                aa,br,bi={},{},{}
                for w in range(n+1-shift):
                    weight=(comb(n,w)*prod(range(n-w-shift+1,n-w+1))
                            *(2*w+shift-n)**power)
                    for dest,src,phase in ((w+shift,w,imag),(w,w+shift,-imag)):
                        for i,pi in components[dest]:
                            for j,pj in components[src]:
                                angle=(phase+pj-pi)%4
                                if angle%2==0:
                                    add_term(aa,i,j,weight*(-1)**(angle//2))
                            for j,pj in components[n-src]:
                                angle=(phase-pi-pj+2*(n-src))%4
                                add_term((br,bi)[angle%2],i,j,weight*(-1)**(angle//2))
                out += [{key:c for key,c in poly.items() if c} for poly in (aa,br,bi)]
    return out


def value(poly,point):
    return sum(c*point[i]*point[j] for (i,j),c in poly.items())


def derivative(poly,col,point):
    return sum(c*((point[j] if i==col else 0)+(point[i] if j==col else 0))
               for (i,j),c in poly.items())


def invert(matrix):
    size=len(matrix)
    rows=[list(row)+[Q(i==j) for j in range(size)] for i,row in enumerate(matrix)]
    for j in range(size):
        pivot=next(i for i in range(j,size) if rows[i][j])
        rows[j],rows[pivot]=rows[pivot],rows[j]
        pivot_value=rows[j][j]
        rows[j]=[v/pivot_value for v in rows[j]]
        for i in range(size):
            if i!=j and rows[i][j]:
                coefficient=rows[i][j]
                rows[i]=[a-coefficient*b for a,b in zip(rows[i],rows[j])]
    return [row[size:] for row in rows]


def dot(row,vector):
    return sum(x*y for x,y in zip(row,vector))


def bounds(polys,columns,point,radius=RADIUS,free=9):
    jac=[[derivative(poly,j,point) for j in columns] for poly in polys]
    inv=invert(jac)
    # The box perturbs only the real, even seed coordinates 1..9.
    # Entrywise Hessian bounds, summed across each Jacobian row.
    hsum=[]
    for poly in polys:
        size=0
        for col in columns:
            for j in range(1,free+1):
                key=min(j,col),max(j,col)
                size+=(1+int(j==col))*abs(poly.get(key,0))
        hsum.append(size)
    contraction=radius*max(dot(list(map(abs,row)),hsum) for row in inv)
    correction=max(abs(dot(row,[value(poly,point) for poly in polys])) for row in inv)
    return correction,contraction


def main():
    polys=polynomial_system()
    assert len(polys)==30
    point=[Q(1)]+[Q(c,10**16) for c in CENTER_NUM]+[Q(0)]*27
    active=[index for index,poly in enumerate(polys) if any(j<=9 for _,j in poly)]
    assert active==[0,3,7,11,13,17,18,25,29]
    correction,contract=bounds([polys[i] for i in active],list(range(1,10)),point)
    assert correction+contract*RADIUS < RADIUS and contract<1
    cols=[i+1 for i in COLUMNS_ZERO_BASED]
    _,full=bounds(polys,cols,point)
    assert correction<Q(55,10**18) and max(contract,full)<Q(1,10**6)
    print("9-dimensional contraction: correction < 5.5e-17, Lipschitz < 1e-6.")
    print("30-by-30 Jacobian inverse perturbation < 1e-6.")
    print("Certified a six-real-dimensional Kramers solution manifold.")

    scalar=Path(__file__).with_name("nineteen_interior.json")

    from scalar import rows
    a=list(map(Q,json.loads(scalar.read_text())))
    equal,b,positive=rows(19,2)
    assert [dot(row,a) for row in equal]==b
    assert min(a)>0 and min(dot(row,a) for row in positive)>0
    print("Strict rational scalar feasibility holds in every unforced inequality.")


if __name__=="__main__":
    main()
