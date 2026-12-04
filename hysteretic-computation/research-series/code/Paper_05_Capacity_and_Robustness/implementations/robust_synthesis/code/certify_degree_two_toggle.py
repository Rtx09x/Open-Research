



from certify_small_reciprocal import cert,traces
from reciprocal_toggle import matrix,ROOT
from itertools import combinations,product
from fractions import Fraction as F
import json,time
PERMS=sorted({tuple((a+i)%4 for i in range(4)) for a in range(4)}|{tuple((a-i)%4 for i in range(4)) for a in range(4)})
def tr(x,p):return sum(((x>>j)&1)<<p[j] for j in range(4))
def canon(s,t):return min((tr(a,p),tr(b,p)) for a,b in [(s,t),(t,s)] for p in PERMS)
def projected(enc,paths):
 A,edges=matrix(4,enc,paths);keep=list(range(4))+[4+j for j,e in enumerate(edges) if e in [(0,1),(0,3),(1,2),(2,3)]]+[10,11]
 return sorted(set(tuple(row[j] for j in keep) for row in A))
def main():
 start=time.monotonic();cache={};cases=[];encs=[(s,t) for s in range(16) for t in range(16) if s!=t and canon(s,t)==(s,t)]
 for enc in encs:
  for p,q in product(traces(4,*enc),traces(4,*enc[::-1])):
   rows=projected(enc,[p,q]);key=tuple(rows)
   if key not in cache:
    opposite={tuple(-v for v in row):i for i,row in enumerate(rows)}
    pair=next(((i,opposite[tuple(row)]) for i,row in enumerate(rows) if tuple(row) in opposite and i!=opposite[tuple(row)]),None)
    cache[key]=[[pair[0],1],[pair[1],1]] if pair else cert(rows)
   cases.append({'encoding':list(enc),'traces':[p,q],'dual':cache[key]})
   if len(cases)%1000==0:print('checkpoint',len(cases),'seconds',time.monotonic()-start,flush=True)
  print(enc,'cases',len(cases),'seconds',time.monotonic()-start,flush=True)
 out={'n':4,'support':[[0,1],[0,3],[1,2],[2,3]],'encoding_orbits':[list(x) for x in encs],'cases':cases,'count':len(cases),'distinct_systems':len(cache),'seconds':time.monotonic()-start}
 (ROOT/'results/reciprocal_degree_two_exclusions.json').write_text(json.dumps(out,separators=(',',':')))
 print({k:v for k,v in out.items() if k!='cases'},flush=True)
if __name__=='__main__':main()
