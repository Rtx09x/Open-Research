


from __future__ import annotations
import hashlib
import json
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Sequence
sys.path.insert(0, str(Path(__file__).resolve().parent / 'vendor'))
from threshold_bridge import Circuit, Gate, compile_circuit, state_code

LOAD0, LOAD1, CMD0, CMD1, STATE0, STATE1, STEP, RESET = range(8)
OP_NAMES = ('LOAD0','LOAD1','CMD0','CMD1','STATE0','STATE1','STEP','RESET')

@dataclass(frozen=True)
class Capacity:
    states: int
    commands: int

    def __post_init__(self):
        if type(self.states) is not int or self.states < 2:
            raise ValueError('At least two logical states are required.')
        if type(self.commands) is not int or self.commands < 1:
            raise ValueError('At least one logical command is required.')

    @property
    def k(self): return (self.states - 1).bit_length()
    @property
    def r(self): return (self.commands - 1).bit_length()
    @property
    def p(self): return self.states * self.commands * self.k
    @property
    def K(self): return self.k + self.r + self.p
    @property
    def nbits(self): return self.K + 3
    @property
    def base_gates(self): return (self.k+1)*self.states*self.commands+self.k+2
    @property
    def gates(self): return self.base_gates + 11*self.K + 12
    @property
    def switches(self): return 12*self.nbits + 4*self.gates + 9

    def check_table(self, table: Sequence[Sequence[int]]):
        if len(table) != self.commands or any(len(row) != self.states for row in table):
            raise ValueError('Transition table must have command-major shape q by m.')
        if any(type(v) is not int or not 0 <= v < self.states for row in table for v in row):
            raise ValueError('Destination outside logical state range.')

    def program(self, table: Sequence[Sequence[int]]) -> int:
        self.check_table(table)
        return sum(v << ((s*self.states+i)*self.k)
                   for s,row in enumerate(table) for i,v in enumerate(row))

    def pack(self, program: int, x: int=0, command: int=0, prefix: int=0):
        if not 0 <= program < (1 << self.p): raise ValueError('Program width exceeded.')
        if not 0 <= x < (1 << self.k): raise ValueError('State register width exceeded.')
        if not 0 <= command < (1 << self.r): raise ValueError('Command register width exceeded.')
        if not 0 <= prefix < 8: raise ValueError('Invalid parser prefix.')
        return x | (command << self.k) | (program << (self.k+self.r)) | (prefix << self.K)

    def unpack(self, word: int):
        if not 0 <= word < (1 << self.nbits): raise ValueError('Machine state width exceeded.')
        return {'x':word & ((1<<self.k)-1),
                'command':(word>>self.k)&((1<<self.r)-1),
                'program':(word>>(self.k+self.r))&((1<<self.p)-1),
                'prefix':word>>self.K}


def append_gate(gates: list[Gate], k: int, weights, threshold: int):
    idx=k+len(gates)
    gates.append(Gate(tuple(weights),threshold))
    return idx


def table_interpreter(cap: Capacity) -> Circuit:
    K=cap.K;g=[]
    z=append_gate(g,K,(),1);one=append_gate(g,K,(),0)
    matches=[]
    for s in range(cap.commands):
        for i in range(cap.states):
            weights=[(b,1 if (i>>b)&1 else -1) for b in range(cap.k)]
            weights += [(cap.k+b,1 if (s>>b)&1 else -1) for b in range(cap.r)]
            matches.append(append_gate(g,K,weights,i.bit_count()+s.bit_count()))
    out_bits=[]
    for b in range(cap.k):
        terms=[]
        for row,eq in enumerate(matches):
            pnode=cap.k+cap.r+row*cap.k+b
            terms.append(append_gate(g,K,((eq,1),(pnode,1)),2))
        out_bits.append(append_gate(g,K,((j,1) for j in terms),1))
    out=[]
    for op in range(8):
        row=list(range(K))
        if op in (LOAD0,LOAD1):
            start=cap.k+cap.r
            for j in range(cap.p-1):row[start+j]=start+j+1
            row[start+cap.p-1]=one if op==LOAD1 else z
        elif op in (CMD0,CMD1) and cap.r:
            for j in range(cap.r-1):row[cap.k+j]=cap.k+j+1
            row[cap.k+cap.r-1]=one if op==CMD1 else z
        elif op in (STATE0,STATE1):
            for j in range(cap.k-1):row[j]=j+1
            row[cap.k-1]=one if op==STATE1 else z
        elif op==STEP:
            row[:cap.k]=out_bits
        elif op==RESET:
            row[:cap.k+cap.r]=[z]*(cap.k+cap.r)
        out.append(tuple(row))
    cc=Circuit(K,tuple(g),tuple(out));cc.check()
    assert len(g)==cap.base_gates
    return cc


def binary_wrapper(base: Circuit) -> Circuit:


    base.check()
    if len(base.outputs)!=8:raise ValueError('Exactly eight opcode maps required.')
    K=base.k;k=K+3
    def remap(j):return j if j<K else j+3
    g=[Gate(tuple((remap(i),w) for i,w in gate.weights),gate.threshold) for gate in base.gates]
    outs=[tuple(remap(j) for j in row) for row in base.outputs]
    
    if not base.gates or base.gates[0] != Gate((),1):
        raise ValueError('The base must start with a constant-zero gate.')
    zero=k
    eq=[]
    for u in range(7):
        eq.append(append_gate(g,k,((K+b,1 if (u>>b)&1 else -1) for b in range(3)),u.bit_count()))
    final=append_gate(g,k,((eq[j],1) for j in range(3,7)),1)
    hold=append_gate(g,k,((final,-1),),0)
    holdbits=[append_gate(g,k,((i,1),(hold,1)),2) for i in range(K)]
    outputs=[]
    for b in (0,1):
        row=[]
        for i in range(K):
            terms=[holdbits[i]]
            for u in range(4):
                terms.append(append_gate(g,k,((eq[3+u],1),(outs[2*u+b][i],1)),2))
            row.append(append_gate(g,k,((j,1) for j in terms),1))
        outputs.append(row)
    a=append_gate(g,k,((eq[j],1) for j in (0,1,2)),1)
    b=append_gate(g,k,((eq[j],1) for j in (0,2)),1)
    c=append_gate(g,k,((eq[j],1) for j in (1,2)),1)
    outputs[0] += [a,eq[1],eq[2]]
    outputs[1] += [zero,b,c]
    result=Circuit(k,tuple(g),tuple(tuple(row) for row in outputs));result.check()
    assert len(g)==len(base.gates)+11*K+12
    return result


def fixed_device(cap: Capacity):
    circ=binary_wrapper(table_interpreter(cap))
    dev=compile_circuit(circ,enumerate_states=False)
    assert len(dev.names)==cap.switches
    return circ,dev


def opcode_symbols(op: int):
    if type(op) is not int or not 0<=op<8:raise ValueError('Invalid opcode.')
    return [(op>>b)&1 for b in (2,1,0)]


def write_register(value: int,width: int,op0: int,op1: int):
    if not 0<=value<(1<<width):raise ValueError('Value outside register.')
    return [symbol for b in range(width) for symbol in opcode_symbols(op1 if (value>>b)&1 else op0)]


def load_program(cap: Capacity,table):
    return write_register(cap.program(table),cap.p,LOAD0,LOAD1)


def set_state(cap: Capacity,x: int):
    if not 0<=x<cap.states:raise ValueError('Invalid logical state.')
    return write_register(x,cap.k,STATE0,STATE1)


def run_command(cap: Capacity,s: int):
    if not 0<=s<cap.commands:raise ValueError('Invalid logical command.')
    return write_register(s,cap.r,CMD0,CMD1)+opcode_symbols(STEP)


def reference_opcode(cap: Capacity,word: int,op: int):
    d=cap.unpack(word);p=d['program'];x=d['x'];a=d['command']
    if op==LOAD0 or op==LOAD1:p=(p>>1)|((op==LOAD1)<<(cap.p-1))
    elif (op==CMD0 or op==CMD1) and cap.r:a=(a>>1)|((op==CMD1)<<(cap.r-1))
    elif op==STATE0 or op==STATE1:x=(x>>1)|((op==STATE1)<<(cap.k-1))
    elif op==STEP:
        x=((p>>((a*cap.states+x)*cap.k))&((1<<cap.k)-1)) if a<cap.commands and x<cap.states else 0
    elif op==RESET:x=a=0
    return cap.pack(p,x,a)


def reference_symbol(cap: Capacity,word: int,symbol: int):
    if symbol not in (0,1):raise ValueError('Only two symbols.')
    d=cap.unpack(word);pref=d['prefix']
    if pref<=2:return cap.pack(d['program'],d['x'],d['command'],2*pref+1+symbol)
    if pref<=6:return reference_opcode(cap,word,2*(pref-3)+symbol)
    return cap.pack(d['program'],d['x'],d['command'],0)


def device_fingerprint(dev):
    data={'a':list(map(str,dev.a)),
          'edges':[[i,j,str(w)] for i,row in enumerate(dev.W) for j,w in sorted(row.items()) if i<j],
          'span':str(dev.delta),'peaks':list(map(str,dev.peaks))}
    return hashlib.sha256(json.dumps(data,separators=(',',':'),sort_keys=True).encode()).hexdigest()


def decode_canonical(mask: int,nbits: int):
    word=0
    for b in range(nbits):
        pattern=(mask>>(4*b))&15
        if pattern==12:word|=1<<b
        elif pattern!=3:raise ValueError('Noncanonical data pair.')
    if mask>>(4*nbits):raise ValueError('A helper remained occupied.')
    return word

if __name__=='__main__':
    cap=Capacity(2,2);circ,dev=fixed_device(cap)
    print(json.dumps({'states':cap.states,'commands':cap.commands,'program_bits':cap.p,
          'register_bits':cap.nbits,'gates':len(circ.gates),'switches':len(dev.names),
          'physical_pulse_heights':list(map(str,dev.peaks)),'parameter_hash':device_fingerprint(dev)},indent=2))
