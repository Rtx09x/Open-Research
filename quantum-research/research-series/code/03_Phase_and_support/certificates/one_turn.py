#!/usr/bin/env python3
"""Exact finite controls for the phase-budget bound and its AAB equality family."""

from fractions import Fraction
from math import comb, factorial, prod


def falling(value, order):
    return prod(value - step for step in range(order))


def barycentric_masses(rows):
    return [
        Fraction(1, prod(abs(row - other) for other in rows if other != row))
        for row in rows
    ]


def edge_square(length, gap, rows, masses, edge):
    lower = rows[edge]
    return (
        masses[edge] * masses[edge + 1]
        * falling(length - lower, gap) * falling(lower + gap, gap)
    )


def check(errors):
    distance = 2 * errors + 1
    gap = distance - 1
    length = distance * gap
    rows = [index * gap for index in range(distance + 1)]
    masses = barycentric_masses(rows)
    assert all(mass == masses[0] * comb(distance, index) for index, mass in enumerate(masses))
    central_orientation = [
        edge_square(length, gap, rows, masses, edge)
        for edge in range(errors % 2, distance, 2)
    ]
    assert central_orientation == central_orientation[::-1]
    assert len(central_orientation) % 2 == 1 and all(central_orientation)

    length += 1
    left = [index * gap for index in range(errors + 1)]
    rows = left + [length - row for row in reversed(left)]
    masses = barycentric_masses(rows)
    signed_moments = [
        sum((-1) ** index * mass * row ** degree for index, (row, mass) in enumerate(zip(rows, masses)))
        for degree in range(distance + 1)
    ]
    assert signed_moments[:-1] == [0] * distance and signed_moments[-1]
    for edge in range(distance):
        step = rows[edge + 1] - rows[edge]
        if edge == errors:
            assert step == distance
            continue
        reflected = distance - 1 - edge
        assert step == gap and edge % 2 == reflected % 2
        assert edge_square(length, gap, rows, masses, edge) == edge_square(
            length, gap, rows, masses, reflected
        )
        odd_endpoint = edge + (edge % 2 == 0)
        reflected_odd_endpoint = reflected + (reflected % 2 == 0)
        assert (odd_endpoint <= errors) != (reflected_odd_endpoint <= errors)

    published_masses = [
        comb(errors, index) * factorial(errors + 1) / falling(Fraction(length, gap) - index, errors + 1)
        for index in range(errors + 1)
    ]
    assert all(
        masses[index] * published_masses[0] == masses[0] * published_mass
        for index, published_mass in enumerate(published_masses)
    )


if __name__ == "__main__":
    for errors in range(1, 21):
        check(errors)
    print("Passed 20 exact controls of the forbidden and sharp phase-budget families.")
