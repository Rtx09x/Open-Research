#!/usr/bin/env python3

from pathlib import Path
from fractions import Fraction as F
import json,sys
from check_reciprocal_theorems import inequalities
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'code/vendor'))
from reference_checker import verify
from robust_resources import radius

def main():
 d=json.loads((ROOT/'results/reciprocal_eight_event_family.json').read_text());enc=d['encoding'];paths=d['paths'];rows=inequalities(4,enc,paths)
 P,B,C=(list(map(F,d[k])) for k in ['P','B','C']);assert len(rows)==62
 for row in rows:
  assert sum(a*b for a,b in zip(row,P))>=F(1,7)
  assert sum(a*b for a,b in zip(row,B))>=0
  assert sum(a*b for a,b in zip(row,C))>=0
 assert sum(len(leg) for path in paths for leg in path)==8
 replays=0
 for D,e in [(F(1),F(1,10**k)) for k in range(1,8)]+[(F(1),F(10**k)) for k in range(7)]+[(F(13,17),F(5,19))]:
  lam=min(D,e);t=[lam*x+(D-lam)*y+(e-lam)*z for x,y,z in zip(P,B,C)]
  w={'n':4,'encoding':enc,'span':str(D),'biases':list(map(str,t[:4])),'terms':[[u,1<<v,str(t[4+k])] for k,(i,j) in enumerate(d['edges']) for u,v in [(i,j),(j,i)] if t[4+k]]}
  p={'table':[[1],[0]],'waveforms':[[0,str(D+e),0]]};r=verify(p,w);assert r['events_replayed']==8 and F(r['minimum_strict_margin'])>=lam/7
  assert F(radius(p,w,'bias_only')['radius_supremum'])==lam/14;replays+=1
 bad=P[:];bad[0]+=100
 assert not all(sum(a*b for a,b in zip(row,bad))>0 for row in rows)
 out={'status':'PASS','independent_comparison_rows':len(rows),'family_replays':replays,'events_per_closed_cycle':8,'corrupted_parameters_rejected':True,'exact_bias_radius':'min(Delta,H-Delta)/14'}
 (ROOT/'results/reciprocal_eight_event_check.json').write_text(json.dumps(out,indent=2));print(json.dumps(out,indent=2))
if __name__=='__main__':main()
