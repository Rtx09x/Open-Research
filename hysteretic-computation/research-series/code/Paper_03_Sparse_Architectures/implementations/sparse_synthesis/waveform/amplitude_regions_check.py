
from fractions import Fraction as F


def run(levels, width, rows, encode):
    commands = ("id", "set_a", "set_a", "set_ab", "id", "clear_b", "clear_b", "clear_ab")
    masks = {encode(a, b): (a, b) for a in range(2) for b in range(2)}
    traces = flips = worst_leg = 0
    for state, (a, b) in masks.items():
        for command, peak in zip(commands, levels):
            conf = state
            current = F(0)
            for end in (peak, F(0)):
                rising = end > current
                events_on_leg = 0
                while True:
                    up, down = [], []
                    for i, (bias, couplings) in enumerate(rows):
                        level = bias + sum(c for bit, c in couplings.items() if conf & (1 << bit))
                        if conf & (1 << i):
                            down.append((level-width, i))
                        else:
                            up.append((level, i))
                    assert all(level < current for level, i in down)
                    assert all(level > current for level, i in up)
                    events = sorted(up if rising else down, reverse=not rising)
                    if not events or (events[0][0] > end if rising else events[0][0] < end):
                        current = end
                        worst_leg = max(worst_leg, events_on_leg)
                        break
                    level, bit = events[0]
                    assert level != end and all(other != level for other, j in events[1:])
                    conf ^= 1 << bit
                    current = level
                    flips += 1
                    events_on_leg += 1
            a_out = 1 if command in ("set_a", "set_ab") else 0 if command == "clear_ab" else a
            b_out = 1 if command == "set_ab" else 0 if command in ("clear_ab", "clear_b") else b
            assert conf == encode(a_out, b_out)
            traces += 1
    return traces, flips, worst_leg


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Use an interpreter with assertions enabled")
    print("two switches", run([1, 2, 4, 5, -1, -2, -4, -5], 6,
                              [(F("1.5"), {}), (F("4.5"), {})], lambda a, b: a + 2*b))
    print("three switches", run([1, 2, 9, 10, -1, -2, -4, -5], 11,
                                [(F("1.4"), {1:F("5.1")}), (F("6.3"), {0:F("-4.7")}),
                                 (F("9.5"), {})], lambda a, b: 3*a + 4*b))
    for shift in (F(0), F(1, 8), F(1, 4)):
        levels = [1, 2, 6-shift, 7, -1, -2, -4, -5]
        three = [(F("1.4"), {1: F("2.1")}), (F("3.3"), {0: F("-1.7")}), (F("6.5"), {})]
        print("separated levels", shift, run(levels, 8, three, lambda a, b: 3*a+4*b))
        if shift:
            width = 7-shift/2
            two = [(2-shift/4, {}), (6-3*shift/4, {})]
            print("two-switch side", shift, run(levels, width, two, lambda a, b: a+2*b))

    for width, heights in [(11, [1,2,9,10]), (8, [1,2,6,7])]:
        rows = [(F(-2), {1: F(width+3)}), (width-F("4.5"), {0: F(6)-width}),
                (width-F("1.5"), {})]
        result = run([*heights, -1, -2, -4, -5], width, rows,
                     lambda a, b: (2 if a else 1)+4*b)
        assert result == (32, 24, 2), result
        print("joint optimum", width, result)
