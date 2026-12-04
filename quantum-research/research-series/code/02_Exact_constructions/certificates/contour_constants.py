"""Verify the uniform weighted interpolation estimates."""
from fractions import Fraction
from math import comb, factorial, prod

from flint import arb, ctx


def check_ratio(name, left, right):
    if not left < right:
        raise ValueError(f"{name}: inequality failed, {left} against {right}")
    print(f"{name}: {left} < {right}")


def uniform_constants(onset=4800):
    ctx.prec = 192
    T = arb(onset)
    U = arb(1) / 18
    D = U - 1 / T
    X, X_low, Y = arb("0.401"), arb("0.399"), arb("0.29")
    mu = 10 / T
    V = arb(16) / 3 * (U + 1 / T) * (U + 2 / T)
    A = 4 * U + 6 / T
    C = Y**2 + V + 2 * mu**2
    E = arb(1).exp() / (4 * D)
    S_min = 1 / (1 + 1/T) + (2-U-1/T) / (2 * (1 + 1/T)**2)
    check_ratio("real Gaussian", arb("1.9"), S_min)
    check_ratio("anchors fit", A, 1)
    check_ratio("vertical side lower end", X_low, arb("0.4") - 1/T)
    check_ratio("vertical side upper end", arb("0.4") + 1/T, X)
    strip = arb("1.9") * (1 - Y**2 - X**2/2) / (1 + Y**2)**2
    check_ratio("complex Gaussian", arb(4)/3, strip)
    check_ratio("horizontal attenuation", U/C, arb(4)/3)
    check_ratio("vertical kernel attenuation", 2*Y, 3*arb.pi()/8)
    check_ratio("horizontal sinh factor", (-arb.pi()*T*Y).exp(), arb(1)/3)
    hlog = (E * C.sqrt()).log()
    vlog = (E * ((X+mu)**2 + Y**2 + V).sqrt()).log()
    tlog = (E * ((1+mu)**2 + V).sqrt()).log()
    for logbase in (hlog, vlog, tlog):
        check_ratio("positive majorant logarithm", arb(0), logbase)
    check_ratio("horizontal exponent", 2*Y**2-3*arb.pi()*Y/8+U*hlog, arb("-.097"))
    check_ratio("vertical exponent", -arb(4)/3*X_low**2+U*vlog, arb("-.097"))
    check_ratio("tail exponent", -arb("1.9")*X_low**2+U*tlog, arb("-.097"))
    check_ratio("contour and tail prefactor", 3*X+2*Y+2, arb(4))
    check_ratio("convexity", 1-A**2, 64*D)
    if onset == 1400:
        check_ratio("anchor center exponent", 72/(T**2*(1-A**2)), arb(".081"))
        check_ratio("anchor endpoint exponent", 2*A**2/(1-A**2)-D/2, arb(".081"))
        check_ratio("sine variable valid", 8*T*(arb("-.016")*T).exp(), arb(1)/2)
        check_ratio("contraction", 32*T*(U*T+1)**2*(arb("-.016")*T).exp(), arb(1)/2)
        check_ratio("decrease thereafter", 1/T+2*U/(U*T+1), arb(".016"))
        return
    check_ratio("anchor center exponent", 72 / (T**2*(1-A**2)), arb(".08"))
    check_ratio("anchor endpoint exponent", 2*A**2/(1-A**2)-D/2, arb(".08"))
    check_ratio("sine variable valid", (arb("-.008")*T).exp(), arb(1)/2)
    check_ratio("image of zero", 4*T*(arb("-.007")*T).exp(), arb(1)/2)
    check_ratio("contraction", 4*(U*T+1)**2*(arb("-.008")*T).exp(), arb(1)/2)
    check_ratio("first bound decreases", 1/T, arb(".007"))
    check_ratio("second bound decreases", 2*U/(U*T+1), arb(".008"))
    assert (2*4800+1)*(2*4800-4800//18) == 89615734


def falling(n, k):
    return factorial(n) // factorial(n-k)


def phase_weight_checks():
    cases = 0
    for t in range(2, 13):
        for g in range(t+1, 2*t+1):
            n, m = g*(2*t+1), 2*t+1
            def raw(i):
                return comb(m,i)*comb(m,i+1)*falling(n-g*i,g)*falling(g*i+g,g)
            for i in range(2*t+1):
                center = i-t
                ratio = Fraction(comb(2*t,i), comb(2*t,t))**2
                ratio *= prod(1-Fraction(center*g,t*g+v)**2 for v in range(1,g))
                if Fraction(raw(i),raw(t)) != ratio:
                    raise ValueError(f"physical/analytic mismatch at {t},{g},{i}")
                cases += 1
    print(f"physical-to-product exact rational weight identities: {cases}")


def grid_checks():
    rows = 0
    for d in range(1, 26):
        for shift in (Fraction(-1,2), Fraction(1,2)):
            for i in range(d+1):
                total = Fraction(0)
                for j in range(d+1):
                    zj = j+shift
                    value = prod(Fraction(zj-k, i-k) for k in range(d+1) if k != i)
                    total += abs(value) * Fraction(comb(d,j),comb(d,i))
                if total > 2*(d+1)**2:
                    raise ValueError("wrong half-grid row bound")
                rows += 1
    print(f"exact weighted half-grid row sums checked: {rows}")


if __name__ == "__main__":
    for onset in (4800, 1400):
        print(f"Analytic constants from integer {onset}")
        uniform_constants(onset)
    phase_weight_checks()
    grid_checks()
