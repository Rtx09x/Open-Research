"""Certify the contour bounds for a modified population at coefficient 3.64684."""

from flint import arb, ctx


ctx.prec = 144
LENGTH_COEFFICIENT = arb("3.64684")
EXTRA_FRACTION = arb("0.00015")
GAP_RATE = LENGTH_COEFFICIENT * (1 - EXTRA_FRACTION) ** 2 / 2
RATES = tuple(arb(rate) for rate in ("0.0004484", "0.0005893", "0.0002736"))
CORE = 4 - 2 * GAP_RATE - 4 * EXTRA_FRACTION + 2 * sum(RATES) + arb("0.000001")
OFFSETS = tuple(arb(offset) for offset in ("0.0018854", "0.0040257", "0.0006642"))
DUMMY_ROOTS = tuple((CORE - offset) ** 2 for offset in OFFSETS)
HEIGHT = arb("0.32204")
RIGHT_EDGES = (arb("1.01"), arb("1.03"))
CORE_UPPER = arb("-1.023932")
CONTOUR_LOWER = arb("-1.023920")
CORRECTION_RATE = arb("1.023926")
DUMMY_CLIP = arb("1e-8")
POPULATION_CLIP = arb("0.001")
ONSET = 70_000_000


def x_log_x(value):
    if value > 0:
        return value * value.log()
    # The exact argument is nonnegative on a real core cell.
    bound = value.abs_upper()
    if not 0 < bound < arb(1) / 3:
        return arb.nan()
    return arb(0, -bound * bound.log())


def potential(x, y, segment):
    def z_log_z_realpart(real):
        if segment == "core":
            return x_log_x(real)
        if segment == "top":
            angle = arb.pi() / 2 - (real / y).atan()
        elif real > 0:
            angle = (y / real).atan()
        else:
            assert real < 0
            angle = arb.pi() - (y / -real).atan()
        return real * (real**2 + y**2).log() / 2 - y * angle

    def j(length):
        return z_log_z_realpart(length + x) + z_log_z_realpart(length - x)

    finite_modulus_squared = ((1 - x) ** 2 + y**2) * ((1 + x) ** 2 + y**2)
    value = (
        2 * j(arb(1))
        - j(CORE) / 2
        - 2
        + CORE
        + arb.pi() * y / 2
        - GAP_RATE * finite_modulus_squared.log() / 2
    )
    for node, rate in zip(DUMMY_ROOTS, RATES):
        if segment == "core":
            value += rate * max(DUMMY_CLIP.upper(), (x**2 - node).abs_upper()).log()
        else:
            modulus_squared = (x**2 - y**2 - node) ** 2 + (2 * x * y) ** 2
            value += rate * modulus_squared.log() / 2
    if segment == "core":
        return value - 2 * EXTRA_FRACTION * (x**2 + HEIGHT**2).log()
    # The population log has a zero on the top at x=0. Its upper enclosure,
    # which is all the lower bound on the potential needs, is finite there.
    population_modulus_squared = (x**2 - y**2 + HEIGHT**2) ** 2 + (2 * x * y) ** 2
    clip_squared_upper = (POPULATION_CLIP**2).upper()
    return value - EXTRA_FRACTION * max(clip_squared_upper, population_modulus_squared.abs_upper()).log()


def certify(label, evaluate, threshold, upper=False):
    pending = [(0, 0)]
    cells = 0
    deepest = 0
    while pending:
        index, depth = pending.pop()
        position = arb(2 * index + 1, 1) / 2 ** (depth + 1)
        value = evaluate(position)
        passed = value < threshold if upper else value > threshold
        if passed:
            cells += 1
            deepest = max(deepest, depth)
        else:
            assert depth < 32, (label, index, depth, value)
            pending.extend(((2 * index, depth + 1), (2 * index + 1, depth + 1)))
    print(f"{label}: {cells} cells, maximum depth {deepest}")


def certify_onset():
    radius = arb(ONSET)
    max_modulus_squared = RIGHT_EDGES[-1] ** 2 + HEIGHT**2
    assert max_modulus_squared < arb(6) / 5
    assert max_modulus_squared.sqrt() < arb(11) / 10
    assert 2 * max_modulus_squared / HEIGHT < 8
    assert 3 * (2 * arb(100).log() + 3 * arb(300).log()) < 80
    assert arb(5).log() + 2 * arb(3).log() + arb(1) / 6 < 5
    assert CORE < arb("0.36")
    assert RIGHT_EDGES[0] > 1 + 1 / radius
    assert RIGHT_EDGES[0] ** 2 - 1 > arb(1) / 50
    assert HEIGHT**2 > arb(1) / 50
    assert arb("1.02") ** 2 - RIGHT_EDGES[0] ** 2 > arb(1) / 50
    assert RIGHT_EDGES[-1] ** 2 - arb("1.02") ** 2 > arb(1) / 50
    assert 2 * max_modulus_squared.sqrt() * (2 * RIGHT_EDGES[-1] + 2 * HEIGHT) < 6
    assert HEIGHT**2 > arb(-3).exp()
    assert RIGHT_EDGES[0] ** 2 - CORE**2 > arb(-3).exp()
    assert max_modulus_squared + CORE**2 < arb(3).exp()

    # The population log is bounded below on the real core and from above on
    # the contour, where the clipped reference modulus lies in [0.001, 2].
    assert CORE**2 + HEIGHT**2 < 1
    assert EXTRA_FRACTION / HEIGHT < 1
    assert -POPULATION_CLIP.log() < 7
    assert max_modulus_squared + HEIGHT**2 < 2
    assert 2 * EXTRA_FRACTION * arb("1.2") / POPULATION_CLIP < 1
    assert arb("1.1") + 1 / (4 * radius) < arb("1.2")
    core_error = 15 * (2 * radius).log() + 6 - 6 * DUMMY_CLIP.log() + 1
    contour_error = 116 + 4 * (5 * radius).log() + 18 + 15
    core_gap = (-CORE_UPPER - CORRECTION_RATE) * radius - core_error - arb(2).log()
    contour_gap = (CORRECTION_RATE + CONTOUR_LOWER) * radius - contour_error - arb(120).log()
    assert core_gap > 0 and contour_gap > 0
    assert -CORE_UPPER - CORRECTION_RATE > 15 / radius
    assert CORRECTION_RATE + CONTOUR_LOWER > 4 / radius

    degree_slack = GAP_RATE - 2 + 2 * EXTRA_FRACTION + CORE / 2 - sum(RATES)
    assert degree_slack * radius >= arb("8.5")
    assert (GAP_RATE - 1) * radius > 4
    assert GAP_RATE < 2 * (1 - EXTRA_FRACTION)
    assert CORRECTION_RATE * radius > arb(2).log()
    assert (1 + arb("1.5") / radius) ** 2 + HEIGHT**2 < 2
    assert EXTRA_FRACTION * arb(4).log() < 1
    assert (arb(3) / radius).log() < -5
    assert sum(RATES) * (1 - CORE**2).log() > -1
    assert radius > 4 * radius.log()
    print(f"t >= {ONSET:,}: core and contour margins > "
          f"{float(core_gap.lower()):.4f} and {float(contour_gap.lower()):.4f}")


def main():
    assert 0 < CORE < 1
    assert 1 < GAP_RATE / (1 - EXTRA_FRACTION) < 2
    assert 1 - CORE / 2 + sum(RATES) < GAP_RATE - 1 + 2 * EXTRA_FRACTION
    assert all(0 < node < CORE**2 for node in DUMMY_ROOTS)
    assert CORE_UPPER < -CORRECTION_RATE < CONTOUR_LOWER
    certify("core", lambda u: potential(CORE * u, arb(0), "core"), CORE_UPPER, upper=True)
    certify("top", lambda u: potential(RIGHT_EDGES[-1] * u, HEIGHT, "top"), CONTOUR_LOWER)
    for i, length in enumerate(RIGHT_EDGES):
        certify(f"right-{i}", lambda u: potential(length, HEIGHT * u, "right"), CONTOUR_LOWER)
    print("Certified population-shaped length coefficient 3.64684 with potential gap > 0.000012.")
    certify_onset()


if __name__ == "__main__":
    main()
