



from pathlib import Path
from itertools import product
from fractions import Fraction as F
import importlib.util,json
from core import waveform
ROOT=Path(__file__).resolve().parents[1]

def load(name,relative):
 path=ROOT/'vendor'/relative;spec=importlib.util.spec_from_file_location(name,path);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m

def replay(d):
 n=len(d['rows']);a=[r[0] for r in d['rows']];W=[[0]*n for _ in range(n)]
 for i,(_,cs) in enumerate(d['rows']):
  for j,w in cs:W[i][j]=w
 assert len(set(d['codes']))==len(d['codes'])
 assert all(W[i][i]==0 for i in range(n))
 pulses=events=0
 for x,row in zip(d['codes'],d['table']):
  for H,target in zip(d['heights'],row):
   final,trace=waveform(a,W,d['span'],x,(0,H,0));assert final==d['codes'][target]
   pulses+=1;events+=len(trace)
 return pulses,events

def main():
 path=''
 unary=load('arch_unary',path+'unary_fanin1.py');comp=load('arch_fixed',path+'compilers.py')
 totals={'unary':{'devices':0,'pulses':0,'events':0},'prescribed2':{'devices':0,'pulses':0,'events':0},'prescribed3':{'devices':0,'pulses':0,'events':0}}
 for m in range(1,5):
  for f in product(range(m),repeat=m):
   d=unary.compile_unary(f);assert all(len(cs)<=1 for _,cs in d['rows']);p,e=replay(d)
   totals['unary']['devices']+=1;totals['unary']['pulses']+=p;totals['unary']['events']+=e
 tables=[[[1,0],[0,1]],[[1,0],[2,0],[0,0]],[[1,0,0],[2,0,1],[0,1,2]],[[1,0,4],[2,0,3],[3,0,2],[4,0,1],[0,0,0]]]
 for table in tables:
  q=len(table[0])
  for mode,name,heights in [('fixed2','prescribed2',[F(1)+F(999999*s,1000000*max(1,q-1)) for s in range(q)]),('fixed3','prescribed3',[F(10)**(12*(2*s-(q-1))) for s in range(q)])]:
   d=comp.compile_table(table,mode,heights);cap=2 if mode=='fixed2' else 3;assert all(len(cs)<=cap for _,cs in d['rows']);p,e=replay(d)
   totals[name]['devices']+=1;totals[name]['pulses']+=p;totals[name]['events']+=e
 report={'status':'PASS','arithmetic':'exact integers/Fraction','checker':'exact direct event recomputation','scope':'all unary maps through 4 states and four multi-command fixtures per prescribed-height compiler','checks':totals}
 (ROOT/'results/sparse_compiler_replay.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report,indent=2))
if __name__=='__main__':main()
