
from open_ports import OpenCircuit, Gate
class Builder:
    def __init__(self,state_bits,input_bits):
        self.n=state_bits;self.r=input_bits;self.k=state_bits+input_bits;self.g=[];self.memo={}
        self.zero=self.add((),1);self.one=self.add((),0)
    def add(self,ws,t):
        merged={}
        for j,w in ws:merged[j]=merged.get(j,0)+w
        key=(tuple(sorted((j,w) for j,w in merged.items() if w)),t)
        if key not in self.memo:
            self.memo[key]=self.k+len(self.g);self.g.append(Gate(key[0],t))
        return self.memo[key]
    def AND(self,*xs):
        xs=tuple(sorted(set(xs)));return self.add(((j,1) for j in xs),len(xs))
    def OR(self,*xs):return self.add(((j,1) for j in sorted(set(xs))),1)
    def NOT(self,x):return self.add(((x,-1),),0)
    def XOR(self,a,b):return self.OR(self.AND(a,self.NOT(b)),self.AND(self.NOT(a),b))
    def MUX(self,s,a,b):return self.OR(self.AND(s,a),self.AND(self.NOT(s),b))
    def EQ(self,nodes,value):return self.add(((j,1 if value>>i&1 else -1) for i,j in enumerate(nodes)),value.bit_count())
    def finish(self,*rows):return OpenCircuit(self.n,self.r,tuple(self.g),tuple(tuple(row) for row in rows))

def from_function(n,r,fun,commands=1):
    b=Builder(n,r);matches=[];vals=[]
    for u in range(1<<r):
        for s in range(1<<n):
            matches.append(b.EQ(range(n+r),s|(u<<n)))
            rows=[fun(s,u,c) for c in range(commands)]
            if any(type(x)is not int or not 0<=x<(1<<n) for x in rows):raise ValueError('Next state outside width.')
            vals.append(rows)
    out=[]
    for c in range(commands):
        out.append([b.OR(*(matches[i] for i,row in enumerate(vals) if row[c]>>j&1)) for j in range(n)])
    return b.finish(*out)

def fifo_circuit(width=1):


    if width<1:raise ValueError('Positive payload width required.')
    n=width+2;b=Builder(n,width+2);full=0;valid=n;take=n+1
    ready=b.OR(b.NOT(full),take);accept=b.AND(valid,ready);pop=b.AND(full,take)
    nxt=[b.OR(accept,b.AND(full,b.NOT(pop)))]
    nxt += [b.MUX(accept,n+2+j,1+j) for j in range(width)]
    nxt += [accept]
    return b.finish(nxt)

def product_registered(left:OpenCircuit,right:OpenCircuit,right_inputs):



    if len(left.outputs)!=1 or len(right.outputs)!=1 or len(right_inputs)!=right.input_bits:
        raise ValueError('Single-command modules and a complete input mapping required.')
    n=left.state_bits+right.state_bits
    r=max(left.input_bits,1+max((v for kind,v in right_inputs if kind=='external'),default=-1))
    g=[];out=[]
    for cc,base,ports in ((left,0,[('external',j) for j in range(left.input_bits)]),(right,left.state_bits,right_inputs)):
        def inp(j):
            if j<cc.state_bits:return base+j
            kind,v=ports[j-cc.state_bits]
            if kind=='external':return n+v
            if kind=='left' and 0<=v<left.state_bits:return v
            raise ValueError('Bad source mapping.')
        refs={i:inp(i) for i in range(cc.inputs)}
        for j,gate in enumerate(cc.gates):
            refs[cc.inputs+j]=n+r+len(g)
            
            weights={}
            for a,w in gate.weights:weights[refs[a]]=weights.get(refs[a],0)+w
            g.append(Gate(tuple((a,w) for a,w in weights.items() if w),gate.threshold))
        out += [refs[j] for j in cc.outputs[0]]
    result=OpenCircuit(n,r,tuple(g),(tuple(out),));result.check();return result
