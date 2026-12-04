#!/usr/bin/env python3
"""Replay the exact shift-four obstruction on the forced ten-row grids."""

from fractions import Fraction
from math import comb, prod


def weighted_monomials(length, pad, edge):
    lower = pad + 4 * edge
    upper_index = edge + 1
    ladder_square = prod((length - lower - step) * (lower + 4 - step) for step in range(4))
    source_weight = comb(4 - edge % 2, edge // 2)
    scale = Fraction(comb(9, edge) * comb(9, upper_index) * ladder_square, source_weight ** 2)
    index_sum = edge + upper_index
    index_product = edge * upper_index
    # The basis consists of q0^2, q0 q1, q0 q2, q1^2, q1 q2, q2^2.
    return [
        scale * term for term in (
            1, index_sum, edge ** 2 + upper_index ** 2, index_product,
            index_product * index_sum, index_product ** 2,
        )
    ]


def constraints(length, pad):
    odd = [weighted_monomials(length, pad, edge) for edge in range(1, 9, 2)]
    even = [weighted_monomials(length, pad, edge) for edge in range(0, 9, 2)]
    rows = [[value - reference for value, reference in zip(row, odd[0])] for row in odd[1:]]
    rows.extend(
        [sum(coefficient * value for coefficient, value in zip((-1, 3, -3, 1), column))
         for column in zip(*even[start:start + 4])]
        for start in range(2)
    )
    return rows


def echelon(rows):
    rows = [list(row) for row in rows]
    pivots = []
    for column in range(len(rows[0])):
        rank = len(pivots)
        pivot_row = next((index for index in range(rank, len(rows)) if rows[index][column]), None)
        if pivot_row is None:
            continue
        rows[rank], rows[pivot_row] = rows[pivot_row], rows[rank]
        divisor = rows[rank][column]
        rows[rank] = [value / divisor for value in rows[rank]]
        for index, row in enumerate(rows):
            if index != rank:
                rows[index] = [value - row[column] * pivot for value, pivot in zip(row, rows[rank])]
        pivots.append(column)
    return rows[:len(pivots)], pivots


def check():
    half = Fraction(1, 2)
    expected_37 = [
        [1, 0, 0, -half, 0, 0],
        [0, 1, 0, 0, 0, 0],
        [0, 0, 1, half, 0, 0],
        [0, 0, 0, 0, 1, 0],
        [0, 0, 0, 0, 0, 1],
    ]
    for pad in (0, 1):
        assert echelon(constraints(37, pad)) == (expected_37, [0, 1, 2, 4, 5])
    # The last row forces q2=0, then rows three and one force q1=q0=0.

    first_coefficient = Fraction(14706657754, 41992575)
    second_coefficient = Fraction(39688384839, 223960400)
    third_coefficient = Fraction(40440650213, 671881200)
    expected_36 = [
        [1, 0, 0, -half, 0, -first_coefficient],
        [0, 1, 0, 0, 0, second_coefficient],
        [0, 0, 1, half, 0, -third_coefficient],
        [0, 0, 0, 0, 1, 9],
    ]
    assert echelon(constraints(36, 0)) == (expected_36, [0, 1, 2, 4])
    # If q2=0 the same first and third rows again rule it out.
    # Otherwise the last row gives q1/q2=-9, and row two fixes q0/q2.
    residual = (second_coefficient / 9) ** 2 - 81 * half - first_coefficient
    assert residual == Fraction(-1362061236102955031, 451424346913440000)
    assert residual != 0


if __name__ == "__main__":
    check()
    print("Passed the exact shift-four obstructions at lengths 36 and 37.")
