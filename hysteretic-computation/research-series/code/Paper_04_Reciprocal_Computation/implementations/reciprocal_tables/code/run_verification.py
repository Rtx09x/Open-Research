from reciprocal_multicommand import *
from verify_integer import verify,integer_device,run_pulse
from collections import defaultdict
import platform,hashlib
ROOT=Path(__file__).resolve().parents[1]

def main():
    t0=time.time();cases=0;pulses=0;events=0;groups=[]
    for m,q in [(1,1),(1,2),(1,3),(1,4),(2,1),(2,2),(2,3),(3,1),(3,2),(4,1)]:
        local=0;lp=0;le=0;t=time.time()
        for flat in itertools.product(range(m),repeat=m*q):
            table=[list(flat[r*m:(r+1)*m]) for r in range(q)]
            receipt=verify(compile_machine(table));local+=1;lp+=receipt['pulses'];le+=receipt['events']
        groups.append({'m':m,'q':q,'all_tables':True,'cases':local,'pulses':lp,'events':le})
        print('PASS all tables',m,q,local,round(time.time()-t,2),flush=True)
        cases+=local;pulses+=lp;events+=le
    stress=[]
    for m,q,seeds in [(4,2,10),(5,3,10),(8,5,3),(15,10,1),(25,8,1),(32,2,1),(1,50,1),(2,20,1)]:
        for seed in range(seeds):
            rng=random.Random(m*10000+q*100+seed)
            tb=[[rng.randrange(m) for _ in range(m)] for _ in range(q)]
            dev=compile_machine(tb);r=verify(dev);r.update({'m':m,'q':q,'seed':seed});stress.append(r)
            cases+=1;pulses+=r['pulses'];events+=r['events']
        print('PASS stress',m,q,seeds,flush=True)
    tb=[[1,2,0],[1,0,2],[0,0,0]]
    dev=compile_machine(tb);save(dev,ROOT/'results/noncommuting_reset_witness.json')
    r=verify(dev);cases+=1;pulses+=r['pulses'];events+=r['events']
    
    a,W,span,peaks,den=integer_device(dev);rng=random.Random(12012026);logical=0;state=dev.codes[0];word=[]
    for k in range(1000):
        s=rng.randrange(3);word.append(s);state,ev,_,_=run_pulse(a,W,span,peaks[s],state)
        logical=tb[s][logical];assert state==dev.codes[logical]
        pulses+=1;events+=len(ev)
    
    broken=[row[:] for row in W];broken[0][1]+=1
    try:run_pulse(a,broken,span,peaks[0],dev.codes[0])
    except ValueError:pass
    else:raise AssertionError('failed reciprocity negative control')
    bad=compile_machine(tb);bad.table=tuple([tuple([0,0,0]),*bad.table[1:]])
    try:verify(bad)
    except AssertionError:pass
    else:raise AssertionError('failed target negative control')
    report={'status':'PASS','cases':cases,'pulses_including_word_test':pulses,'switching_events_including_word_test':events,'exhaustive_groups':groups,'stress':stress,'word_test':{'length':1000,'initial':0,'final':logical,'seed':12012026},'negative_controls':['broken reciprocity rejected','wrong target rejected'],'seconds':time.time()-t0,'python':platform.python_version(),'limits':'Finite tests check the implementation; the proof supplies the all-size theorem. '}
    (ROOT/'results/verification.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps({k:v for k,v in report.items() if k not in ['exhaustive_groups','stress']},indent=2))
if __name__=='__main__':main()
