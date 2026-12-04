
from pathlib import Path
import subprocess
import sys
root=Path(__file__).resolve().parent
for test in ('run_tests.py','test_processor.py'):
    subprocess.run([sys.executable,str(root/test)],check=True)
print('Both exact suites passed. See results/*.json for scope and counts.')
