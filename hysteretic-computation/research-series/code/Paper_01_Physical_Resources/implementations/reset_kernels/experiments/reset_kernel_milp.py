from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
import math,json,time,numpy as np
from scipy.optimize import milp,Bounds,LinearConstraint
from scipy.sparse import lil_matrix

def formula(n,a,b):
 return max(1+sum(math.comb(k,i) for i in range(1,min(k,a)+1))*sum(math.comb(n-k,j) for j in range(min(n-k,b)+1)) for k in range(n+1))
def solve(n,k,a,b,tl=10):
 r=n-k;B=1<<r; pc=[x.bit_count() for x in range(B)]
 allowed=[x for x in range(B) if pc[x]<=b]; index={v:i for i,v in enumerate(allowed)};K=len(allowed)
 ds={a:1}
 for h in range(1,min(k,a)+1): ds[a-h]=ds.get(a-h,0)+math.comb(k,h)
 ys=[(x,d) for x in allowed for d in ds]; N=K+len(ys)
 rows=[];ubs=[]
 for x in allowed:
  if x:
   row={index[x]:1}
   for i in range(r):
    if x>>i&1: row[index[x^(1<<i)]]=-1
   rows.append(row);ubs.append(0)
 for j,(x,d) in enumerate(ys):
  row={K+j:1}
  for y in allowed:
   if y & x==x and pc[y]-pc[x]<=d:row[index[y]]=-1
  rows.append(row);ubs.append(0)
 M=lil_matrix((len(rows),N),dtype=float)
 for i,row in enumerate(rows):
  for j,v in row.items():M[i,j]=v
 c=np.ones(N);c[K:]=[-ds[d] for x,d in ys]
 lb=np.zeros(N);lb[0]=1;ub=np.ones(N)
 res=milp(c,integrality=np.ones(N),bounds=Bounds(lb,ub),constraints=LinearConstraint(M.tocsr(),-np.inf,np.array(ubs)),options={'time_limit':tl,'mip_rel_gap':0})
 return dict(n=n,k=k,a=a,b=b,status=res.message,success=bool(res.success),value=round(1-res.fun) if res.fun is not None else None,bound=float(1-res.mip_dual_bound) if getattr(res,'mip_dual_bound',None) is not None else None,formula=formula(n,a,b),kernel=[x for i,x in enumerate(allowed) if res.x is not None and res.x[i]>.5])
if __name__=='__main__':
 out=[]
 for n in range(5,9):
  for a in range(1,min(n,5)):
   for b in range(1,n+1):
    for k in range(a):
     row=solve(n,k,a,b,5)
     print(json.dumps(row),flush=True);out.append(row)
     with open(ROOT/'results/reset_milp.json','w') as f:json.dump(out,f,indent=2)
