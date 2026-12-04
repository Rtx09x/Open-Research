
from fractions import Fraction as Q
from pathlib import Path
from math import lcm
from dataclasses import replace
import itertools,random,json,time,copy
from compact_reciprocal import Device
from threshold_bridge import Gate,compile_circuit
from reverse_bridge import compile_reverse
from new_simulator import ExactDevice
from inherited_core import waveform
from families import *
ROOT=Path(__file__).resolve().parents[1]

def raw_device(a,W,span,peaks):
    n=len(a)
    return Device((),[f'x{i}' for i in range(n)],list(map(Q,a)),[{j:Q(v) for j,v in enumerate(row) if v} for row in W],Q(span),list(map(Q,peaks)),[],{})

def check_device_all(dev):
    eng=ExactDevice(dev);pulses=events=0;gap=None
    for src,code in enumerate(dev.codes):
        for cmd,row in enumerate(dev.table):
            result=eng.pulse(code,cmd)
            assert result['mask']==dev.codes[row[src]]
            pulses+=1;events+=result['events'];value=Q(result['gap'])
            gap=value if gap is None else min(gap,value)
    return {'pulses':pulses,'events':events,'minimum_gap':str(gap)}

def reverse_tests():
    rng=random.Random(20261203)
    stats={'devices':0,'input_commands':0,'valid':0,'invalid':0,'events':0,'max_gates':0,'cross_engine_valid_pulses':0,'categories':{}}
    def check(dev,masks,category,cross=False):
        rev=compile_reverse(dev);eng=ExactDevice(dev);n=eng.n;q=len(dev.peaks)
        assert len(rev.circuit.gates)<=q*(7*n**3+8*n*n+22*n+4)
        stats['max_gates']=max(stats['max_gates'],len(rev.circuit.gates));stats['devices']+=1
        stats['categories'][category]=stats['categories'].get(category,0)+1
        for x in masks:
            for s in range(q):
                rr=rev.evaluate(x,s,True)
                try:z=eng.pulse(x,s,True);ok=True
                except AssertionError:ok=False
                assert rr['valid']==ok,(category,n,x,s,rr)
                stats['input_commands']+=1
                if ok:
                    stats['valid']+=1;stats['events']+=z['events']
                    assert rr['mask']==z['mask'] and rr['trace']==z['trace']
                    if cross:
                        mat=[[dev.W[i].get(j,Q(0)) for j in range(n)] for i in range(n)]
                        end,tr=waveform(dev.a,mat,dev.delta,x,[Q(0),dev.peaks[s],Q(0)])
                        assert end==rr['mask'] and [(i,d,int(h*rev.scale)) for _,i,d,h,_ in tr]==rr['trace']
                        stats['cross_engine_valid_pulses']+=1
                else:stats['invalid']+=1
    for a0,a1,w,d in itertools.product(range(-2,2),range(-2,2),range(-2,3),[1,3,5]):
        check(raw_device([a0,a1],[[0,w],[w,0]],d,[Q(1,2),Q(3,2)]),range(4),'exhaustive_two_switch_grid')
    for n in range(1,6):
        for _ in range(18):
            a=[Q(rng.randrange(-12,7),3) for _ in range(n)];W=[[Q(0)]*n for _ in range(n)]
            for i in range(n):
                for j in range(i):W[i][j]=W[j][i]=Q(rng.randrange(-7,8),4)
            check(raw_device(a,W,Q(rng.randrange(1,15),2),[Q(5,7),Q(17,7)]),range(1<<n),'random_reciprocal')
    for a,d,H in [(-1,2,Q(3,2)),(1,2,Q(1,2)),(-2,3,Q(5,2)),(-1,3,Q(5,2))]:
        check(raw_device([a],[[0]],d,[H]),range(2),'one_switch_event_replay',True)
    for k in range(1,6):check(identity_device(k,2),range(1<<k),'identity_full_cube')
    base=raw_device([-1],[[0]],2,[Q(3,2)]);rev=compile_reverse(base);gs=list(rev.circuit.gates)
    winner=rev.step_nodes[0][0]['winner'][0];gs[winner-1]=Gate((),1)
    bad=replace(rev,circuit=replace(rev.circuit,gates=tuple(gs)))
    assert bad.evaluate(0,0,True)!=rev.evaluate(0,0,True)
    stats['negative_control']='forced_zero_winner_detected'
    return stats

def family_tests():
    rng=random.Random(347)
    stats={'formulas':0,'logical_states':0,'physical_devices':0,'physical_pulses':0,'events':0,'satisfiable':0,'unsatisfiable':0};examples=[]
    for n in range(1,6):
        formulas=[[],[[]],[(1,),(-1,)],[(1,)]]
        for _ in range(12):
            clauses=[]
            for _ in range(rng.randrange(1,9)):
                clauses.append(tuple(rng.choice([-1,1])*rng.randrange(1,n+1) for _ in range(rng.randrange(1,4))))
            formulas.append(clauses)
        for ix,clauses in enumerate(formulas):
            cc=conditional_toggle_circuit(n,clauses);m=1<<(n+1)
            sat=[x for x in range(1<<n) if formula_value(n,clauses,x)];row=[]
            for state in range(m):
                x=state&((1<<n)-1);b=state>>n;expected=x+((b^formula_value(n,clauses,x))<<n)
                got=cc.evaluate(state)[0];assert got==expected and cc.evaluate(got)[0]==state;row.append(got)
            assert len(set(row))==m
            assert len(peak_workspace_targets([row]))==2*len(sat)
            assert peak_workspace_lower_bound([row])==n+1+bool(sat)
            stats['formulas']+=1;stats['logical_states']+=m;stats['satisfiable' if sat else 'unsatisfiable']+=1
            if n<=3 and ix<=4:
                dev=compile_circuit(cc);r=check_device_all(dev)
                stats['physical_devices']+=1;stats['physical_pulses']+=r['pulses'];stats['events']+=r['events']
                examples.append({'n':n,'clauses':clauses,'satisfying_assignments':len(sat),'compiled_switches':len(dev.a),'storage_minimum_attained':not bool(sat)})
            if not sat:
                eng=ExactDevice(identity_device(n+1))
                for state in range(m):assert eng.pulse(state,0)['mask']==state
    stats['examples']=examples;return stats

def normalized(dev):
    v=copy.deepcopy(dev);scale=dev.delta
    v.a=[x/scale for x in dev.a];v.W=[{j:w/scale for j,w in row.items()} for row in dev.W]
    v.delta=Q(1);v.peaks=[x/scale for x in dev.peaks]
    return v

def capacity_tests():
    r=2;k=4;signatures=set()
    for flat in itertools.product(range(1<<r),repeat=k*r):
        row=[]
        for x in range(1<<k):
            u=x&3;z=x>>2;y=0
            for b in range(k):y|=int(sum(flat[b*r+i] for i in range(r) if (u>>i)&1)>=z)<<b
            row.append(y)
        signatures.add(tuple(row))
    assert len(signatures)==1<<(k*r*r)
    rng=random.Random(897)
    stats={'exhaustive_r':r,'distinct_maps':len(signatures),'physical_devices':0,'pulses':0,'events':0,'rows':[],'noise_pulses':0}
    for r in [1,2,3]:
        k=2*r
        for trial in range(2):
            A=[[rng.randrange(1<<r) for _ in range(r)] for _ in range(k)];cc=capacity_circuit(A)
            for b in range(k):
                for i in range(r):
                    seen=[z for z in range(1<<r) if (cc.evaluate((1<<i)|(z<<r))[1]>>b)&1]
                    assert max(seen)==A[b][i]
            dev=compile_circuit(cc);assert len(dev.a)==24*k+5
            norm=Q(k+1)+sum(abs(Q(g.threshold)-Q(1,2))+sum(abs(w) for _,w in g.weights) for g in cc.gates)
            t=2*norm;assert t.denominator==1 and t<=16*k*k*(1<<r)
            D0=384000*(2*k+1)*(4*k+1)*(k+1)*int(t)
            vals=dev.a+[dev.delta]+dev.peaks+[w for row in dev.W for w in row.values()]
            assert all((v*D0).denominator==1 for v in vals)
            assert all(abs(v)<=100*(1000*(40*k*k+2659*k+3202)) for v in dev.a+[w for row in dev.W for w in row.values()])
            assert dev.delta<=400*(len(dev.a)+1)*(1000*(40*k*k+2659*k+3202))+4
            nd=normalized(dev);Dnorm=Q(D0)*dev.delta;assert Dnorm.denominator==1
            assert all((v*Dnorm).denominator==1 for v in nd.a+[nd.delta]+nd.peaks+[w for row in nd.W for w in row.values()])
            assert all(abs(nd.a[i])+sum(abs(w) for w in nd.W[i].values())<Q(1,4) for i in range(len(nd.a)))
            rr=check_device_all(nd);assert Q(rr['minimum_gap'])>=1/Dnorm
            stats['physical_devices']+=1;stats['pulses']+=rr['pulses'];stats['events']+=rr['events']
            eps=1/(4*Dnorm*(14*k+9))
            if r<=2 and trial==0:
                noisy=copy.deepcopy(nd);n=len(noisy.a)
                for i in range(n):noisy.a[i]+=rng.choice([-1,0,1])*eps
                for i in range(n):
                    for j in range(i):
                        w=noisy.W[i].get(j,Q(0))+rng.choice([-1,0,1])*eps
                        if w:noisy.W[i][j]=noisy.W[j][i]=w
                        else:noisy.W[i].pop(j,None);noisy.W[j].pop(i,None)
                noisy.delta+=eps;noisy.peaks=[h-eps for h in noisy.peaks]
                stats['noise_pulses']+=check_device_all(noisy)['pulses']
            stats['rows'].append({'k':k,'switches':len(dev.a),'independent_description_bits':k*r*r,'pulses':rr['pulses'],'normalized_common_denominator_bound':str(Dnorm),'sufficient_error':str(eps)})
    return stats

def main():
    start=time.time();result={}
    for name,fn in [('reverse',reverse_tests),('hardness_reduction',family_tests),('capacity',capacity_tests)]:
        t=time.time();print('Running',name,flush=True);result[name]=fn();result[name]['seconds']=round(time.time()-t,3);print(name,'PASS',flush=True)
    result['status']='PASS';result['seconds']=round(time.time()-start,3)
    result['qualification']='Exact finite checks and parameter identities; all-size statements are established by the accompanying proofs.'
    (ROOT/'results/verification.json').write_text(json.dumps(result,indent=2)+'\n');print('ALL CHECKS PASSED',result['seconds'],flush=True)
if __name__=='__main__':main()
