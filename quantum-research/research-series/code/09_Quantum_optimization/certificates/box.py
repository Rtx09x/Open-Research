"""Enclose QAOA values on the six-dimensional radius-1/400 angle box."""
from fractions import Fraction as F
from math import factorial,isqrt
from itertools import product
from functools import lru_cache
from pathlib import Path
import json,numpy as np
from ladders import G,B,cone
Q=1<<80;S=1<<29;hist=list(product((1,-1),repeat=6))
@lru_cache(None)
def trig(x,c,s):
 k=0 if c else 1;v=t=F(1) if c else x
 for j in range(k+2,221,2):t=-t*x*x/F(j*(j-1));v+=t
 a=round(v*s);assert abs(F(a,s)-v)+abs(x)**221/factorial(221)<1/F(s);return a

def add(x,y):return tuple(a+b for a,b in zip(x,y))
def mul(x,y):
 a,b,e=x;c,d,h=y;return (a*c-b*d)//Q,(a*d+b*c)//Q,2+((abs(a)+abs(b))*h+(abs(c)+abs(d))*e+e*h+Q-1)//Q
def conj(x):return x[0],-x[1],x[2]
def neg(x):return -x[0],-x[1],x[2]
def tree(p):
 g,b=p[:3],p[3:];m=[[(trig(v,1,Q),0,1),(0,-trig(v,0,Q),1)] for v in b];br=[];me=[]
 for h in hist:
  w=(Q//2,0,0)
  for j in range(2):w=mul(w,mul(m[j][h[j]!=h[j+1]],conj(m[j][h[j+3]!=h[j+4]])))
  br.append(w if h[2]==h[5] else (0,0,0));me.append(mul(w,add(mul(m[2][h[2]!=1],conj(m[2][h[5]!=1])),neg(mul(m[2][h[2]!=-1],conj(m[2][h[5]!=-1]))))))
 E=[]
 for h in hist:
  row=[]
  for k in hist:
   a=sum(g[i]*(h[i]*k[i]-h[i+3]*k[i+3])/2 for i in range(3));row.append((trig(a,1,Q),trig(a,0,Q),2))
  E.append(row)
 def message(v):
  out=[]
  for row in E:
   a=(0,0,0)
   for x,y in zip(row,v):a=add(a,mul(x,y))
   out.append(a)
  return out
 a=[(trig(g[0]*(h[0]-h[3])/2,1,Q),0,1) for h in hist]
 for _ in range(2):a=message([mul(w,mul(x,x)) for w,x in zip(br,a)])
 v=[mul(w,mul(x,x)) for w,x in zip(me,a)];z=(0,0,0)
 for x,y in zip(v,message(v)):z=add(z,mul(x,y))
 return F(Q-z[0]-z[2],2*Q),F(Q-z[0]+z[2],2*Q)

def edge(n,E,obs,p):
 D=1<<n;ix=np.arange(D,dtype='int64');cost=sum((ix>>a^ix>>b)&1 for a,b in E);u=np.full(D,isqrt(S*S//D),np.int64);v=np.zeros(D,np.int64)
 for ga,be in zip(p[:3],p[3:]):
  c=np.array([trig(ga*k,1,S) for k in range(len(E)+1)],np.int64)[cost];s=np.array([trig(ga*k,0,S) for k in range(len(E)+1)],np.int64)[cost];assert max(np.abs(u).max(),np.abs(v).max())<2*S;u,v=(c*u+s*v)//S,(c*v-s*u)//S;c,s=trig(be,1,S),trig(be,0,S)
  for j in range(n):
   k=1<<j;U=u.reshape(-1,2,k);V=v.reshape(-1,2,k);assert max(np.abs(U).max(),np.abs(V).max())<2*S;a,b,h,l=U[:,0].copy(),V[:,0].copy(),U[:,1].copy(),V[:,1].copy();U[:,0]=(c*a+s*l)//S;V[:,0]=(c*b-s*h)//S;U[:,1]=(c*h+s*b)//S;V[:,1]=(c*l-s*a)//S
 mark=((ix>>obs[0]^ix>>obs[1])&1)>0;val=F(sum(int(x)**2 for x in u[mark])+sum(int(x)**2 for x in v[mark]),S*S);e=F(isqrt(D)+1,S)
 for _ in range(3*(n+1)):e=(1+F(2,S))*e+F(3+isqrt(2*D),S)
 return val-e*(2+e),val+e*(2+e)

def counts(E,obs):
 V=set(obs);c=[];m=[]
 for _ in range(3):m.append(2*len(V));L=[e for e in E if any(i in V for i in e)];c.append(len(L));V|={i for e in L for i in e}
 return c[::-1]+m[::-1]

def bound(fn,c):
 r=F(1,400);h=F(1,1500);p=G+B;lo,hi=fn(p);s=0
 for i in range(6):
  v=list(p);v[i]+=h;a,b=fn(v);v[i]-=2*h;x,y=fn(v);s+=max(abs(b-x),abs(a-y))/(2*h)+F(c[i]**2,4)*h
 e=r*s+F(sum(c)**2,4)*r*r;return lo-e,hi+e
if __name__=='__main__':
 tl,th=bound(tree,[29,13,5,28,12,4]);out=[]
 for m in range(2,10):
  for z in (0,1):
   if m==2 and not z:continue
   opt=3*m-(0 if m%2==z else 2);low=0
   for w,t in ((2,(0,1)),(1,(0,m))):
    n,E,o=cone(m,z,t);a,b=bound(lambda p:edge(n,E,o,p),counts(E,o));low+=w*m*a/opt
   assert low>th;out.append({'rungs':m,'twist':z,'margin_lower_millionths':int((low-th)*10**6)})
 Path(__file__).with_name('angle_box.json').write_text(json.dumps({'radius':'1/400','lower_margins':out},indent=2));print('All six-angle box margins positive; minimum lower margin exceeds',min(o['margin_lower_millionths'] for o in out)/10**6)
