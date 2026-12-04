#!/usr/bin/env python3


from fractions import Fraction as Q

from check_waveform_witness import verify


def runtime(peaks, traces, slew=Q(1), delay=Q(1)):
    return max(2 * peaks[i % len(peaks)] / slew + delay * sum(map(len, trace))
               for i, trace in enumerate(traces))


def fixed_encoding_fixture(short_peak):
    n = 4
    span = Q(2)
    unused_lower = -Q(1, 2)
    short_rise = short_peak / 2
    long_rise = (short_peak + 1) / 2
    first_fall = short_peak / 3
    second_fall = short_peak / 4
    last_fall = short_peak / 5
    assigned = {
        (2, 3): short_rise - span,
        (3, 7): long_rise - span,
        (1, 5): first_fall,
        (0, 4): second_fall,
        (2, 0): last_fall,
    }
    biases = []
    terms = []
    for bit in range(n):
        monomials = {}
        for context in range(1 << n):
            if context & (1 << bit):
                continue
            value = assigned.get((bit, context), unused_lower)
            monomials[context] = value - sum(coefficient for support, coefficient in monomials.items()
                                            if support & context == support)
        biases.append(monomials[0])
        terms.extend([bit, support, coefficient] for support, coefficient in monomials.items()
                     if support and coefficient)

    traces = [
        [[], []], [[], []],
        [[[2, short_rise]], [[1, first_fall], [0, second_fall], [2, last_fall]]],
        [[[2, short_rise], [3, long_rise]], []],
        [[], []], [[], []],
    ]
    problem = {"table": [[0, 0], [0, 2], [2, 2]], "waveforms": [[0, short_peak, 0], [0, 1, 0]]}
    witness = {"n": n, "span": span, "encoding": [0, 3, 15],
               "biases": biases, "terms": terms, "traces": traces}
    result = verify(problem, witness, switches=4, flips=3)
    assert result["recorded_traces_checked"]
    assert result["events_replayed"] == 6
    assert result["resources"]["flips"] == 3
    return runtime([short_peak, Q(1)], traces)


def main():
    simple = {"table": [[0, 1], [1, 1]], "waveforms": [[0, Q(1, 2), 0], [0, 1, 0]]}
    traces = [[[], []], [[[0, Q(3, 4)]], []], [[], []], [[], []]]
    witness = {"n": 1, "span": 1, "encoding": [0, 1], "biases": [-Q(1, 4)],
               "terms": [], "traces": traces}
    simple_result = verify(simple, witness, switches=1, flips=1, degree=0, terms=0)
    assert simple_result["events_replayed"] == 1
    assert runtime([Q(1, 2), Q(1)], traces) == 3
    print("One-switch table attains the hand lower bound (n,B,r,h,b,T)=(1,1,0,0,1,3).")

    count = 0
    for b in range(1, 7):
        residues = range(1, 2 ** b)
        times = [fixed_encoding_fixture(Q(numerator, 2 ** b)) for numerator in residues]
        assert times == [4 + Q(numerator, 2 ** (b - 1)) for numerator in residues]
        assert min(times) == 4 + Q(1, 2 ** (b - 1))
        count += len(times)
    assert count == 120
    print(f"All {count} dyadic placements through b=6 attain the fixed-encoding hand bound.")
    print("Fixed-encoding grid minima equal 4+2^(1-b), with infimum 4 unattained.")


if __name__ == "__main__":
    main()
