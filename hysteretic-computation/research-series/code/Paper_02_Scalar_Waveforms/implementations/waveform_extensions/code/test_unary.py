from pathlib import Path
from itertools import product
from random import Random
import argparse,json,time
from compilers import replay,export_witness
from unary_fanin1 import compile_unary
import reference_checker as ind
ROOT=Path(__file__).resolve().parents[1]
a=argparse.ArgumentParser();a.add_argument('mode',choices=['small','medium','large']);args=a.parse_args();R=Random(20261128)
if args.mode=='small':maps=[list(f) for m in range(1,6) for f in product(range(m),repeat=m)]
elif args.mode=='medium':maps=[[R.randrange(m) for _ in range(m)] for m in [6,8,13,20,31] for __ in range(4)]
else:
    maps=[]
    for m in [50,100]:maps.extend([list(range(1,m))+[0],list(range(1,m))+[m-1],[0]*m,list(range(m))])
s={'cases':0,'pulses':0,'events':0,'independent_fixtures':0,'independent_pulses':0,'max_switches':0};start=time.monotonic()
for f in maps:
    d=compile_unary(f);r=replay(d);ic=(args.mode=='small' and s['cases']%131==0) or (args.mode=='medium' and s['cases']%5==0)
    if ic:
        w=export_witness(d);ind.verify(w['problem'],w['witness']);s['independent_fixtures']+=1;s['independent_pulses']+=len(f)
    s['cases']+=1;s['pulses']+=r['pulses'];s['events']+=r['events'];s['max_switches']=max(s['max_switches'],len(d['rows']))
    if s['cases']%250==0 or args.mode!='small':print(args.mode,s['cases'],len(f),len(d['rows']),round(time.monotonic()-start,2),flush=True)
s['seconds']=time.monotonic()-start;s['status']='PASS';(ROOT/'results'/f'unary_{args.mode}_tests.json').write_text(json.dumps(s,indent=2));print(json.dumps(s),flush=True)
f=[1,2,0,1,3,3,5,8,8,8,11,10,11];d=compile_unary(f);w=export_witness(d);ind.verify(w['problem'],w['witness']);(ROOT/'results/unary_one_neighbor_witness.json').write_text(json.dumps(w,indent=2))
