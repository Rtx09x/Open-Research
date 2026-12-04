



from fractions import Fraction as F
from pathlib import Path
import time,json,re,sys
from z3_bridge import solve
ROOT=Path(__file__).resolve().parents[1]
FRONT=ROOT/'code/vendor'
sys.path.insert(0,str(FRONT))
from reference_checker import verify

def rat(x):
    x=F(x)
    if x<0:return '(- '+rat(-x)+')'
    return str(x.numerator) if x.denominator==1 else f'(/ {x.numerator} {x.denominator})'
def And(xs):
    xs=list(xs);return 'true' if not xs else xs[0] if len(xs)==1 else '(and '+' '.join(xs)+')'
def Or(xs):
    xs=list(xs);return 'false' if not xs else xs[0] if len(xs)==1 else '(or '+' '.join(xs)+')'
def Sum(xs):
    xs=list(xs);return '0' if not xs else xs[0] if len(xs)==1 else '(+ '+' '.join(xs)+')'
def Not(x):return '(not '+x+')'
def Imp(x,y):return f'(=> {x} {y})'
def Eq(x,y):return f'(= {x} {y})'

class Formula:
    def __init__(self):self.rows=['(set-logic QF_LIRA)'];self.variables=[]
    def var(self,name,typ):self.rows.append(f'(declare-const {name} {typ})');self.variables.append(name);return name
    def define(self,name,typ,value):self.rows.append(f'(define-fun {name} () {typ} {value})');return name
    def add(self,x):self.rows.append('(assert '+x+')')
    def render(self):return '\n'.join(self.rows)+'\n'

def encode(problem,n,*,fanin=None,reciprocal=False,margin=None,coefficient_bound=None,span=None,encoding=None,support=None,symmetry=True,bias_error=None):
    table=problem['table'];m=len(table);waves=[[F(h) for h in w] for w in problem['waveforms']];q=len(waves)
    if any(len(r)!=q or any(not 0<=x<m for x in r) for r in table):raise ValueError('invalid table')
    if any(w[0]!=0 or w[-1]!=0 for w in waves):raise ValueError('waveforms must start/end at zero')
    if n<0:raise ValueError('invalid n')
    eps=F(bias_error) if bias_error is not None else F(0)
    if eps<0:raise ValueError('bias_error must be nonnegative')
    sensitivities={}
    def sensitivity(expr):return sensitivities.get(expr,['0']*n)
    A=Formula();D=A.var('D','Real');a=[A.var(f'a{i}','Real') for i in range(n)]
    W={(i,j):A.var(f'w{i}_{j}','Real') for i in range(n) for j in range(n) if i!=j}
    A.add('(> D 0)')
    if span is not None:A.add(Eq('D',rat(span)))
    if coefficient_bound is not None:
        B=rat(coefficient_bound)
        for x in a:
            actual=rat(F(coefficient_bound)-eps);A.add(f'(and (<= (- {actual}) {x}) (<= {x} {actual}))')
        for x in W.values():A.add(f'(and (<= (- {B}) {x}) (<= {x} {B}))')
    for i in range(n):
        if fanin is not None:A.add(f'(<= {Sum(f"(ite (= {W[i,j]} 0) 0 1)" for j in range(n) if i!=j)} {fanin})')
        for j in range(n):
            if i==j:continue
            if reciprocal and i<j:A.add(Eq(W[i,j],W[j,i]))
            if support is not None and (i,j) not in support:A.add(Eq(W[i,j],'0'))
    E=[[A.var(f'e{s}_{i}','Bool') for i in range(n)] for s in range(m)]
    for s in range(m):
        if encoding is not None:
            for i in range(n):A.add(Eq(E[s][i],'true' if encoding[s]>>i&1 else 'false'))
        for t in range(s):A.add(Or(f'(xor {E[s][i]} {E[t][i]})' for i in range(n)))
    if symmetry and encoding is None and support is None:
        cols=[A.define(f'col{i}','Int',Sum(f'(ite {E[s][i]} {1<<(m-1-s)} 0)' for s in range(m))) for i in range(n)]
        for x,y in zip(cols,cols[1:]):A.add(f'(>= {x} {y})')
    def gt(x,y):
        base=f'(- {x} {y})'
        if eps:
            cx,cy=sensitivity(x),sensitivity(y);terms=[]
            for u,v in zip(cx,cy):
                if u==v:continue
                d=f'(- {u} {v})';terms.append(f'(ite (>= {d} 0) {d} (- {d}))')
            if terms:base=f'(- {base} (* {rat(eps)} {Sum(terms)}))'
        return f'(> {base} 0)' if margin is None else f'(>= {base} {rat(margin)})'
    def lowers(name,bits):
        out=[A.define(f'l_{name}_{i}','Real',Sum([a[i]]+[f'(ite {bits[j]} {W[i,j]} 0)' for j in range(n) if i!=j])) for i in range(n)]
        if eps:
            for i,key in enumerate(out):
                sensitivities[key]=['1' if j==i else '0' for j in range(n)]
                sensitivities[f'(+ {key} D)']=sensitivities[key]
        return out
    def stable(bits,low,h):
        return And(f'(ite {bits[i]} {gt(h,low[i])} {gt(f"(+ {low[i]} D)",h)})' for i in range(n))
    for s in range(m):
        ll=lowers(f'enc{s}',E[s]);A.add(stable(E[s],ll,'0'))
        for c,wave in enumerate(waves):
            previous=E[s]
            for leg,(h0,h1) in enumerate(zip(wave,wave[1:])):
                if h0==h1:continue
                rise=h1>h0;tag=f'{s}_{c}_{leg}';bits=[previous];fields=[rat(h0)];lastactive='true'
                L=[lowers(tag+'_0',previous)]
                for k in range(n):
                    tagk=f'{tag}_{k}';active=A.var(f'on_{tagk}','Bool');A.add(Imp(active,lastactive));lastactive=active
                    select=[A.var(f'pick_{tagk}_{i}','Bool') for i in range(n)]
                    A.add(Eq(Sum(f'(ite {z} 1 0)' for z in select),f'(ite {active} 1 0)'))
                    nxt=[A.var(f'x_{tag}_{k+1}_{i}','Bool') for i in range(n)]
                    for i in range(n):
                        A.add(Eq(nxt[i],f'(ite {select[i]} {"true" if rise else "false"} {bits[k][i]})'))
                        A.add(Imp(select[i],Not(bits[k][i]) if rise else bits[k][i]))
                    ff=A.var(f'h_{tag}_{k+1}','Real');ln=lowers(f'{tag}_{k+1}',nxt)
                    if eps:
                        previous_sens=sensitivity(fields[k]);sensitivities[ff]=[A.define(f'z_{tagk}_{i}','Int',f'(ite {active} (ite {select[i]} 1 0) {previous_sens[i]})') for i in range(n)]

                    for i,z in enumerate(select):
                        trig=f'(+ {L[k][i]} D)' if rise else L[k][i]
                        cond=[Eq(ff,trig),gt(ff,fields[k]) if rise else gt(fields[k],ff),gt(rat(h1),ff) if rise else gt(ff,rat(h1)),stable(nxt,ln,ff)]
                        for j in range(n):
                            if i==j:continue
                            tj=f'(+ {L[k][j]} D)' if rise else L[k][j]
                            cond.append(Imp(Not(bits[k][j]) if rise else bits[k][j],gt(tj,ff) if rise else gt(ff,tj)))
                        A.add(Imp(z,And(cond)))
                    A.add(Imp(Not(active),And([Eq(ff,fields[k]),stable(bits[k],L[k],rat(h1))])))
                    bits.append(nxt);fields.append(ff);L.append(ln)
                A.add(stable(bits[-1],L[-1],rat(h1)));previous=bits[-1]
            for i in range(n):A.add(Eq(previous[i],E[table[s][c]][i]))
    return A.render()

def sexpr_value(txt):
    
    ts=re.findall(r'\(|\)|[^\s()]+',txt);pos=0
    def node():
        nonlocal pos
        v=ts[pos];pos+=1
        if v!='(':return v
        out=[]
        while ts[pos]!=')':out.append(node())
        pos+=1;return out
    ast=node()
    def val(x):
        if x=='true':return True
        if x=='false':return False
        if isinstance(x,str):return F(x)
        if x[0]=='-':return -val(x[1]) if len(x)==2 else val(x[1])-val(x[2])
        if x[0]=='/':return val(x[1])/val(x[2])
        raise ValueError(x)
    return val(ast)

def read_model(text):
    hits=list(re.finditer(r'(?m)^([A-Za-z0-9_]+) -> ',text));out={}
    for z,h in enumerate(hits):
        part=text[h.end():hits[z+1].start() if z+1<len(hits) else len(text)].strip()
        try:out[h.group(1)]=sexpr_value(part)
        except Exception:pass 
    return out

def synth(problem,n,**kwargs):
    timeout_ms=kwargs.pop('timeout_ms',10000);name=kwargs.pop('name',None);start=time.monotonic();formula=encode(problem,n,**kwargs);tbuild=time.monotonic()-start;r=solve(formula,timeout_ms)
    r['n']=n;r['build_seconds']=tbuild;r['total_seconds']=time.monotonic()-start;r['formula_bytes']=len(formula)
    if r['status']=='sat':
        v=read_model(r['model']);w={'n':n,'span':str(v['D']),'biases':[str(v[f'a{i}']) for i in range(n)],'encoding':[sum(1<<i for i in range(n) if v.get(f'e{s}_{i}',False)) for s in range(len(problem['table']))],
        'terms':[[i,1<<j,str(v[f'w{i}_{j}'])] for i in range(n) for j in range(n) if i!=j and v.get(f'w{i}_{j}',0)!=0]}
        r['witness']=w;r['independent_replay']=verify(problem,w)
        if kwargs.get('bias_error'):
            from robust_resources import radius
            rr=radius(problem,w,'bias_only');assert F(rr['radius_supremum'])>F(kwargs['bias_error'])
            r['independent_bias_radius']=rr['radius_supremum']

    if name:
        (ROOT/'results'/f'{name}.json').write_text(json.dumps({'problem':problem,'settings':{k:(str(v) if isinstance(v,F) else v) for k,v in kwargs.items()},'result':r},indent=2))
        (ROOT/'results'/f'{name}.smt2').write_text(formula+'\n(check-sat)\n(get-model)\n')
    return r

if __name__=='__main__':
    for m,n in [(2,1),(2,2),(3,2),(3,3)]:
        P={'table':[[(s+1)%m,0] for s in range(m)],'waveforms':[[0,3,0],[0,5,0]]}
        r=synth(P,n,timeout_ms=5000,name=f'smt_counter_reset_{m}_n{n}')
        print(m,n,r['status'],round(r['total_seconds'],3),r.get('independent_replay'),flush=True)
