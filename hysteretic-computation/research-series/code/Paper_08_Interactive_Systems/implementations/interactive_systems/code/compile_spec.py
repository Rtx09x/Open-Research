


import argparse,json
from pathlib import Path
from logic import Builder
from planner import plan,Budget
from readout import HeldReadout

def circuit_from_table(spec):
    m=spec['states'];r=spec['input_bits'];o=spec['output_bits'];tables=spec['tables']
    if not (isinstance(m,int) and m>=2 and isinstance(r,int) and r>=0 and isinstance(o,int) and o>=1 and tables):raise ValueError('Invalid dimensions.')
    k=(m-1).bit_length();n=k+o;b=Builder(n,r)
    matches=[]
    for u in range(1<<r):
        for x in range(m):
            nodes=list(range(k))+list(range(n,n+r))
            matches.append(b.EQ(nodes,x|(u<<k)))
    outputs=[]
    for table in tables:
        if len(table)!=(1<<r) or any(len(row)!=m for row in table):raise ValueError('Table shape must be inputs by states.')
        flat=[]
        for row in table:
            for pair in row:
                if len(pair)!=2 or not 0<=pair[0]<m or not 0<=pair[1]<(1<<o):raise ValueError('Invalid [next_state,outputs] entry.')
                flat.append(pair[0]|(pair[1]<<k))
        outputs.append([b.OR(*(matches[j] for j,v in enumerate(flat) if v>>bit&1)) for bit in range(n)])
    return b.finish(*outputs),tuple(range(k,k+o))

def main():
    p=argparse.ArgumentParser();p.add_argument('spec');p.add_argument('--out',default='results/compiled');args=p.parse_args()
    spec=json.loads(Path(args.spec).read_text());cc,bits=circuit_from_table(spec)
    readbits=bits if spec.get('held_outputs',False) else ()
    report,dev=plan(cc,Budget(**spec['budget']),readbits,spec['states'])
    out=Path(args.out);out.mkdir(parents=True,exist_ok=True)
    report['output_register_bits']=list(bits)
    if dev:
        dev.save(out/'core.json')
        if readbits:report['held_output_bank']=HeldReadout(dev,readbits).report()
    (out/'report.json').write_text(json.dumps(report,indent=2));print(json.dumps(report,indent=2))
if __name__=='__main__':main()
