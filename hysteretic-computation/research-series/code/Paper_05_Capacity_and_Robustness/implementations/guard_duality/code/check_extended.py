



from fractions import Fraction as F
from pathlib import Path
import random,json,importlib.util,sys
from core import waveform, weighted_energy
ROOT=Path(__file__).resolve().parents[1]

def load(name,path):
 spec=importlib.util.spec_from_file_location(name,path);mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod);return mod

def prime_factors(n):
 out=set();d=2
 while d*d<=n:
  while n%d==0:out.add(d);n//=d
  d+=1
 if n>1:out.add(n)
 return out

def cycles(f):
 found=set();done=set()
 for start in range(len(f)):
  path=[];at={};x=start
  while x not in at and x not in done:at[x]=len(path);path.append(x);x=f[x]
  if x in at:found.add(tuple(path[at[x]:]))
  done.update(path)
 return found

def cascade_controls():
 rng=random.Random(559102);tests=0;orbits=0;maxperiod=1
 for _ in range(1500):
  sizes=rng.choice([(1,1,1,1),(2,2),(2,1,2),(3,1),(1,2,2),(2,2,2)])
  tables=[];prefix=1
  for b in sizes:
   k=1<<b;local=[]
   for upstream in range(prefix):
    if b==1:local.append(rng.choice([(0,0),(0,1),(1,1)]))
    else:local.append(tuple(rng.randrange(k) for _ in range(k)))
   tables.append(local);prefix*=k
  trans=[]
  for state in range(prefix):
   old=state;upstream=0;mult=1;out=0
   for b,t in zip(sizes,tables):
    k=1<<b;digit=old%k;old//=k
    out+=mult*t[upstream][digit]
    upstream+=mult*digit;mult*=k
   trans.append(out)
  bound=max([1]+[(1<<b) for b in sizes if b>=2])
  for orbit in cycles(trans):
   assert all(p<=bound for p in prime_factors(len(orbit)))
   maxperiod=max(maxperiod,len(orbit));orbits+=1
  tests+=1
 return {'status':'PASS','abstract_cascades':tests,'orbits_checked':orbits,'largest_period_found':maxperiod,'scope':'abstract triangular finite-state controls with singleton reset maps; not hysteron construction tests'}

def weighted_residual_controls():
 rng=random.Random(721);identities=0;boundchecks=0
 for n in range(1,6):
  for _ in range(40):
   d=[F(rng.randrange(1,8)) for i in range(n)];a=[F(rng.randrange(-8,9),3) for i in range(n)]
   W=[[F(0) if i==j else F(rng.randrange(-9,10),4) for j in range(n)] for i in range(n)]
   S=[[(d[i]*W[i][j]+d[j]*W[j][i])/2 for j in range(n)] for i in range(n)]
   A=[[(d[i]*W[i][j]-d[j]*W[j][i])/2 for j in range(n)] for i in range(n)]
   span=F(6);hc=F(1);R=F(2)
   def energy(x):
    return sum((d[i]*(a[i]+span/2-hc)+sum(A[i])/2) for i in range(n) if x>>i&1)+sum(S[i][j] for i in range(n) for j in range(i+1,n) if (x>>i&1) and (x>>j&1))
   for x in range(1<<n):
    for i in range(n):
     sign=-1 if x>>i&1 else 1;l=a[i]+sum(W[i][j] for j in range(n) if x>>j&1)
     de=energy(x^(1<<i))-energy(x)
     rhs=sign*(d[i]*(l+span/2-hc)-sum(A[i][j]*(F((x>>j)&1)-F(1,2)) for j in range(n)))
     assert de==rhs;identities+=1
     for h in (hc-R/2,hc,hc+R/2):
      if (sign==1 and h>=l+span) or (sign==-1 and h<=l):
       assert de<=(d[i]*(R-span)+sum(map(abs,A[i])))/2;boundchecks+=1
 return {'status':'PASS','exact_weighted_residual_identities':identities,'enabled_flip_bounds':boundchecks}

def pair_mask(profile):
 m=len(profile);mask=0;k=0
 for i in range(m):
  for j in range(i+1,m):
   if profile[i]!=profile[j]:mask|=1<<k
   k+=1
 return mask

def weighted_cover(profiles,m):
 full=(1<<(m*(m-1)//2))-1;best={0:(0,())}
 for ix,(profile,cost) in enumerate(profiles):
  pm=pair_mask(profile);new=dict(best)
  for mask,(price,chosen) in best.items():
   merged=mask|pm;candidate=(price+cost,chosen+(ix,))
   if merged not in new or candidate[0]<new[merged][0]:new[merged]=candidate
  best=new
 return best.get(full)

def module_controls():
 
 table=((1,3),(1,3),(2,3),(3,3));m=4
 
 from itertools import product
 profiles=[]
 for p in product((0,1),repeat=m):
  if len(set(p))==1:continue
  if all(any(all(p[table[x][s]]== (p[x] if typ=='id' else 1) for x in range(m)) for typ in ('id','set')) for s in range(2)):
   
   maps=[]
   for s in range(2):
    maps.append(tuple(p[table[x][s]] for x in range(m)))
   if maps[0]==(1,)*m and maps[1]!=maps[0]:continue
   profiles.append((p,1))
 independent=weighted_cover(profiles,m);assert independent[0]==3
 with_pair=weighted_cover(profiles+[(tuple(range(m)),2)],m);assert with_pair[0]==2
 
 a=[F(-3),F(-2)];W=[[F(0),F(1)],[F(1),F(0)]]
 for x,row in enumerate(table):
  for target,H in zip(row,(F(5,2),F(9,2))):assert waveform(a,W,F(5),x,(0,H,0))[0]==target
 return {'status':'PASS','independent_profiles':len(profiles),'independent_exact_minimum':3,'paired_exact_minimum':2,'note':'cover DP over explicit independent library plus independently verified 2-bit profile; no complete general LP-library generator implemented'}

def compact_chain():
 path=ROOT/'vendor/compact_compiler.py'
 if not path.exists():return {'status':'NOT_AVAILABLE','reason':'source reader extraction needed'}
 comp=load('compact_reference',path);m=100;table=[[min(i+1,m-1)] for i in range(m)];device=comp.compile_table(table);comp.replay(table,device)
 n,span,heights,default,thresholds=device
 
 pulses=events=0
 def l(x,i):return thresholds.get((x&~(1<<i),i),default)
 def stable(x,h):return all(l(x,i)<h if x>>i&1 else h<l(x,i)+span for i in range(n))
 for source,row in enumerate(table):
  x=source;assert stable(x,0)
  for rising,start,end in ((True,0,heights[0]),(False,heights[0],0)):
   h=start
   for _ in range(n+1):
    cand=[(l(x,i)+(span if rising else 0),i) for i in range(n) if bool(x>>i&1)!=rising]
    if not cand:break
    level,bit=min(cand) if rising else max(cand)
    if level>end if rising else level<end:break
    assert (h<level<end if rising else end<level<h)
    assert sum(v==level for v,i in cand)==1
    x^=1<<bit;h=level;events+=1;assert stable(x,h)
   else:raise AssertionError('too many events')
   assert stable(x,end)
  assert x==row[0];pulses+=1
 assert n==16
 return {'status':'PASS','logical_states':m,'unrestricted_table_switches':n,'feedforward_lower_bound':m-1,'pulses_independently_replayed':pulses,'events_independently_replayed':events,'threshold_entries':len(thresholds),'scope':'feedback-allowed high-order threshold tables; NOT a 16-bit pairwise result and NOT a 16-bit optimality claim'}

if __name__=='__main__':
 out={'cascade':cascade_controls(),'weighted_residual':weighted_residual_controls(),'module_cover':module_controls(),'compact_chain':compact_chain()}
 (ROOT/'results/extended_checks.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
