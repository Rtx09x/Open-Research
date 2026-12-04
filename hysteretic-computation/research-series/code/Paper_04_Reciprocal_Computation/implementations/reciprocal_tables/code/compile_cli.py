
import argparse
from fractions import Fraction
import json
from pathlib import Path
from reciprocal_multicommand import compile_machine, normalize_to_span, save
from verify_integer import verify

def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('table', type=Path, help='JSON array: table[command][state] = next state (zero-based)')
    parser.add_argument('output', type=Path, help='output witness JSON file')
    parser.add_argument('--span', type=Fraction, help='optional positive common span, such as 1 or 1/10')
    parser.add_argument('--headroom', type=Fraction, default=Fraction(1, 10), help='relative amplitude headroom when --span is used; default 1/10')
    parser.add_argument('--verify', action='store_true', help='replay all table transitions with exact integer arithmetic')
    args = parser.parse_args()
    try:
        table = json.loads(args.table.read_text())
        dev = compile_machine(table)
        if args.span is not None:
            dev = normalize_to_span(dev, args.span, args.headroom)
        receipt = verify(dev) if args.verify else {'switches': len(dev.a), 'verified': False}
        args.output.parent.mkdir(parents=True, exist_ok=True)
        save(dev, args.output)
    except (OSError, ValueError, TypeError) as exc:
        parser.error(str(exc))
    print(json.dumps({'witness': str(args.output), **receipt}, indent=2))

if __name__ == '__main__':
    main()
