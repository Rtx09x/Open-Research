
from fractions import Fraction
from math import lcm

from pair_clock import compile_machine
from pair_clock_audit import check_pair_clock


def integer_machine(levels, sizes, upward, downward):
    levels = list(map(Fraction, levels))
    span, biases, rows, states = compile_machine(levels, sizes, upward, downward)
    values = [*levels, span, *biases, *(c for row in rows for c in row.values())]
    scale = lcm(*(c.denominator for c in values))
    return {
        "span": int(scale * span),
        "levels": [int(scale * value) for value in levels],
        "rows": [(int(scale * bias), {1 << j: int(scale * value) for j, value in row.items()})
                 for bias, row in zip(biases, rows)],
        "canonical": [[sum(1 << bit for bit in state) for state in layer] for layer in states],
    }


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("The event simulator requires assertions")
    check_pair_clock.compile_graph = integer_machine
    check_pair_clock.run()
