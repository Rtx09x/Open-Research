
import json,random
from pathlib import Path
from fractions import Fraction as Q
from new_simulator import ExactDevice
from families import peak_workspace_targets,peak_workspace_lower_bound
from threshold_bridge import compile_circuit,counter_reset_circuit
from run_tests import raw_device
ROOT=Path(__file__).resolve().parents[1]

def main():
    rng=random.Random(2003);stats={'devices':0,'nonempty_invariant_tasks':0,'logical_states':0,'workspace_targets':0,'nontrivial_tasks':0,'valid_pulses':0}
    def check(dev,designated=None):
        eng=ExactDevice(dev);n=len(dev.a);q=len(dev.peaks);trans={};stats['devices']+=1
        masks=range(1<<n) if designated is None else designated
        for x in masks:
            vals=[]
            for s in range(q):
                try:vals.append(eng.pulse(x,s,True));stats['valid_pulses']+=1
                except AssertionError:break
            if len(vals)==q:trans[x]=vals
        V=set(trans)
        while True:
            nv={x for x in V if all(t['mask'] in V for t in trans[x])}
            if nv==V:break
            V=nv
        if not V:return
        codes=sorted(V);index={x:i for i,x in enumerate(codes)}
        table=[[index[trans[x][s]['mask']] for x in codes] for s in range(q)]
        U=peak_workspace_targets(table);peaks=[]
        for y in U:
            command=next(s for s,row in enumerate(table) if y in row and row[y]!=y)
            src=table[command].index(y);p=codes[src];trace=trans[p][command]['trace']
            assert any(d==-1 for _,d,_ in trace)
            for i,d,h in trace:
                if d==-1:break
                p|=1<<i
            assert p not in V
            peaks.append(p)
        assert len(set(peaks))==len(U)
        assert len(V)+len(U)<=1<<n and peak_workspace_lower_bound(table)<=n
        stats['nonempty_invariant_tasks']+=1;stats['logical_states']+=len(V);stats['workspace_targets']+=len(U);stats['nontrivial_tasks']+=bool(U)
    for n in range(1,8):
        for _ in range(30):
            a=[Q(rng.randrange(-10,10),3) for _ in range(n)];W=[[Q(0)]*n for _ in range(n)]
            for i in range(n):
                for j in range(i):W[i][j]=W[j][i]=Q(rng.randrange(-9,10),4)
            check(raw_device(a,W,Q(rng.randrange(1,15),2),[Q(4,3),Q(10,3)]))
    for k in range(1,4):
        d=compile_circuit(counter_reset_circuit(k));check(d,d.codes)
    file=ROOT/'results/synthesis.json'
    if file.exists():
        from synthesize import deserialize
        for item in json.loads(file.read_text()):
            if item.get('witness'):
                d=deserialize(item['witness']);check(d,d.codes)
    stats['status']='PASS';(ROOT/'results/workspace.json').write_text(json.dumps(stats,indent=2)+'\n');print(json.dumps(stats,indent=2))
if __name__=='__main__':main()
