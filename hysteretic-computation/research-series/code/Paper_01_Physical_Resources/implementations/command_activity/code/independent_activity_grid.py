



from itertools import product
from pathlib import Path
import random,json,time
from optimal_activity import compile_table

def command(dev,state,s,rng,noise=None):
    initial=state;up=down=0;maximum=8*dev.peaks[s-1]
    noise={} if noise is None else noise
    def upper(bit,st):
        key=(bit,st & ~(1<<bit))
        return 8*dev.upper.get(key,dev.span-2)+noise.get(key,0)
    def unstable(h):
        events=[]
        for bit in range(dev.n):
            on=bool(state & (1<<bit));u=upper(bit,state)
            if on and h<=u-8*dev.span:events.append((bit,-1))
            if not on and h>=u:events.append((bit,1))
        return events
    assert not unstable(0)
    for sign,levels in [(1,range(1,maximum+1)),(-1,range(maximum-1,-1,-1))]:
        for h in levels:
            relax=0
            while True:
                options=unstable(h)
                if not options:break
                bit,direction=rng.choice(options)
                assert direction==sign,('wrong-direction event',state,s,h,options)
                state^=1<<bit;up+=direction==1;down+=direction==-1;relax+=1
                assert relax<=2*dev.n,'nonterminating relaxation'
    assert not unstable(0)
    assert initial.bit_count()==1 and initial.bit_length()<=len(dev.table)
    source=initial.bit_length()-1;target=dev.table[source][s-1]
    assert state==1<<target,(source,s,target,state)
    changes=sum(v<=s for v in dev.changes[source]);want=changes+1 if changes else 0
    assert up==down==want,(source,s,up,down,want)
    return state

def run():
    start=time.time();rng=random.Random(87410);tables=transitions=0
    for m,q in [(2,3),(3,2),(4,1)]:
        for flat in product(range(m),repeat=m*q):
            table=[list(flat[i*q:(i+1)*q]) for i in range(m)];dev=compile_table(table)
            for i in range(m):
                for s in range(1,q+1):command(dev,1<<i,s,rng);transitions+=1
            tables+=1
    noisy=concatenated=0
    for _ in range(35):
        m=rng.randrange(2,8);q=rng.randrange(1,7)
        tab=[[rng.randrange(m) for s in range(q)] for i in range(m)];dev=compile_table(tab)
        
        
        class Noise(dict):
            def get(self,key,default=0):
                b,mask=key
                return ((mask*137+b*71+_)*179)%3-1
        noise=Noise();st=1<<rng.randrange(m)
        for step in range(50):st=command(dev,st,rng.randrange(1,q+1),rng,noise);noisy+=1;concatenated+=1
    
    broken=compile_table([[1],[0]])
    first=next(k for k,v in broken.upper.items() if v==3)
    broken.upper[first]=broken.span-2
    rejected=False
    try:command(broken,1<<0,1,rng)
    except AssertionError:rejected=True
    assert rejected
    result=dict(status='PASS',separately_scheduled_tables=tables,unperturbed_transitions=transitions,
                perturbed_concatenated_commands=noisy,damaged_device_rejected=rejected,
                perturbation='fixed other-bit offsets -1/8,0,1/8; common span unchanged',seconds=time.time()-start)
    out=Path(__file__).resolve().parents[1]/'results/independent_activity_grid.json';out.write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))
if __name__=='__main__':run()
