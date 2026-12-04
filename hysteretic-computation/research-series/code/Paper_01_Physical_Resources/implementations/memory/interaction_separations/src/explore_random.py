
from pathlib import Path
RESULTS = Path(__file__).resolve().parents[1] / "results"

import numpy as np
from numba import njit
import json,time
@njit
def search(n,k,samples,seed):
 np.random.seed(seed)
 lowlist=[]
 for s in range(1<<n):
  count=0
  for i in range(n):count+=(s>>i)&1
  if count==k:lowlist.append(s)
 lows=np.array(lowlist)
 ix=np.full(1<<n,-1)
 for t,s in enumerate(lows):ix[s]=t
 best=0;bestJ=np.zeros((n,n));besta=np.zeros(n);bestb=np.zeros(n);bestcyc=np.zeros(len(lows),dtype=np.int64);bestp=bestcyc.copy(); passes=0
 for it in range(samples):
  J=np.random.random((n,n));a=np.random.random(n)*0.5;b=np.random.random(n)*0.5
  for i in range(n):J[i,i]=0
  U=np.zeros(len(lows),dtype=np.int64);F=U.copy();seen=np.zeros(1<<n,dtype=np.int64);good=True
  alo=-1.e99;ahi=1.e99;blo=-1.e99;bhi=1.e99
  for t,s in enumerate(lows):
   v=1.e99;p=-1
   for i in range(n):
    if not s>>i&1:
     z=a[i]
     for j in range(n):
      if s>>j&1:z+=J[i,j]
     if z<v:v=z;p=i
   P=s|(1<<p);U[t]=P
   if seen[P]:good=False;break
   seen[P]=1
   alo=max(alo,v)
  if not good:continue
  for t,s in enumerate(lows):
   P=U[t];v=-1.e99;r=-1
   for i in range(n):
    if P>>i&1:
     z=b[i]
     for j in range(n):
      if P>>j&1:z+=J[i,j]
     if z>v:v=z;r=i
   F[t]=ix[P^(1<<r)];bhi=min(bhi,v)
  seenF=np.zeros(len(lows),dtype=np.int64);q=0;t=0
  while not seenF[t]:
   seenF[t]=1;q+=1;t=F[t]
  if t!=0:continue
  if q>best:
   best=q;bestJ=J.copy();besta=a.copy();bestb=b.copy();t=0
   for z in range(q):bestcyc[z]=lows[t];bestp[z]=U[t];t=F[t]
  if q==len(lows):
   passes+=1
   for s in lows:
    for i in range(n):
     if s>>i&1:
      z=b[i]
      for j in range(n):
       if s>>j&1:z+=J[i,j]
      blo=max(blo,z)
   for P in U:
    for i in range(n):
     if not P>>i&1:
      z=a[i]
      for j in range(n):
       if P>>j&1:z+=J[i,j]
      ahi=min(ahi,z)
   if alo<ahi and blo<bhi:
    return best,J,a,b,bestcyc,bestp,it+1,passes,alo,ahi,blo,bhi
 return best,bestJ,besta,bestb,bestcyc,bestp,samples,passes,0.,0.,0.,0.
if __name__=='__main__':
 t=time.time();r=search(5,2,2000000,81026)
 names=['best','J','a','b','cycle','peaks','samples','topological_hits','alpha_lo','alpha_hi','beta_lo','beta_hi']
 d={key:val.tolist() if hasattr(val,'tolist') else val for key,val in zip(names,r)}
 d['seconds']=time.time()-t
 print(json.dumps(d,indent=2))
 with open(RESULTS / 'random_search.json','w') as f:json.dump(d,f,indent=2)
