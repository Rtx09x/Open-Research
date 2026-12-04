


from __future__ import annotations
from dataclasses import dataclass, replace
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import hashlib, json, sys
from math import lcm
sys.path.insert(0, str(Path(__file__).resolve().parent/'vendor'))
from threshold_bridge import Gate, Circuit, compile_circuit, state_code
from compact_reciprocal import Device
from verify_exact import ExactDevice

@dataclass(frozen=True)
class OpenCircuit:
    state_bits: int
    input_bits: int
    gates: tuple[Gate, ...]
    outputs: tuple[tuple[int, ...], ...]
    @property
    def inputs(self): return self.state_bits+self.input_bits
    def check(self):
        if self.state_bits<1 or self.input_bits<0 or not self.outputs:
            raise ValueError('Positive state width; nonnegative input width; at least one command.')
        k=self.inputs
        for r,g in enumerate(self.gates):
            if type(g.threshold) is not int or len({j for j,_ in g.weights})!=len(g.weights):
                raise ValueError('Integer threshold and unique gate references required.')
            if any(type(w)is not int or type(j)is not int or not 0<=j<k+r for j,w in g.weights):
                raise ValueError('Gate references must precede the gate.')
        if any(len(row)!=self.state_bits or any(not 0<=j<k+len(self.gates) for j in row) for row in self.outputs):
            raise ValueError('Output width or node index invalid.')
    def evaluate(self,state:int,input_word:int,command:int=0)->int:
        if not 0<=state<(1<<self.state_bits) or not 0<=input_word<(1<<self.input_bits):
            raise ValueError('Logical input outside bit width.')
        if not 0<=command<len(self.outputs): raise ValueError('Invalid command.')
        bits=[(state>>j)&1 for j in range(self.state_bits)]+[(input_word>>j)&1 for j in range(self.input_bits)]
        for g in self.gates: bits.append(int(sum(w*bits[j] for j,w in g.weights)>=g.threshold))
        return sum(bits[j]<<b for b,j in enumerate(self.outputs[command]))

@dataclass(frozen=True)
class Feature:
    channel:int
    threshold:Q=Q(1,2)
    def __post_init__(self):
        object.__setattr__(self,'threshold',Q(self.threshold))
        if type(self.channel)is not int or self.channel<0 or not 0<self.threshold<1:
            raise ValueError('Nonnegative channel, threshold strictly between zero and one required.')

@dataclass
class OpenDevice:
    core:Device
    B:list[dict[int,Q]]
    circuit:OpenCircuit
    features:tuple[Feature,...]
    scales:tuple[Q,...]
    @property
    def channels(self): return 1+max((f.channel for f in self.features),default=-1)
    @property
    def switches(self): return len(self.core.names)
    @property
    def total_bits(self): return self.circuit.inputs
    def input_word(self,values):
        vals=tuple(map(Q,values))
        if len(vals)!=self.channels or any(not 0<=v<=1 for v in vals):
            raise ValueError('Each physical input must be in [0,1].')
        out=0
        for j,f in enumerate(self.features):
            if vals[f.channel]==f.threshold: raise ValueError('Input lies exactly on an uncertified decision threshold.')
            out|=int(vals[f.channel]>f.threshold)<<j
        return out
    def expected(self,state,values,command=0):
        return self.circuit.evaluate(state,self.input_word(values),command)
    def canonical(self,state):
        if not 0<=state<(1<<self.circuit.state_bits): raise ValueError('State width exceeded.')
        return state_code(state,self.total_bits) 
    def with_inputs(self,values,validate=True):
        vals=tuple(map(Q,values))
        if validate:self.input_word(vals)
        if len(vals)!=self.channels:raise ValueError('Physical input width.')
        return replace(self.core,a=[a+sum(w*vals[c] for c,w in row.items()) for a,row in zip(self.core.a,self.B)])
    def fingerprint(self):
        d=self.core
        serial={'a':list(map(str,d.a)),'W':[[i,j,str(w)] for i,row in enumerate(d.W) for j,w in sorted(row.items()) if i<j],
                'B':[[i,c,str(w)] for i,row in enumerate(self.B) for c,w in sorted(row.items())],
                'delta':str(d.delta),'peaks':list(map(str,d.peaks))}
        return hashlib.sha256(json.dumps(serial,sort_keys=True,separators=(',',':')).encode()).hexdigest()
    def resource_report(self):
        d=self.core
        vals=d.a+[d.delta]+d.peaks+[v for row in d.W for v in row.values()]+[v for row in self.B for v in row.values()]
        den=lcm(*(v.denominator for v in vals))
        return {'switches':self.switches,'internal_edges':sum(map(len,d.W))//2,'port_edges':sum(map(len,self.B)),
                'max_internal_degree':max(map(len,d.W),default=0),'input_channels':self.channels,
                'features':len(self.features),'persistent_logical_bits':self.circuit.state_bits,
                'input_shadow_bits_counted':self.circuit.input_bits,'gates_including_zero':d.meta['gates'],
                'pulse_heights':len(d.peaks),'max_flips_per_pulse':2*(4*self.total_bits+2*d.meta['gates']+len(d.peaks)*self.total_bits+5+2*len(d.peaks)),
                'common_denominator':str(den),'parameter_sha256':self.fingerprint(),
                'output_contract':'Read at pulse boundaries; transient rails are NOT glitch-free output pins.'}
    def save(self,path):
        d=self.core
        obj={'names':d.names,'a':list(map(str,d.a)),'W':[{str(j):str(w) for j,w in row.items()} for row in d.W],
             'B':[{str(c):str(w) for c,w in row.items()} for row in self.B],
             'delta':str(d.delta),'peaks':list(map(str,d.peaks)),
             'features':[{'channel':f.channel,'threshold':str(f.threshold)} for f in self.features],
             'resource_report':self.resource_report(), 'initial_canonical_zero':str(self.canonical(0))}
        Path(path).write_text(json.dumps(obj,indent=2))


def compile_open(cc:OpenCircuit,features=None,scales=None)->OpenDevice:
    cc.check();k=cc.inputs
    fs=tuple(features) if features is not None else tuple(Feature(j) for j in range(cc.input_bits))
    if len(fs)!=cc.input_bits:raise ValueError('One feature per Boolean input node.')
    
    gates=list(cc.gates);zero=k+len(gates);gates.append(Gate((),1))
    closed=Circuit(k,tuple(gates),tuple(tuple(row)+(zero,)*cc.input_bits for row in cc.outputs))
    dev=compile_circuit(closed,enumerate_states=False)
    eps=dev.meta['eps'];etas=tuple(Q(x) for x in scales) if scales is not None else (eps,)*len(fs)
    if len(etas)!=len(fs) or any(not 0<e<=eps for e in etas):raise ValueError('Port scales must be positive and no larger than inherited epsilon.')
    names={name:i for i,name in enumerate(dev.names)};B=[{} for _ in dev.names]
    for j,(f,eta) in enumerate(zip(fs,etas)):
        r=cc.state_bits+j
        for v in (0,1):
            data=names[f'D{r}.{v}.0']
            for z in (0,1):
                h=names[f'H{r}.{v}.{z}']
                assert dev.W[h].pop(data)==-eps and dev.W[data].pop(h)==-eps
                dev.a[h] += -eps/2 + (eta*f.threshold if v else -eta*f.threshold)
                B[h][f.channel]= -eta if v else eta
    
    L=max(abs(a)+sum(map(abs,w.values()))+sum(map(abs,b.values())) for a,w,b in zip(dev.a,dev.W,B))
    delta=max(dev.delta,4*L+4);shift=delta-dev.delta
    dev.delta=delta;dev.peaks=[p+shift for p in dev.peaks]
    dev.meta.update({'open_input_extension':True,'external_channels':1+max((f.channel for f in fs),default=-1),'extended_L':L})
    return OpenDevice(dev,B,cc,fs,etas)

class PortEngine:
    def __init__(self,dev:OpenDevice):self.dev=dev;self.cache={}
    def pulse(self,mask,values,command=0,record=False):
        vv=tuple(map(Q,values));self.dev.input_word(vv)
        if vv not in self.cache:self.cache[vv]=ExactDevice(self.dev.with_inputs(vv))
        return self.cache[vv].pulse(mask,command,record)


def certify_box(dev:OpenDevice,state:int,command:int,lo,hi):



    lo=tuple(map(Q,lo));hi=tuple(map(Q,hi))
    if len(lo)!=dev.channels or len(hi)!=dev.channels or any(a>b for a,b in zip(lo,hi)):
        raise ValueError('Invalid box.')
    for f in dev.features:
        if lo[f.channel]<=f.threshold<=hi[f.channel]:raise ValueError('Box crosses a feature threshold.')
    engine=PortEngine(dev);trace=None;gap=None;vertices=0;dest=None
    for vv in product(*[(a,) if a==b else (a,b) for a,b in zip(lo,hi)]):
        rr=engine.pulse(dev.canonical(state),vv,command,True)
        sig=[(i,s) for i,s,_ in rr['trace']]
        expected=dev.expected(state,vv,command)
        assert rr['mask']==dev.canonical(expected)
        if trace is None:trace=sig;dest=expected
        elif trace!=sig or dest!=expected:raise ValueError('No common fixed-trace box certificate.')
        g=Q(rr['gap']);gap=g if gap is None else min(gap,g);vertices+=1
    return {'status':'CERTIFIED_FIXED_TRACE_BOX','vertices':vertices,'minimum_guard':str(gap),'destination':dest,
            'lo':list(map(str,lo)),'hi':list(map(str,hi)),'events':len(trace)}


def independent_pulse(dev:Device,mask:int,command:int):
    vals=dev.a+[dev.delta]+dev.peaks+[v for row in dev.W for v in row.values()]
    den=lcm(*(v.denominator for v in vals));a=[int(v*den) for v in dev.a]
    W=[{j:int(w*den) for j,w in row.items()} for row in dev.W];D=int(dev.delta*den)
    H=int(dev.peaks[command]*den);n=len(a);tr=[]
    def lower(x):return [a[i]+sum(w for j,w in row.items() if (x>>j)&1) for i,row in enumerate(W)]
    def stable(x,h):
        ll=lower(x)
        assert all(L<h if (x>>i)&1 else h<L+D for i,L in enumerate(ll))
        return ll
    h=0;stable(mask,h)
    for sign,end in ((1,H),(-1,0)):
        for _ in range(n+1):
            ll=lower(mask);cand=[(L+(D if sign==1 else 0),i) for i,L in enumerate(ll) if bool(mask>>i&1)==(sign==-1)]
            if not cand:break
            f,i=min(cand) if sign==1 else max(cand)
            if f>end if sign==1 else f<end:break
            assert h<f<end if sign==1 else end<f<h
            assert sum(jj==f for jj,_ in cand)==1
            h=f;mask^=1<<i;stable(mask,h);tr.append((i,sign,Q(f,den)))
        else:raise AssertionError('Excessive switches')
        h=end;stable(mask,h)
    return mask,tr

class FastExactEngine:


    def __init__(self,dev):
        self.dev=dev;self.n=len(dev.a)
        for i,row in enumerate(dev.W):
            if i in row or any(dev.W[j].get(i)!=w for j,w in row.items()):raise ValueError('Not reciprocal.')
        vals=dev.a+[dev.delta]+dev.peaks+[w for row in dev.W for w in row.values()]
        self.scale=lcm(*(v.denominator for v in vals))
        self.a=[int(v*self.scale) for v in dev.a]
        self.W=[tuple((j,int(w*self.scale)) for j,w in row.items()) for row in dev.W]
        self.D=int(dev.delta*self.scale);self.peaks=[int(v*self.scale) for v in dev.peaks]
    def pulse(self,mask,command,record=False):
        if mask<0 or mask>>self.n:raise ValueError('Physical state outside width.')
        on=[bool(mask>>i&1) for i in range(self.n)]
        lower=[a+sum(w for j,w in row if on[j]) for a,row in zip(self.a,self.W)]
        h=0;gap=None;events=0;trace=[];occ=sum(on);maxocc=occ;D=self.D
        def guard(v,message):
            nonlocal gap
            if v<=0:raise AssertionError((message,v,h))
            if gap is None or v<gap:gap=v
        for up,end in ((True,self.peaks[command]),(False,0)):
            while True:
                best=None;second=None;winner=None;stgap=None
                for i,L in enumerate(lower):
                    margin=h-L if on[i] else L+D-h
                    if stgap is None or margin<stgap:stgap=margin
                    if on[i]==up:continue
                    f=L+D if up else L
                    if best is None or (f<best if up else f>best):
                        second=best;best=f;winner=i
                    elif second is None or (f<second if up else f>second):second=f
                guard(stgap,'state stability')
                if best is None or (best>end if up else best<end):
                    h=end
                    guard(min(h-L if on[i] else L+D-h for i,L in enumerate(lower)),'endpoint')
                    break
                guard(best-h if up else h-best,'order')
                guard(end-best if up else best-end,'interior')
                if second is not None:guard(second-best if up else best-second,'unique next event')
                i=winner;h=best;on[i]=up;mask^=1<<i;sgn=1 if up else -1
                for j,w in self.W[i]:lower[j]+=sgn*w
                events+=1;occ+=sgn;maxocc=max(maxocc,occ)
                if record:trace.append((i,sgn,h))
                if events>2*self.n:raise AssertionError('Excessive event count.')
        return {'mask':mask,'events':events,'trace':trace,'gap':str(Q(gap,self.scale)),'max_occupancy':maxocc}

class FastPortEngine(PortEngine):
    def pulse(self,mask,values,command=0,record=False):
        vv=tuple(map(Q,values));self.dev.input_word(vv)
        if vv not in self.cache:self.cache[vv]=FastExactEngine(self.dev.with_inputs(vv))
        return self.cache[vv].pulse(mask,command,record)
