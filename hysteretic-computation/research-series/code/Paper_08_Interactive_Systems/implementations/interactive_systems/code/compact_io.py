



from dataclasses import dataclass
from open_ports import *
import nand_processor as NP
import programmable_io as IO

@dataclass(frozen=True)
class CompactCapacity:
    state_bits:int
    input_bits:int
    output_bits:int
    gates:int
    commands:int=1
    def __post_init__(self):
        if min(self.state_bits,self.input_bits,self.output_bits,self.gates,self.commands)<1:raise ValueError('Positive capacities required.')
    @property
    def processor(self):return NP.ProcessorCapacity(self.state_bits+self.output_bits+self.input_bits,self.gates,self.commands)
    @property
    def data_prefix(self):return self.state_bits+self.output_bits
    def program(self,gates,outputs):
        p=self.processor
        if any(len(row)!=self.data_prefix for row in outputs):raise ValueError('Outputs must contain next state followed by output bits.')
        return p.program(gates,[list(row)+[p.k]*self.input_bits for row in outputs])

def open_processor(c:CompactCapacity):
    p=c.processor;base=NP.processor_circuit(p);K=p.K;r=c.input_bits
    def remap(j):return j if j<K else j+r
    gates=tuple(Gate(tuple((remap(j),w) for j,w in g.weights),g.threshold) for g in base.gates)
    outs=[list(map(remap,row)) for row in base.outputs]
    workoff,_=p.ranges['work']
    for j in range(r):outs[6][workoff+c.data_prefix+j]=K+j
    cc=OpenCircuit(K,r,gates,tuple(tuple(row) for row in outs));cc.check()
    return IO.binary_wrapper(cc)

def compile_compact(c):return compile_open(open_processor(c))

def reference(c,w,u,symbol):
    p=c.processor;d=p.unpack(w);pref=d['prefix']
    if pref<=2 or pref==7:return NP.reference_symbol(p,w,symbol)
    op=2*(pref-3)+symbol;res=NP.reference_opcode(p,w,op)
    if op==6:
        d=p.unpack(res);mask=((1<<c.input_bits)-1)<<c.data_prefix
        d['work']=(d['work']&~mask)|(u<<c.data_prefix)
        res=p.pack(**d)
    return res

def tests(root):
    import random,json,time
    root=Path(root);rng=random.Random(815);logical=0
    for c in [CompactCapacity(1,1,1,1),CompactCapacity(2,2,2,3,2)]:
        cc=open_processor(c);p=c.processor
        for _ in range(160):
            w=rng.getrandbits(p.nbits);u=rng.randrange(1<<c.input_bits)
            for symbol in (0,1):assert cc.evaluate(w,u,symbol)==reference(c,w,u,symbol);logical+=1
    c=CompactCapacity(1,1,1,1);p=c.processor
    
    program=c.program([(2,2)],[[0,p.k+2]])
    d=compile_compact(c);eng=FastPortEngine(d);state=p.pack(program=program);mask=d.canonical(state)
    pulses=events=0;demo=[]
    for captured in (0,1):
        def send(seq,u):
            nonlocal state,mask,pulses,events
            for b in seq:
                expected=reference(c,state,u,b);rr=eng.pulse(mask,[u],b)
                assert rr['mask']==d.canonical(expected)
                state=expected;mask=rr['mask'];pulses+=1;events+=rr['events']
        send(IO.symbols(6),captured)
        
        for _ in range(p.gates+p.k+1):send(IO.symbols(7),1-captured)
        got=p.unpack(state);output=(got['x']>>c.state_bits)&1
        assert output==1-captured and got['busy']==0 and got['program']==program
        demo.append({'captured_input':captured,'input_during_later_ticks':1-captured,'computed_output':output})
    report={'status':'PASS','logical_symbol_checks':logical,'physical_pulses':pulses,'physical_events':events,'switches':d.switches,
            'demonstration':demo,'scope':'Physical test starts with a preloaded canonical program; table-interpreter tests separately exercise pulse uploads.'}
    (root/'results/compact_io_verification.json').write_text(json.dumps(report,indent=2));print('compact snapshot',report,flush=True)
    return report
if __name__=='__main__':tests(Path(__file__).resolve().parents[1])
