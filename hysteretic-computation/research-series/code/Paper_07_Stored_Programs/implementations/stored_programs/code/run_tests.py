
from __future__ import annotations
import copy
from fractions import Fraction as Q
import itertools
import json
from math import lcm
from pathlib import Path
import random
import time
from stored_program import *
from verify_exact import ExactDevice
ROOT=Path(__file__).resolve().parents[1]


def independent_replay(dev,mask,command):


    vals=dev.a+[dev.delta]+dev.peaks+[w for row in dev.W for w in row.values()]
    den=lcm(*(v.denominator for v in vals))
    bias=[int(v*den) for v in dev.a];W=[{j:int(w*den) for j,w in row.items()} for row in dev.W]
    D=int(dev.delta*den);peak=int(dev.peaks[command]*den);trace=[]
    def lows(x):return [bias[i]+sum(w for j,w in W[i].items() if (x>>j)&1) for i in range(len(bias))]
    def stable(x,h):
        vv=lows(x)
        assert all(v<h if (x>>i)&1 else h<v+D for i,v in enumerate(vv))
        return vv
    h=0;stable(mask,h)
    for direction,end in ((1,peak),(-1,0)):
        for _ in range(len(bias)+1):
            vv=lows(mask)
            cand=[(v+(D if direction==1 else 0),i) for i,v in enumerate(vv)
                  if bool((mask>>i)&1)==(direction==-1)]
            if not cand:break
            f,i=min(cand) if direction==1 else max(cand)
            if (f>end if direction==1 else f<end):break
            assert (h<f<end if direction==1 else end<f<h)
            assert sum(z==f for z,j in cand)==1
            mask^=1<<i;h=f;stable(mask,h);trace.append((i,direction,Q(h,den)))
        else:raise AssertionError('Too many events')
        h=end;stable(mask,h)
    return mask,trace


def main():
    rng=random.Random(2026120344);start=time.time();out={}
    logical_cases=0
    for cap in (Capacity(2,1),Capacity(2,2)):
        cc=binary_wrapper(table_interpreter(cap))
        for word in range(1<<cap.nbits):
            got=cc.evaluate(word)
            for symbol in (0,1):
                assert got[symbol]==reference_symbol(cap,word,symbol)
                logical_cases+=1
    for cap in (Capacity(3,2),Capacity(4,3),Capacity(8,4)):
        cc=binary_wrapper(table_interpreter(cap))
        for _ in range(250):
            word=rng.getrandbits(cap.nbits)
            assert cc.evaluate(word)==[reference_symbol(cap,word,0),reference_symbol(cap,word,1)]
            logical_cases+=2
    out['logical_symbol_checks']=logical_cases
    print('logical symbols:',logical_cases,flush=True)
    
    cap=Capacity(3,2);cc=binary_wrapper(table_interpreter(cap));word=0;frames=0;tables=0
    for entries in itertools.product(range(3),repeat=6):
        table=[entries[:3],entries[3:]]
        for symbol in load_program(cap,table):
            nxt=reference_symbol(cap,word,symbol);assert cc.evaluate(word)[symbol]==nxt;word=nxt;frames+=1
        for i in range(3):
            for s in range(2):
                for symbol in set_state(cap,i)+run_command(cap,s):
                    nxt=reference_symbol(cap,word,symbol);assert cc.evaluate(word)[symbol]==nxt;word=nxt;frames+=1
                d=cap.unpack(word)
                assert d['x']==table[s][i] and d['program']==cap.program(table) and d['prefix']==0
        tables+=1
    out['all_three_state_tables_logical']={'tables':tables,'symbol_checks':frames}
    print('logical tables:',out['all_three_state_tables_logical'],flush=True)
    
    cap=Capacity(2,2);cc,dev=fixed_device(cap);eng=ExactDevice(dev);hash0=device_fingerprint(dev)
    word=0;mask=state_code(word,cap.nbits);counts={'pulses':0,'switching_events':0,'programs':0,'queries':0};minimum=None
    def send(symbols):
        nonlocal word,mask,minimum
        for symbol in symbols:
            expected=reference_symbol(cap,word,symbol)
            result=eng.pulse(mask,symbol)
            assert result['mask']==state_code(expected,cap.nbits)
            assert decode_canonical(result['mask'],cap.nbits)==expected
            word=expected;mask=result['mask'];counts['pulses']+=1;counts['switching_events']+=result['events']
            if result['gap'] is not None:
                gg=Q(result['gap']);minimum=gg if minimum is None else min(gg,minimum)
    for entries in itertools.product(range(2),repeat=4):
        table=[entries[:2],entries[2:]];send(load_program(cap,table))
        assert cap.unpack(word)['program']==cap.program(table)
        for i in range(2):
            for s in range(2):
                send(set_state(cap,i)+run_command(cap,s))
                d=cap.unpack(word)
                assert d['program']==cap.program(table) and d['x']==table[s][i] and d['prefix']==0
                counts['queries']+=1
        send(opcode_symbols(RESET))
        assert cap.unpack(word)['x']==0 and cap.unpack(word)['program']==cap.program(table)
        counts['programs']+=1
    assert device_fingerprint(dev)==hash0
    out['single_frozen_device_all_two_state_programs']={**counts,'switches':len(dev.names),'parameter_sha256':hash0,'minimum_tested_gap':str(minimum)}
    print('all physical programs:',out['single_frozen_device_all_two_state_programs'],flush=True)
    table1=[[1,0],[0,0]];table2=[[0,1],[1,1]];demo=[]
    for name,table in [('toggle_and_reset',table1),('identity_and_set',table2)]:
        send(load_program(cap,table));send(set_state(cap,0));series=[0]
        for s in [0,0,1,0,1,1,0]:
            send(run_command(cap,s));series.append(cap.unpack(word)['x'])
            assert cap.unpack(word)['program']==cap.program(table)
        demo.append({'name':name,'table':table,'commands':[0,0,1,0,1,1,0],'observed_states':series,'parameter_sha256':device_fingerprint(dev)})
    out['same_device_demo']=demo
    for _ in range(80):send([rng.randrange(2)])
    out['continuous_total']={**counts,'parameter_sha256':device_fingerprint(dev)}
    assert device_fingerprint(dev)==hash0
    print('continuous:',out['continuous_total'],flush=True)
    more=[]
    for cap2 in (Capacity(2,1),Capacity(3,2)):
        cc2,d2=fixed_device(cap2);e2=ExactDevice(d2);w=cap2.pack(0);ev=0;npu=0
        for symbol in opcode_symbols(LOAD1)+opcode_symbols(STATE1)+opcode_symbols(STEP):
            res=e2.pulse(state_code(w,cap2.nbits),symbol);w=reference_symbol(cap2,w,symbol)
            assert res['mask']==state_code(w,cap2.nbits);ev+=res['events'];npu+=1
        more.append({'m':cap2.states,'q':cap2.commands,'switches':len(d2.names),'pulses':npu,'events':ev})
    out['additional_capacity_physical_samples']=more
    cross=[]
    cap0=Capacity(2,1);cc0,d0=fixed_device(cap0);e0=ExactDevice(d0)
    for w,symbol in [(0,0),(cap0.pack(1,1,0,3),1)]:
        initial=state_code(w,cap0.nbits);target,trace=independent_replay(d0,initial,symbol)
        ref=e0.pulse(initial,symbol,record=True)
        assert target==ref['mask']
        assert trace==[(i,sg,Q(h,e0.scale)) for i,sg,h in ref['trace']]
        cross.append({'symbol':symbol,'events':len(trace)})
    out['cross_simulator_replays']=cross
    n=cc0.k;G=len(cc0.gates);M=8*n+2*G+9
    eta=Q(1,4*e0.scale*(M+2));noise=[]
    for trial in range(2):
        noisy=copy.deepcopy(d0);N=len(noisy.names)
        for i in range(N):noisy.a[i]+=rng.choice((-1,0,1))*eta
        for i in range(N):
            for j in range(i+1,N):
                ww=noisy.W[i].get(j,Q(0))+rng.choice((-1,0,1))*eta
                if ww:noisy.W[i][j]=noisy.W[j][i]=ww
                else:noisy.W[i].pop(j,None);noisy.W[j].pop(i,None)
        noisy.delta+=rng.choice((-1,0,1))*eta
        noisy.peaks=[h+rng.choice((-1,0,1))*eta for h in noisy.peaks]
        ee=ExactDevice(noisy);w=0;mk=state_code(w,cap0.nbits);ev=0
        for symbol in opcode_symbols(LOAD1):
            res=ee.pulse(mk,symbol);w=reference_symbol(cap0,w,symbol)
            assert res['mask']==state_code(w,cap0.nbits);mk=res['mask'];ev+=res['events']
        noise.append({'pulses':3,'events':ev})
    out['bounded_static_noise']={'epsilon':str(eta),'trials':noise,'assumption':'Independent static bounded errors, not incorrect input symbols or stochastic drift.'}
    negatives=[]
    try:assert reference_opcode(cap,cap.pack(cap.program(table1),0),STEP)==cap.pack(cap.program(table2),0)
    except AssertionError:negatives.append('wrong_program_expectation_rejected')
    else:raise AssertionError('Bad negative control')
    bad=copy.deepcopy(d0);i=0;j=next(iter(bad.W[i]));bad.W[i][j]+=1
    try:ExactDevice(bad)
    except ValueError:negatives.append('asymmetric_coupling_rejected')
    else:raise AssertionError('Asymmetry not caught')
    bad=copy.deepcopy(d0);zz=bad.names.index('Z')
    for j in list(bad.W[zz]):bad.W[j].pop(zz)
    bad.W[zz].clear()
    try:
        wrong=ExactDevice(bad).pulse(state_code(0,cap0.nbits),0)
        assert wrong['mask']==state_code(reference_symbol(cap0,0,0),cap0.nbits)
    except AssertionError:negatives.append('missing_cleanup_or_wrong_canonical_output_rejected')
    else:raise AssertionError('Missing cleanup not caught')
    out['negative_controls']=negatives
    out['status']='PASS';out['seconds']=round(time.time()-start,3)
    out['qualification']='All tests use exact arithmetic. All-size statements follow from the interpreter proofs and the circuit-compiler theorem.'
    (ROOT/'results'/'verification.json').write_text(json.dumps(out,indent=2)+'\n')
    from compact_reciprocal import save
    save(dev,ROOT/'results'/'two_state_two_command_frozen_device.json')
    (ROOT/'results'/'demonstration.json').write_text(json.dumps(demo,indent=2)+'\n')
    print('ALL PASS',out['seconds'],flush=True)

if __name__=='__main__':main()
