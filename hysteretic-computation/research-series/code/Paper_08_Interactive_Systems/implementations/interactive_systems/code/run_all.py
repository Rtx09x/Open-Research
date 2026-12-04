


from __future__ import annotations
import json,random,time,sys,itertools,hashlib
from pathlib import Path
from fractions import Fraction as Q
from open_ports import *
from logic import *
from network import *
from readout import *
from planner import *
import programmable_io as P
ROOT=Path(__file__).resolve().parents[1]
R=ROOT/'results';R.mkdir(exist_ok=True)

def save(name,data):
    (R/name).write_text(json.dumps(data,indent=2,default=str))
    print(name,json.dumps(data,default=str)[:700],flush=True)

def ports_test():
    rng=random.Random(20261204);pulses=events=0;devices=0;cross=0;min_gap=None
    for case in range(28):
        n=1+case%3;r=1+(case//3)%3;k=n+r;g=[]
        for t in range(case%9):
            inds=rng.sample(range(k+t),rng.randrange(min(k+t,4)+1))
            g.append(Gate(tuple((j,rng.choice([-2,-1,1,2])) for j in inds),rng.randrange(-2,4)))
        qs=1+case%2
        cc=OpenCircuit(n,r,tuple(g),tuple(tuple(rng.randrange(k+len(g)) for _ in range(n)) for _ in range(qs)))
        d=compile_open(cc);e=FastPortEngine(d);devices+=1
        pairs=list(itertools.product(range(1<<n),range(1<<r),range(qs)))
        rng.shuffle(pairs)
        for s,u,c in pairs[:24]:
            vals=[u>>j&1 for j in range(r)];res=e.pulse(d.canonical(s),vals,c,case<4)
            assert res['mask']==d.canonical(cc.evaluate(s,u,c))
            pulses+=1;events+=res['events'];gap=Q(res['gap']);min_gap=gap if min_gap is None else min(min_gap,gap)
        if case<4:
            s,u,c=pairs[0];vals=[u>>j&1 for j in range(r)]
            res=e.pulse(d.canonical(s),vals,c,True)
            old=ExactDevice(d.with_inputs(vals));rr=old.pulse(d.canonical(s),c,True)
            slow,tr=independent_pulse(d.with_inputs(vals),d.canonical(s),c)
            assert rr['mask']==res['mask']==slow
            fast_trace=[(i,sg,Q(f,e.cache[tuple(map(Q,vals))].scale)) for i,sg,f in res['trace']]
            assert fast_trace==[(i,sg,Q(f,old.scale)) for i,sg,f in rr['trace']]==tr
            cross+=1
    
    cc=OpenCircuit(2,2,(),((2,3),));d=compile_open(cc,[Feature(0,Q(1,3)),Feature(0,Q(2,3))]);eng=FastPortEngine(d)
    for s in range(4):
        for u in [0,Q(1,4),Q(1,2),Q(3,4),1]:
            rr=eng.pulse(d.canonical(s),[u]);assert rr['mask']==d.canonical(d.expected(s,[u]));pulses+=1;events+=rr['events']
    boxes=[certify_box(d,s,0,[lo],[hi]) for s in range(4) for lo,hi in [(0,Q(1,4)),(Q(5,12),Q(7,12)),(Q(3,4),1)]]
    rejected=0
    for value in (Q(1,3),Q(2,3)):
        try:eng.pulse(d.canonical(0),[value])
        except ValueError:rejected+=1
    assert rejected==2
    
    import copy
    broken=copy.deepcopy(d)
    j=0;rnode=broken.circuit.state_bits
    for v in (0,1):
        for z in (0,1):
            h=broken.core.names.index(f'H{rnode}.{v}.{z}')
            eta=broken.scales[j];tau=broken.features[j].threshold
            broken.core.a[h] -= (eta*tau if v else -eta*tau)
            broken.B[h]={}
    bad=False
    try:FastPortEngine(broken).pulse(broken.canonical(0),[0])
    except AssertionError:bad=True
    assert bad
    d.save(R/'analog_quantizer_witness.json')
    result={'status':'PASS','physical_devices':devices+1,'physical_pulses':pulses,'physical_events':events,'cross_engine_pulses':cross,
            'minimum_sampled_gap':str(min_gap),'input_box_certificates':boxes,
            'negative_controls':{'decision_threshold_rejected':rejected,'disabled_sampler_detected':bad}}
    save('ports_verification.json',result);return result

def programmable_test():
    rng=random.Random(77);logical=0
    for cap in (P.Capacity(2,1,1),P.Capacity(3,2,2,2),P.Capacity(4,2,3)):
        circ=P.binary_wrapper(P.interpreter(cap))
        for _ in range(120):
            w=rng.getrandbits(cap.n);u=rng.randrange(1<<cap.input_bits)
            for symbol in (0,1):assert circ.evaluate(w,u,symbol)==P.reference(cap,w,u,symbol);logical+=1
    c=P.Capacity(2,2,2);d=P.compile_capacity(c);engine=FastPortEngine(d);initial=d.fingerprint();state=0;mask=d.canonical(0)
    counts={'physical_pulses':0,'physical_events':0};demos=[]
    def send(seq,u=0):
        nonlocal state,mask
        values=[u&1,u>>1]
        for bit in seq:
            target=P.reference(c,state,u,bit)
            rr=engine.pulse(mask,values,bit);assert rr['mask']==d.canonical(target)
            state=target;mask=rr['mask'];counts['physical_pulses']+=1;counts['physical_events']+=rr['events']
    tables=[]
    tableA=[[[] for _ in range(4)]];tableB=[[[] for _ in range(4)]]
    for u in range(4):
        a=u&1;b=u>>1
        for x in range(2):
            new=int(bool(x or a or b));tableA[0][u].append((new,new|((a&b)<<1)))
            new=a&b;tableB[0][u].append((new,new|((a^b)<<1)))
    for name,table in [('latched_either_sensor',tableA),('coincidence_and_disagreement',tableB)]:
        print('physical upload:',name,flush=True);send(P.load(c,table))
        assert c.unpack(state)['p']==c.program(table)
        queries=[]
        for x in range(2):
            for u in range(4):
                send(P.set_state(c,x),u);send(P.command(c,0),u)
                got=c.unpack(state);expected=table[0][u][x]
                assert (got['x'],got['y'])==expected and got['p']==c.program(table)
                queries.append({'old_state':x,'input_word':u,'new_state':got['x'],'output_word':got['y']})
        send(P.symbols(P.RESET));trace=[]
        for u in [0,1,0,2,3,0]:
            send(P.command(c,0),u);got=c.unpack(state);trace.append({'input_word':u,'state':got['x'],'outputs':got['y']})
        assert d.fingerprint()==initial
        demos.append({'program':name,'parameter_sha256':initial,'queries':queries,'continuous_trace':trace})
    d.save(R/'programmable_mimo_witness.json')
    result={'status':'PASS','logical_symbol_checks':logical,'same_physical_device_programs':2,
            'physical_switches':d.switches,'external_data_channels':2,'output_bits':2,'program_bits':c.p,
            'same_control_pulse_heights':list(map(str,d.core.peaks)),**counts,'demo':demos,'resource_report':d.resource_report()}
    save('programmable_verification.json',result);return result

def network_test():
    cc=OpenCircuit(1,1,(),((1,),));copy=compile_open(cc)
    b=Builder(1,1);inv=compile_open(b.finish([b.NOT(1)]))
    
    net=Network([copy,copy,copy],[Link(0,0,1,0),Link(0,0,2,0)])
    e=NetworkEngine(net);pulses=events=ties=0
    for st in itertools.product(range(2),repeat=3):
        for u in range(2):
            for active in ({0:0},{1:0,2:0}):
                target=net.next_states(st,active,{(0,0):u});rr=e.batch(net.canonical(st),active,{(0,0):u})
                assert rr['mask']==net.canonical(target)
                pulses+=len(active);events+=rr['events'];ties+=rr['simultaneous_independent_event_groups']
    assert ties>0
    bad=False
    try:e.batch(net.canonical([0,0,0]),{0:0,1:0},{(0,0):1})
    except ValueError:bad=True
    assert bad
    
    feedback=Network([inv,copy],[Link(0,0,1,0),Link(1,0,0,0)])
    ef=NetworkEngine(feedback);st=[0,0];mask=feedback.canonical(st);history=[st]
    for _ in range(8):
        for active in ({0:0},{1:0}):
            target=feedback.next_states(st,active,{})
            rr=ef.batch(mask,active);assert rr['mask']==feedback.canonical(target)
            st=target;mask=rr['mask'];history.append(st);pulses+=1;events+=rr['events']
    result={'status':'PASS','physical_local_pulses':pulses,'physical_events':events,'independent_simultaneous_event_groups':ties,
            'fanout_network':net.report(),'feedback_network':feedback.report(),'feedback_trace':history,
            'unsupported_adjacent_overlap_rejected':bad}
    save('network_verification.json',result);return result

def streaming_test():
    rng=random.Random(902);cc=fifo_circuit(1);d=compile_open(cc);eng=FastPortEngine(d);logic=0;pulses=events=0
    for s in range(8):
        for u in range(8):
            full=s&1;data=s>>1&1;valid=u&1;take=u>>1&1;payload=u>>2
            accept=bool(valid and (not full or take));pop=bool(full and take)
            target=int(accept or (full and not pop))|((payload if accept else data)<<1)|(int(accept)<<2)
            assert cc.evaluate(s,u)==target;logic+=1
            rr=eng.pulse(d.canonical(s),[valid,take,payload]);assert rr['mask']==d.canonical(target);pulses+=1;events+=rr['events']
    twin=product_registered(cc,cc,[('external',j) for j in (3,4,5)])
    dt=compile_open(twin);et=FastPortEngine(dt)
    for s in range(64):
        for u in range(64):
            expected=cc.evaluate(s&7,u&7)|(cc.evaluate(s>>3,u>>3)<<3)
            assert twin.evaluate(s,u)==expected;logic+=1
    streams=[[rng.randrange(2) for _ in range(35)] for _ in range(2)];heads=[0,0];pending=[None,None];received=[[],[]]
    s=0;mask=dt.canonical(s);steps=0;both=0
    while any(heads[j]<len(streams[j]) or pending[j] is not None or ((s>>(3*j))&1) for j in range(2)):
        if steps>1000:raise AssertionError('Progress failure.')
        u=0
        for j in range(2):
            if pending[j] is None and heads[j]<len(streams[j]) and rng.random()<.65:pending[j]=streams[j][heads[j]]
            full=s>>(3*j)&1;data=s>>(3*j+1)&1;take=int(rng.random()<.65);valid=int(pending[j] is not None);payload=pending[j] or 0
            if full and take:received[j].append(data)
            u|=(valid|(take<<1)|(payload<<2))<<(3*j)
        expected=twin.evaluate(s,u) 
        rr=et.pulse(mask,[u>>j&1 for j in range(6)]);assert rr['mask']==dt.canonical(expected)
        mask=rr['mask']
        
        s=sum(((mask>>(4*j+2))&1)<<j for j in range(twin.state_bits))
        assert s==expected
        accepted=[bool((s>>(3*j+2))&1) for j in range(2)]
        both+=int(all(accepted));steps+=1;pulses+=1;events+=rr['events']
        for j,ack in enumerate(accepted):
            if ack:
                assert pending[j] is not None
                heads[j]+=1;pending[j]=None
    assert received==streams and both>0
    result={'status':'PASS','logical_exhaustive_checks':logic,'physical_pulses':pulses,'physical_events':events,
            'delivered_per_source':[len(a) for a in received],'simultaneous_acceptances':both,'service_steps':steps,
            'single_slot_switches':d.switches,'two_lane_switches':dt.switches,
            'acknowledgements_are_counted_persistent_physical_outputs':True,
            'scope':'Sampled ready/valid protocol; input hold assumed; no arbitrary-time metastability theorem.'}
    save('streaming_verification.json',result);return result

def readout_test():
    cc=OpenCircuit(2,2,(),((2,3),));d=compile_open(cc);out=HeldReadout(d,[0,1]);pulses=events=roevents=0
    for s in range(4):
        for u in range(4):
            for load in (Q(0),out.J/8,-out.J/8):
                rr=out.pulse(out.canonical(s),[u&1,u>>1],loads=[load,-load])
                assert rr['mask']==out.canonical(u)
                assert rr['readout_events']==(s^u).bit_count()
                for bit in range(2):
                    hist=[v>>bit&1 for v in rr['output_history']]
                    assert sum(a!=b for a,b in zip(hist,hist[1:]))==int((s^u)>>bit&1)
                pulses+=1;events+=rr['events'];roevents+=rr['readout_events']
    
    eng=FastPortEngine(d);rr=eng.pulse(d.canonical(0),[0,0],record=True);state=d.canonical(0);seen=[]
    for i,sign,h in rr['trace']:
        state^=1<<i;seen.append((state>>2)&1)
    assert 1 in seen and (state>>2)&1==0
    safely=out.pulse(out.canonical(0),[0,0]);assert safely['output_history']==[0]
    result={'status':'PASS','physical_pulses':pulses,'physical_events':events,'readout_events':roevents,
            'certificate':out.report(),'unbuffered_zero_to_zero_has_false_high':True,'buffered_zero_to_zero_history':safely['output_history'],
            'scope':'Smaller-span readout latches and zero local drive are an explicit model extension.'}
    save('readout_verification.json',result);return result

def budget_test():
    b=Builder(2,2);unused=b.AND(0,1);cc=b.finish([2,3])
    sm=simplify(cc)
    for s in range(4):
        for u in range(4):assert sm.evaluate(s,u)==cc.evaluate(s,u)
    feasible,d=plan(cc,Budget(100),readout_bits=(0,1),required_distinguishable_states=4)
    unknown,_=plan(cc,Budget(20),readout_bits=(0,1),required_distinguishable_states=4)
    impossible,_=plan(cc,Budget(1),required_distinguishable_states=4)
    assert feasible['status']=='FEASIBLE_CONSTRUCTION' and unknown['status']=='NO_CERTIFIED_DESIGN_FOUND' and impossible['status']=='PROVEN_INFEASIBLE'
    save('budget_verification.json',{'status':'PASS','feasible':feasible,'not_found':unknown,'proven_impossible':impossible})
    return {'status':'PASS','cases':3}

def compact_test():
    import compact_io
    return compact_io.tests(ROOT)

def example_test():
    from compile_spec import circuit_from_table
    spec=json.loads((ROOT/'examples/controller.json').read_text())
    cc,bits=circuit_from_table(spec);report,core=plan(cc,Budget(**spec['budget']),bits,spec['states'])
    assert core is not None
    out=HeldReadout(core,bits);pulses=events=0;non_atomic_example=None
    for s in range(1<<cc.state_bits):
        for u in range(1<<cc.input_bits):
            target=cc.evaluate(s,u)
            result=out.pulse(out.canonical(s),[u>>j&1 for j in range(cc.input_bits)])
            assert result['mask']==out.canonical(target)
            pulses+=1;events+=result['events']
            
            vals=result['output_history']
            if len(vals)>2:non_atomic_example=vals
    assert non_atomic_example is not None
    result={'status':'PASS','physical_pulses':pulses,'physical_events':events,'switches':out.n,
            'budget_report':report,'example_nonatomic_word_history':non_atomic_example,
            'scope':'Bitwise held outputs; whole output word is valid after pulse completion.'}
    save('example_verification.json',result);return result

if __name__=='__main__':
    start=time.time();which=set(sys.argv[1:]);data={}
    suites=[('ports',ports_test),('programmable',programmable_test),('network',network_test),('streaming',streaming_test),('readout',readout_test),('budget',budget_test),('compact',compact_test),('example',example_test)]
    for name,func in suites:
        if not which or name in which:
            print('START',name,flush=True);t=time.time();data[name]=func();data[name]['seconds']=round(time.time()-t,3)
    data['status']='PASS';data['seconds']=round(time.time()-start,3)
    save('SUMMARY.json',data)
