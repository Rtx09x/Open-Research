
from pathlib import Path
from fractions import Fraction as F
from itertools import product
from random import Random
import json,time
from compilers import compile_table,replay,export_witness
import reference_checker as ind
ROOT=Path(__file__).resolve().parents[1];R=Random(20261128);summary={}

def check(mode,cases):
    st=time.monotonic();a={'tables':0,'pulses':0,'events':0,'independent_fixtures':0,'independent_pulses':0}
    for k,(table,heights) in enumerate(cases):
        d=compile_table(table,mode,heights);r=replay(d)
        cap=3 if mode=='fixed3' else 2;assert all(len(co)<=cap for b,co in d['rows'])
        a['tables']+=1;a['pulses']+=r['pulses'];a['events']+=r['events']
        if k%29==0:
            x=export_witness(d);ind.verify(x['problem'],x['witness']);a['independent_fixtures']+=1;a['independent_pulses']+=len(table)*len(table[0])
    a['seconds']=time.monotonic()-st;a['status']='PASS';summary[mode]=a
    (ROOT/'results/compiler_tests.json').write_text(json.dumps(summary,indent=2));print(mode,json.dumps(a),flush=True)

small=[]
for m,q in [(1,1),(1,3),(2,1),(2,2),(2,3),(3,1),(3,2)]:
    for flat in product(range(m),repeat=m*q):small.append([list(flat[i*q:(i+1)*q]) for i in range(m)])
check('original',[(t,None) for t in small])
for mode in ['fixed2','fixed3']:
    cases=[]
    for k,table in enumerate(small):
        q=len(table[0])
        if mode=='fixed2':
            H=[F(1)+F(s,10**6*(q+1)) for s in range(q)] if k%2 else [F(1)+F(999999*s,10**6*max(1,q-1)) for s in range(q)]
        else:H=[F(10)**(6*s) for s in range(q)] if k%2 else [F(1)+F(s,10**12) for s in range(q)]
        cases.append((table,H))
    for m,q in [(4,4),(8,5),(13,3)]:
        for _ in range(3):
            table=[[R.randrange(m) for _ in range(q)] for _ in range(m)]
            H=[F(1)+F(s,q) for s in range(q)] if mode=='fixed2' else [F(1,10**9)]+[F(10)**(3*s) for s in range(1,q)]
            cases.append((table,H))
    check(mode,cases)
for mode,T,H in [('fixed2',[[1,0],[2,0],[0,0]],[F(1),F(1999999,1000000)]),('fixed3',[[((i+1)%5),((i-1)%5),0] for i in range(5)],[F(1,10**12),F(1),F(10**12)])]:
    d=compile_table(T,mode,H);w=export_witness(d);ind.verify(w['problem'],w['witness']);(ROOT/'results'/f'{mode}_witness.json').write_text(json.dumps(w,indent=2))
