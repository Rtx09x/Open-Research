"""Fixed-point certificate for a depth-three ladder edge. Standard library only."""
from fractions import Fraction as F
from math import factorial,isqrt
from functools import lru_cache
from pathlib import Path
import json
S=1<<48;G=list(map(F,['.4220840819023261','.7984127540558412','.9370887965673924']));B=list(map(F,['.608757260014991','.45927530900125874','.23539562255067184']))
@lru_cache(None)
def trig(x,cos):
 k=0 if cos else 1;v=t=F(1) if cos else x
 for j in range(k+2,221,2):t=-t*x*x/F(j*(j-1));v+=t
 a=round(S*v);assert abs(v-F(a,S))+abs(x)**221/factorial(221)<1/F(S);return a

def cone(m,tw,obs):
 edges=set()
 for r in (0,1):
  for i in range(m):
   j=(i+1)%m;v=(r^int(tw and not j))*m+j;edges.add(tuple(sorted((r*m+i,v))));edges.add((i,m+i))
 V=set(obs)
 for _ in range(3):V|={i for e in edges if any(x in V for x in e) for i in e}
 V=sorted(V);return len(V),[(V.index(i),V.index(j)) for i,j in edges if i in V and j in V],tuple(V.index(i) for i in obs)

def local(n,E,obs):
 D=1<<n;v=[0]*D;u=[isqrt(S*S//D)]*D;cost=[sum((x>>a^x>>b)&1 for a,b in E) for x in range(D)]
 for g,b in zip(G,B):
  T=[(trig(g*k,1),trig(g*k,0)) for k in range(len(E)+1)]
  for x,k in enumerate(cost):c,s=T[k];a,h=u[x],v[x];u[x]=(c*a+s*h)//S;v[x]=(c*h-s*a)//S
  c,s=trig(b,1),trig(b,0)
  for j in range(n):
   k=1<<j
   for start in range(0,D,2*k):
    for x in range(start,start+k):
     y=x+k;a,b,h,l=u[x],v[x],u[y],v[y];u[x]=(c*a+s*l)//S;v[x]=(c*b-s*h)//S;u[y]=(c*h+s*b)//S;v[y]=(c*l-s*a)//S
 val=F(sum(a*a+b*b for x,(a,b) in enumerate(zip(u,v)) if (x>>obs[0]^x>>obs[1])&1),S*S);err=F(isqrt(D)+1,S)
 for _ in range(3*(n+1)):err=(1+F(2,S))*err+F(3+isqrt(2*D),S)
 return val-err*(2+err),val+err*(2+err)

def main():
 out=[];Q=10**10
 for m in range(2,10):
  for t in (0,1):
   if m==2 and t==0:continue
   a=local(*cone(m,t,(0,1)));b=local(*cone(m,t,(0,m)));opt=3*m-(0 if m%2==t else 2);l,h=[m*(2*x+y)/opt for x,y in zip(a,b)];out.append(dict(rungs=m,twist=t,maximum_cut=opt,lower=l.numerator*Q//l.denominator,upper=-((-h.numerator*Q)//h.denominator),denominator=Q))
 assert min(x['lower'] for x in out)>8217*10**6;Path(__file__).with_name('ladder_bounds.json').write_text(json.dumps(out,indent=2));print('Verified cases:',len(out))
if __name__=='__main__':main()
