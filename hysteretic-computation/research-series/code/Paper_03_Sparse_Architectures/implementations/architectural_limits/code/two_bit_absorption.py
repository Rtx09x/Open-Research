


from itertools import permutations,product
from pathlib import Path
import json,math,sys
from fractions import Fraction as F

DIM=6 

def v(i=None):
 a=[0]*DIM
 if i is not None:a[i]=1
 return tuple(a)
def add(a,b):return tuple(x+y for x,y in zip(a,b))
def sub(a,b):return tuple(x-y for x,y in zip(a,b))
def neg(a):return tuple(-x for x in a)
ZERO=v();SPAN=v(3);HS=v(4);HL=v(5)
def low(x,i):return add(v(i),v(2)) if x>>(1-i)&1 else v(i)
def stable(rows,x,h):
 for i in range(2):
  z=low(x,i)
  rows.add(sub(h,z) if x>>i&1 else sub(add(z,SPAN),h))
def traces(a,b):
 for p in range(4):
  if a|b|p!=p:continue
  ups=[i for i in range(2) if (p&~a)>>i&1]
  downs=[i for i in range(2) if (p&~b)>>i&1]
  for u in permutations(ups):
   for d in permutations(downs):yield (a,b,u,d)
def trace_rows(t,big):
 a,b,u,d=t;rows=set();H=HL if big else HS;x=a;h=ZERO
 stable(rows,x,h)
 for rising,order in ((True,u),(False,d)):
  if not rising:stable(rows,x,H);h=H
  for i in order:
   z=add(low(x,i),SPAN) if rising else low(x,i)
   rows.add(sub(z,h) if rising else sub(h,z))
   rows.add(sub(H,z) if rising else z)
   for j in range(2):
    if j!=i and bool(x>>j&1)!=rising:
     other=add(low(x,j),SPAN) if rising else low(x,j)
     rows.add(sub(other,z) if rising else sub(z,other))
   x^=1<<i;stable(rows,x,z);h=z
  if rising:stable(rows,x,H)
 assert x==b
 stable(rows,x,ZERO)
 return rows

TR={(a,b):tuple(traces(a,b)) for a,b in product(range(4),repeat=2)}
CACHE={(t,k):trace_rows(t,k) for ts in TR.values() for t in ts for k in (False,True)}
BASE={SPAN,HS,sub(HL,HS)}
def systems():
 
 for big in (False,True):
  for x,y,z in product(range(4),repeat=3):
   if y==z:continue
   for p,q in product(TR[x,y],TR[y,z]):
    yield ('idempotence',int(big),x,y,z,p[2:],q[2:]),tuple(sorted(BASE|CACHE[p,big]|CACHE[q,big]))
 
 for x,y,z in product(range(4),repeat=3):
  if y==z:continue
  for p,q in product(TR[x,y],TR[y,z]):
   yield ('short_after_long',x,y,z,p[2:],q[2:]),tuple(sorted(BASE|CACHE[p,True]|CACHE[q,False]))
 
 for x,y,z,w in product(range(4),repeat=4):
  if y==w:continue
  for p,q,r in product(TR[x,y],TR[x,z],TR[z,w]):
   yield ('long_after_short',x,y,z,w,p[2:],q[2:],r[2:]),tuple(sorted(BASE|CACHE[p,True]|CACHE[q,False]|CACHE[r,True]))

def cert(rows,use_lp):
 if ZERO in rows:return {rows.index(ZERO):1}
 idx={r:i for i,r in enumerate(rows)}
 for i,r in enumerate(rows):
  if neg(r) in idx:return {i:1,idx[neg(r)]:1}
 
 for i in range(len(rows)):
  for j in range(i+1,len(rows)):
   k=idx.get(neg(add(rows[i],rows[j])))
   if k is not None:
    out={}
    for z in (i,j,k):out[z]=out.get(z,0)+1
    return out
 if not use_lp:return None
 import numpy as np
 from scipy.optimize import linprog
 A=np.array(rows,dtype=float)
 result=linprog(np.zeros(len(rows)),A_eq=np.vstack([A.T,np.ones(len(rows))]),b_eq=np.array([0]*DIM+[1]),bounds=(0,None),method='highs')
 if not result.success:
  possible=linprog(np.zeros(DIM),A_ub=-A,b_ub=-np.ones(len(rows)),bounds=[(None,None)]*DIM,method='highs')
  raise RuntimeError(('no dual',result.message,'primal',possible.message,possible.x))
 coeff=[F(float(c)).limit_denominator(10**7) for c in result.x]
 scale=math.lcm(*(c.denominator for c in coeff));ints=[int(c*scale) for c in coeff]
 out={i:c for i,c in enumerate(ints) if c}
 verify_one(rows,out)
 return out

def verify_one(rows,c):
 if not c or any(v<=0 for v in c.values()):raise AssertionError('nonpositive certificate')
 if any(sum(co*rows[i][j] for i,co in c.items()) for j in range(DIM)):raise AssertionError('inexact dual')

DEST=Path(__file__).resolve().parents[1]/'results'/'two_bit_absorption_certificates.json'
def main():
 mode=sys.argv[1] if len(sys.argv)>1 else 'count'
 ss=list(systems());uniq={r for key,r in ss}
 if mode=='count':print({'raw_cases':len(ss),'unique_systems':len(uniq),'trace_count':sum(map(len,TR.values()))});return
 if mode=='generate':
  records=[]
  for rows in sorted(uniq):
   co=cert(rows,True);verify_one(rows,co)
   records.append({'rows':rows,'positive_dual':sorted(co.items())})
  DEST.write_text(json.dumps({'raw_cases':len(ss),'systems':records},separators=(',',':'))+'\n')
 elif mode!='verify':raise ValueError(mode)
 data=json.loads(DEST.read_text());lookup={tuple(map(tuple,r['rows'])):dict(r['positive_dual']) for r in data['systems']}
 assert set(lookup)==uniq and data['raw_cases']==len(ss)
 for rows,c in lookup.items():verify_one(rows,c)
 out={'status':'PASS','raw_trace_cases':len(ss),'distinct_constraint_systems':len(uniq),'maximum_certificate_support':max(map(len,lookup.values())),'arithmetic':'exact integers; verifier needs only standard library','scope':'all two-bit reciprocal common-span strict aligned positive pulses; all code sets; all free positive peaks/spans'}
 (DEST.parent/'two_bit_absorption_verification.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
if __name__=='__main__':main()
