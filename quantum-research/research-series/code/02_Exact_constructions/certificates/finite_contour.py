#!/usr/bin/env python3
"""Certified finite Hermite contours for a bare binomial Dicke grid."""

from dataclasses import dataclass
from fractions import Fraction

from flint import acb, arb, ctx


ctx.prec = 100


def q(x):
    value = Fraction(x)
    return arb(value.numerator) / value.denominator


@dataclass(frozen=True)
class Config:
    t: int
    g: int
    core: Fraction
    height: Fraction
    inner: Fraction
    outer: Fraction
    cutoff: Fraction
    core_ceiling: Fraction
    contour_ceiling: Fraction
    lift_powers: tuple[int, int]


CASE = Config(1000, 1829, Fraction(173, 500), Fraction(13, 40),
              Fraction(101, 100), Fraction(103, 100), Fraction(102, 100),
              Fraction('-1.044'), Fraction('1.0365'), (1505, 1508))


def adaptive(name, interval_length, bound, ceiling):
    stack = [(0, 0)]
    accepted = 0
    largest = float('-inf')
    deepest = 0
    while stack:
        depth, index = stack.pop()
        u = interval_length * arb(2 * index + 1, 1) / (2 << depth)
        result = bound(u)
        if result < ceiling:
            accepted += 1
            if depth > deepest:
                deepest = depth
            largest = max(largest, float(result.upper()))
        else:
            if depth >= 19:
                raise ValueError((name, depth, index, result, ceiling))
            stack.extend(((depth + 1, 2 * index), (depth + 1, 2 * index + 1)))
    print(f'{name}: {accepted} intervals, depth at most {deepest}, '
          f'diagnostic upper bound {largest:.8f} per t', flush=True)


def parity(config, e):
    M, g = config.t, config.g
    original_nodes = sorted({abs(i - M) for i in range(e, 2 * M + 1, 2)})
    nodes = [(q(Fraction(i * i, M * M)), 1 if Fraction(i, M) <= config.core else 2)
             for i in original_nodes]
    d = 2 * M - g
    max_degree = M + 1 - e - d - 2
    degree = sum(power for _, power in nodes)
    assert degree <= max_degree
    print(f'parity {e}: degree {degree}, allowed {max_degree}', flush=True)

    A = q(Fraction(M + 1 + e, 2))
    static = 4 * A.lgamma()
    half_M = q(Fraction(M, 2))
    finite_limit = (1 + 1 / arb(M)) ** 2
    pi = arb.pi()

    def core_bound(w):
        # At a real core node |Omega| may vanish, so work only with upper factors.
        square = w * w
        log_om_upper = sum(power * (square - node).abs_upper().log()
                           for node, power in nodes)
        x = half_M * w
        log_F_lower = (static - 2 * ((A + x).lgamma() + (A - x).lgamma())
                       + (g - 1) * (1 - square).log())
        return (log_om_upper - log_F_lower) / M

    def contour_bound(real, imag, reflect=False):
        w = acb(real, imag)
        square = w * w
        x = half_M * w
        left, right = A + x, A - x
        if reflect:
            # 1/Gamma(z) = Gamma(1-z) sin(pi*z)/pi. The modulus of sin
            # is at most exp(pi*abs(im z)), including at exact product zeros.
            inv_right_upper = (1 - right).lgamma().real + pi * right.imag.abs_upper() - pi.log()
        else:
            inv_right_upper = -right.lgamma().real
        log_bin_upper = static - 2 * left.lgamma().real + 2 * inv_right_upper
        # Convexity of |u - w**2| for real u in [1, (1+1/M)**2].
        ladder_upper = max((1 - square).abs_upper(), (finite_limit - square).abs_upper())
        log_F_upper = log_bin_upper + (g - 1) * ladder_upper.log()
        log_om_lower = sum(power * (square - node).abs_lower().log()
                           for node, power in nodes)
        return (log_F_upper - log_om_lower) / M

    adaptive(f'parity {e} core', q(config.core), core_bound, q(config.core_ceiling))
    adaptive(f'parity {e} top', q(config.outer),
             lambda real: contour_bound(real, q(config.height)), q(config.contour_ceiling))
    for length in (config.inner, config.outer):
        adaptive(f'parity {e} right {length}', q(config.height),
                 lambda imag: contour_bound(q(length), imag, True), q(config.contour_ceiling))


def scalar_checks(config):
    M, g = config.t, config.g
    assert M < g < 2 * M and g % 2 == 1
    assert config.inner < config.cutoff < config.outer
    # ds_y = 2|w| ds_w and dist(y,Gamma) >= min(b^2, L|L-cutoff|).
    max_radius_sq = config.outer ** 2 + config.height ** 2
    assert max_radius_sq < Fraction(6, 5) ** 2
    length_bound = Fraction(12, 5) * (2 * config.outer + 2 * config.height)
    distance_bound = min(config.height ** 2, config.inner * (config.cutoff - config.inner),
                         config.outer * (config.outer - config.cutoff))
    cauchy_prefactor = q(length_bound / distance_bound) / (2 * arb.pi())
    # The rational interpolation data are F for parity zero and pi**2 * F
    # for parity one. Lift by the indicated integer power of two in each
    # scaled polynomial, then divide by its scale for the log comparison.
    log_rem = cauchy_prefactor.log() + q(config.contour_ceiling) * M
    assert Fraction(1 + M, M) ** 2 < config.cutoff ** 2
    # F can be negative only between the first and last finite ladder zeros.
    # There |F| <= (3/M)^(g-1) and Omega >= (2/(gM))^2 exp(-2M).
    assert Fraction(1 + M, M) ** 2 <= 2
    log_negative_ratio = (g - 1) * (3 / arb(M)).log() + 2 * M - 2 * (2 / arb(g * M)).log()
    for e, power in enumerate(config.lift_powers):
        log_lambda = power * arb(2).log() - 2 * e * arb.pi().log()
        assert log_rem + arb(4).log() < log_lambda
        assert log_lambda + arb(2).log() + q(config.core_ceiling) * M < 0
        assert log_negative_ratio + arb(4).log() < log_lambda
    print('Cauchy constants, core margin, and the negative real strip checked.', flush=True)


if __name__ == '__main__':
    print(f't={CASE.t}, g={CASE.g}, n={(2 * CASE.t + 1) * CASE.g}', flush=True)
    scalar_checks(CASE)
    for e in (0, 1):
        parity(CASE, e)
    print('Both finite Hermite certificates passed.', flush=True)
