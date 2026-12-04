#!/usr/bin/env python3
"""Build selected manuscripts and technical supplements with their supplied LaTeX sources."""
from __future__ import annotations
import argparse
from pathlib import Path
import shutil
import subprocess
import sys

ROOT = Path(__file__).resolve().parent

def executable(name: str, fallback: str | None = None) -> str:
    path = shutil.which(name)
    if path:
        return path
    if fallback:
        path = shutil.which(fallback)
        if path:
            return path
    raise RuntimeError(f'Required executable not found: {name}')

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--papers', type=int, nargs='+', choices=range(1, 9), default=list(range(1, 9)))
    parser.add_argument('--main-only', action='store_true')
    parser.add_argument('--supplements-only', action='store_true')
    args = parser.parse_args()
    if args.main_only and args.supplements_only:
        parser.error('Choose at most one of --main-only and --supplements-only.')
    logs = ROOT / 'build_output'
    logs.mkdir(exist_ok=True)
    try:
        pdf = executable('pdflatex') if not args.supplements_only else None
        bib = executable('bibtex', 'bibtex.original') if not args.supplements_only else None
        lua = executable('lualatex') if not args.main_only else None
        for number in args.papers:
            matches = sorted(ROOT.glob(f'Paper_{number:02d}_*'))
            if len(matches) != 1:
                raise RuntimeError(f'Expected one directory for paper {number}, found {len(matches)}.')
            folder = matches[0]
            commands: list[list[str]] = []
            if not args.supplements_only:
                latex = [pdf, '-interaction=nonstopmode', '-halt-on-error', 'main.tex']
                commands.extend([latex, [bib, 'main'], latex, latex])
            if not args.main_only:
                latex = [lua, '-interaction=nonstopmode', '-halt-on-error', 'supplement.tex']
                commands.extend([latex, latex])
            with (logs / f'{folder.name}.txt').open('w', encoding='utf-8') as log:
                for command in commands:
                    log.write('$ ' + ' '.join(command) + '\n')
                    log.flush()
                    result = subprocess.run(command, cwd=folder, stdout=log, stderr=subprocess.STDOUT)
                    if result.returncode:
                        raise RuntimeError(f'Build failed for {folder.name}; see build_output/{folder.name}.txt')
            print(f'Built {folder.name}', flush=True)
    except (RuntimeError, OSError) as exc:
        print(str(exc), file=sys.stderr)
        return 1
    return 0

if __name__ == '__main__':
    raise SystemExit(main())
