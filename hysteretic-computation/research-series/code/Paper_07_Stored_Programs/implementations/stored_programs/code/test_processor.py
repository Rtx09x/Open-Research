from __future__ import annotations
import itertools,json,random,time
from pathlib import Path
from nand_processor import *
from verify_exact import ExactDevice
ROOT=Path(__file__).resolve().parents[1]

def main():
    start=time.time();rng=random.Random(2026120356);checks=0;programs=0;executions=0
    for c in [ProcessorCapacity(1,1,1),ProcessorCapacity(2,3,2),ProcessorCapacity(3,4,3)]:
        base=processor_circuit(c);cc=binary_wrapper(base)
        expectedG=c.p+6*c.V+5*c.gates+8*c.k+c.commands*(c.k+1)+7*c.t+3*c.a+9
        assert len(base.gates)==expectedG,(len(base.gates),expectedG)
        for _ in range(200):
            word=rng.getrandbits(c.nbits)
            assert cc.evaluate(word)==[reference_symbol(c,word,0),reference_symbol(c,word,1)]
            checks+=2
        for _ in range(30):
            gates=[tuple(rng.randrange(c.k+2+j) for _ in range(2)) for j in range(c.gates)]
            outputs=[[rng.randrange(c.V) for _ in range(c.k)] for s in range(c.commands)]
            program=c.program(gates,outputs)
            word=c.pack(program=program)
            for x in range(1<<c.k):
                for s in range(c.commands):
                    word=c.pack(program=program,x=x)
                    for symbol in execution_symbols(c,s):
                        exp=reference_symbol(c,word,symbol)
                        assert cc.evaluate(word)[symbol]==exp
                        checks+=1;word=exp
                    d=c.unpack(word)
                    assert d['x']==c.eval_program(program,x)[s]
                    assert d['program']==program and d['busy']==0 and d['prefix']==0
                    executions+=1
            programs+=1
    print('logical pass',checks,programs,executions,flush=True)
    
    c=ProcessorCapacity(1,1,1);base=processor_circuit(c);cc=binary_wrapper(base)
    dev=compile_circuit(cc,enumerate_states=False);eng=ExactDevice(dev);digest=device_fingerprint(dev)
    word=0;mask=state_code(word,c.nbits);events=pulses=0;trace=[]
    def send(symbols):
        nonlocal word,mask,events,pulses
        for symbol in symbols:
            rr=eng.pulse(mask,symbol);word=reference_symbol(c,word,symbol)
            assert rr['mask']==state_code(word,c.nbits)
            assert decode_canonical(rr['mask'],c.nbits)==word
            mask=rr['mask'];events+=rr['events'];pulses+=1
    for name,outs in [('NOT',[[3]]),('IDENTITY',[[0]])]:
        program=c.program([(0,0)],outs)
        send(write_register(program,c.p,LOAD0,LOAD1))
        results=[]
        for x in (0,1):
            send(write_register(x,c.k,STATE0,STATE1));send(execution_symbols(c,0))
            d=c.unpack(word);assert d['x']==c.eval_program(program,x)[0]
            assert d['program']==program and not d['busy'] and not d['prefix']
            results.append([x,d['x']])
        assert device_fingerprint(dev)==digest
        trace.append({'program':name,'pairs':results,'parameter_sha256':digest})
        print(name,results,'pulses',pulses,flush=True)
    
    out={'status':'PASS','logical_symbol_checks':checks,'valid_programs':programs,'logical_executions':executions,
         'physical':{'switches':len(dev.names),'program_bits':c.p,'pulses':pulses,'events':events,'demonstrations':trace},
         'seconds':round(time.time()-start,3),'scope':'Two physical programs in one processor; 90 separately tested logical programs. Not an exhaustive physical check of all circuit programs.'}
    (ROOT/'results'/'processor_verification.json').write_text(json.dumps(out,indent=2)+'\n')
    from compact_reciprocal import save
    save(dev,ROOT/'results'/'one_bit_stored_nand_processor.json')
    print('ALL PASS',out['seconds'],flush=True)

if __name__=='__main__':main()
