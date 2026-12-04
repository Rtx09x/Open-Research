
from pathlib import Path
from itertools import permutations
import json,random,time,sys
from independent import Device,from_legacy,verify_device,InvalidDynamics,sweep
from resources import explicit_device
ROOT=Path(__file__).resolve().parents[1];R=ROOT/'results'
from project_paths import reference_models
O,G=reference_models()

def follow(d,state,fields):
    def stable(h):
        return all((h>d.evaluate(i,state,False)) if state>>i&1 else
                   (h<d.evaluate(i,state,True)) for i in range(d.n))
    assert stable(fields[0]);events=0
    for start,end in zip(fields,fields[1:]):
        if start==end:continue
        rising=end>start;field=start
        while True:
            candidates=[(d.evaluate(i,state,rising),i) for i in range(d.n) if bool(state>>i&1)!=rising]
            if not candidates:break
            h,j=min(candidates) if rising else max(candidates)
            if (h>end if rising else h<end):break
            assert h!=end and (h>field if rising else h<field)
            assert sum(z==h for z,_ in candidates)==1
            state^=1<<j;assert stable(h);field=h;events+=1
        assert stable(end)
    return state,events

def preparation():
    result=[]
    for filename,purge,pulses in [('six_hysteron_uniform_pairwise_decimal.json',-40,6),
                                 ('five_hysteron_three_body_decimal.json',-3,10)]:
        d=from_legacy(json.loads((O/'results'/filename).read_text()));starts=events=0
        for s in range(1<<d.n):
            if not all((d.low>d.evaluate(i,s,False)) if s>>i&1 else
                       (d.low<d.evaluate(i,s,True)) for i in range(d.n)):continue
            fields=[d.low,purge*d.scale,d.low]+[h for _ in range(pulses) for h in (d.highs[0],d.low)]
            final,e=follow(d,s,fields);assert final==3;starts+=1;events+=e
        result.append({'file':filename,'baseline_stable_starts':starts,'events':events})
    return result

def perturbation(seed=918261,trials=200):
    rng=random.Random(seed);out=[]
    inputs=[O/'results'/'six_hysteron_uniform_pairwise_decimal.json',
            O/'results'/'five_hysteron_three_body_decimal.json',
            R/'reset37_11bits_degree2.json',R/'cycle_n7_q35_d2_c1_u1_p1_completed.json']
    for path in inputs:
        data=json.loads(path.read_text());base=explicit_device(data)
        margin=verify_device(base)['margin'];rho=(margin-1)//2
        assert 2*rho<margin
        for _ in range(trials):
            errors={}
            def T(i,s,u):
                key=(i,s&~(1<<i),u)
                if key not in errors:errors[key]=rng.randint(-rho,rho)
                return base.evaluate(i,s,u)+errors[key]
            d=Device(base.n,base.low+rng.randint(-rho,rho),
                     [h+rng.randint(-rho,rho) for h in base.highs],base.scale,T,
                     base.codes,base.successors,base.gates)
            verify_device(d)
        out.append({'model':path.name,'trials':trials,'rho_scaled':rho,'scale':base.scale})
    return {'seed':seed,'models':out}

def types_and_minima():
    records=json.loads((R/'unary_types_through6.json').read_text())['records']
    extra=json.loads((R/'unary_seven_extension.json').read_text())['records']
    records += [{'f':r['f'],**r['geometry']} for r in extra]
    out=[]
    for m in range(1,8):
        seen=bytearray(m**m);reps=[r for r in records if len(r['f'])==m]
        covered=feasible=0;power=[m**i for i in range(m)]
        for rec in reps:
            f=rec['f'];orbit=set()
            for p in permutations(range(m)):
                orbit.add(sum(p[t]*power[p[i]] for i,t in enumerate(f)))
            for code in orbit:
                assert not seen[code];seen[code]=1
            covered+=len(orbit)
            if rec.get('minimum') is not None:feasible+=len(orbit)
        assert covered==m**m
        out.append({'m':m,'types':len(reps),'labelled_maps_covered':covered,
                    'labelled_maps_feasible':feasible})
    
    sys.path.insert(0,str(G/'src'));import minimize
    comparisons=0
    for r in records:
        previous=minimize.minimize(r['f']);assert previous['minimum']==r.get('minimum')
        comparisons+=1
    return {'exact_relabeling_orbits':out,'different_search_comparisons':comparisons}

def main():
    start=time.monotonic();r={'preparation':preparation(),'perturbations':perturbation(),
                          'unary_type_coverage_and_search':types_and_minima(),
                          'seconds':time.monotonic()-start}
    (R/'additional_audits.json').write_text(json.dumps(r,indent=2));print(json.dumps(r,indent=2))
if __name__=='__main__':main()
