"""Exact phase-system reduction and independent separation certificates."""
from itertools import combinations
from pathlib import Path
import json
H=Path(__file__).resolve().parent

def rref(rows,order,n):
 rows=list(rows);j=0;ps=[]
 for c in order:
  q=next((i for i in range(j,len(rows)) if rows[i]>>c&1),None)
  if q is None:continue
  rows[j],rows[q]=rows[q],rows[j];r=rows[j]
  for i in range(len(rows)):
   if i!=j and rows[i]>>c&1:rows[i]^=r
  ps.append(c);j+=1
 if 1<<n in rows:raise ValueError('Inconsistent system')
 return rows[:j],ps

def solve(A,b,m):
 n=len(A[0]);R=[[v%m for v in row]+[t%m] for row,t in zip(A,b)];ps=[]
 if m==1:return [0]*n
 for c in range(n):
  j=len(ps);q=next((i for i in range(j,len(R)) if R[i][c]%2),None)
  if q is None:continue
  R[j],R[q]=R[q],R[j];iv=pow(R[j][c],-1,m);R[j]=[v*iv%m for v in R[j]]
  for i in range(len(R)):
   if i!=j and R[i][c]:
    z=R[i][c];R[i]=[(a-z*d)%m for a,d in zip(R[i],R[j])]
  ps.append(c)
 free=[j for j in range(n) if j not in ps];tail=R[len(ps):];x=[0]*n
 if any(r[-1]%2 for r in tail):raise ValueError('Inconsistent modular row')
 if free and tail:
  y=solve([[r[i]//2 for i in free] for r in tail],[r[-1]//2 for r in tail],m//2)
  for i,v in zip(free,y):x[i]=v
 for r,c in zip(R,ps):x[c]=(r[-1]-sum(r[j]*x[j] for j in free))%m
 assert all((sum(a*v for a,v in zip(r,x))-d)%m==0 for r,d in zip(A,b));return x

def setup():
 T=[[sum(1<<i for i in ts) for ts in combinations(range(10),k)] for k in (2,3,4)];pw={(0,6):2,(1,6):2,(0,7):1,(1,8):1,(3,9):1};tw={(0,1,6):1,(2,3,6):1,(4,5,6):1};val=lambda b,w:sum(v for t,v in w.items() if all(b>>i&1 for i in t));B=[b for b in range(1,1024) if b.bit_count()>=2 and (val(b,pw)+2*val(b,tw))%4==0];M=[[fac*int(b&s==s) for b in B] for fac,t in zip((1,1,2),T) for s in t]+[[(val(b,pw)//2)%4 for b in B]];rhs=[0]*(len(M)-1)+[2];M=[r+[0]*10 for r in M]+[[b>>i&1 for b in B]+[int(i==j) for j in range(10)] for i in range(10)];rhs += [0]*10;B += [1<<i for i in range(10)];O={u^3 for u in range(128) if sum((u>>(2*j)&1)*(u>>(2*j+1)&1) for j in range(3))%2}-{0};o=[i for i,b in enumerate(B) if b in O];e=[i for i,b in enumerate(B) if b not in O];n=len(B);rs=[]
 for r,b in zip(M,rhs):
  z=b-sum(r[i] for i in o);assert z%2==0;rs.append(sum((x%2)<<i for i,x in enumerate(r))|((z//2%2)<<n))
 rr,ps=rref(rs,o+e,n);red=[sum((r>>i&1)<<j for j,i in enumerate(e))|(r>>n<<len(e)) for r,p in zip(rr,ps) if p in e];return B,o,e,list(zip(rr,ps)),red

def make():
 B,o,e,rr,red=setup();ids=[45,52,72,73,82,85,124,127,128,134,149,151,169,192,195,203,212,221,229,238,247,254,266,269,288,290,293,295];X=sum(1<<e[j] for j in ids);n=len(B)
 for row,p in rr:
  if p in o and ((row&X).bit_count()+(row>>n))%2:X|=1<<p
 co={b:int(i in o)+2*(X>>i&1) for i,b in enumerate(B) if i in o or X>>i&1};basis=[];tab={0:0}
 for v in co:
  if v not in tab:
   k=len(basis);basis.append(v);tab.update({x^v:y^(1<<k) for x,y in tuple(tab.items())})
 C={tab[b]:m for b,m in co.items() if tab[b].bit_count()>1};p,t=[[sum(1<<i for i in T) for T in combinations(range(10),k)] for k in (2,3)];tau=[sum(m for b,m in C.items() if b&s==s)//4%2 for s in p];A=[[int(b&s==s) for s in p]+[2*int(b&s==s) for s in t] for b in sorted(C)]+[[2*x for x in tau]+[0]*len(t)];w=solve(A,[0]*len(C)+[2],4);return dict(core=10,blocks=sorted(C.items()),tau=tau,dual=w,basis=basis,full_phase=sorted(co.items()))

def check(d):
 c=d['core'];C=dict(d['blocks']);w=d['dual'];p,t,q=[[sum(1<<i for i in T) for T in combinations(range(c),k)] for k in (2,3,4)];mu=lambda s:sum(m for b,m in C.items() if b&s==s);tau=[mu(s)//4%2 for s in p];assert c==10 and len(C)==len(d['blocks'])==73 and all(mu(s)%4==0 for s in p+t) and all(mu(s)%2==0 for s in q) and tau==d['tau'];assert all((sum(h for s,h in zip(p,w) if b&s==s)+2*sum(h for s,h in zip(t,w[len(p):]) if b&s==s))%4==0 for b in C) and sum(h*v for h,v in zip(w,tau))%2==1
 singles=[mu(1<<i) for i in range(c)];margin=999
 for x in range(1<<c):
  f=sum(m*((x&b).bit_count()%2) for b,m in C.items())-sum(s for i,s in enumerate(singles) if x>>i&1);assert (f-8*sum(v for s,v in zip(p,tau) if x&s==s))%16==0
  if x:margin=min(margin,sum((x&b).bit_count()%2 for b in C)-c+x.bit_count()-1)
 assert margin>0;return margin
if __name__=='__main__':
 if not __debug__:raise RuntimeError('Run without -O')
 d=make();print('83 vertices; common standard-form margin',check(d));(H/'graph.json').write_text(json.dumps(d,indent=1)+'\n')
