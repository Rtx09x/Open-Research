"""Validate a normalized Kramers center by rigorous ball arithmetic in spin tensors.

Read PROOF.md for the derivation. Inputs are binary64 coordinates interpreted
as exact dyadic rationals. Floating QR only proposes a right inverse.
"""
import argparse
import hashlib
import json
from math import comb, frexp, isfinite
from pathlib import Path

import numpy as np
from scipy.linalg import qr, solve_triangular
from threadpoolctl import threadpool_limits
from flint import arb, arb_mat, ctx


def spin_bands(n, t, parity=1):
    """Entries in one band of each HS-normalized spin tensor via commutators."""
    ladder = [arb(w*(n-w+1)).sqrt() for w in range(n+2)]
    for rank in range(1 if parity else 2,2*t+1,2):
        norm_sq = arb(comb(n+rank+1,2*rank+1))
        v = [(arb(comb(w+rank,rank)*comb(n-w,rank))/norm_sq).sqrt()
             for w in range(n-rank+1)]
        for q in range(rank,-1,-1):
            yield q, v
            if q:
                extend = [arb(0), *v, arb(0)]
                low = arb((rank+q)*(rank-q+1)).sqrt()
                v = [(ladder[w+q]*extend[w+1]-ladder[w]*extend[w])/low
                     for w in range(n-q+2)]


def hu_components(x, n, t, parity=1):
    """Real and imaginary parts of H u in the requested Hermitian spin ranks."""
    size=n+1
    a,b = x[:size],x[size:]
    for q,band in spin_bands(n,t,parity):
        if q == 0:
            yield [s*z for s,z in zip(band,a)], [s*z for s,z in zip(band,b)]
            continue
        h=[v/arb(2).sqrt() for v in band]
        for imaginary in (False,True):
            re=[arb(0) for _ in a]
            im=[arb(0) for _ in b]
            for k,s in enumerate(h):
                j=k+q
                if imaginary:
                    re[j]-=s*b[k]
                    im[j]+=s*a[k]
                    re[k]+=s*b[j]
                    im[k]-=s*a[j]
                else:
                    re[j]+=s*a[k]
                    im[j]+=s*b[k]
                    re[k]+=s*a[j]
                    im[k]+=s*b[j]
            yield re,im


def physical_jacobian(x,n,t):
    rows=[]
    size=n+1
    sign=[(-1)**(n-k) for k in range(size)]
    for re,im in hu_components(x,n,t):
        br=[r*s for r,s in zip(re[::-1],sign)]
        bi=[i*s for i,s in zip(im[::-1],sign)]
        rows.extend(([2*v for v in re+im],
                     [2*v for v in br]+[-2*v for v in bi],
                     [2*v for v in bi+br]))
    rows.append([2*v for v in x])
    return rows


def sumabs(row):
    return sum(map(abs,row),arb(0))


def verify(path,precision=224):
    ctx.prec=precision
    ctx.threads=1
    with np.load(path,allow_pickle=False) as z:
        n,t=int(z['n']),int(z['t'])
        raw=z['x']
    if n%2!=1 or not 0<t or 2*t>n or raw.shape!=(2*(n+1),) or raw.dtype!=np.float64 or not np.isfinite(raw).all():
        raise ValueError('invalid input or unsupported parameter')
    x=[arb(float(v)) for v in raw]
    rows=physical_jacobian(x,n,t)
    m=len(rows)
    if m!=3*t*(2*t+1)+1 or m>len(x):
        raise ValueError('unexpected/ineligible equation count')
    j=arb_mat(rows)
    f=j*arb_mat(len(x),1,x)/2
    f[m-1,0]-=1
    eps=max(f[k,0].abs_upper() for k in range(m))
    approx=np.array([[float(v.mid()) for v in row] for row in rows])
    q,r=qr(approx.T,mode='economic')
    inverse=solve_triangular(r, q.T, lower=False).T
    B=arb_mat([[arb(float(v)) for v in row] for row in inverse])
    prod=j*B
    for k in range(m):
        prod[k,k]-=1
    defect=max(sumabs(row).upper() for row in prod.tolist())
    beta2=sum((sumabs(row)**2 for row in B.tolist()),arb(0)).upper()
    if not isfinite(float(eps)) or eps==0:
        raise ValueError('degenerate norm bound')
    radius=arb(2)**(frexp(float(eps))[1]+1)
    lip=defect+2*beta2*radius
    inclusion=eps/radius+lip
    if not inclusion<1:
        raise ValueError(f'contraction/inclusion failed: {inclusion}')
    result=dict(center=Path(path).name,sha256=hashlib.sha256(Path(path).read_bytes()).hexdigest(),
                n=n,t=t,scalar_equations=m,real_coordinates=len(x),precision_bits=precision,
                residual_inf_upper=str(eps),right_inverse_defect_inf_upper=str(defect),
                preconditioner_norm_squared_upper=str(beta2),
                variable_domain_radius=str(radius),lipschitz_upper=str(lip),
                image_radius_over_domain_radius_upper=str(inclusion),
                physical_vector_distance_upper=str(radius*beta2.sqrt()),verified=True)
    return result


def main():
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument('center',type=Path)
    cli.add_argument('--precision',type=int,default=224)
    cli.add_argument('--output',type=Path)
    args=cli.parse_args()
    with threadpool_limits(limits=1):
        result=verify(args.center,args.precision)
    report=json.dumps(result,indent=2)+'\n'
    if args.output:
        args.output.write_text(report)
    print(report,end='')


if __name__=='__main__':
    main()
