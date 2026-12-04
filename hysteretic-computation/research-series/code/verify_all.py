#!/usr/bin/env python3
"""Run the exact finite replay and certificate suites in this scientific companion."""
from __future__ import annotations
import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
import json
import os
from pathlib import Path
import subprocess
import sys
from threading import Lock
import time

ROOT = Path(__file__).resolve().parent

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--papers', type=int, nargs='+', choices=range(1, 9), default=list(range(1, 9)))
    parser.add_argument('--jobs', type=int, default=3, help='Parallel independent modules; suites sharing a directory are serialized.')
    parser.add_argument('--timeout', type=float, default=1200, help='Seconds per suite; a timeout is not an infeasibility result.')
    args = parser.parse_args()
    if args.jobs < 1 or args.timeout <= 0:
        parser.error('jobs and timeout must be positive')
    if not __debug__:
        parser.error('Do not run with -O: certificate checks use assertions.')
    specs = json.loads((ROOT / 'verification_manifest.json').read_text())
    specs = [x for x in specs if x['paper'] in args.papers]
    locks = {x['directory']: Lock() for x in specs}
    logs = ROOT / 'verification_output'
    logs.mkdir(exist_ok=True)
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1', OPENBLAS_NUM_THREADS='1', OMP_NUM_THREADS='1')
    def run(spec: dict) -> dict:
        with locks[spec['directory']]:
            start = time.monotonic()
            log = logs / (spec['name'] + '.txt')
            try:
                with log.open('w', encoding='utf-8') as f:
                    proc = subprocess.run([sys.executable, *spec['arguments']], cwd=ROOT/spec['directory'], env=env, stdout=f, stderr=subprocess.STDOUT, timeout=args.timeout)
                code = proc.returncode
                status = 'PASS' if code == 0 else 'FAIL'
            except subprocess.TimeoutExpired:
                code, status = None, 'TIMEOUT'
            except OSError as exc:
                log.write_text(str(exc), encoding='utf-8')
                code, status = None, 'ERROR'
            return dict(suite=spec['name'], paper=spec['paper'], directory=spec['directory'], command=[sys.executable, *spec['arguments']], status=status, exit_code=code, seconds=round(time.monotonic()-start,3), log=log.relative_to(ROOT).as_posix())
    records=[]
    with ThreadPoolExecutor(max_workers=args.jobs) as executor:
        for future in as_completed([executor.submit(run,s) for s in specs]):
            record=future.result();records.append(record)
            print(record['status'], record['suite'], flush=True)
    report=dict(status='PASS' if all(r['status']=='PASS' for r in records) else 'FAIL', suite_count=len(records), suites=sorted(records,key=lambda x:x['suite']))
    (logs/'summary.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
    print(report['status'], f"({len(records)} suites)")
    return 0 if report['status']=='PASS' else 1

if __name__=='__main__':
    raise SystemExit(main())
