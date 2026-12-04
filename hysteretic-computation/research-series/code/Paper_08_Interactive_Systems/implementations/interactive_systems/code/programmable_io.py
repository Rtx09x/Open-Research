



from dataclasses import dataclass
from open_ports import *
from logic import Builder
LOAD0,LOAD1,CMD0,CMD1,STATE0,STATE1,STEP,RESET=range(8)

@dataclass(frozen=True)
class Capacity:
    states:int
    input_bits:int
    output_bits:int
    commands:int=1
    def __post_init__(self):
        if self.states<2 or self.input_bits<0 or self.output_bits<1 or self.commands<1:
            raise ValueError('Invalid finite capacity.')
    @property
    def k(self):return (self.states-1).bit_length()
    @property
    def a(self):return (self.commands-1).bit_length()
    @property
    def rows(self):return self.states*(1<<self.input_bits)*self.commands
    @property
    def p(self):return self.rows*(self.k+self.output_bits)
    @property
    def K(self):return self.k+self.output_bits+self.a+self.p
    @property
    def n(self):return self.K+3
    @property
    def poff(self):return self.k+self.output_bits+self.a
    def pack(self,p=0,x=0,y=0,a=0,prefix=0):
        if not (0<=p<(1<<self.p) and 0<=x<(1<<self.k) and 0<=y<(1<<self.output_bits) and 0<=a<(1<<self.a) and 0<=prefix<8):raise ValueError('Register width.')
        return x|(y<<self.k)|(a<<(self.k+self.output_bits))|(p<<self.poff)|(prefix<<self.K)
    def unpack(self,w):
        if not 0<=w<(1<<self.n):raise ValueError('State width.')
        return {'x':w&((1<<self.k)-1),'y':(w>>self.k)&((1<<self.output_bits)-1),
                'a':(w>>(self.k+self.output_bits))&((1<<self.a)-1),'p':(w>>self.poff)&((1<<self.p)-1),'prefix':w>>self.K}
    def program(self,table):
        
        if len(table)!=self.commands:raise ValueError('Command dimension.')
        p=0;j=0
        for cmds in table:
            if len(cmds)!=(1<<self.input_bits):raise ValueError('Input dimension.')
            for states in cmds:
                if len(states)!=self.states:raise ValueError('State dimension.')
                for x,y in states:
                    if not 0<=x<self.states or not 0<=y<(1<<self.output_bits):raise ValueError('Invalid destination/output.')
                    p|=(x|(y<<self.k))<<j;j+=self.k+self.output_bits
        return p

def append(g,k,weights,t):
    g.append(Gate(tuple(weights),t));return k+len(g)-1

def interpreter(c:Capacity)->OpenCircuit:
    K=c.K;k=K+c.input_bits;g=[]
    zero=append(g,k,(),1);one=append(g,k,(),0);match=[]
    for a in range(c.commands):
        for u in range(1<<c.input_bits):
            for x in range(c.states):
                ws=[(j,1 if x>>j&1 else -1) for j in range(c.k)]
                ws += [(c.k+c.output_bits+j,1 if a>>j&1 else -1) for j in range(c.a)]
                ws += [(K+j,1 if u>>j&1 else -1) for j in range(c.input_bits)]
                match.append(append(g,k,ws,x.bit_count()+a.bit_count()+u.bit_count()))
    dest=[]
    for b in range(c.k+c.output_bits):
        terms=[append(g,k,((eq,1),(c.poff+j*(c.k+c.output_bits)+b,1)),2) for j,eq in enumerate(match)]
        dest.append(append(g,k,((j,1) for j in terms),1))
    outputs=[]
    for op in range(8):
        row=list(range(K))
        if op in (LOAD0,LOAD1):row[c.poff:c.poff+c.p]=list(range(c.poff+1,c.poff+c.p))+[one if op==LOAD1 else zero]
        elif op in (CMD0,CMD1) and c.a:
            start=c.k+c.output_bits;row[start:start+c.a]=list(range(start+1,start+c.a))+[one if op==CMD1 else zero]
        elif op in (STATE0,STATE1):row[:c.k]=list(range(1,c.k))+[one if op==STATE1 else zero]
        elif op==STEP:row[:c.k+c.output_bits]=dest
        elif op==RESET:row[:c.poff]=[zero]*c.poff
        outputs.append(tuple(row))
    out=OpenCircuit(K,c.input_bits,tuple(g),tuple(outputs));out.check()
    assert len(g)==(c.k+c.output_bits+1)*c.rows+c.k+c.output_bits+2
    return out

def binary_wrapper(base:OpenCircuit)->OpenCircuit:
    if len(base.outputs)!=8 or base.gates[0]!=Gate((),1):raise ValueError('Eight maps starting with zero gate required.')
    K=base.state_bits;r=base.input_bits;k=K+3+r
    def remap(j):return j if j<K else j+3
    g=[Gate(tuple((remap(j),w) for j,w in a.weights),a.threshold) for a in base.gates]
    outs=[tuple(remap(j) for j in row) for row in base.outputs];zero=k
    eq=[append(g,k,((K+j,1 if u>>j&1 else -1) for j in range(3)),u.bit_count()) for u in range(7)]
    final=append(g,k,((eq[j],1) for j in range(3,7)),1)
    hold=append(g,k,((final,-1),),0)
    kept=[append(g,k,((j,1),(hold,1)),2) for j in range(K)]
    output=[]
    for b in (0,1):
        row=[]
        for j in range(K):
            terms=[kept[j]]+[append(g,k,((eq[3+u],1),(outs[2*u+b][j],1)),2) for u in range(4)]
            row.append(append(g,k,((t,1) for t in terms),1))
        output.append(row)
    a=append(g,k,((eq[j],1) for j in (0,1,2)),1)
    b=append(g,k,((eq[j],1) for j in (0,2)),1)
    c=append(g,k,((eq[j],1) for j in (1,2)),1)
    output[0]+=[a,eq[1],eq[2]];output[1]+=[zero,b,c]
    result=OpenCircuit(K+3,r,tuple(g),tuple(tuple(row) for row in output));result.check()
    assert len(g)==len(base.gates)+11*K+12
    return result

def compile_capacity(c):return compile_open(binary_wrapper(interpreter(c)))
def symbols(op):
    if not 0<=op<8:raise ValueError('Opcode out of range.')
    return [(op>>b)&1 for b in (2,1,0)]
def write(value,width,op0,op1):return [s for j in range(width) for s in symbols(op1 if value>>j&1 else op0)]
def load(c,table):return write(c.program(table),c.p,LOAD0,LOAD1)
def set_state(c,x):return write(x,c.k,STATE0,STATE1)
def command(c,a):return write(a,c.a,CMD0,CMD1)+symbols(STEP)

def reference(c,w,u,b):
    d=c.unpack(w);p,x,y,a,pref=(d[k] for k in ('p','x','y','a','prefix'))
    if pref<=2:return c.pack(p,x,y,a,2*pref+1+b)
    if pref==7:return c.pack(p,x,y,a,0)
    op=2*(pref-3)+b
    if op in (LOAD0,LOAD1):p=(p>>1)|((op==LOAD1)<<(c.p-1))
    elif op in (CMD0,CMD1) and c.a:a=(a>>1)|((op==CMD1)<<(c.a-1))
    elif op in (STATE0,STATE1):x=(x>>1)|((op==STATE1)<<(c.k-1))
    elif op==RESET:x=y=a=0
    elif op==STEP:
        row=(a*(1<<c.input_bits)+u)*c.states+x
        v=(p>>(row*(c.k+c.output_bits)))&((1<<(c.k+c.output_bits))-1) if a<c.commands and x<c.states else 0
        x=v&((1<<c.k)-1);y=v>>c.k
    return c.pack(p,x,y,a,0)
