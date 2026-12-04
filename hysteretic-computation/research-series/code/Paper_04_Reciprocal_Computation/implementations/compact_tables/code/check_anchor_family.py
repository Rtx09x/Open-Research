



from __future__ import annotations
import json
import random
from pathlib import Path
from compact_reciprocal import compile_machine
from compile_best import compile_best
from verify_exact import ExactDevice


def main() -> None:
    rng = random.Random(2026120107)
    records = []
    for m, q in [(16, 5), (32, 2), (128, 2)]:
        table = [list(range(1, m)) + [0]]
        table += [[rng.randrange(m) for _ in range(m)] for _ in range(q - 1)]
        device = compile_machine(table)
        engine = ExactDevice(device)
        full = engine.check_all()
        mask, logical = device.codes[0], 0
        stream_events = 0
        for _ in range(m):
            response = engine.pulse(mask, 0)
            logical = table[0][logical]
            mask = response['mask']
            assert mask == device.codes[logical]
            stream_events += response['events']
        assert mask == device.codes[0]
        for _ in range(100):
            command = rng.randrange(q)
            response = engine.pulse(mask, command)
            logical = table[command][logical]
            mask = response['mask']
            assert mask == device.codes[logical]
            stream_events += response['events']
        records.append({'m': m, 'q': q, 'full_table': full,
                        'continuous_pulses': m + 100,
                        'continuous_events': stream_events})
    
    fallback = compile_best([[1, 0]])
    assert fallback.meta['mode'] == 'inherited_one_hot'
    fallback_result = ExactDevice(fallback).check_all()
    trivial = compile_best([[0], [0], [0]])
    assert not trivial.a
    trivial_result = ExactDevice(trivial).check_all()
    result = {'anchor_family': records, 'legacy_fallback': fallback_result,
              'one_state_case': trivial_result, 'status': 'passed',
              'note': 'Additional tests, not included in verification.json totals.'}
    out = Path(__file__).resolve().parents[1] / 'results' / 'anchor_family.json'
    out.write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
