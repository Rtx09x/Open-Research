
import argparse,copy,itertools,json,random,time
from pathlib import Path
from fractions import Fraction as Q
from compact_reciprocal import compile_machine,save
from verify_exact import ExactDevice
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'results';OUT.mkdir(exist_ok=True)

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--extended',action='store_true');args=ap.parse_args()
    start=time.time();rng=random.Random(20261201)
    totals={'devices':0,'pulses':0,'events':0};suites={};samples=[]
    def check(tab,mode=None,u=None):
        st=time.time();dev=compile_machine(tab,u,mode);res=ExactDevice(dev).check_all()
        totals['devices']+=1;totals['pulses']+=res['pulses'];totals['events']+=res['events']
        return dev,res,time.time()-st
    for m,q in [(2,1),(2,2),(2,3),(3,1),(3,2),(4,1)]:
        before=dict(totals);st=time.time()
        for values in itertools.product(range(m),repeat=m*q):
            table=[values[s*m:(s+1)*m] for s in range(q)];check(table)
        key=f'all_{m}_states_{q}_commands';suites[key]={k:totals[k]-before[k] for k in totals}
        suites[key]['seconds']=round(time.time()-st,4);print('PASS exhaustive',key,suites[key],flush=True)
    before=dict(totals);st=time.time()
    for m in range(2,13):
        for q in [1,2,4,7]:
            tab=[[rng.randrange(m) for i in range(m)] for s in range(q)]
            for u in range(m.bit_length()):
                if 1<<u>m:continue
                for mode in ['entries','column_bits','row_bits']:check(tab,mode,u)
    suites['all_modes_and_splits']={k:totals[k]-before[k] for k in totals}
    suites['all_modes_and_splits']['seconds']=round(time.time()-st,4)
    print('PASS modes/splits',suites['all_modes_and_splits'],flush=True)
    large=[(16,2),(32,4),(64,2),(128,2),(256,2),(32,16)]
    if args.extended:large +=[(1024,2),(128,8)]
    for m,q in large:
        tab=[[rng.randrange(m) for i in range(m)] for s in range(q)];dev,res,elapsed=check(tab)
        samples.append({'m':m,'q':q,'old_ceiling':m*q+3*m+2*q+2,'new_size':len(dev.names),
                        'u':dev.meta['u'],'mode':dev.meta['mode'],**res,'seconds':round(elapsed,4)})
        if (m,q) in [(32,4),(256,2)]:save(dev,OUT/f'witness_{m}_{q}.json')
        print('PASS large',m,q,samples[-1],flush=True)
    sequences=[]
    for m,q in [(7,3),(16,5)]:
        tab=[[rng.randrange(m) for _ in range(m)] for s in range(q)];dev=compile_machine(tab);engine=ExactDevice(dev)
        logical=rng.randrange(m);mask=dev.codes[logical];ev=0
        for _ in range(1000):
            s=rng.randrange(q);r=engine.pulse(mask,s);mask=r['mask'];logical=tab[s][logical];ev+=r['events']
            assert mask==dev.codes[logical]
        sequences.append({'m':m,'q':q,'pulses':1000,'events':ev});totals['pulses']+=1000;totals['events']+=ev
    from inherited_core import waveform
    cross=[]
    for m,q in [(2,2),(3,2),(4,3)]:
        tab=[[rng.randrange(m) for _ in range(m)] for s in range(q)]
        for mode in ['column_bits','row_bits','entries']:
            d=compile_machine(tab,mode=mode);eng=ExactDevice(d);N=len(d.a)
            dense=[[d.W[i].get(j,Q(0)) for j in range(N)] for i in range(N)]
            for i,s in [(0,0),(m-1,q-1)]:
                x,tr=waveform(d.a,dense,d.delta,d.codes[i],[Q(0),d.peaks[s],Q(0)])
                rr=eng.pulse(d.codes[i],s,True);converted=[(j,sgn,int(h*eng.scale)) for _,j,sgn,h,_ in tr]
                assert x==rr['mask'] and converted==rr['trace']
                cross.append({'m':m,'q':q,'mode':mode,'source':i,'command':s,'events':len(tr)})
    noise=[];tab=[[1,2,0],[0,0,1]];base=compile_machine(tab);nom=ExactDevice(base).check_all()
    maxocc=nom['max_occupancy'];gamma=Q(nom['minimum_gap']);eps=gamma/(8*(maxocc+2))
    for trial in range(12):
        d=copy.deepcopy(base);N=len(d.a)
        for i in range(N):d.a[i]+=rng.choice([-1,0,1])*eps
        for i in range(N):
            for j in range(i+1,N):
                v=d.W[i].get(j,Q(0))+rng.choice([-1,0,1])*eps
                if v:d.W[i][j]=v;d.W[j][i]=v
                else:d.W[i].pop(j,None);d.W[j].pop(i,None)
        d.delta+=rng.choice([-1,0,1])*eps;d.peaks=[v+rng.choice([-1,0,1])*eps for v in d.peaks]
        noise.append(ExactDevice(d).check_all())
    negatives=[]
    for tab in [[],[[]],[[1]],[[0,1],[0]],[[False,1]]]:
        try:compile_machine(tab)
        except ValueError:negatives.append('invalid_table_rejected')
        else:raise AssertionError('Invalid table accepted')
    bad=copy.deepcopy(base);i=next(i for i,row in enumerate(bad.W) if row);j=next(iter(bad.W[i]));bad.W[i][j]+=1
    try:ExactDevice(bad)
    except ValueError:negatives.append('nonreciprocal_device_rejected')
    else:raise AssertionError('Nonreciprocal witness accepted')
    bad=copy.deepcopy(base);btab=[list(row) for row in bad.table];btab[0][0]=(btab[0][0]+1)%len(bad.codes);bad.table=tuple(map(tuple,btab))
    try:ExactDevice(bad).check_all()
    except AssertionError:negatives.append('wrong_target_rejected')
    else:raise AssertionError('Wrong table accepted')
    record={'totals':totals,'exhaustive_and_split_suites':suites,'large_examples':samples,'continuous_sequences':sequences,
            'cross_engine':cross,'noise_tests':noise,'noise_epsilon':str(eps),'negative_controls':negatives,
            'seconds':round(time.time()-start,4),'extended':args.extended,
            'interpretation':'Finite exact implementation checks; all-size statements are proved separately.'}
    (OUT/'verification.json').write_text(json.dumps(record,indent=2)+'\n')
    print('ALL PASSED',totals,'seconds',record['seconds'],flush=True)
if __name__=='__main__':main()
