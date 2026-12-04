from __future__ import annotations
import json,random,time
from pathlib import Path
from threshold_bridge import Circuit,Gate,counter_reset_circuit,compile_circuit
from composition import share,product,sequence
from verify_exact import ExactDevice
ROOT=Path(__file__).resolve().parents[1]

def run():
    t=time.time();rng=random.Random(6102026);logical=0
    for _ in range(150):
        k=rng.randrange(1,6)
        def random_one():
            gs=[]
            for r in range(rng.randrange(1,15)):
                ws=tuple((j,rng.randrange(-5,6)) for j in range(k+r) if rng.random()<.35)
                gs.append(Gate(ws,rng.randrange(-5,6)))
            return Circuit(k,tuple(gs),(tuple(rng.randrange(k+len(gs)) for _ in range(k)),))
        a,b=random_one(),random_one();c=sequence(a,b);s=share((a,b))
        for x in range(1<<k):
            assert c.evaluate(x)==b.evaluate(a.evaluate(x)[0])
            assert s.evaluate(x)==a.evaluate(x)+b.evaluate(x)
            logical+=2
    cases=[]
    a=counter_reset_circuit(2);b=counter_reset_circuit(3);p=product(a,b)
    for x in range(1<<p.k):
        aa=a.evaluate(x&3);bb=b.evaluate(x>>2)
        assert p.evaluate(x)==[u|(v<<2) for u,v in zip(aa,bb)]
        logical+=1
    for cc in (p,sequence(Circuit(3,b.gates,(b.outputs[0],)),Circuit(3,b.gates,(b.outputs[0],))),
               share((Circuit(3,b.gates,(b.outputs[0],)),Circuit(3,b.gates,(tuple(reversed(b.outputs[0])),))))):
        d=compile_circuit(cc);stats=ExactDevice(d).check_all()
        cases.append({'bits':cc.k,'gates':len(cc.gates),'commands':len(cc.outputs),'switches':len(d.names),'verification':stats})
    assert len(p.gates)==len(a.gates)+len(b.gates)
    na=8*a.k+4*len(a.gates)+2*len(a.outputs)*a.k+2*len(a.outputs)+5
    nb=8*b.k+4*len(b.gates)+2*len(b.outputs)*b.k+2*len(b.outputs)+5
    np=8*p.k+4*len(p.gates)+2*len(p.outputs)*p.k+2*len(p.outputs)+5
    assert na+nb-np==2*len(a.outputs)+5
    shared=share((Circuit(3,b.gates,(b.outputs[0],)),Circuit(3,b.gates,(tuple(reversed(b.outputs[0])),))))
    result={'status':'PASS','logical_equalities':logical,'physical_devices':cases,
            'product_switches_saved':na+nb-np,'shared_logic_gates_removed':2*len(b.gates)-len(shared.gates),
            'shared_logic_switches_saved':4*(2*len(b.gates)-len(shared.gates)), 'seconds':time.time()-t}
    (ROOT/'results/composition_verification.json').write_text(json.dumps(result,indent=2))
    print(json.dumps(result,indent=2))
if __name__=='__main__':run()
