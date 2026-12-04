
import argparse
from fractions import Fraction as F
import json
from math import lcm
from pathlib import Path
from verify_integer import run_pulse

ROOT = Path(__file__).resolve().parents[1]

def verify_file(path: Path) -> dict:
    data = json.loads(path.read_text())
    a = list(map(F, data['a']))
    W = [list(map(F, row)) for row in data['W']]
    span = F(data['delta'])
    peaks = list(map(F, data['peaks']))
    codes = data['codes']
    table = data['table']
    n, m, q = len(a), len(codes), len(peaks)
    if not n or not m or not q or len(W) != n or any(len(row) != n for row in W):
        raise ValueError('empty or inconsistent dimensions')
    if len(set(codes)) != m or any(not isinstance(c, int) or c < 0 or c >= 2**n for c in codes):
        raise ValueError('invalid/noninjective codes')
    if len(table) != q or any(len(row) != m or any(not isinstance(t, int) or not 0 <= t < m for t in row) for row in table):
        raise ValueError('invalid transition table')
    if not all(0 < h for h in peaks) or any(x >= y for x, y in zip(peaks, peaks[1:])):
        raise ValueError('nonpositive or unordered peaks')
    scale = lcm(*(v.denominator for v in a + [span] + peaks + [z for row in W for z in row]))
    ai = [int(v * scale) for v in a]
    wi = [[int(v * scale) for v in row] for row in W]
    di = int(span * scale)
    hi = [int(h * scale) for h in peaks]
    count = events_total = max_occupancy = 0
    minimum_margin = None
    for source, initial in enumerate(codes):
        for command, peak in enumerate(hi):
            result, events, margin, occupancy = run_pulse(ai, wi, di, peak, initial)
            if result != codes[table[command][source]]:
                raise AssertionError(('wrong successor', source, command))
            count += 1
            events_total += len(events)
            max_occupancy = max(max_occupancy, occupancy)
            minimum_margin = margin if minimum_margin is None else min(minimum_margin, margin)
    return {'status': 'PASS', 'switches': n, 'states': m, 'commands': q, 'pulses': count,
            'events': events_total, 'minimum_margin': str(F(minimum_margin, scale)),
            'max_occupancy': max_occupancy, 'constructor_used': False}

def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('witness', nargs='?', type=Path, default=ROOT/'results/noncommuting_reset_witness.json')
    args = parser.parse_args()
    try:
        receipt = verify_file(args.witness)
    except (OSError, ValueError, KeyError, TypeError) as exc:
        parser.error(str(exc))
    print(json.dumps(receipt, indent=2))

if __name__ == '__main__':
    main()
