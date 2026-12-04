"""Certify the phase family at finite t using weighted cardinal moments and Arb."""
import argparse
import json
from functools import lru_cache
from math import comb, factorial, prod
from pathlib import Path

from flint import arb, ctx


@lru_cache(None)
def cross_norm(d):
    # Weighted half-grid Lagrange matrix, equal infinity norms under reflection.
    denominator = arb(2**d * factorial(d))
    sums = [arb(0) for _ in range(d+1)]
    for j in range(d+1):
        odds = [2*(j-k)+1 for k in range(d+1)]
        numer = arb(abs(prod(odds)) * comb(d,j)) / denominator
        for i,odd in enumerate(odds):
            sums[i] += numer / abs(odd)
    return max(v.abs_upper() for v in sums)


def log_edge(n, m, g, i):
    w = g*i
    # Constants independent of i cancel when the central log weight is subtracted.
    return ((arb(n-w+1).lgamma() - arb(n-w-g+1).lgamma()) +
            (arb(w+g+1).lgamma() - arb(w+1).lgamma()) -
            (arb(i+1).lgamma()+arb(m-i+1).lgamma()) -
            (arb(i+2).lgamma()+arb(m-i).lgamma()))/2


def diagnostics(t):
    d=t//18
    if d<1:
        raise ValueError("this interpolation routine uses a positive degree")
    m=2*t+1
    g=2*t-d
    n=g*m
    grids=[]
    for e in (0,1):
        s=(t-e-4*d+2)//8
        # The imaginary base phases control the real increments on the first grid.
        for first_axis,stagger in [(0,4),(1,0)]:
            grid=[e+8*s+stagger+8*j for j in range(d+1)]
            assert min(grid)>=0 and max(grid)<=2*t
            grids.append((e,first_axis,grid))

    weights={}
    central_log=log_edge(n,m,g,t)
    def weight(i):
        key=min(i,2*t-i)
        if key not in weights:
            weights[key]=(log_edge(n,m,g,key)-central_log).exp() if key!=t else arb(1)
        return weights[key]

    D=max((arb(comb(d,j))/(2**d*weight(i))).abs_upper()
          for _,_,grid in grids for j,i in enumerate(grid))
    lam=cross_norm(d)
    tau=arb(t)
    # Try the closed-form contour bound before summing the cardinal moments.
    S0=tau/(tau+1)+(g-1)*tau/(2*(tau+1)**2)
    X=arb(2)/5+1/tau
    low=arb(2)/5-1/tau
    Y=arb(29)/100
    strip=S0*(1-Y**2-X**2/2)/(1+Y**2)**2
    E=arb(1).exp()*tau/(4*d)
    V=arb(16)*(d+1)*(d+2)/(3*tau**2)
    mu=10/tau
    C=Y**2+V+2*mu**2
    if strip > (d/tau)/C and tau*Y>1 and X<1:
        H=2*Y**2-3*arb.pi()*Y/8+d/tau*(E*C.sqrt()).log()
        Vexp=-strip*low**2+d/tau*(E*((X+mu)**2+Y**2+V).sqrt()).log()
        tail=-S0*low**2+d/tau*(E*((1+mu)**2+V).sqrt()).log()
        R=tau*(3*X*(H*tau).exp()+2*Y*(Vexp*tau).exp()+2*(tail*tau).exp())
        bound=(4*lam*D*R).abs_upper()
        if bound<arb(1)/2 and 2*R*D<arb(1)/2:
            return "contour",float(bound),float(R)

    sigma=1/arb(2).sqrt()
    patterns=[[1,-sigma,0,sigma,-1,sigma,0,-sigma], [0,sigma,-1,sigma,0,-sigma,1,-sigma]]
    all_bounds=[]
    for e,axis,grid in grids:
        sums=[arb(0) for _ in grid]
        indices={node:j for j,node in enumerate(grid)}
        norm=arb(4**d*factorial(d))
        for i in range(e,2*t+1,2):
            phase=patterns[axis][((i-e)//2)%8]
            if type(phase) is int and phase==0:
                continue
            val=weight(i)*phase
            if i in indices:
                j=indices[i]
                sums[j]+=(-1)**(d-j)*val*2**d/comb(d,j)
            else:
                delta=[i-node for node in grid]
                shared=val*prod(delta)/norm
                for j,diff in enumerate(delta):
                    sums[j]+=shared/diff
        all_bounds.extend(abs(s).upper() for s in sums)
    R=max(all_bounds)
    bound=(4*lam*D*R).abs_upper()
    status="sum" if bound<arb(1)/2 and 2*R*D<arb(1)/2 else "inconclusive"
    return status,float(bound),float(R)


def main():
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument("first",type=int); cli.add_argument("last",type=int)
    cli.add_argument("--out",type=Path)
    cli.add_argument("--require-all",action="store_true")
    a=cli.parse_args()
    if not 18<=a.first<=a.last:
        cli.error("require 18 <= first <= last")
    ctx.prec=320
    ctx.threads=1
    rows=[]
    for t in range(a.first,a.last+1):
        method,q,r=diagnostics(t)
        rows.append(dict(t=t,slack=t//18,method=method,lipschitz_display=q,residual_display=r))
    if a.out:
        a.out.write_text(json.dumps(rows,indent=1)+"\n")
    failing=[r["t"] for r in rows if r["method"]=="inconclusive"]
    print(f"{a.first} through {a.last}, by method: " +
          str({k:sum(r["method"]==k for r in rows) for k in ("contour","sum","inconclusive")}))
    print(f"Inconclusive cases: {failing}")
    if a.require_all and failing:
        raise SystemExit(1)


if __name__=="__main__":
    main()
