
import json,itertools,math,time
from pathlib import Path
from reset_kernel import compile_reset,verify_device,validate_kernel,shadow
ROOT=Path(__file__).resolve().parents[1]

WITNESSES=[
 dict(n=5,a=1,b=5,target=0,kernel=[0,1,2,4,9,13,15,18,19,22,26,29,31],claimed_capacity=20),
 dict(n=6,a=1,b=6,target=0,kernel=[0,2,3,7,8,11,12,16,23,28,29,30,43,44,47,48,49,50,53,54,59,60,63],claimed_capacity=42),
 
 dict(n=6,a=2,b=5,target=1,kernel=[1|(x<<1) for x in [0,1,4,8,10,11,15,20,21,22,27,28,31]],claimed_capacity=52),
]

def grid_simulate(d,s):
    
    x=s; counts=[0,0]
    for leg,heights in enumerate((range(0,7),range(6,-1,-1))):
        for h in heights:
            for _ in range(2*d.n+3):
                active=[]
                for j in range(d.n):
                    upper=d.levels.get((j,x&~(1<<j)),7)
                    if x>>j&1 and h<=upper-8: active.append((j,1))
                    if not(x>>j&1) and h>=upper: active.append((j,0))
                if not active: break
                j,direction=active[-1] 
                assert direction==leg
                x^=1<<j;counts[leg]+=1
            else: raise AssertionError('nontermination')
    assert x==d.target and counts[0]<=d.a and counts[1]<=d.b
    return x


def old_C(n,a,b):
    return max(1+sum(math.comb(k,i) for i in range(1,min(a,k)+1))*
               sum(math.comb(n-k,j) for j in range(min(b,n-k)+1))
               for k in range(n+1))


def run():
    out={'witnesses':[], 'exhaustive_small':[], 'negative_controls':[]}
    for w in WITNESSES:
        d=compile_reset(w['n'],w['target'],set(w['kernel']),w['a'],w['b'])
        result=verify_device(d)
        assert result['capacity']==w['claimed_capacity']
        for s in d.encoded: grid_simulate(d,s)
        result['old_binomial_expression']=old_C(d.n,d.a,d.b)
        result['kernel']=sorted(d.kernel)
        result['independent_grid']='PASS'
        out['witnesses'].append(result)
        
        key=next(key for key,value in d.levels.items() if value==4)
        old=d.levels.pop(key)
        try:
            verify_device(d)
        except AssertionError:
            out['negative_controls'].append('missing required up edge rejected')
        else: raise AssertionError('negative control accepted')
        d.levels[key]=old
    assert verify_device(compile_reset(0,0,{0},0,0))['capacity']==1
    total_kernels=total_transitions=0
    for n in range(1,5):
        best={}
        
        for k in range(n+1):
            R=(1<<k)-1;r=n-k
            nodes=[R | (u<<k) for u in range(1<<r)]
            for bits in range(1<<(len(nodes)-1)):
                K={R}|{nodes[i+1] for i in range(len(nodes)-1) if bits>>i&1}
                if any(c!=R and not any((c^(1<<j)) in K for j in range(k,n) if c>>j&1) for c in K):
                    continue
                b=max((c^R).bit_count() for c in K)
                total_kernels+=1
                for a in range(n+1):
                    d=compile_reset(n,R,K,a,b)
                    rr=verify_device(d)
                    total_transitions+=rr['tested_states']
                    for B in range(b,n+1):
                        best[a,B]=max(best.get((a,B),0),rr['capacity'])
        for a in range(n+1):
            for b in range(n+1):
                val=best.get((a,b),1)
                if a==0: assert val==1
                if a>=1 and b==1: assert val==old_C(n,a,b)
                if a==2 and b==2: assert val==old_C(n,a,b)
                out['exhaustive_small'].append({'n':n,'a':a,'b':b,'exact_capacity_from_kernel_enumeration':val})
    out['kernels_checked']=total_kernels
    out['state_transitions_checked']=total_transitions
    out['status']='PASS'
    (ROOT/'results/reset_verification.json').write_text(json.dumps(out,indent=2))
    (ROOT/'results/reset_witnesses.json').write_text(json.dumps(WITNESSES,indent=2))
    print(json.dumps({k:v for k,v in out.items() if k!='exhaustive_small'},indent=2))

if __name__=='__main__': run()
