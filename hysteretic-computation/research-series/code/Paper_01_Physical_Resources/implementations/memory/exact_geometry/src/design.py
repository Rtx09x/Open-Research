
from pathlib import Path
import argparse,json
from resources import reset_construct,reset_frontier,independent_machine
from sparse import sparse_unary
from validate_model import validate

def main():
    ap=argparse.ArgumentParser();sp=ap.add_subparsers(dest='command',required=True)
    p=sp.add_parser('reset');p.add_argument('states',type=int);p.add_argument('switches',type=int);p.add_argument('degree',type=int)
    p.add_argument('--output',required=True)
    p=sp.add_parser('sparse-unary');p.add_argument('successors');p.add_argument('--output',required=True)
    p=sp.add_parser('independent');p.add_argument('successors');p.add_argument('--output',required=True)
    p=sp.add_parser('verify');p.add_argument('model')
    a=ap.parse_args()
    try:
        if a.command=='verify':
            m=json.loads(Path(a.model).read_text());print(json.dumps(validate(m),indent=2));return
        if a.command=='reset':m=reset_construct(a.states,a.switches,a.degree)
        elif a.command=='sparse-unary':m=sparse_unary(json.loads(a.successors))
        else:m=independent_machine(json.loads(a.successors))
        result=validate(m);Path(a.output).write_text(json.dumps(m,indent=2))
        print(json.dumps({'file':str(Path(a.output).resolve()),'verification':result},indent=2))
    except (ValueError,KeyError,TypeError,IndexError) as exc:ap.exit(2,f'Error: {exc}\n')
if __name__=='__main__':main()
