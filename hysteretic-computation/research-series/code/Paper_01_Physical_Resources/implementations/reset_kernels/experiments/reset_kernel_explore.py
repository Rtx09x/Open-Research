from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
from itertools import product
from math import comb
import json,time

def C(n,a,b,k):
 return 1+sum(comb(k,h) for h in range(1,min(k,a)+1))*sum(comb(n-k,j) for j in range(min(n-k,b)+1))

def enum(r):
 B=1<<r
 sub=[[c for c in range(B) if c & x == x] for x in range(B)]
 pc=[x.bit_count() for x in range(B)]
 parent=[sum(1<<(x^(1<<i)) for i in range(r) if x>>i&1) for x in range(B)]
 best={}
 for mask in range(1,1<<B,2):
  if any(mask>>x&1 and not mask & parent[x] for x in range(1,B)):
   continue
  b=max(pc[x] for x in range(B) if mask>>x&1)
  ds=[min([pc[c]-pc[x] for c in sub[x] if mask>>c&1] or [999]) for x in range(B)]
  hist=[ds.count(d) for d in range(r+1)]
  key=(b,tuple(hist))
  best.setdefault(key,mask)
 return best

start=time.time(); out=[]
for r in range(5):
 opts=enum(r)
 print('r',r,'distinct histograms',len(opts),'seconds',time.time()-start,flush=True)
 for k in range(8-r):
  n=k+r
  if not n: continue
  for a in range(1,n+1):
   for b in range(1,n+1):
    vals=[]
    for (maxb,hist),mask in opts.items():
     if maxb>b:continue
     v=1+sum(hist[d]*sum(comb(k,h) for h in range(1,min(k,a-d)+1)) for d in range(len(hist)) if d<=a)
     v+=sum(hist[d] for d in range(1,min(a,r)+1))
     vals.append((v,mask))
    mx,mask=max(vals)
    target=C(n,a,b,k)
    globalC=max(C(n,a,b,kk) for kk in range(n+1))
    if mx>globalC:
     row=dict(n=n,k=k,r=r,a=a,b=b,capacity=mx,globalC=globalC,mask=mask)
     print('COUNTEREXAMPLE',row,flush=True);out.append(row)
 print('total counterexamples',len(out),flush=True)
json.dump(out,open(ROOT/'results/reset_kernel_explore.json','w'),indent=2)
