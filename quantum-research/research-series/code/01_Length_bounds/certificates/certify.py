"""Dyadic contraction certificates for physical reduced-state equations."""
from collections import defaultdict
from fractions import Fraction as F
from math import comb,isqrt
from pathlib import Path
import json,sys,numpy as np
from scipy.linalg import pinv

def dyadic(v,S):a,b=float(v).as_integer_ratio();return a*S//b

def system(n,t,P):
 S=1<<P;N=n+1;k=2*t;h=n-k;rows=[];err=[]
 def pos(w,j):
  if not j:return [(w,1),(N+w,1)]
  s=(-1)**w;return [(n-w,s),(N+n-w,-s)]
 for typ in (0,1):
  for a in range(k+1):
   for b in range(k-a):
    if typ==0 and a>b:continue
    for im in (0,1):
     if typ==0 and a==b and im:continue
     co=defaultdict(int);e=0
     for l in range(h+1):
      u=comb(k,a)*comb(k,b)*comb(h,l)**2;den=comb(n,a+l)*comb(n,b+l);c=isqrt(u*S*S//den);ex=c*c*den==u*S*S
      for j1,j2,z in ([(0,0,1),(1,1,-1)] if not typ else [(0,1,1)]):
       A=pos(a+l,j1);B=pos(b+l,j2)
       for i,j,s in ([(0,1,1),(1,0,-1)] if im else [(0,0,1),(1,1,1)]):
        x,xx=A[i];y,yy=B[j];co[tuple(sorted((x,y)))]+=z*s*xx*yy*c;e+=int(not ex)
     rows.append(co);err.append(e)
 rows.append({(i,i):S for i in range(2*N)});err.append(0);return rows,err

def exactmul(A,B):
 # Each limb dot product fits exactly in the binary64 significand.
 k=(50-(A.shape[1]-1).bit_length())//2;mask=(1<<k)-1
 def split(X):
  T=np.abs(X);sign=np.sign(X);bb=[]
  while T.any():bb.append(np.array((T&mask)*sign,dtype=float));T=T>>k
  return bb
 aa,bb=split(A),split(B);C=np.zeros((A.shape[0],B.shape[1]),object)
 for i,a in enumerate(aa):
  for j,b in enumerate(bb):C+=np.rint(a@b).astype('int64').astype(object)<<(k*(i+j))
 return C

def verify(path,P=192):
 S=1<<P;D=S**3
 with np.load(path,allow_pickle=False) as f:n,t=int(f['n']),int(f['t']);x=np.array([dyadic(v,S) for v in f['x']],object)
 if n%2!=1 or len(x)!=2*(n+1) or not 0<2*t<=n:raise ValueError('Invalid parameters')
 rows,err=system(n,t,P);m=len(rows)
 for step in range(4):
  J=np.zeros((m,len(x)),object);Y=0;X=max(abs(x));fv=[]
  for i,row in enumerate(rows):
   v=-D if i==m-1 else 0
   for (j,k),c in row.items():v+=c*x[j]*x[k];J[i,j]+=c*x[k];J[i,k]+=c*x[j]
   fv.append(v);Y=max(Y,abs(v)+err[i]*X*X)
  B=np.array([[dyadic(v,S) for v in row] for row in pinv(np.asarray(J/S**2,dtype=float))],object);W=np.sum(abs(B),axis=1);ww=max(W);Jb=exactmul(J,B);Z=L=0
  for i,row in enumerate(rows):
   r=Jb[i];r[i]-=D;Z=max(Z,sum(abs(r))+2*err[i]*X*ww);L=max(L,2*(sum(abs(c)*W[j]*W[k] for (j,k),c in row.items())+err[i]*ww**2))
  for e in reversed(range(1,P+9)):
   R=1<<e
   if Y*R*R+Z*R+L<D*R:
    k=2*t+1;N=n+1;den=comb(n,k);obs=[sum((-1)**a*comb(w,a)*comb(n-w,k-a) for a in range(max(0,k-(n-w)),min(w,k)+1)) for w in range(N)];signal=F(abs(sum((x[w]**2+x[N+w]**2)*obs[w] for w in range(N))),S*S*den);u=F((isqrt(len(x))+1)*ww,S*R);gap=signal-u*(2+u)
    return dict(n=n,t=t,equations=m,precision=P,Y=str(Y),Z=str(Z),L=str(L),denominator=str(D),radius_exponent=-e,strict_inclusion=True,distance_at_least=k,exact_distance=k if gap>0 else None,order_witness_gap=str(gap),refinement_steps=step)
  x=x-(B@np.array(fv,object))//D
 raise ArithmeticError('No verified contraction')
if __name__=='__main__':print(json.dumps(verify(Path(sys.argv[1])),indent=2))
