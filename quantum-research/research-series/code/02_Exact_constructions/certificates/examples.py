"""Integer polygon tests and exact reflected projection at t=20."""
from math import comb,isqrt,gcd
from functools import reduce
from fractions import Fraction as F

def weights(t,g,e):
 m=2*t+1;I=list(range(e,m,2));w=[comb(m,i)*comb(m,i+1)*comb(g*(m-i),g)*comb(g*(i+1),g) for i in I];d=reduce(gcd,w);return [i-t for i in I],[v//d for v in w]
def polygon(x,w,refl=False):
 S=1<<192;M=max(w);lo=[];hi=[]
 for a,v in zip(x,w):
  if refl and a>0:continue
  k=isqrt(v*S*S//M);c=2 if refl and a else 1;lo.append(c*k);hi.append(c*(k+(k*k*M!=v*S*S)))
 if all(sum(lo)-l>=h for l,h in zip(lo,hi)):return True
 if any(l>sum(hi)-h for l,h in zip(lo,hi)):return False
 raise ArithmeticError('Undecided interval')
if __name__=='__main__':
 for t in range(1,18):assert all(polygon(*weights(t,2*t,e)) for e in (0,1))==(t>=10)
 x,w=weights(20,39,0);assert polygon(x,w,True);x,w=weights(20,39,1);s=sum(w);t=sum(v*i*i for v,i in zip(w,x));assert sum(v*i for v,i in zip(w,x))==0
 z=[1-2*v*(F(1,s)+F(i*i,t)) for i,v in zip(x,w)];assert all(z);k=lambda j:sum(F(v*a**j)/d for v,a,d in zip(w,x,z));r=lambda j:sum(F(v*v*a**j)/d for v,a,d in zip(w,x,z));A=1+r(0)/s**2;B=r(2)/t**2;C=r(2)/s**2;D=1+r(4)/t**2;det=A*D-B*C;u0=(D*k(0)-B*k(2))/det;u2=(A*k(2)-C*k(0))/det;u=[(1-v*(u0/s**2+a*a*u2/t**2))/d for v,a,d in zip(w,x,z)]
 assert min(u)>0 and u==u[::-1]
 for i in range(len(w)):assert z[i]*u[i]+sum(w[i]*w[j]*(F(1,s)+F(x[i]*x[j],t))**2*u[j] for j in range(len(w)))==1
 print('Grid onset 10, and two orientation certificates at 1599 qubits and t=20.')
