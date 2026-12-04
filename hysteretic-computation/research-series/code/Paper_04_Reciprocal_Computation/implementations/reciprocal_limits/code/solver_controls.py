#!/usr/bin/env python3

from symbolic_synthesis import synth
from itertools import product
from pathlib import Path
import json,time
ROOT=Path(__file__).resolve().parents[1]

def main():
 start=time.monotonic();I=(0,1);Z=(0,0);O=(1,1);possible={(I,I),(I,Z),(Z,Z),(I,O),(O,O)};records=[]
 for eps in ['0','49/100','1/2']:
  for maps in product(list(product(range(2),repeat=2)),repeat=2):
   p={'table':[[maps[c][s] for c in range(2)] for s in range(2)],'waveforms':[[0,1,0],[0,2,0]]}
   expected='sat' if maps in (possible if eps!='1/2' else {(I,I)}) else 'unsat'
   r=synth(p,1,bias_error=eps,timeout_ms=10000);assert r['status']==expected,(eps,maps,r['status'],expected)
   records.append({'bias_error':eps,'maps':maps,'expected':expected,'status':r['status'],'seconds':r['total_seconds'],'independent_radius':r.get('independent_bias_radius')})
 for n,expected in [(3,'unsat'),(4,'sat')]:
  p={'table':[[1],[0]],'waveforms':[[0,2,0]]};r=synth(p,n,reciprocal=True,span=1,bias_error='1/100',timeout_ms=30000,name=f'final_robust_toggle_{n}')
  assert r['status']==expected,(n,r['status']);records.append({'n':n,'reciprocal':True,'expected':expected,'status':r['status'],'seconds':r['total_seconds'],'independent_radius':r.get('independent_bias_radius')})
 out={'status':'PASS','one_switch_tables':48,'robust_toggle_controls':2,'seconds':time.monotonic()-start,'records':records};(ROOT/'results/solver_controls.json').write_text(json.dumps(out,indent=2));print(json.dumps({k:v for k,v in out.items() if k!='records'},indent=2))
if __name__=='__main__':main()
