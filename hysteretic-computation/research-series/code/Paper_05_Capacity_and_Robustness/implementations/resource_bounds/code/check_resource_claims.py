
from fractions import Fraction as Q
from math import lcm
from pathlib import Path
import json,random
from compact_reciprocal import compile_machine,layouts
from verify_exact import ExactDevice
from resource_bounds import ceiling,table_geometry_lower,counting_excludes_universality

def main():
    rng=random.Random(2912026);results=[]
    for m,q in [(2,1),(2,3),(3,2),(7,4),(16,2),(32,4),(128,2)]:
        tab=[[rng.randrange(m) for _ in range(m)] for _ in range(q)]
        for mode in ['entries','column_bits','row_bits']:
            d=compile_machine(tab,mode=mode);E=ExactDevice(d);k=d.meta['k'];c=d.meta['c'];R=d.meta['R']
            palette=set(w for row in d.W for w in row.values())
            assert len(palette)<=2*q+14
            gamma=Q(1,32*(2*k+1)*(R+1)*(q+1));mins=[]
            for i,s in [(0,0),(m-1,q-1)]:
                r=E.pulse(d.codes[i],s)
                assert r['mask']==d.codes[tab[s][i]]
                assert r['events']==2*(2*k+c+2*(s+1)+4)
                assert r['max_occupancy']==4*k+c+2*(s+1)+4
                assert Q(r['gap'])>=gamma;mins.append(r['gap'])
            assert table_geometry_lower(tab)<=len(d.names)
            denom=32*(2*k+1)*(R+1)*(q+1)
            vals=d.a+[d.delta]+d.peaks+[w for row in d.W for w in row.values()]
            assert all((v*denom).denominator==1 for v in vals)
            results.append({'m':m,'q':q,'mode':mode,'switches':len(d.names),'palette_size':len(palette),
                'palette_cap':2*q+14,'observed_margins':mins,'proved_grid_margin':str(gamma),
                'edges':sum(map(len,d.W))//2,'max_integer_parameter_bits':max(abs(int(v*denom)).bit_length() for v in vals)})
    
    scalar_cases=0
    for k in [1,2,7,32,81,128,1024,1000000]:
        for q in [1,2,10,1000]:
            for c,l in [(q*k,k),(2*k,k),(q,1)]:
                B=1000*(k+q+c+1);RC=Q(B,4);T=55*c-49*l
                assert RC-21-k-Q(T,2)>0
                assert Q(B,2)+1-100*c>0
                assert Q(B,2)+3>40*k+2
                tq=B+4*q+1;lock=tq+100+k
                assert lock-20-k>tq+Q(1,2)
                assert 100*c+10>100*c
                scalar_cases+=1
    out={'physical_bookkeeping':results,'scalar_cases':scalar_cases,
         'note':'These finite checks accompany, and do not replace, the symbolic all-size proofs.'}
    p=Path(__file__).resolve().parents[1]/'results/resource_checks.json';p.write_text(json.dumps(out,indent=2)+'\n')
    print('PASS',len(results),'physical bookkeeping cases;',scalar_cases,'scalar cases')
if __name__=='__main__':main()
