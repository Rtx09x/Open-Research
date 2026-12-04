
from pathlib import Path
RESULTS = Path(__file__).resolve().parents[1] / "results"

import numpy as np
from scipy.optimize import linprog
from itertools import permutations
from collections import Counter
import json

def matchings(n=5,k=2):
 lows=[s for s in range(1<<n) if s.bit_count()==k];highs=[s for s in range(1<<n) if s.bit_count()==k+1]
 opts={s:[s|(1<<i) for i in range(n) if not s>>i&1] for s in lows}
 ms=[]
 def dfs(idx,taken,assign):
  if idx==len(lows):ms.append(tuple(assign));return
  for t in opts[lows[idx]]:
   if t not in taken:dfs(idx+1,taken|{t},assign+[t])
 dfs(0,set(),[])
 return lows,highs,ms

def mat(U,lows,n=5):
 pairs=[(i,j) for i in range(n) for j in range(n) if i!=j];pi={p:t+n for t,p in enumerate(pairs)}
 def row(i,S):
  v=np.zeros(n*n,dtype=int);v[i]=1
  for j in range(n):
   if j!=i and S>>j&1:v[pi[i,j]]=1
  return v
 rows=[]
 for s,t in zip(lows,U):
  p=(s^t).bit_length()-1
  for i in range(n):
   if not s>>i&1 and i!=p:rows.append(row(i,s)-row(p,s))
 return np.array(rows)

def parity(seq):return sum(seq[i]>seq[j] for i in range(len(seq)) for j in range(i+1,len(seq)))%2
if __name__=='__main__':
 lows,highs,ms=matchings();stats=Counter();out=[]
 for ix,U in enumerate(ms):
  A=mat(U,lows);r=linprog(np.zeros(A.shape[1]),A_ub=-A,b_ub=-np.ones(len(A)),bounds=[(None,None)]*A.shape[1],method='highs')
  p=parity([highs.index(t) for t in U]);stats[(r.success,p)]+=1
  out.append({'id':ix,'matching':U,'feasible':r.success,'parity':p})
 print('matchings',len(ms),'statistics',stats)
 json.dump({'lows':lows,'highs':highs,'matchings':out},open(RESULTS / 'matchings_classification.json','w'),indent=2)
