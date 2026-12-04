"""Binary completion after a dyadic hierarchy lift; exact LC4 / non-LC3 verification."""
from itertools import combinations
from pathlib import Path
import json,sys
H=Path(__file__).resolve().parent

def h(v):
 q=sum((v>>(2*j)&1)*(v>>(2*j+1)&1) for j in range(3));a=2*(v>>6&1)*(q+(v&1)+(v>>1&1))+sum((v>>i&1)*(v>>(7+j)&1) for j,i in enumerate((0,1,3)));return 2*(v>>10&1)*a+sum((v>>(7+j)&1)*(v>>(11+j)&1) for j in range(3))

def system():
 old=dict(json.loads((H/'graph.json').read_text())['full_phase']);old[0]=-sum(old.values())%8;assert old[0]==1;base={v|(y<<10):m for v,m in old.items() for y in (0,1)};base.pop(0);L=[v for v in range(1,1<<14) if not h(v)%8];assert len(L)==5183 and set(base)<=set(L)
 J=[sum(1<<j for j in t) for k in (1,2,3) for t in combinations(range(14),k)];col=lambda v:sum((v&j==j)<<i for i,j in enumerate(J));mus=[sum(m for v,m in base.items() if v&j==j) for j in J];assert all(x%4==0 for x in mus);rhs=sum((x//4%2)<<i for i,x in enumerate(mus));free=list(base);pv={}
 for i,v in enumerate(free):
  s=col(v);e=1<<i
  while s:
   p=s.bit_length()-1
   if p in pv:a,b=pv[p];s^=a;e^=b
   else:pv[p]=(s,e);break
 def reduce(s):
  e=0
  for p in sorted(pv,reverse=True):
   if s>>p&1:a,b=pv[p];s^=a;e^=b
  return s,e
 rr,_=reduce(rhs);by={}
 for v in L:
  if v in base:continue
  y,_=reduce(col(v))
  if y and y not in by:by[y]=v
 cols=list(by);cost=list(by.values());n=len(cost);rows=[];ps={}
 for i in range(len(J)):
  r=sum((s>>i&1)<<j for j,s in enumerate(cols))|((rr>>i&1)<<n)
  while r&((1<<n)-1):
   p=(r&-r).bit_length()-1
   if p in ps:r^=ps[p]
   else:ps[p]=r;rows.append(r);break
  assert r!=1<<n
 return base,free,cost,rows,reduce,col,rhs

def check(F):
 assert all(h(v)%8==0 for v in F) and sum(h(v)//8 for v,m in F.items() if m%2)%2==1
 T={0:0};basis=[]
 for v in sorted(F):
  if v not in T:
   i=len(basis);basis.append(v);T.update({x^v:y^(1<<i) for x,y in tuple(T.items())})
 c=len(basis);assert c==14;B={T[v]:m for v,m in F.items() if T[v].bit_count()>1};M=[[sum(1<<j for j in t) for t in combinations(range(c),k)] for k in (2,3,4,5)];mu=lambda a:sum(m for v,m in B.items() if v&a==a)
 for js,k in zip(M,(8,8,4,2)):assert all(not mu(j)%k for j in js)
 tau=[mu(j)//8%2 for j in M[0]];s=[mu(1<<i) for i in range(c)];coef=[0]*(1<<c)
 for x,y in T.items():coef[y]=h(x)%8
 for i in range(c):
  for x in range(1<<c):
   if x>>i&1:coef[x]=(coef[x]-coef[x^(1<<i)])%8
 assert all(not a for x,a in enumerate(coef) if not 2<=x.bit_count()<=4);J=sum(M[:3],[]);factor=[1<<(j.bit_count()-2) for j in J];assert all(coef[j]%k==0 for j,k in zip(J,factor));w=[coef[j]//k for j,k in zip(J,factor)];assert all(sum(a*k for j,k,a in zip(J,factor,w) if v&j==j)%8==0 for v in B);assert sum(4*a*b for a,b in zip(w,tau))%8==4
 margin=999
 for x in range(1<<c):
  m=sum(v*((x&b).bit_count()%2) for b,v in B.items())-sum(a for i,a in enumerate(s) if x>>i&1);assert (m-16*sum(a for b,a in zip(M[0],tau) if b&x==b))%32==0
  if x:margin=min(margin,sum((x&v).bit_count()%2 for v in B)-c+x.bit_count()-1)
 assert margin>0;return {'vertices':len(B)+c,'basis':basis,'blocks':sorted(B.items()),'tau':tau,'dual':w,'margin':margin,'full':sorted(F.items())}
if __name__=='__main__':
 if not __debug__:raise ValueError('Assertions required')
 if sys.argv[1:]==['prepare']:
  base,free,cost,rows,red,col,rhs=system();n=len(cost);W=(n+64)//64;(H/'lift_input.txt').write_text(f'{n} {len(rows)}\n'+'\n'.join(' '.join(str((r>>64*j)%2**64) for j in range(W)) for r in rows)+'\n0\n')
 elif sys.argv[1:]==['build']:
  base,free,cost,rows,red,col,s=system();line=min((H/'lift_solution.txt').read_text().splitlines(),key=lambda l:int(l.split()[1]));ids=list(map(int,line.split()))[2:];F=base.copy()
  for j in ids:s^=col(cost[j]);F[cost[j]]=4
  left,e=red(s);assert not left
  for i,v in enumerate(free):F[v]=(F[v]+4*(e>>i&1))%8
  d=check({v:m for v,m in F.items() if m});(H/'level_four.json').write_text(json.dumps(d,separators=(',',':')));print('Strict level-four witness:',d['vertices'],'standard margin:',d['margin'])
 else:
  d=json.loads((H/'level_four.json').read_text());assert d==json.loads(json.dumps(check(dict(d['full']))));print('Verified',d['vertices'],'vertices at level four')
