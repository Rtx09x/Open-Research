#!/usr/bin/env python3

from pathlib import Path
import argparse,json,sys
from memory import *
from minimize import minimize,capacity
from cycle_operations import model,lift
ROOT=Path(__file__).resolve().parents[1]


def parse_json(text):
    try:return json.loads(text)
    except json.JSONDecodeError as exc:raise ValueError(f'Invalid JSON: {exc.msg}') from exc


def choose_counter(q,polynomial=False):
    candidates=[]
    for p in (ROOT/'results').glob('spectrum_n*.json'):
        candidates.extend(json.loads(p.read_text()).values())
    for name in ('large_cycle_witnesses.json','composition_ingredients.json','composed_cycles.json'):
        p=ROOT/'results'/name
        if p.exists():candidates.extend(json.loads(p.read_text()).values())
    options=[]
    for row in candidates:
        n,Q,p=row['n'],row['q'],row['path']
        if Q==q:options.append((n,p,'saved exact cycle'))
        if 3<=q<=2*Q+1:options.append((n+2,lift(n,p,q),'two-auxiliary-bit lift'))
    fallback=cycle_model(q,not polynomial)
    chosen=min(options,key=lambda x:x[0]) if options else None
    if chosen is not None and chosen[0]<fallback['n']:
        n,p,method=chosen;m=model(n,p,not polynomial)
    else:m=fallback;method='search-free Gray-code fallback'
    lower=3
    while capacity(lower)<q:lower+=1
    return m,{'method':method,'capacity_lower_bound':lower,'exact_switch_minimum':m['n']==lower,
              'note':'Rich-interaction switch minimum; interaction order itself is not minimized.'}


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    sub=parser.add_subparsers(dest='command',required=True)
    c=sub.add_parser('counter');c.add_argument('period',type=int);c.add_argument('--polynomial',action='store_true')
    u=sub.add_parser('unary');u.add_argument('successors');u.add_argument('--minimize',action='store_true',help='Exact unrestricted encoding search; potentially exponential runtime')
    a=sub.add_parser('amplitudes');a.add_argument('table',help='Rows are states; columns are increasing amplitudes')
    r=sub.add_parser('reset');r.add_argument('states',type=int)
    b=sub.add_parser('broom');b.add_argument('leaves',type=int)
    v=sub.add_parser('verify');v.add_argument('file',type=Path)
    for p in (c,u,a,r,b):p.add_argument('--output',type=Path,required=True)
    args=parser.parse_args();metadata={}
    try:
        if args.command=='counter':m,metadata=choose_counter(args.period,args.polynomial)
        elif args.command=='unary':
            f=parse_json(args.successors);validate_map(f)
            if args.minimize:
                info=minimize(f)
                require(info['minimum'] is not None,'A two-cycle is impossible in this model')
                m=table_compile(info['codes'],f,info['minimum']);metadata=info
            else:m=one_hot(f)
        elif args.command=='amplitudes':m=amplitude_compile(parse_json(args.table))
        elif args.command=='reset':
            require(args.states>=2,'Use at least two reset states')
            n=1
            while 1+(n+1)**2//4<args.states:n+=1
            m=reset_machine(n);m['codes']=m['codes'][:args.states];m['f']=[0]*args.states
        elif args.command=='broom':m=broom_machine(args.leaves)
        else:m=json.loads(args.file.read_text())
        verification=check_machine(m)
        if args.command!='verify':
            args.output.parent.mkdir(parents=True,exist_ok=True)
            args.output.write_text(json.dumps(m,indent=2)+'\n')
        print(json.dumps({'n':m['n'],'logical_states':len(m['codes']),
                          'verification':verification,'analysis':metadata},indent=2))
    except (ValueError,KeyError,TypeError,OSError) as exc:
        parser.exit(2,f'error: {exc}\n')
if __name__=='__main__':main()
