
from fractions import Fraction as F
from pathlib import Path
import json,itertools
from robust_resources import radius,materialize,parameters,verify
from symbolic_synthesis import synth
ROOT=Path(__file__).resolve().parents[1]

def maximum_events(length,epsilon):
 x=F(length)/(2*F(epsilon));ceil=-((-x.numerator)//x.denominator);return max(0,ceil-1)

def independent_pack(H,eps,e):
 H,eps=F(H),F(eps);assert e>=1 and H>2*e*eps
 gap=(H-2*e*eps)/(e+1);D=H+2*eps+1
 U=[eps+gap+j*(2*eps+gap) for j in range(e)]
 w={'n':e,'span':str(D),'biases':[str(u-D) for u in U],'terms':[],'encoding':[0,(1<<e)-1]}
 return {'table':[[1],[1]],'waveforms':[[0,str(H),0]]},w

def main():
 tests=[];corner_count=0
 for H,eps in [(F(1),F(1,3)),(F(1),F(1,5)),(F(1),F(1,7)),(F(1),F(1,10)),(F(1),F(1,11)),(F(1),F(1,15)),(F(3,2),F(1,8))]:
  e=maximum_events(H,eps);P,w=independent_pack(H,eps,e);r=radius(P,w,'bias_only');assert F(r['radius_supremum'])>eps
  theta,_=parameters(w)
  for signs in itertools.product([-1,1],repeat=e):
   d=dict(theta)
   for i,sg in enumerate(signs):d[f'a{i}']+=sg*eps
   checked=verify(P,materialize(w,d));assert checked['events_replayed']==e;corner_count+=1
  tests.append({'H':str(H),'epsilon':str(eps),'exact_maximum':e,'achieved_events':e,'bias_radius':r['radius_supremum']})
 controllers=[]
 for h,expected in [('11/10','unsat'),('6/5','unsat'),('121/100','sat')]:
  P={'table':[[0,1],[1,1]],'waveforms':[[0,1,0],[0,h,0]]};r=synth(P,1,bias_error='1/10',timeout_ms=3000,name='input_spacing_'+h.replace('/','_'))
  assert r['status']==expected;controllers.append({'upper_height':h,'epsilon':'1/10','status':r['status'],'independent_bias_radius':r.get('independent_bias_radius')})
 out={'status':'PASS','packing_families':tests,'all_corner_replays':corner_count,'input_spacing_controls':controllers}
 (ROOT/'results/robust_limits_checks.json').write_text(json.dumps(out,indent=2));print(json.dumps(out,indent=2))
if __name__=='__main__':main()
