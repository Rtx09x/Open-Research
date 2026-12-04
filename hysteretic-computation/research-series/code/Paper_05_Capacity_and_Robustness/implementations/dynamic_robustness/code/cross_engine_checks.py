


from fractions import Fraction as F
from itertools import combinations, permutations, product
from pathlib import Path
import json, sys, random, time
ROOT=Path(__file__).resolve().parent.parent


def verify_witness(payload, source_indices=None):
    problem=payload['problem'];w=payload['witness'];n=w['n'];delta=F(w['span'])
    a=list(map(F,w['biases']));W=[[F(0)]*n for _ in range(n)]
    assert delta>0 and len(a)==n
    for i,mask,value in w['terms']:
        assert mask>0 and mask&(mask-1)==0
        j=mask.bit_length()-1
        assert 0<=i<n and 0<=j<n and i!=j
        W[i][j]+=F(value)
    assert all(W[i][j]==W[j][i] for i in range(n) for j in range(n))
    codes=w['encoding'];assert len(set(codes))==len(codes)
    assert all(0<=x<(1<<n) for x in codes)
    def lows(state):
        active=[j for j in range(n) if state>>j&1]
        return [a[i]+sum(W[i][j] for j in active) for i in range(n)]
    def stable(state,h):
        lo=lows(state)
        assert all((lo[i]<h if state>>i&1 else h<lo[i]+delta) for i in range(n))
    count=events=0;allpaths=[]
    for source in (range(len(codes)) if source_indices is None else source_indices):
        for cmd,wave in enumerate(problem['waveforms']):
            start,peak,end=map(F,wave);assert start==end==0 and peak>0
            state=codes[source];stable(state,0);path=[]
            for rising,endpoint in [(True,peak),(False,F(0))]:
                h=F(0) if rising else peak
                for step in range(n+1):
                    lo=lows(state)
                    candidates=[(lo[i]+(delta if rising else 0),i) for i in range(n) if bool(state>>i&1)!=rising]
                    levels=[v for v,i in candidates if (h<v<endpoint if rising else endpoint<v<h)]
                    
                    assert all((v>h if rising else v<h) for v,i in candidates)
                    if not levels:break
                    t=min(levels) if rising else max(levels)
                    winners=[i for v,i in candidates if v==t]
                    assert len(winners)==1
                    i=winners[0];state^=1<<i;h=t;stable(state,h);events+=1
                    path.append((1 if rising else -1,i))
                else:raise AssertionError('too many events')
                stable(state,endpoint)
            assert state==codes[problem['table'][source][cmd]]
            count+=1;allpaths.append(path)
    return {'pulses':count,'flips':events,'paths':allpaths}


def independent_matrix(n,enc,paths):
    pairs=list(combinations(range(n),2));dim=n+len(pairs)+2
    at={p:n+k for k,p in enumerate(pairs)}
    def z():return [0]*dim
    h=z();h[-1]=1
    inequalities=[]
    def threshold(x,i,up):
        v=z();v[i]=1;v[-2]=int(up)
        for j in range(n):
            if i!=j and x>>j&1:v[at[tuple(sorted([i,j]))]]=1
        return v
    def demand_stability(x,field):
        for i in range(n):
            if x>>i&1:inequalities.append((threshold(x,i,False),field))
            else:inequalities.append((field,threshold(x,i,True)))
    for state,legs in zip(enc,paths):
        for up,path in [(True,legs[0]),(False,legs[1])]:
            first,last=(z(),h) if up else (h,z());prev=first
            demand_stability(state,first)
            for i in path:
                assert bool(state>>i&1)!=up
                level=threshold(state,i,up)
                inequalities.extend([(prev,level),(level,last)] if up else [(level,prev),(last,level)])
                for j in range(n):
                    if j!=i and bool(state>>j&1)!=up:
                        v=threshold(state,j,up)
                        inequalities.append((level,v) if up else (v,level))
                state^=1<<i;demand_stability(state,level);prev=level
            demand_stability(state,last)
    out={tuple(b-a for a,b in zip(left,right)) for left,right in inequalities}
    span=z();span[-2]=1;out.add(tuple(span));out.add(tuple(h))
    return sorted(out)


def certificate_audit():
    from budget_certificate import traces, matrix
    data=json.loads((ROOT/'results/two_per_leg_toggle_certificate.json').read_text())
    keyed={}
    for case in data['cases']:
        enc=case['encoding'];legs=case['traces']
        rows=independent_matrix(4,enc,legs)
        assert rows==matrix(4,enc,legs)
        assert all(sum(k*rows[i][j] for i,k in case['dual'])==0 for j in range(len(rows[0])))
        assert case['dual'] and all(k>0 for i,k in case['dual'])
        keyed[json.dumps([enc,legs])]=case
    autos=list(permutations(range(4)));checked=0
    def transform(x,p):return sum(((x>>i)&1)<<p[i] for i in range(4))
    for a in range(16):
        for b in range(16):
            if a==b:continue
            rep,p,sw=min((([transform(b,p),transform(a,p)] if sw else [transform(a,p),transform(b,p)]),p,sw) for p in autos for sw in [False,True])
            for p0,p1 in product(traces(4,a,b),traces(4,b,a)):
                legs=[p1,p0] if sw else [p0,p1]
                converted=[[[p[i] for i in path] for path in leg] for leg in legs]
                assert json.dumps([rep,converted]) in keyed
                checked+=1
    return {'orbit_cases':len(keyed),'raw_ordered_encoding_trace_cases':checked,'all_raw_cases_covered':True,'independent_row_expansion':True}


def noise_tests():
    from reciprocal_unary import compile_unary
    from model import export_witness
    rng=random.Random(282026);cases=pulses=events=0
    
    rho=F(1,256)
    for m in [2,3,5,8,13]:
        for _ in range(12):
            f=[rng.randrange(m) for i in range(m)]
            p=export_witness(compile_unary(f));w=p['witness'];n=w['n']
            old={(i,mask.bit_length()-1):F(val) for i,mask,val in w['terms']}
            w['biases']=[str(F(v)+rng.choice([-rho,rho])) for v in w['biases']]
            w['span']=str(F(w['span'])+rng.choice([-rho,rho]))
            terms=[]
            for i in range(n):
                for j in range(i):
                    val=old.get((i,j),F(0))+rng.choice([-rho,rho])
                    terms.extend([[i,1<<j,str(val)],[j,1<<i,str(val)]])
            w['terms']=terms
            result=verify_witness(p)
            expected=[]
            for i,j in enumerate(f):
                expected.append([(1,2*m+i),(-1,2*m+i)] if i==j else [(1,2*m+i),(1,2*j),(1,2*j+1),(-1,2*i),(-1,2*i+1),(-1,2*m+i)])
            assert result['paths']==expected
            cases+=1;pulses+=result['pulses'];events+=result['flips']
    return {'cases':cases,'pulses':pulses,'flips':events,'error_magnitude':str(rho),'errors':'bias, common span, and ALL possible symmetric edges including absent ones','caveat':'finite static stress tests; the bounded time-varying guarantee is an analytic theorem, not inferred from sampling'}


def main():
    t0=time.monotonic();examples={}
    for name in ['reciprocal_unary_example.json','reciprocal_acyclic_example.json']:
        r=verify_witness(json.loads((ROOT/'results'/name).read_text()))
        examples[name]={k:v for k,v in r.items() if k!='paths'}
    result={'status':'PASS','independent_examples':examples,'certificate':certificate_audit(),'perturbation_tests':noise_tests(),'seconds':time.monotonic()-t0}
    (ROOT/'results/cross_engine_checks.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))

if __name__=='__main__':main()
