
from pathlib import Path
import argparse,subprocess,sys,json,time,hashlib
ROOT=Path(__file__).resolve().parents[1]

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--synthesize',action='store_true');args=ap.parse_args()
    scripts=(['synthesize.py'] if args.synthesize else [])+['run_tests.py','check_workspace.py','check_saved_witnesses.py']
    statuses=[];start=time.time()
    for name in scripts:
        print('===',name,'===',flush=True)
        proc=subprocess.run([sys.executable,str(ROOT/'code'/name)],cwd=ROOT,capture_output=True,text=True)
        log=ROOT/'results'/(name.replace('.py','')+'.log');log.write_text(proc.stdout+proc.stderr)
        print((proc.stdout+proc.stderr)[-2500:],flush=True)
        statuses.append({'script':name,'return_code':proc.returncode,'log':str(log.relative_to(ROOT))})
    result={'status':'PASS' if all(x['return_code']==0 for x in statuses) else 'FAIL','checks':statuses,'seconds':round(time.time()-start,3),'code_sha256':{p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted((ROOT/'code').glob('*.py'))},'qualification':'Finite computational checks only. Solver UNSAT statuses are not independently certified; UNKNOWN is not impossibility.'}
    (ROOT/'results/RUN_STATUS.json').write_text(json.dumps(result,indent=2)+'\n')
    print('OVERALL',result['status'],flush=True)
    if result['status']!='PASS':raise SystemExit(1)
if __name__=='__main__':main()
