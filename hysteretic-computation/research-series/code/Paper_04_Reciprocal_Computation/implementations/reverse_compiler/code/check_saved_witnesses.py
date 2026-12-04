
from pathlib import Path
import json
from synthesize import deserialize
from new_simulator import ExactDevice
from verify_exact import ExactDevice as InheritedEngine
ROOT=Path(__file__).resolve().parents[1]

def main():
    path=ROOT/'results/synthesis.json';out={'status':'PASS','witnesses':0,'pulses':0,'events':0,'negative_controls':0}
    if not path.exists():
        out['qualification']='No saved synthesis run; no witness claims.'
    else:
        for row in json.loads(path.read_text()):
            if not row.get('witness'):continue
            d=deserialize(row['witness']);a=ExactDevice(d);b=InheritedEngine(d)
            for t,x in enumerate(d.codes):
                for s,f in enumerate(d.table):
                    ra=a.pulse(x,s);rb=b.pulse(x,s)
                    assert ra['mask']==rb['mask']==d.codes[f[t]]
                    assert ra['events']==rb['events']
                    out['pulses']+=1;out['events']+=ra['events']
            if len(d.codes)>1:
                expected=d.codes[d.table[0][0]];wrong=next(c for c in d.codes if c!=expected)
                assert a.pulse(d.codes[0],0)['mask']!=wrong;out['negative_controls']+=1
            out['witnesses']+=1
    (ROOT/'results/saved_witness_replay.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
if __name__=='__main__':main()
