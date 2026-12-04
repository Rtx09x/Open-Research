#!/usr/bin/env python3


from fractions import Fraction

from check_waveform_witness import Rejected, verify


def problem(peaks, table):
    return {"waveforms": [[0, peak, 0] for peak in peaks], "table": table}


def scale_device(witness, factor):
    def scale(value):
        return factor * Fraction(value)

    return {
        **witness,
        "span": scale(witness["span"]),
        "biases": [scale(value) for value in witness["biases"]],
        "terms": [[target, mask, scale(value)] for target, mask, value in witness["terms"]],
        "traces": [
            [[[bit, scale(field)] for bit, field in leg] for leg in pulse]
            for pulse in witness["traces"]
        ],
    }


def round_peak_grid(peaks, verified_margin):
    if len(peaks) == 1:
        return 0, peaks
    smallest_gap = min(right - left for left, right in zip((0, *peaks), peaks))
    tolerance = min(smallest_gap, verified_margin) / 3
    bits = 0
    while Fraction(1, 2**bits) >= tolerance:
        bits += 1
    denominator = 2**bits
    return bits, tuple(Fraction(int(peak * denominator), denominator) for peak in peaks)


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def check_interacting():
    short_rise = [[1, "1/10"], [0, "1/5"]]
    template = {
        "n": 3,
        "encoding": [0, 1],
        "span": 2,
        "biases": ["-3/4", "-19/10", "1/20"],
        "terms": [
            [0, 2, "-21/20"], [0, 6, "12/5"],
            [1, 1, "41/20"], [1, 4, "11/5"], [1, 5, "-31/10"],
            [2, 1, "-4/5"], [2, 2, "-4/5"], [2, 3, "3/10"],
        ],
        "traces": [
            [short_rise, [[1, "3/20"]]],
            [short_rise + [[2, "3/4"]], [[0, "3/5"], [1, "3/10"], [2, "1/20"]]],
            [[], []],
            [[], []],
        ],
        "resources": [3, 3, 2, 8],
    }
    table = [[1, 0], [1, 1]]
    original_peaks = (Fraction(21, 5), Fraction(7))
    original = scale_device(template, 7)
    start = verify(problem(original_peaks, table), original)
    scale = 1 / original_peaks[-1]
    normalized_peaks = tuple(peak * scale for peak in original_peaks)
    normalized = scale_device(original, scale)
    exact = verify(problem(normalized_peaks, table), normalized)

    bits, rounded = round_peak_grid(normalized_peaks, Fraction(exact["minimum_strict_margin"]))
    dyadic = verify(problem(rounded, table), normalized)
    one_bit = verify(problem((Fraction(1, 2), 1), table), normalized)
    for report in (start, exact, dyadic, one_bit):
        require(report["recorded_traces_checked"] and report["events_replayed"] == 9,
                "all nine expected events must replay in order")
    require(rounded != normalized_peaks and rounded[-1] == 1,
            "the test must actually change the short peak and preserve full scale")
    require(0 < rounded[0] < rounded[1] and all((peak * 2**bits).denominator == 1 for peak in rounded),
            "rounding must produce distinct positive grid levels")
    try:
        verify(problem((Fraction(3, 4), 1), table), normalized)
    except Rejected as exc:
        require("endpoint is not strictly stable" in str(exc),
                "the exact event threshold should be rejected as a strict peak")
    else:
        raise RuntimeError("a command peak equal to the next trigger was accepted")
    print(f"Interacting control verified at {original_peaks}, {normalized_peaks}, {rounded} "
          f"(margin cutoff b={bits}), and (1/2, 1) (b=1). Peak at the next trigger rejected.")


def check_complete_frontier():
    peaks = (Fraction(1, 2), Fraction(1))
    table = [[0, 1], [1, 1]]
    relay = {
        "n": 1,
        "encoding": [0, 1],
        "span": 1,
        "biases": ["-1/4"],
        "terms": [],
        "traces": [[[], []], [[[0, "3/4"]], []], [[], []], [[], []]],
        "resources": [1, 1, 0, 0],
    }
    report = verify(problem(peaks, table), relay)
    require(report["events_replayed"] == 1 and report["recorded_traces_checked"],
            "one-bit frontier witness must reset one source in one event")
    print("Autonomous control attained the componentwise lower bound (1, 1, 0, 0, 1).")

    empty = {"n": 0, "encoding": [0], "span": 1, "biases": [], "terms": []}
    report = verify(problem((1,), [[0]]), empty)
    require(report["events_replayed"] == 0 and round_peak_grid((1,), None) == (0, (1,)),
            "the non-switching single command must admit the zero-bit grid")


if __name__ == "__main__":
    check_interacting()
    check_complete_frontier()
