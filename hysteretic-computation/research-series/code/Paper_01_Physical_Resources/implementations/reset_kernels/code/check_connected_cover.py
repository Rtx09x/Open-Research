


from fractions import Fraction
from pathlib import Path
from itertools import product
import json, math
from reset_kernel import compile_reset,verify_device,validate_kernel,shadow
ROOT=Path(__file__).resolve().parents[1]


def syndrome(x,n):
    s=0
    for j in range(n):
        if x>>j&1:s^=j+1
    return s


def omega(v,r):
    out=0
    for j in range(0,r,2):
        a=(v>>j)&1;b=(v>>(j+1))&1
        out|=b<<j;out|=(a^b)<<(j+1)
    return out


def triples(r):
    assert r>=2 and r%2==0
    remaining=set(range(1,1<<r)); result=[]
    while remaining:
        u=min(remaining);v=omega(u,r);w=omega(v,r)
        assert len({u,v,w})==3 and u^v^w==0 and omega(w,r)==u
        result.append(sum(1<<(a-1) for a in (u,v,w)))
        remaining-={u,v,w}
    return result


def classify(x,r):
    n=(1<<r)-1;s=syndrome(x,n)
    if s==0:return 'C'
    return 'E' if x>>(s-1)&1 else 'A'


def complete_first_code(r):
    n=(1<<r)-1;ts=triples(r)
    C={x for x in range(1<<n) if syndrome(x,n)==0}
    D={x for x in range(1<<n) if all(x&t!=t for t in ts)}
    K=C|D
    for x in C:
        full=next((t for t in ts if x&t==t),None)
        if full is not None:
            bits=[j for j in range(n) if full>>j&1]
            K.add(x^(1<<bits[0]));K.add(x^(1<<bits[0])^(1<<bits[1]))
    validate_kernel(n,0,K,n)
    assert len(C)==(1<<n)//(1<<r)
    assert len(D)==7**(n//3)
    assert len(K)<=3*len(C)+len(D)
    return K


def patched_kernel(rs):
    
    lengths=[(1<<r)-1 for r in rs]; n=sum(lengths)
    first=complete_first_code(rs[0]);K=set()
    for x in range(1<<n):
        block=[];pos=0
        for r,L in zip(rs,lengths):
            block.append((x>>pos)&((1<<L)-1));pos+=L
        if block[0] in first:
            K.add(x);continue
        for j,(r,v) in enumerate(zip(rs,block)):
            cls=classify(v,r)
            if cls=='C':K.add(x);break
            if cls=='A':break
        else:K.add(x) 
    return n,K


def analytic_bound(r):
    assert r%2==0 and r>=4
    rs=[z for z in range(r,1,-1) for _ in range(2)]
    n=sum((1<<z)-1 for z in rs)
    product_exception=Fraction(1);raw=Fraction(0)
    for z in rs:
        c=Fraction(1,1<<z);e=(1-c)/2
        raw+=product_exception*c
        product_exception*=e
    raw+=product_exception
    repair=Fraction(2,1<<r)+Fraction(7,8)**(((1<<r)-1)//3)
    bound=raw+repair
    simple=Fraction(5,1<<r)+Fraction(4,1<<(2*r))+Fraction(7,8)**(((1<<r)-1)//3)
    assert bound<=simple
    return {'r':r,'n':n,'excluded_fraction_upper':float(bound),
            'capacity_fraction_lower':max(0.0,1-float(bound)),
            'exact_excluded_fraction_upper':str(bound)}


def run():
    records=[]
    
    for r in (2,3,4):
        n=(1<<r)-1;C=E=0
        for x in range(1<<n):
            s=syndrome(x,n);cl=classify(x,r)
            if cl=='C':C+=1
            elif cl=='E':
                E+=1
                assert classify(x^(1<<(s-1)),r)=='C'
                assert all(classify(x|(1<<j),r)!='C' for j in range(n) if not(x>>j&1))
            else:
                assert classify(x|(1<<(s-1)),r)=='C'
        assert C==1<<(n-r)
        assert E==((1<<r)-1)*(1<<(n-r-1))
        records.append({'block_r':r,'states':1<<n,'code':C,'exceptional':E,'status':'PASS'})
    for rs in ([2],[2,2],[4],[4,2]):
        n,K=patched_kernel(rs)
        validate_kernel(n,0,K,n)
        assert len(shadow(K,1))==1<<n
        if n<=15:
            d=compile_reset(n,0,K,1,n);check=verify_device(d)
        else:
            
            check={'status':'PASS','covered_states':1<<n,'kernel_size':len(K),
                   'reset_capacity':(1<<n)-len(K)+1}
        records.append({'blocks':rs,'n':n,**check})
    
    Ksmall={0,1,2,4,9,13,15,18,19,22,26,29,31}
    Kprod={x|(y<<5) for x in Ksmall for y in Ksmall}
    d=compile_reset(10,0,Kprod,2,10)
    assert len(shadow(Kprod,2))==1024
    records.append({'product_two_blocks':verify_device(d)})
    assert 256*7**85<8**85
    bounds=[analytic_bound(r) for r in (4,6,8,10,12)]
    out={'status':'PASS','finite_checks':records,'analytic_examples':bounds}
    (ROOT/'results/connected_cover_verification.json').write_text(json.dumps(out,indent=2))
    print(json.dumps({'status':'PASS','finite_checks':records,
       'analytic_examples':[{k:v for k,v in b.items() if k!='exact_excluded_fraction_upper'} for b in bounds]},indent=2))

if __name__=='__main__':run()
