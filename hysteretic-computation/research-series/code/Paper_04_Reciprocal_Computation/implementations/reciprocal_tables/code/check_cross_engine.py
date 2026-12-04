


from fractions import Fraction as F
from pathlib import Path
import json
from reciprocal_multicommand import compile_machine, normalize_to_span, simulate
from inherited_core import waveform
from verify_integer import integer_device, run_pulse

ROOT = Path(__file__).resolve().parents[1]

def main():
    table = [[1, 2, 0], [1, 0, 2], [0, 0, 0]]
    original = compile_machine(table)
    devices = [original, normalize_to_span(original, F(1), F(1, 1000))]
    tested = 0
    event_count = 0
    sample = []
    for label, dev in zip(['native', 'normalized'], devices):
        a, W, delta, peaks, denominator = integer_device(dev)
        for initial, code in enumerate(dev.codes):
            for command, peak in enumerate(dev.peaks):
                out, events = waveform(dev.a, dev.W, dev.delta, code, [F(0), peak, F(0)])
                int_out, int_events, _, _ = run_pulse(a, W, delta, peaks[command], code)
                naive_out, naive_events, _, _ = simulate(dev, code, command)
                expected = dev.codes[table[command][initial]]
                assert out == int_out == naive_out == expected
                assert [(bit, sign, height) for pre, bit, sign, height, post in events] == [
                    (bit, sign, F(height, denominator)) for bit, sign, height in int_events]
                assert [(dev.names[bit], sign, height) for pre, bit, sign, height, post in events] == naive_events
                tested += 1
                event_count += len(events)
                if label == 'native' and initial == 0 and command == 1:
                    sample = [{'switch': dev.names[bit], 'direction': sign, 'field': str(height),
                               'pre_mask': pre, 'post_mask': post}
                              for pre, bit, sign, height, post in events]
    receipt = {'status': 'PASS', 'pulse_cases': tested, 'events': event_count,
               'engines': ['new integer incremental', 'new Fraction direct', 'Nov 29 inherited Fraction'],
               'limitations': 'Exact event replay with two implementations.'}
    (ROOT / 'results/cross_engine.json').write_text(json.dumps(receipt, indent=2) + '\n')
    (ROOT / 'results/example_trace.json').write_text(json.dumps(sample, indent=2) + '\n')
    print('PASS: three engines agree on', tested, 'pulses and', event_count, 'events')

if __name__ == '__main__':
    main()
