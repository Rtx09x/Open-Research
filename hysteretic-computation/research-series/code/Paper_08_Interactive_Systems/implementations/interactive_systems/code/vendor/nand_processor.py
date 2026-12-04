



from __future__ import annotations
from dataclasses import dataclass
from stored_program import *

@dataclass(frozen=True)
class ProcessorCapacity:
    k: int
    gates: int
    commands: int
    def __post_init__(self):
        if any(type(v) is not int or v<1 for v in (self.k,self.gates,self.commands)):
            raise ValueError('Positive input width, gate budget, and command count required.')
    @property
    def V(self):return self.k+2+self.gates
    @property
    def a(self):return (self.V-1).bit_length()
    @property
    def r(self):return (self.commands-1).bit_length()
    @property
    def t(self):return (self.gates+self.k).bit_length()
    @property
    def p(self):return (2*self.gates+self.commands*self.k)*self.a
    @property
    def ranges(self):
        lens=[('x',self.k),('command',self.r),('program',self.p),('work',self.V),('output',self.k),('pc',self.t),('busy',1)]
        out={};j=0
        for name,n in lens:out[name]=(j,n);j+=n
        return out
    @property
    def K(self):return sum(n for _,n in self.ranges.values())
    @property
    def nbits(self):return self.K+3
    def pack(self,**kwargs):
        ans=0
        for name,(off,n) in self.ranges.items():
            v=kwargs.get(name,0)
            if type(v) is not int or not 0<=v<(1<<n):raise ValueError(('width',name))
            ans|=v<<off
        pref=kwargs.get('prefix',0)
        if not 0<=pref<8:raise ValueError('parser')
        return ans|(pref<<self.K)
    def unpack(self,word):
        if not 0<=word<(1<<self.nbits):raise ValueError('state width')
        out={name:(word>>off)&((1<<n)-1) for name,(off,n) in self.ranges.items()}
        out['prefix']=word>>self.K
        return out
    def program(self,gates,outputs):
        if len(gates)!=self.gates or len(outputs)!=self.commands or any(len(row)!=self.k for row in outputs):
            raise ValueError('Program exceeds capacity or has wrong output shape.')
        for j,pair in enumerate(gates):
            if len(pair)!=2 or any(type(u)is not int or not 0<=u<self.k+2+j for u in pair):
                raise ValueError('NAND inputs must refer to inputs, constants, or earlier gates.')
        if any(type(u)is not int or not 0<=u<self.V for row in outputs for u in row):
            raise ValueError('Invalid output address')
        words=[u for pair in gates for u in pair]+[u for row in outputs for u in row]
        return sum(v<<(j*self.a) for j,v in enumerate(words))
    def eval_program(self,program,x):
        w=[(x>>b)&1 for b in range(self.k)]+[0,1]
        words=[(program>>(j*self.a))&((1<<self.a)-1) for j in range(2*self.gates+self.commands*self.k)]
        for j in range(self.gates):
            u,v=words[2*j:2*j+2]
            if u>=len(w) or v>=len(w):raise ValueError('Program is not feedforward.')
            w.append(1-(w[u]&w[v]))
        return [sum(w[words[2*self.gates+s*self.k+b]]<<b for b in range(self.k)) for s in range(self.commands)]

class Logic:
    def __init__(self,k):
        self.k=k;self.g=[]
        self.zero=self.add((),1);self.one=self.add((),0)
        self.neg={}
    def add(self,weights,threshold):
        merged={}
        for i,w in weights:merged[i]=merged.get(i,0)+w
        return append_gate(self.g,self.k,((i,w) for i,w in merged.items() if w),threshold)
    def AND(self,*nodes):
        nn=sorted(set(nodes))
        if not nn:return self.one
        return self.add(((j,1) for j in nn),len(nn))
    def OR(self,*nodes):
        nn=sorted(set(nodes))
        if not nn:return self.zero
        return self.add(((j,1) for j in nn),1)
    def NOT(self,x):
        if x not in self.neg:self.neg[x]=self.add(((x,-1),),0)
        return self.neg[x]
    def MUX(self,s,a,b):return self.OR(self.AND(s,a),self.AND(self.NOT(s),b))
    def EQ(self,nodes,value,extra=()):
        return self.add([(node,1 if (value>>j)&1 else -1) for j,node in enumerate(nodes)]+[(u,1) for u in extra],value.bit_count()+len(extra))
    def read(self,array,address):
        return self.OR(*(self.AND(self.EQ(address,i),node) for i,node in enumerate(array)))


def processor_circuit(c: ProcessorCapacity):
    K=c.K;b=Logic(K);R={name:list(range(off,off+n)) for name,(off,n) in c.ranges.items()}
    X,A,P,W,Y,PC,B=[R[name] for name in ('x','command','program','work','output','pc','busy')];busy=B[0]
    pcsel=[b.EQ(PC,j,(busy,)) for j in range(c.gates+c.k+1)]
    
    operands=[]
    for side in range(2):
        addr=[b.OR(*(b.AND(pcsel[j],P[(2*j+side)*c.a+bit]) for j in range(c.gates))) for bit in range(c.a)]
        operands.append(b.read(W,addr))
    nand=b.NOT(b.AND(*operands))
    ww=list(W)
    for j in range(c.gates):ww[c.k+2+j]=b.MUX(pcsel[j],nand,W[c.k+2+j])
    
    cmds=[b.EQ(A,s) for s in range(c.commands)]
    sel=[b.AND(pcsel[c.gates+bit],cmds[s]) for s in range(c.commands) for bit in range(c.k)]
    addr=[b.OR(*(b.AND(sel[j],P[2*c.gates*c.a+j*c.a+bit]) for j in range(c.commands*c.k))) for bit in range(c.a)]
    value=b.read(W,addr)
    yy=[b.MUX(pcsel[c.gates+bit],value,Y[bit]) for bit in range(c.k)]
    done=pcsel[-1]
    xx=[b.MUX(done,Y[bit],X[bit]) for bit in range(c.k)]
    
    inc=[b.NOT(PC[0])]
    for bit in range(1,c.t):
        carry=b.AND(*PC[:bit]);both=b.AND(PC[bit],carry)
        inc.append(b.add(((PC[bit],1),(carry,1),(both,-2)),1))
    pcnew=[b.AND(b.NOT(done),b.MUX(busy,inc[bit],PC[bit])) for bit in range(c.t)]
    busynew=b.AND(busy,b.NOT(done))
    outputs=[]
    for op in range(8):
        row=list(range(K))
        if op<2:
            for j,node in enumerate(P):row[node]=P[j+1] if j+1<len(P) else (b.one if op else b.zero)
        elif op<4:
            for j,node in enumerate(A):row[node]=A[j+1] if j+1<len(A) else (b.one if op==3 else b.zero)
        elif op<6:
            for j,node in enumerate(X):row[node]=X[j+1] if j+1<len(X) else (b.one if op==5 else b.zero)
        elif op==6: 
            for j,node in enumerate(W):row[node]=X[j] if j<c.k else (b.one if j==c.k+1 else b.zero)
            for node in Y+PC:row[node]=b.zero
            row[busy]=b.one
        else:
            for reg,updates in ((W,ww),(Y,yy),(X,xx),(PC,pcnew),(B,[busynew])):
                for node,value in zip(reg,updates):row[node]=value
        outputs.append(tuple(row))
    out=Circuit(K,tuple(b.g),tuple(outputs));out.check();return out


def reference_opcode(c: ProcessorCapacity,word,op):
    d=c.unpack(word);d['prefix']=0
    if op<2:d['program']=(d['program']>>1)|((op==1)<<(c.p-1))
    elif op<4 and c.r:d['command']=(d['command']>>1)|((op==3)<<(c.r-1))
    elif op<6 and op>=4:d['x']=(d['x']>>1)|((op==5)<<(c.k-1))
    elif op==6:
        d.update(work=d['x']|(1<<(c.k+1)),output=0,pc=0,busy=1)
    elif op==7 and d['busy']:
        pc=d['pc'];mask=(1<<c.a)-1
        if pc<c.gates:
            u=(d['program']>>(2*pc*c.a))&mask;v=(d['program']>>((2*pc+1)*c.a))&mask
            val=1-(((d['work']>>u)&1 if u<c.V else 0)&((d['work']>>v)&1 if v<c.V else 0))
            j=c.k+2+pc;d['work']=(d['work']&~(1<<j))|(val<<j)
        elif pc<c.gates+c.k:
            bit=pc-c.gates;command=d['command']
            address=(d['program']>>((2*c.gates+command*c.k+bit)*c.a))&mask if command<c.commands else 0
            value=(d['work']>>address)&1 if address<c.V else 0
            d['output']=(d['output']&~(1<<bit))|(value<<bit)
        elif pc==c.gates+c.k:d.update(x=d['output'],busy=0)
        d['pc']=(pc+1)&((1<<c.t)-1) if d['busy'] else 0
    return c.pack(**d)


def reference_symbol(c,word,symbol):
    d=c.unpack(word);prefix=d['prefix']
    if prefix<=2:d['prefix']=2*prefix+1+symbol;return c.pack(**d)
    if prefix<=6:return reference_opcode(c,word,2*(prefix-3)+symbol)
    d['prefix']=0;return c.pack(**d)


def execution_symbols(c,s):
    if not 0<=s<c.commands:raise ValueError('command')
    return (write_register(s,c.r,CMD0,CMD1)+opcode_symbols(6)
            +opcode_symbols(7)*(c.gates+c.k+1))

if __name__=='__main__':
    c=ProcessorCapacity(1,1,1);base=processor_circuit(c);cc=binary_wrapper(base)
    print({'program_bits':c.p,'data_bits':c.K,'base_gates':len(base.gates),'gates':len(cc.gates),'switches':12*cc.k+4*len(cc.gates)+9})
