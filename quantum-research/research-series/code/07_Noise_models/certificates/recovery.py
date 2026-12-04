"""Integer enclosures for known-site loss and coherent address-query errors."""
from fractions import Fraction as F
from math import comb,isqrt
import json
from pathlib import Path

def check(g=201,m=100,k=200,q=79):
 n=g*m;assert g>k and q>=1;den=2**(m-1)*comb(n,k);p=[[0]*(k+1) for _ in range(2)];v=[F(0),F(0)]
 for i in range(m+1):
  c=comb(m,i);w=g*i;x=F(n-2*w,n);a,b=F(1),x
  for _ in range(1,2*q):a,b=b,2*x*b-a
  v[i%2]+=F(c,2**(m-1))*b
  for j in range(max(0,k-n+w),min(w,k)+1):p[i%2][j]+=c*comb(w,j)*comb(n-w,k-j)
 assert list(map(sum,p))==[den,den];S=1<<240;B=sum(isqrt(a*b*S*S)//den for a,b in zip(*p));lo,hi=F(S-B-k-1,S),F(S-B,S);r=[(1+x)/2 for x in v];C=0
 for a,b in (r,[1-x for x in r]):z=a*b;C+=isqrt(z.numerator*S*S//z.denominator)+1
 lower=1-F(C,S);assert F(77504,10**45)<lo<=hi<F(77506,10**45) and lower>F(8198,10000)
 out=dict(n=n,g=g,m=m,losses=k,queries=q,loss_lower=str(lo),loss_upper=str(hi),coherent_lower=str(lower));Path(__file__).with_name('error_bounds.json').write_text(json.dumps(out,indent=2));print(float(lo),float(hi),float(lower))
if __name__=='__main__':check()
