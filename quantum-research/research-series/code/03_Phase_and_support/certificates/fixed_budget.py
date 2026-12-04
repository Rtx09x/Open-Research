#!/usr/bin/env python3
"""Certify the reflected b=2 phase construction using python-flint Arb balls."""

from fractions import Fraction

from flint import arb, ctx


T = 400
GAP = 2 * T - 1
RADIUS = "0.0000001"
CENTERS = (("0.32561301", "0.35318944"), ("0.33488663", "0.36594365"))


def enclose(value):
    return arb(value.numerator) / value.denominator


def cubic_step(value):
    value = min(Fraction(1), max(Fraction(0), value))
    return value ** 2 * (3 - 2 * value)


def nodes():
    binomial_ratio = arb(1)
    denominators = [(GAP * T + index) ** 2 for index in range(1, GAP)]
    for offset in range(T + 1):
        if offset:
            binomial_ratio = binomial_ratio * (T - offset + 1) / (T + offset)
        ladder_ratio = arb(1)
        offset_square = (GAP * offset) ** 2
        for denominator in denominators:
            ladder_ratio *= arb(denominator - offset_square) / denominator
        mass = (2 if offset else 1) * binomial_ratio * ladder_ratio.sqrt()
        x = Fraction(offset, 20)
        bump = cubic_step((x - Fraction(2, 5)) / Fraction(3, 25))
        bump *= cubic_step((Fraction(6, 5) - x) / Fraction(1, 4))
        yield offset, enclose(x), mass, enclose(bump)


def phase(location, bump, center, height):
    halfwidth = arb(9) / 100
    ramp_coordinate = (location - center + halfwidth) / (2 * halfwidth)
    if ramp_coordinate < 0:
        ramp, center_derivative = arb(0), arb(0)
    elif ramp_coordinate > 1:
        ramp, center_derivative = arb(1), arb(0)
    else:
        assert 0 < ramp_coordinate < 1
        ramp = ramp_coordinate ** 2 * (3 - 2 * ramp_coordinate)
        center_derivative = -arb.pi() * 6 * ramp_coordinate * (1 - ramp_coordinate) / (2 * halfwidth)
    return arb.pi() * ramp + height * bump, (center_derivative, bump)


def moment(data, parameters):
    values = [arb(0), arb(0)]
    jacobian = [[arb(0), arb(0)], [arb(0), arb(0)]]
    for _, location, mass, bump in data:
        angle, gradient = phase(location, bump, *parameters)
        sine, cosine = mass * angle.sin(), mass * angle.cos()
        values[0] += cosine
        values[1] += sine
        for parameter in range(2):
            jacobian[0][parameter] -= sine * gradient[parameter]
            jacobian[1][parameter] += cosine * gradient[parameter]
    return values, jacobian


def certify(data, coordinates):
    center = [arb(value) for value in coordinates]
    box = [arb(value, RADIUS) for value in coordinates]
    radius = arb(RADIUS)
    values, derivative_at_center = moment(data, center)
    _, derivative_at_box = moment(data, box)

    (a, b), (c, d) = derivative_at_center
    determinant = a * d - b * c
    assert not determinant.contains(0)
    # Each midpoint is an exact dyadic, after using Arb to find an inverse.
    preconditioner = [[(entry / determinant).mid() for entry in row] for row in ((d, -b), (-c, a))]
    displacements = [abs(sum(entry * value for entry, value in zip(row, values))) for row in preconditioner]
    row_sums = [
        sum(abs(int(row == column) - sum(
            preconditioner[row][index] * derivative_at_box[index][column] for index in range(2)
        )) for column in range(2))
        for row in range(2)
    ]
    # One common bound on the infinity-norm derivative of x -> x - R F(x).
    contraction = arb(1) / 1000
    assert all(row_sum < contraction for row_sum in row_sums)
    assert all(displacement + contraction * radius < radius for displacement in displacements)
    # The same norm bound at the center makes R * DF invertible, so R is invertible.
    print("displacement bounds", displacements)
    print("contraction row bounds", row_sums)
    return box


def check():
    ctx.prec = 128
    data = list(nodes())
    boxes = [certify(data[parity::2], center) for parity, center in enumerate(CENTERS)]
    angles = [phase(location, bump, *boxes[offset % 2])[0] for offset, location, _, bump in data]
    differences = [abs(right - left) for left, right in zip(angles, angles[1:])]
    # Strictly shorter than pi makes each real difference the principal arc length.
    assert all(difference < arb.pi() for difference in differences)
    variation_in_pi = 2 * sum(differences) / arb.pi()
    assert arb(25308) / 10000 < variation_in_pi < arb(2531) / 1000
    print("total variation divided by pi", variation_in_pi)


if __name__ == "__main__":
    check()
