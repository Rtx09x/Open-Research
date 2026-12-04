
from pathlib import Path
import subprocess
import sys

root=Path(__file__).resolve().parent
for command in [
    ['reciprocal_unary.py','5'],
    ['reciprocal_acyclic.py','5'],
    ['budget_certificate.py','verify'],
    ['cross_engine_checks.py'],
    ['symbolic_guards.py'],
]:
    print('\n=== '+ ' '.join(command)+' ===',flush=True)
    subprocess.run([sys.executable,str(root/command[0]),*command[1:]],check=True,cwd=root.parent)
print('\nALL REPRODUCTION CHECKS PASSED',flush=True)
