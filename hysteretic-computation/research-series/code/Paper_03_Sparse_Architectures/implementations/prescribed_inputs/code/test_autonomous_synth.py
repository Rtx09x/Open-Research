from pathlib import Path
from fractions import Fraction as F
from random import Random
import time,json
from autonomous_synth import synthesize,brute_feasibility
import reference_checker as ind
ROOT=Path(__file__).resolve().parents[1];R=Random(271128);t=time.monotonic()
pool=[[0,2,0],[0,-2,0],[0,1,-1,0],[0,-2,3,0],[0,2,-3,0],[0,1,-3,2,0],[0]];feasible=impossible=0
for trial in range(120):
    m=1+trial%4;q=1+trial%3;T=[[R.randrange(m) for _ in range(q)] for _ in range(m)];waves=[R.choice(pool) for _ in range(q)];r=synthesize(T,waves);assert r['feasible']==brute_feasibility(T,waves)
    if r['feasible']:ind.verify(r['problem'],r['witness']);feasible+=1
    else:impossible+=1
records=[]
for m in [2,4,8,16]:
    T=[list(range(m)) for _ in range(m)];waves=[[0,F(2*k+1,2),F(2*k+1,2)-m,0] for k in range(m)]
    s=time.monotonic();r=synthesize(T,waves);elapsed=time.monotonic()-s;assert r['feasible'] and r['minimum_proved'] and r['proved_minimum']==m-1;ind.verify(r['problem'],r['witness']);records.append({'states':m,'switches':m-1,'synthesis_seconds':elapsed,'independent_check':'PASS'})
    if m==16:(ROOT/'results/autonomous_exact_minimum_16.json').write_text(json.dumps(r,indent=2))

assert not synthesize([[1],[0]],[[0,1,0]])['feasible']
result={'small_crosschecks':120,'feasible':feasible,'infeasible':impossible,'strongly_connected_optimal_designs':records,'two_cycle_impossibility_control':'PASS','seconds':time.monotonic()-t,'status':'PASS'};(ROOT/'results/autonomous_synthesis_tests.json').write_text(json.dumps(result,indent=2));print(json.dumps(result,indent=2))
