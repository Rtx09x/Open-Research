
from compact_reciprocal import compile_machine,Device,validate,save

def compile_best(table):
    table=validate(table);new=compile_machine(table);m=len(table[0]);q=len(table)
    old_size=m*q+3*m+2*q+2
    if len(new.a)<=old_size:return new
    from table_reference import compile_machine as old_compile
    old=old_compile(table)
    W=[{j:v for j,v in enumerate(row) if v} for row in old.W]
    return Device(table,old.names,old.a,W,old.delta,old.peaks,old.codes,
          {'m':m,'q':q,'mode':'inherited_one_hot','construction':'reciprocal table compiler'})

if __name__=='__main__':
    import argparse,json
    from pathlib import Path
    from verify_exact import ExactDevice
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('table');p.add_argument('output');p.add_argument('--verify',action='store_true')
    args=p.parse_args();d=compile_best(json.loads(Path(args.table).read_text()));save(d,args.output)
    result={'switches':len(d.a),'construction':d.meta['mode'],'output':args.output,'global_minimum_claim':False}
    if args.verify:result['verification']=ExactDevice(d).check_all()
    print(json.dumps(result,indent=2))
