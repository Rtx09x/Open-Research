#!/usr/bin/env python3


from pathlib import Path
import argparse,contextlib,sys,time,json,runpy,traceback,hashlib
if not __debug__:raise RuntimeError('Assertions must be enabled; do not use -O.')
ROOT=Path(__file__).resolve().parents[1]
commands=[['test_compilers.py'],['test_unary.py','small'],['test_unary.py','medium'],['test_unary.py','large'],['robust_controls.py'],['autonomous_reciprocal_checks.py'],['avalanche_checks.py'],['negative_and_noise_controls.py'],['test_autonomous_synth.py']]
p=argparse.ArgumentParser();p.add_argument('--resume',action='store_true');p.add_argument('--max-suites',type=int);args=p.parse_args()
if args.max_suites is not None and args.max_suites<1:p.error('--max-suites must be positive')
(ROOT/'results').mkdir(exist_ok=True);(ROOT/'logs').mkdir(exist_ok=True)
fingerprint={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted((ROOT/'code').glob('*.py'))}
receipt=ROOT/'results/REPLAY_STATUS.json';records=[]
if args.resume:
    prior=json.loads(receipt.read_text())
    if prior.get('source_sha256')!=fingerprint:raise RuntimeError('Source changed or old receipt has no hash; start a fresh replay.')
    records=prior['completed']
    if [r['command'] for r in records]!=commands[:len(records)] or any(r['returncode']!=0 for r in records):raise RuntimeError('Invalid completed-suite prefix.')
def save(status):
    receipt.write_text(json.dumps({'source_sha256':fingerprint,'completed':records,'all_completed':len(records)==len(commands) and status=='PASS','status':status},indent=2))
class Tee:
    def __init__(self,*files):self.files=files
    def write(self,s):
        for f in self.files:f.write(s)
        return len(s)
    def flush(self):
        for f in self.files:f.flush()
start_index=len(records);todo=commands[start_index:]
if args.max_suites is not None:todo=todo[:args.max_suites]
save('RUNNING')
for cmd in todo:
    start=time.monotonic();print('RUN',' '.join(cmd),flush=True);name='_'.join(x.replace('.py','') for x in cmd);error=None
    with (ROOT/'logs'/f'{name}.log').open('w') as log:
        tee=Tee(sys.stdout,log);oldargv=sys.argv;sys.argv=[str(ROOT/'code'/cmd[0]),*cmd[1:]]
        try:
            with contextlib.redirect_stdout(tee),contextlib.redirect_stderr(tee):runpy.run_path(sys.argv[0],run_name='__main__')
        except BaseException as exc:error=exc;traceback.print_exc(file=log)
        finally:sys.argv=oldargv
    records.append({'command':cmd,'returncode':0 if error is None else 1,'seconds':time.monotonic()-start})
    save('RUNNING' if error is None else 'FAILED')
    if error is not None:raise error
if len(records)==len(commands):save('PASS');print('ALL NINE SUITES COMPLETED: PASS',flush=True)
else:save('PAUSED');print(f'PAUSED after {len(records)} completed suites; resume with --resume.',flush=True)
