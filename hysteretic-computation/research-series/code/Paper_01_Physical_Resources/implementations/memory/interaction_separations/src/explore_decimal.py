


from pathlib import Path
RESULTS = Path(__file__).resolve().parents[1] / "results"

from itertools import combinations
from collections import Counter
import numpy as np
from scipy.optimize import linprog
import json,time

def cycles(n=5,k=2):
 nodes=[s for s in range(1<<n) if s.bit_count() in (k,k+1)]
 adj={s:[s^(1<<i) for i in range(n) if s^(1<<i) in nodes] for s in nodes}
 start=(1<<k)-1; first=(1<<(k+1))-1
 path=[start,first];seen={start,first}
 def dfs():
  s=path[-1]
  if len(path)==len(nodes):
   if start in adj[s]:yield tuple(path)
   return
  for t in adj[s]:
   if t in seen:continue
   path.append(t);seen.add(t)
   
   feasible=True
   allowed=set(nodes)-seen|{start,t}
   for v in set(nodes)-seen:
    if sum(w in allowed for w in adj[v])<2:
     feasible=False;break
   if feasible:yield from dfs()
   seen.remove(t);path.pop()
 yield from dfs()

def constraint_matrix(path,n=5,split=False):
 pairs=[(i,j) for i in range(n) for j in range(n) if i!=j]
 nv=2*n+len(pairs)*(2 if split else 1)
 pind={p:t+2*n for t,p in enumerate(pairs)}
 def threshold(i,S,up):
  v=np.zeros(nv,dtype=np.int64);v[i if up else n+i]=1
  for j in range(n):
   if j!=i and S>>j&1:v[pind[i,j]+(len(pairs) if split and not up else 0)]=1
  return v
 rows=[];labels=[]
 for t in range(0,len(path),2):
  A=path[t];B=path[t+1];C=path[(t+2)%len(path)]
  p=(A^B).bit_length()-1;r=(B^C).bit_length()-1
  for i in range(n):
   if not A>>i&1 and i!=p:
    rows.append(threshold(i,A,True)-threshold(p,A,True));labels.append(['up',A,p,i])
   if B>>i&1 and i!=r:
    rows.append(threshold(r,B,False)-threshold(i,B,False));labels.append(['down',B,r,i])
 return np.array(rows),labels

if __name__=='__main__':
 t=time.time();cycs=list(cycles());print('Cycles with fixed initial directed edge:',len(cycs),flush=True)
 stats=Counter();out=[]
 for z,path in enumerate(cycs):
  A,labels=constraint_matrix(path)
  res=linprog(np.zeros(A.shape[1]),A_ub=-A,b_ub=-np.ones(len(A)),bounds=[(None,None)]*A.shape[1],method='highs')
  stats[str(res.status)]+=1
  if res.success:
   print('SAT',z,path,res.x,flush=True);out.append({'cycle':path,'x':res.x.tolist()})
   if len(out)>=3:break
 print('stats',dict(stats),'seconds',time.time()-t,flush=True)
 with open(RESULTS / 'decimal_initial_search.json','w') as f:json.dump({'cycles':cycs,'stats':dict(stats),'sat':out},f,indent=2)
