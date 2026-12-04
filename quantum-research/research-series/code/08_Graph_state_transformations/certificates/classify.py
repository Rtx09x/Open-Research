"""Exact target subspace and phase assignments on the specified 83-form support."""
from phase import rref,H
import numpy as np,json
from itertools import combinations

def dim(B,c,r):
 m=1<<r;v=np.array(sorted(B),dtype=np.int64);p=c*(c-1)//2;rows=[]
 for k in range(2,min(c,r+1)+1):
  for T in combinations(range(c),k):s=sum(1<<j for j in T);rows.append(((v&s)==s).astype(np.int64)<<(k-2))
 A=np.array(rows);Y=np.zeros((len(rows),p),np.int64);Y[:p]=np.eye(p,dtype=np.int64)*(m//2)
 while m>1 and A.size:
  ps=[];j=0
  for col in range(A.shape[1]):
   hits=np.flatnonzero(A[j:,col]&1)
   if not len(hits):continue
   q=j+int(hits[0]);A[[q,j]]=A[[j,q]];Y[[q,j]]=Y[[j,q]];iv=pow(int(A[j,col]),-1,m);A[j]=A[j]*iv%m;Y[j]=Y[j]*iv%m;f=A[:,col].copy();f[j]=0;A=(A-f[:,None]*A[j])%m;Y=(Y-f[:,None]*Y[j])%m;ps.append(col);j+=1
  free=[k for k in range(A.shape[1]) if k not in ps];A=A[j:,free];Y=Y[j:]
  if m==2 or not A.size:break
  assert not np.any(A%2) and not np.any(Y%2);A//=2;Y//=2;m//=2
 assert np.all((Y==0)|(Y==m//2));rr,ps=rref([sum(int(v!=0)<<i for i,v in enumerate(row)) for row in Y],range(p),p);return p-len(ps),rr

def support(F):
 v=np.array(sorted(F));A=np.array([(((v&s)==s)*(2 if k==4 else 1)) for k in range(1,5) for T in combinations(range(10),k) for s in [sum(1<<i for i in T)]],np.int64);j=0;ps=[]
 for col in range(len(v)):
  ids=np.flatnonzero(A[j:,col]&1)
  if not len(ids):continue
  q=j+int(ids[0]);A[[q,j]]=A[[j,q]];A[j]=A[j]*A[j,col]%4;f=A[:,col].copy();f[j]=0;A=(A-f[:,None]*A[j])%4;ps.append(col);j+=1
 free=[k for k in range(len(v)) if k not in ps];rr,pp=rref([sum((int(row[k])//2)<<i for i,k in enumerate(free)) for row in A[j:]],range(len(free)),len(free));lowfree=[k for k in range(len(free)) if k not in pp];hist={}
 for a in range(1<<len(lowfree)):
  low=sum((a>>i&1)<<k for i,k in enumerate(lowfree));low|=sum(((r&low).bit_count()%2)<<k for r,k in zip(rr,pp))
  for h in range(1<<len(free)):
   x=np.zeros(len(v),np.int64);x[free]=[(low>>i&1)+2*(h>>i&1) for i in range(len(free))];x[ps]=-(A[:j,free]@x[free])%4;k=(int(np.any(x%2)),int(np.count_nonzero(x)));hist[k]=hist.get(k,0)+1
 return hist
if __name__=='__main__':
 d=json.loads((H/'graph.json').read_text());B=dict(d['blocks']);res=[dim(B,10,r) for r in range(1,10)];hist=support(dict(d['full_phase']));assert [n for n,_ in res]==[35,35]+[36]*7 and sum(hist.values())==512 and hist[(1,83)]==256;(H/'classification.json').write_text(json.dumps({'dimension_and_check_rows':res,'histogram':{str(k):v for k,v in hist.items()}},indent=2));print('512 phase settings; 256 odd settings use all forms. Dimensions:',[x[0] for x in res])
