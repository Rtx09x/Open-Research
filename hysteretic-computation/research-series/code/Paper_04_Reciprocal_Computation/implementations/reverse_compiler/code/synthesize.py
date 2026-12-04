


from __future__ import annotations
import ctypes,ctypes.util,re,json,time
from pathlib import Path
from fractions import Fraction as Q
from compact_reciprocal import Device
from new_simulator import ExactDevice
from families import peak_workspace_lower_bound
ROOT=Path(__file__).resolve().parents[1]

def sexp_add(parts):
    parts=list(parts)
    return '0' if not parts else parts[0] if len(parts)==1 else '(+ '+' '.join(parts)+')'
def OR(xs):
    xs=list(xs);return 'false' if not xs else '(or '+' '.join(xs)+')'
def AND(xs):
    xs=list(xs);return 'true' if not xs else '(and '+' '.join(xs)+')'

def formulation(table,n,timeout_ms=5000):
    table=tuple(tuple(row) for row in table);m=len(table[0]);q=len(table)
    peak_workspace_lower_bound(table)
    if n<1:raise ValueError('Use at least one switch')
    lines=['(set-logic QF_LRA)','(set-option :produce-models true)',f'(set-option :timeout {timeout_ms})'];export=[]
    def decl(name,sort,save=False):
        lines.append(f'(declare-fun {name} () {sort})')
        if save:export.append(name)
        return name
    def assert_(x):lines.append('(assert '+x+')')
    def imply(a,b):assert_(f'(=> {a} {b})')
    a=[decl(f'a_{i}','Real',True) for i in range(n)]
    W={}
    for i in range(n):
        for j in range(i):W[i,j]=W[j,i]=decl(f'w_{i}_{j}','Real',True)
    heights=[decl(f'H_{s}','Real',True) for s in range(q)]
    for h in heights:assert_(f'(> {h} 0)')
    codes=[[decl(f'c_{t}_{i}','Bool',True) for i in range(n)] for t in range(m)]
    for u in range(m):
        for v in range(u):assert_(OR(f'(xor {codes[u][i]} {codes[v][i]})' for i in range(n)))
    for i in range(n-1):imply(codes[0][i+1],codes[0][i])
    if n<peak_workspace_lower_bound(table):assert_('false')
    def lower(x,i):return sexp_add([a[i]]+[f'(ite {x[j]} {W[i,j]} 0)' for j in range(n) if j!=i])
    def stability(x,h,conditional=None):
        for i in range(n):
            ell=lower(x,i);condition=f'(ite {x[i]} (< {ell} {h}) (> (+ {ell} 1) {h}))'
            assert_(condition) if conditional is None else imply(conditional,condition)
    for x in codes:stability(x,'0')
    for t in range(m):
        for s,H in enumerate(heights):
            x=codes[t][:]
            for direction,endpoint,start in [(1,H,'0'),(-1,'0',H)]:
                last=start;previous_active=None
                for step in range(n):
                    label=f't{t}_s{s}_d{direction+1}_r{step}'
                    hits=[decl(f'{label}_hit{i}','Bool') for i in range(n)]
                    active=decl(f'{label}_active','Bool');assert_(f'(= {active} {OR(hits)})')
                    for i in range(n):
                        for j in range(i):assert_(f'(not (and {hits[i]} {hits[j]}))')
                    if previous_active:imply(active,previous_active)
                    h=decl(f'{label}_field','Real');imply(f'(not {active})',f'(= {h} {last})')
                    op='>' if direction==1 else '<'
                    imply(active,f'({op} {h} {last})');imply(active,f'({op} {endpoint} {h})')
                    nx=[decl(f'{label}_x{i}','Bool') for i in range(n)]
                    for i in range(n):
                        ell=lower(x,i);imply(hits[i],f'(not {x[i]})' if direction==1 else x[i])
                        imply(hits[i],f'(= {h} '+(f'(+ {ell} 1)' if direction==1 else ell)+')')
                        imply(f'(and {active} (not {hits[i]}))',f'(ite {x[i]} (< {ell} {h}) (> (+ {ell} 1) {h}))')
                        assert_(f'(= {nx[i]} '+(f'(or {x[i]} {hits[i]})' if direction==1 else f'(and {x[i]} (not {hits[i]}))')+')')
                    stability(nx,h,active);x=nx;last=h;previous_active=active
                stability(x,endpoint)
            for i in range(n):assert_(f'(= {x[i]} {codes[table[s][t]][i]})')
    lines+=['(check-sat)','(get-value ('+' '.join(export)+'))']
    return '\n'.join(lines)+'\n',export

def parse_sexps(text):
    toks=re.findall(r'\(|\)|[^\s()]+',text);i=0
    def one():
        nonlocal i
        tok=toks[i];i+=1
        if tok!='(':return tok
        out=[]
        while i<len(toks) and toks[i]!=')':out.append(one())
        if i>=len(toks):raise ValueError('Unterminated solver output')
        i+=1;return out
    out=[]
    while i<len(toks):out.append(one())
    return out

def rational(expr):
    if isinstance(expr,str):return Q(expr)
    if expr[0]=='-' and len(expr)==2:return -rational(expr[1])
    if expr[0]=='/' and len(expr)==3:return rational(expr[1])/rational(expr[2])
    if expr[0]=='+' :return sum(map(rational,expr[1:]),Q(0))
    raise ValueError('Unsupported exact rational '+repr(expr))

def solve_text(text):
    path=ctypes.util.find_library('z3') or '/usr/lib/x86_64-linux-gnu/libz3.so.4'
    z=ctypes.CDLL(path);vp=ctypes.c_void_p;cp=ctypes.c_char_p
    z.Z3_mk_config.restype=vp;z.Z3_mk_config.argtypes=[]
    z.Z3_mk_context.restype=vp;z.Z3_mk_context.argtypes=[vp]
    z.Z3_del_config.argtypes=[vp];z.Z3_del_context.argtypes=[vp]
    z.Z3_eval_smtlib2_string.restype=cp;z.Z3_eval_smtlib2_string.argtypes=[vp,cp]
    callback_type=ctypes.CFUNCTYPE(None,vp,ctypes.c_int);callback=callback_type(lambda ctx,err:None)
    z.Z3_set_error_handler.argtypes=[vp,callback_type]
    cfg=z.Z3_mk_config();ctx=z.Z3_mk_context(cfg);z.Z3_del_config(cfg)
    try:
        z.Z3_set_error_handler(ctx,callback)
        raw=z.Z3_eval_smtlib2_string(ctx,text.encode()).decode()
    finally:z.Z3_del_context(ctx)
    return raw,path

def serialize(dev):
    return {'table':dev.table,'names':dev.names,'a':list(map(str,dev.a)),'W':[{str(j):str(v) for j,v in row.items()} for row in dev.W],'delta':str(dev.delta),'peaks':list(map(str,dev.peaks)),'codes':dev.codes}

def deserialize(v):
    return Device(tuple(tuple(row) for row in v['table']),v['names'],list(map(Q,v['a'])),[{int(j):Q(w) for j,w in row.items()} for row in v['W']],Q(v['delta']),list(map(Q,v['peaks'])),v['codes'],{})

def run_one(table,n,label,timeout_ms=5000):
    text,exports=formulation(table,n,timeout_ms);(ROOT/'results'/f'{label}.smt2').write_text(text)
    start=time.time();raw,library=solve_text(text);(ROOT/'results'/f'{label}.solver.txt').write_text(raw)
    matches=re.findall(r'(?m)^(sat|unsat|unknown)\s*$',raw)
    if not matches:raise RuntimeError('No solver status: '+raw[:1000])
    status=matches[0];result={'label':label,'n':n,'table':table,'status':status,'seconds':round(time.time()-start,3),'library':library,'timeout_ms':timeout_ms}
    if status=='sat':
        wanted=set(exports);values={}
        for block in parse_sexps(raw):
            if isinstance(block,list):
                for item in block:
                    if isinstance(item,list) and len(item)==2 and isinstance(item[0],str) and item[0] in wanted:values[item[0]]=item[1]
        assert wanted<=set(values),'Incomplete exact model'
        a=[rational(values[f'a_{i}']) for i in range(n)];W=[{} for _ in range(n)]
        for i in range(n):
            for j in range(i):
                w=rational(values[f'w_{i}_{j}'])
                if w:W[i][j]=W[j][i]=w
        codes=[sum((values[f'c_{t}_{i}']=='true')<<i for i in range(n)) for t in range(len(table[0]))]
        dev=Device(tuple(tuple(row) for row in table),[f'x{i}' for i in range(n)],a,W,Q(1),[rational(values[f'H_{s}']) for s in range(len(table))],codes,{})
        eng=ExactDevice(dev);events=pulses=0;gap=None
        
        from verify_exact import ExactDevice as OldEngine
        old=OldEngine(dev)
        for t,code in enumerate(codes):
            for s,row in enumerate(table):
                out=eng.pulse(code,s);other=old.pulse(code,s)
                assert out['mask']==other['mask']==codes[row[t]] and out['events']==other['events']
                pulses+=1;events+=out['events'];gap=Q(out['gap']) if gap is None else min(gap,Q(out['gap']))
        result.update(witness=serialize(dev),pulses=pulses,events=events,minimum_gap=str(gap),independent_exact_replay=True)
    else:result['qualification']='Solver status only; no independent UNSAT certificate. UNKNOWN is not impossibility.'
    return result

def main():
    results=[]
    cases=[(((1,0),),3,'toggle_3',5000),(((1,0),),4,'toggle_4',5000),(((1,0),(0,0)),4,'toggle_reset_4',5000),(((1,2,0),),4,'cycle3_4',5000),(((0,1),(0,0)),2,'identity_reset_2',5000)]
    try:
        for table,n,label,timeout in cases:
            print('Solving',label,flush=True);r=run_one(table,n,label,timeout);results.append(r);print(r['status'],r['seconds'],flush=True)
    except Exception as e:
        results.append({'status':'ERROR','type':type(e).__name__,'message':str(e)})
    (ROOT/'results/synthesis.json').write_text(json.dumps(results,indent=2)+'\n')
    if any(r['status']=='ERROR' for r in results):raise RuntimeError(results[-1])
if __name__=='__main__':main()
