
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent

def main():
    (ROOT / 'results').mkdir(exist_ok=True)
    for filename in ['run_verification.py', 'check_extensions.py', 'check_cross_engine.py', 'verify_witness.py']:
        print('\n===', filename, '===', flush=True)
        subprocess.run([sys.executable, str(HERE / filename)], cwd=ROOT, check=True)
    print('\nALL NEW-CONSTRUCTION CHECKS PASSED', flush=True)

if __name__ == '__main__':
    main()
