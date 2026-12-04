"""Exact lower-precision phase identities for quadratic supports."""
from itertools import combinations
from pathlib import Path
from phase import solve,rref
import json

def main():
 out=[];count=0
 for shift in (0,3,128):
  O=sorted({u^shift for u in range(128) if sum((u>>(2*j)&1)*(u>>(2*j+1)&1) for j in range(3))%2}-{0});c=8 if shift==128 else 7;mons=[T for k in (1,2,3) for T in combinations(range(c),k)];A=[[(2 if len(T)==3 else 1)*int(all(v>>i&1 for i in T)) for v in O] for T in mons];targets=[([(i,2)],[(i,7,4)] if c==8 else []) for i in range(7)]+([([(7,2)],[])] if c==8 else [])+[([],[(i,j,4)]) for i,j in combinations(range(7),2)];gens=[]
  for L,Q in targets:
   l=dict(L);q={(i,j):v for i,j,v in Q};b=[l.get(T[0],0) if len(T)==1 else -q.get(T,0)//2 if len(T)==2 else 0 for T in mons];be=solve(A,b,4);rs=[sum((v>>i&1)<<j for j,v in enumerate(O))|(((l.get(i,0)-sum(w for v,w in zip(O,be) if v>>i&1))%8//4)<<len(O)) for i in range(c)];rr,ps=rref(rs,range(len(O)),len(O));d=sum((r>>len(O)&1)<<p for r,p in zip(rr,ps));be=[(w+4*(d>>j&1))%8 for j,w in enumerate(be)]
   for x in range(1<<c):
    assert (sum(b*((v&x).bit_count()%2) for b,v in zip(be,O))-sum(b*(x>>i&1) for i,b in L)-sum(b*(x>>i&1)*(x>>j&1) for i,j,b in Q))%8==0;count+=1
   gens.append(dict(linear=L,quadratic=Q,coefficients=be))
  out.append(dict(forms=O,identities=gens))
 assert count==14592;Path(__file__).with_name('synthesis.json').write_text(json.dumps(out,separators=(',',':')));print('85 identities;',count,'pointwise checks')
if __name__=='__main__':main()
