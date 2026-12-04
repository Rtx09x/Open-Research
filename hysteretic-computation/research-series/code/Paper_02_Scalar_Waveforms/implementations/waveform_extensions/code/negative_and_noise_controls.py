from pathlib import Path
from fractions import Fraction as F
from random import Random
import copy,json
from compilers import compile_table,replay,export_witness,integerize
from unary_fanin1 import compile_unary
import reference_checker as ind
ROOT=Path(__file__).resolve().parents[1];R=Random(112728)
try:compile_table([[1,0],[0,0]],'fixed2',[F(1),F(2)])
except ValueError:pass
else:raise AssertionError('fixed2 boundary guard failed')


d=compile_table([[1,0],[0,0]],'fixed3',[F(1),F(1000000)]);w=export_witness(d);bad=copy.deepcopy(w);bad['witness']['terms']=[]
try:ind.verify(bad['problem'],bad['witness'])
except (ind.Rejected,AssertionError,ValueError):pass
else:raise AssertionError('corrupted physical coefficients accepted')
bad=copy.deepcopy(w);bad['witness']['encoding'][1]=bad['witness']['encoding'][0]
try:ind.verify(bad['problem'],bad['witness'])
except (ind.Rejected,AssertionError,ValueError):pass
else:raise AssertionError('noninjective encoding accepted')


d=compile_unary([1,0]);bad=dict(d);bad['rows']=[(F(-9,2),[(p,F(6)) for p,v in co]) for b,co in d['rows']];bad['span']=10;bad['scale']=1;bad['heights']=[9]
try:replay(bad)
except (ValueError,AssertionError):pass
else:raise AssertionError('strict-event tie was accepted')


noise=[]
for label,d in [('unary',compile_unary([1,2,0,1,3,3,5,8,8,8,11,10,11])),('fixed2',compile_table([[1,0],[2,0],[0,0]],'fixed2',[F(1),F(1999999,1000000)])),('fixed3',compile_table([[1,0],[2,0],[0,0]],'fixed3',[F(1,10**6),F(10**6)]))]:
    gamma=F(replay(d)['minimum_margin'])*d['scale'];eps=gamma/100
    for _ in range(12):
        def z():return eps*F(R.randrange(-99,100),100)
        a=dict(d);a['rows']=[(b+z(),[(j,v+z()) for j,v in co]) for b,co in d['rows']];a['span']=d['span']+z();a['heights']=[h+z() for h in d['heights']];replay(integerize(a))
    noise.append({'construction':label,'perturbations':12,'coefficient_radius_scaled':str(eps)})
r={'boundary_guard':'PASS','corrupted_coefficients':'REJECTED','noninjective_encoding':'REJECTED','tied_events':'REJECTED','bounded_noise':noise,'status':'PASS'};(ROOT/'results/negative_and_noise_controls.json').write_text(json.dumps(r,indent=2));print(json.dumps(r,indent=2))
