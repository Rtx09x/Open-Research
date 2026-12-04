#!/usr/bin/env python3

import sys,subprocess,json,time,os,argparse
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def main():
 (ROOT/'logs').mkdir(parents=True,exist_ok=True)
 (ROOT/'results').mkdir(parents=True,exist_ok=True)
 ap=argparse.ArgumentParser();ap.add_argument('--core-only',action='store_true');args=ap.parse_args()
 suites=['check_reciprocal_theorems.py','check_degree_two_toggle.py','check_efficient_toggle.py','robust_resources.py','additional_theorems.py','test_robust_limits.py','solver_controls.py'];records=[]
 if args.core_only:suites=suites[:5]
 env=dict(os.environ,OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1');start=time.monotonic()
 for name in suites:
  print('RUN',name,flush=True);t=time.monotonic()
  result=subprocess.run([sys.executable,str(ROOT/'code'/name)],cwd=ROOT,env=env,capture_output=True,text=True,timeout=150)
  (ROOT/'logs'/f'{name}.log').write_text(result.stdout+result.stderr)
  rec={'suite':name,'exit_code':result.returncode,'seconds':time.monotonic()-t};records.append(rec);print(json.dumps(rec),flush=True)
  if result.returncode:
   print(result.stdout,result.stderr);break
 out={'status':'PASS' if len(records)==len(suites) and all(r['exit_code']==0 for r in records) else 'FAIL','suites':records,'seconds':time.monotonic()-start,'core_only':args.core_only,'notes':'Finite tests accompany analytical proofs. UNKNOWN synthesis results are not exclusions. '}
 (ROOT/'results/FINAL_REPLAY.json').write_text(json.dumps(out,indent=2));print(json.dumps(out,indent=2));sys.exit(0 if out['status']=='PASS' else 1)
if __name__=='__main__':main()
