from compilers import compile_table,replay,export_witness,integerize
from fractions import Fraction as F
from itertools import product
from pathlib import Path
from random import Random
import json,time
import reference_checker as ind
ROOT=Path(__file__).resolve().parents[1];R=Random(271128)
summary={};start=time.monotonic()
for mode,intervals in [('fixed2',[(F(1),F(11,10)),(F(12,10),F(125,100)),(F(199,100),F(1999,1000))]),('fixed3',[(F(1,10**12),F(1,10**11)),(F(1),F(2)),(F(10**11),F(10**12))])]:
    s={'devices':0,'tested_pointwise_instances':0,'pulses':0,'events':0,'independent_pointwise_instances':0}
    for k in range(6):
        m=2+k%3;table=[[R.randrange(m) for _ in intervals] for _ in range(m)];d=compile_table(table,mode,intervals=intervals);s['devices']+=1;print('ROBUST device',mode,k,len(d['rows']),flush=True)
        values=list(product(*[(a,b) for a,b in intervals]))
        values.extend([tuple(a+(b-a)*F(R.randrange(101),100) for a,b in intervals) for _ in range(5)])
        for j,H in enumerate(values):
            test=dict(d);test['heights']=[h*d['scale'] for h in H];r=replay(integerize(test));s['tested_pointwise_instances']+=1;s['pulses']+=r['pulses'];s['events']+=r['events']
            if j<2:
                w=export_witness(test);ind.verify(w['problem'],w['witness']);s['independent_pointwise_instances']+=1;print('independent',mode,k,j,round(time.monotonic()-start,3),flush=True)
        witness=export_witness(d);witness['meta']['input_intervals']=[[str(a),str(b)] for a,b in intervals]
        if k==0:(ROOT/'results'/f'{mode}_robust_witness.json').write_text(json.dumps(witness,indent=2))
    s['status']='PASS';s['elapsed_seconds']=time.monotonic()-start;summary[mode]=s;print('ROBUST COMPLETE',mode,s,flush=True)
(ROOT/'results/robust_controls.json').write_text(json.dumps(summary,indent=2));print(json.dumps(summary,indent=2))
