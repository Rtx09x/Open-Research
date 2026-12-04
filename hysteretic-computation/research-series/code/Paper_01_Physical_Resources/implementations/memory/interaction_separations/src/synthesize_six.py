
from pathlib import Path
RESULTS = Path(__file__).resolve().parents[1] / "results"

from itertools import combinations
import numpy as np
from scipy.optimize import linprog
from random import Random
import json,time

def random_cycles(n,k,q,limit,seed=8102026):
 rng=Random(seed)
 lows=[s for s in range(1<<n) if s.bit_count()==k]
 nodes=lows+[s for s in range(1<<n) if s.bit_count()==k+1]
 nodeset=set(nodes);adj={s:[s^(1<<i) for i in range(n) if s^(1<<i) in nodeset] for s in nodes}
 start=(1<<k)-1;first=(1<<(k+1))-1
 total=0;seen_cycles=set()
 while total<limit:
  path=[start,first];seen=set(path)
  def dfs():
   if len(path)==2*q:
    if start in adj[path[-1]]:return tuple(path)
    return
   cand=adj[path[-1]].copy();rng.shuffle(cand)
   for t in cand:
    if t in seen:continue
    if len(path)==2*q-1 and start not in adj[t]:continue
    path.append(t);seen.add(t)
    out=dfs()
    if out:return out
    seen.remove(t);path.pop()
   return
  p=dfs()
  if p and p not in seen_cycles:
   seen_cycles.add(p);total+=1;yield p

def synth(path,n,split=False):
 pairs=[(i,j) for i in range(n) for j in range(n) if i!=j]
 pind={p:t+2*n for t,p in enumerate(pairs)};npair=len(pairs)
 nv=2*n+npair*(2 if split else 1)+2;H=nv-2;G=nv-1
 def T(i,S,up):
  v=np.zeros(nv,dtype=np.int64);v[i if up else n+i]=1
  for j in range(n):
   if j!=i and S>>j&1:v[pind[i,j]+(npair if split and not up else 0)]=1
  return v
 eye=np.eye(nv,dtype=np.int64);rows=[];labels=[]
 def add(row,label):rows.append(row);labels.append(label)
 for i in range(n):
  add(T(i,0,True)-eye[G],['global_up',i])
  add(eye[G]-T(i,(1<<n)-1,False),['global_down',i])
 for t in range(0,len(path),2):
  A=path[t];B=path[t+1];C=path[(t+2)%len(path)]
  p=(A^B).bit_length()-1;r=(B^C).bit_length()-1
  add(eye[H]-T(p,A,True),['up_peak_margin',A,p])
  add(T(r,B,False),['down_low_margin',B,r])
  for i in range(n):
   if A>>i&1:add(-T(i,A,False),['base_stable',A,i])
   elif i!=p:add(T(i,A,True)-T(p,A,True),['up_order',A,p,i])
   if B>>i&1:
    if i!=r:add(T(r,B,False)-T(i,B,False),['down_order',B,r,i])
   else:add(T(i,B,True)-eye[H],['peak_stable',B,i])
 A=np.array(rows);bounds=[(None,None)]*(2*n)+[(0,None)]*(nv-2*n-2)+[(0,None),(0,None)]
 obj=np.zeros(nv);obj[H]=1
 res=linprog(obj,A_ub=-A,b_ub=-np.ones(len(A)),bounds=bounds,method='highs')
 return res,A,labels,pairs

if __name__=='__main__':
 t=time.time()
 for count,path in enumerate(random_cycles(6,2,10,5000),1):
  r,A,labels,pairs=synth(path,6)
  if r.success:
   out={'n':6,'rank':2,'path':path,'attempts':count,'x':r.x.tolist(),'pair_order':pairs,'min_margin':float(min(A@r.x)),'seconds':time.time()-t}
   json.dump(out,open(RESULTS / 'six_pairwise_found.json','w'),indent=2)
   print(json.dumps(out,indent=2));break
  if count%500==0:print('tried',count,'seconds',time.time()-t,flush=True)
 else:print('no result')
