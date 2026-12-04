"""Exact moment cancellation: a reflected polygon and a positive Gram scaling."""
from fractions import Fraction as F
from math import comb,isqrt,gcd
from functools import reduce

def weights(t,g,e):
 m=2*t+1;ix=list(range(e,m,2));w=[comb(m,i)*comb(m,i+1)*comb(g*(m-i),g)*comb(g*(i+1),g) for i in ix];h=reduce(gcd,w);return [i-t for i in ix],[z//h for z in w]
def polygon(x,w,reflect=False):
 S=1<<192;M=max(w);ls=[];us=[]
 for a,v in zip(x,w):
  if reflect and a>0:continue
  z=isqrt(v*S*S//M);h=2 if reflect and a else 1;ls.append(h*z);us.append(h*(z+int(z*z*M!=v*S*S)))
 if all(sum(ls)-l>=u for l,u in zip(ls,us)):return True
 if any(l>sum(us)-u for l,u in zip(ls,us)):return False
 raise ArithmeticError('Increase precision')
if __name__=='__main__':
 for t in range(1,18):assert all(polygon(*weights(t,2*t,e)) for e in (0,1))==(t>=10)
 x,w=weights(20,39,0);assert polygon(x,w,True);x,w=weights(20,39,1);s=sum(w);t=sum(v*a*a for v,a in zip(w,x));assert sum(v*a for v,a in zip(w,x))==0
 z=[1-2*v*(F(1,s)+F(a*a,t)) for a,v in zip(x,w)];assert all(z);k=lambda j:sum(F(v*a**j,d) for v,a,d in zip(w,x,z));r=lambda j:sum(F(v*v*a**j,d) for v,a,d in zip(w,x,z));A=1+r(0)/s**2;B=r(2)/t**2;C=r(2)/s**2;D=1+r(4)/t**2;det=A*D-B*C;v0=(D*k(0)-B*k(2))/det;v2=(A*k(2)-C*k(0))/det;u=[(1-v*(v0/s**2+a*a*v2/t**2))/d for v,a,d in zip(w,x,z)];assert min(u)>0 and u==u[::-1]
 for i in range(len(w)):assert z[i]*u[i]+sum(w[i]*w[j]*(F(1,s)+F(x[i]*x[j],t))**2*u[j] for j in range(len(w)))==1
 print('Polygon onset 10, and both edge orientations at t=20 and length 1599, certified.')
