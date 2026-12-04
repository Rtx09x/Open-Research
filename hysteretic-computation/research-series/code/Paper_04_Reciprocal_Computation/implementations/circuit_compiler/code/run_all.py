



from __future__ import annotations
import argparse,json,subprocess,sys,time
from pathlib import Path

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--quick',action='store_true');args=p.parse_args()
    root=Path(__file__).resolve().parents[1];scripts=[]
    if not args.quick:scripts.append('run_bridge_tests.py')
    scripts+=['run_composition_tests.py','amplitude_window.py','cell_search.py','resource_precision.py']
    start=time.time()
    for name in scripts:
        print('\n===',name,'===',flush=True)
        subprocess.run([sys.executable,str(root/'code'/name)],check=True,cwd=root)
    result={'status':'PASS','mode':'quick' if args.quick else 'full','scripts':scripts,'seconds':round(time.time()-start,3),
            'qualification':'Exact finite checks and certificates, not a substitute for all-size proof review.'}
    (root/('results/quick_verification.json' if args.quick else 'results/package_verification.json')).write_text(json.dumps(result,indent=2)+'\n')
    print('\nPACKAGE PASS',json.dumps(result),flush=True)
if __name__=='__main__':main()
