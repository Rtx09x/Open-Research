#!/usr/bin/env python3

from check_reciprocal_theorems import inequalities,check_dual,alternatives
from fractions import Fraction as F
from itertools import combinations,product
from pathlib import Path
import json,time,sys
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'code/vendor'))
from reference_checker import verify

def main():
 start=time.monotonic();d=json.loads((ROOT/'results/reciprocal_degree_two_exclusions.json').read_text());edges=list(combinations(range(4),2));cycle={(0,1),(1,2),(2,3),(0,3)}
 keep=list(range(4))+[4+i for i,e in enumerate(edges) if e in cycle]+[10,11]
 
 from itertools import permutations
 autos=[p for p in permutations(range(4)) if {tuple(sorted((p[i],p[j]))) for i,j in cycle}==cycle]
 def transform(x,p):return sum(((x>>i)&1)<<p[i] for i in range(4))
 def canonical(a,b):return min((transform(x,p),transform(y,p)) for x,y in [(a,b),(b,a)] for p in autos)
 encs={(a,b) for a in range(16) for b in range(16) if a!=b and canonical(a,b)==(a,b)}
 assert encs==set(map(tuple,d['encoding_orbits']))
 expected={(enc,(p,q)) for enc in encs for p,q in product(alternatives(4,*enc),alternatives(4,*enc[::-1]))}
 seen=set()
 for case in d['cases']:
  enc=tuple(case['encoding']);traces=tuple(tuple(tuple(p) for p in t) for t in case['traces']);key=(enc,traces)
  assert key not in seen;seen.add(key);rows=inequalities(4,enc,traces);rows=sorted({tuple(row[j] for j in keep) for row in rows});check_dual(rows,case['dual'])
 assert seen==expected and len(seen)==49472
 source=json.loads((ROOT/'results/reciprocal_degree2_toggle_n5.json').read_text())['result']['witness'];b=json.loads((ROOT/'results/reciprocal_five_boundary.json').read_text());support=list(map(tuple,b['support']));all_edges=list(combinations(range(5),2));keep=list(range(5))+[5+i for i,e in enumerate(all_edges) if e in support]+[15,16]
 rows=sorted(set(tuple(row[j] for j in keep) for row in inequalities(5,b['encoding'],b['paths'])))
 weights={(i,mask.bit_length()-1):F(v) for i,mask,v in source['terms']};P=list(map(F,source['biases']))+[weights[i,j] for i,j in support]+[F(1),F(2)];B=[F(0)]*10+[F(1),F(1)];C=list(map(F,b['q']))
 slacks=[]
 for row in rows:
  x,y,z=(sum(a*v for a,v in zip(row,vec)) for vec in [P,B,C]);assert x>0 and y>=0 and z>=0;slacks.append([str(x),str(y),str(z)])
 replays=[]
 for D,e in [(F(1),F(1,10**k)) for k in range(1,10)]+[(F(1),F(10**k)) for k in range(8)]+[(F(1,7),F(4,11))]:
  lam=min(D,e);theta=[lam*x+(D-lam)*y+(e-lam)*z for x,y,z in zip(P,B,C)]
  w={'n':5,'span':str(D),'biases':list(map(str,theta[:5])),'encoding':b['encoding'],
     'terms':[[u,1<<v,str(theta[5+i])] for i,(a,c) in enumerate(support) for u,v in [(a,c),(c,a)] if theta[5+i]!=0]}
  result=verify({'table':[[1],[0]],'waveforms':[[0,str(D+e),0]]},w);replays.append(result);assert max(sum(t[0]==j for t in w['terms']) for j in range(5))<=2
 out={'status':'PASS','four_vertex_encoding_orbits':len(encs),'exact_exclusion_cases':len(seen),'five_vertex_inequality_rows':len(rows),'minimum_reference_slack':str(min(F(s[0]) for s in slacks)),
      'family_replays':len(replays),'reference_witness':source,'support':b['support'],'paths':b['paths'],'P':list(map(str,P)),'B':list(map(str,B)),'C':list(map(str,C)),'family_slacks':slacks,'seconds':time.monotonic()-start}
 (ROOT/'results/reciprocal_degree_two_check.json').write_text(json.dumps(out,indent=2));print(json.dumps({k:v for k,v in out.items() if k not in ['reference_witness','P','B','C','family_slacks']},indent=2))
if __name__=='__main__':main()
