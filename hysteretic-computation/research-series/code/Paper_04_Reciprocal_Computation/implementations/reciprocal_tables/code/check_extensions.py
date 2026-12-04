from reciprocal_multicommand import *
from verify_integer import *
from copy import deepcopy

ROOT=Path(__file__).resolve().parents[1]

def energy(a,W,D,x):
    on=[i for i in range(len(a)) if x>>i&1]
    return sum(F(2*a[i]+D,2) for i in on)+sum(W[i][j] for i in on for j in on if i<j)

def main():
    results={'status':'PASS'}
    table=[[1,2,0],[1,0,2],[0,0,0]]
    original=compile_machine(table);amplitude=[]
    for span in [F(1,1000),F(1),F(10**6)]:
        for eta in [F(1),F(1,1000),F(1,10**9)]:
            dev=normalize_to_span(original,span,eta)
            assert all(span<h<(1+eta)*span for h in dev.peaks)
            receipt=verify(dev);receipt.update({'span':str(span),'relative_headroom':str(eta),'peaks':[str(v) for v in dev.peaks]});amplitude.append(receipt)
    results['amplitude_window_checks']=amplitude
    
    dev=compile_machine([[1,2,0],[1,0,2]])
    m=3;q=2;K=2*m+3*q+3;gamma=F(1,4*(max(m,q)+1));epsilon=gamma/(4*(K+2))
    stress=[]
    for seed in range(30):
        rng=random.Random(seed+20261201);noisy=deepcopy(dev);n=len(noisy.a)
        choices=[-1,0,1]
        noisy.a=[v+rng.choice(choices)*epsilon for v in noisy.a]
        for i in range(n):
            for j in range(i):
                v=noisy.W[i][j]+rng.choice(choices)*epsilon;noisy.W[i][j]=noisy.W[j][i]=v
        noisy.delta+=rng.choice(choices)*epsilon
        noisy.peaks=[h+rng.choice(choices)*epsilon for h in noisy.peaks]
        a,W,D,H,den=integer_device(noisy);cases=0;gap=None
        for i,c in enumerate(noisy.codes):
            for s,h in enumerate(H):
                out,ev,g,occ=run_pulse(a,W,D,h,c)
                assert out==noisy.codes[noisy.table[s][i]]
                assert F(g,den)>=gamma/2
                gap=F(g,den) if gap is None else min(gap,F(g,den));cases+=1
        stress.append({'seed':seed,'pulses':cases,'minimum_margin':str(gap)})
    results['bounded_static_error_checks']={'epsilon':str(epsilon),'tests':stress,'includes_parasitic_edges':True}
    
    a,W,D,H,den=integer_device(original);tests=0
    for i,c in enumerate(original.codes):
        for s,h in enumerate(H):
            out,ev,_,_=run_pulse(a,W,D,h,c)
            work=sum(sign*height for j,sign,height in ev)-F(D*len(ev),2)
            assert energy(a,W,D,out)-energy(a,W,D,c)==work
            tests+=1
    results['reciprocal_energy_identities']=tests
    (ROOT/'results/extensions.json').write_text(json.dumps(results,indent=2)+'\n')
    print('PASS:',len(amplitude),'amplitude windows,',len(stress),'perturbed devices,',tests,'energy identities')
if __name__=='__main__':main()
