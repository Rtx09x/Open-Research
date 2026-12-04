from pathlib import Path
import subprocess,sys,json
ROOT=Path(__file__).resolve().parents[1]
if not __debug__:raise RuntimeError('Run without -O; assertions are required.')
(ROOT/'results').mkdir(exist_ok=True)
commands=[['code/check_structural.py'],['code/check_extended.py'],['code/check_sparse.py'],['code/two_bit_absorption.py','verify']]
results=[]
for cmd in commands:
 subprocess.run([sys.executable]+cmd,cwd=ROOT,check=True)
 results.append({'command':'python '+' '.join(cmd),'status':'PASS'})
(ROOT/'results/replay_receipt.json').write_text(json.dumps({'status':'PASS','checks':results},indent=2))
print('ALL CHECKS PASSED')
