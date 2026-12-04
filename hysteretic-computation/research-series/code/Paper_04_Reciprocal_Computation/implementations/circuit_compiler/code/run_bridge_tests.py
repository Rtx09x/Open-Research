
from __future__ import annotations
from fractions import Fraction as Q
import itertools,random,json,time,copy,hashlib
from pathlib import Path
from threshold_bridge import *
from verify_exact import ExactDevice
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'results';OUT.mkdir(exist_ok=True)

def main():
 rng=random.Random(2026120142);start=time.time();tot={'devices':0,'pulses':0,'events':0};records=[]
 def check(dev,label):
  r=ExactDevice(dev).check_all();tot['devices']+=1;tot['pulses']+=r['pulses'];tot['events']+=r['events']
  return r
 for m,q in [(2,1),(2,2),(2,3),(3,1),(3,2),(4,1)]:
  before=tot.copy();t0=time.time()
  for entries in itertools.product(range(m),repeat=m*q):
   tab=[entries[s*m:(s+1)*m] for s in range(q)]
   cc=table_circuit(tab);dd=compile_circuit(cc,m);check(dd,'exhaustive')
  rec={'suite':'all_tables','m':m,'q':q,**{key:tot[key]-before[key] for key in tot},'seconds':round(time.time()-t0,3)}
  records.append(rec);print(rec,flush=True)
 
 before=tot.copy();t0=time.time()
 for trial in range(120):
  k=rng.randrange(1,6);s=rng.randrange(0,20);q=rng.randrange(1,6);g=[]
  for j in range(s):
   inputs=rng.sample(range(k+j),rng.randrange(min(k+j,8)+1))
   mult=10**rng.randrange(5) if trial%5==0 else 1
   w=tuple((i,rng.randint(-7,7)*mult) for i in inputs)
   th=rng.randint(-8,8)*mult;g.append(Gate(w,th))
  out=tuple(tuple(rng.randrange(k+s) for b in range(k)) for a in range(q))
  cc=Circuit(k,tuple(g),out);dd=compile_circuit(cc);check(dd,'random_gate_circuit')
 rec={'suite':'random_circuits',**{key:tot[key]-before[key] for key in tot},'seconds':round(time.time()-t0,3)}
 records.append(rec);print(rec,flush=True)
 
 seq=[]
 for k in [3,8]:
  cc=counter_reset_circuit(k);dd=compile_circuit(cc,enumerate_states=False);eng=ExactDevice(dd)
  logical=(1<<k)-1;mask=state_code(logical,k);ev=0
  for step in range(1000):
   command=int(rng.random()<.025);r=eng.pulse(mask,command);logical=cc.evaluate(logical)[command]
   assert r['mask']==state_code(logical,k);mask=r['mask'];ev+=r['events']
  seq.append({'k':k,'pulses':1000,'events':ev});tot['devices']+=1;tot['pulses']+=1000;tot['events']+=ev
 print('sequences',seq,flush=True)
 
 large=[]
 for k in [10,16,32]:
  cc=counter_reset_circuit(k);dd=compile_circuit(cc,enumerate_states=False);eng=ExactDevice(dd)
  test_states=sorted(set([0,1,2,(1<<k)-1,(1<<(k-1))-1,1<<(k-1)]+[rng.randrange(1<<k) for _ in range(10)]))
  ev=pulses=0;gap=None
  for i in test_states:
   assert cc.evaluate(i)==[(i+1)%(1<<k),0]
   for s in range(2):
    r=eng.pulse(state_code(i,k),s);assert r['mask']==state_code(cc.evaluate(i)[s],k)
    ev+=r['events'];pulses+=1;gg=Q(r['gap']);gap=gg if gap is None else min(gap,gg)
  large.append({'bits':k,'logical_states':1<<k,'switches':len(dd.names),'pulses':pulses,'events':ev,'minimum_tested_gap':str(gap)})
  tot['devices']+=1;tot['pulses']+=pulses;tot['events']+=ev
  if k==32:save(dd,OUT/'counter_reset_32bit_witness.json')
 print('large',large,flush=True)
 
 from inherited_core import waveform
 cross=[]
 for k in [1,2,3]:
  cc=counter_reset_circuit(k);dd=compile_circuit(cc);eng=ExactDevice(dd);n=len(dd.a)
  mat=[[dd.W[i].get(j,Q(0)) for j in range(n)] for i in range(n)]
  for i in [0,(1<<k)-1]:
   for s in range(2):
    xx,tr=waveform(dd.a,mat,dd.delta,dd.codes[i],[Q(0),dd.peaks[s],Q(0)])
    rr=eng.pulse(dd.codes[i],s,True)
    assert xx==rr['mask'] and [(j,sign,int(h*eng.scale)) for _,j,sign,h,_ in tr]==rr['trace']
    cross.append({'k':k,'state':i,'command':s,'events':len(tr)})
 print('cross',len(cross),flush=True)
 
 base=compile_circuit(table_circuit([[1,2,0],[0,0,1]]),3);stats=ExactDevice(base).check_all()
 eps=Q(stats['minimum_gap'])/(16*(len(base.names)+2));noise=[]
 for trial in range(12):
  dd=copy.deepcopy(base);n=len(dd.names)
  for i in range(n):dd.a[i]+=rng.choice([-1,0,1])*eps
  for i in range(n):
   for j in range(i+1,n):
    w=dd.W[i].get(j,Q(0))+rng.choice([-1,0,1])*eps
    if w:dd.W[i][j]=w;dd.W[j][i]=w
    else:dd.W[i].pop(j,None);dd.W[j].pop(i,None)
  dd.delta+=rng.choice([-1,0,1])*eps;dd.peaks=[x+rng.choice([-1,0,1])*eps for x in dd.peaks]
  noise.append(ExactDevice(dd).check_all())
 negatives=[]
 dd=copy.deepcopy(base);i=next(i for i,row in enumerate(dd.W) if row);j=next(iter(dd.W[i]));dd.W[i][j]+=1
 try:ExactDevice(dd)
 except ValueError:negatives.append('asymmetric_edge_rejected')
 else:raise AssertionError('failed reciprocity negative control')
 dd=copy.deepcopy(base);tab=[list(x) for x in dd.table];tab[0][0]=(tab[0][0]+1)%3;dd.table=tuple(map(tuple,tab))
 try:ExactDevice(dd).check_all()
 except AssertionError:negatives.append('wrong_table_rejected')
 else:raise AssertionError('failed target negative control')
 
 dd=copy.deepcopy(base);zz=dd.names.index('Z')
 for j in list(dd.W[zz]):dd.W[j].pop(zz)
 dd.W[zz].clear()
 try:ExactDevice(dd).check_all()
 except AssertionError:negatives.append('missing_cleanup_clock_rejected')
 else:raise AssertionError('failed cleanup negative control')
 save(base,OUT/'three_state_witness.json')
 record={'totals_main':tot,'suites':records,'continuous':seq,'large_symbolic_state_spaces':large,'cross_engine':cross,'noise_tests':noise,'noise_epsilon':str(eps),'negative_controls':negatives,'seconds':round(time.time()-start,3),'qualification':'Finite exact checks support the implementation; the all-size statement is proved separately. Cross-engine and noise replays are not included in main totals.'}
 (OUT/'bridge_verification.json').write_text(json.dumps(record,indent=2)+'\n')
 print('ALL PASSED',tot,'seconds',record['seconds'],flush=True)

if __name__=='__main__':main()
