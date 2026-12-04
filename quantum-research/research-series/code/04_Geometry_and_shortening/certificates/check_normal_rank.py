#!/usr/bin/env python3
"""Build the transverse Knill–Laflamme Jacobian at the real length-19 seed."""

from fractions import Fraction as Q
from math import comb, prod
from pathlib import Path
import sys


N = 19
WEIGHT = tuple(comb(N,w) for w in range(N+1))
PUBLISHED = tuple(map(Q, ("1", ".0477572", "-.0267249", "-.00506367", ".00332914",
                          ".00527235", "-.000947223", ".0152707", ".00888631", ".32678")))
ROWS = (0,1,2,8,29,27,26,16,24,13,39,25,9,11,22,30,41,34,33,32,36,31,6,38,
        35,40,23,28,21,10,4,14,3,12,17,15)


class Ball:
    """Rational center with a rigorous absolute radius."""

    def __init__(self, center, radius=0):
        self.center = Q(center)
        self.radius = Q(radius)

    def __add__(self, value):
        other = value if isinstance(value,Ball) else Ball(value)
        return Ball(self.center+other.center,self.radius+other.radius)

    __radd__ = __add__

    def __neg__(self):
        return Ball(-self.center,self.radius)

    def __sub__(self, value):
        return self + (-value)

    def __mul__(self, value):
        other = value if isinstance(value,Ball) else Ball(value)
        radius = (abs(self.center)*other.radius + abs(other.center)*self.radius
                  + self.radius*other.radius)
        return Ball(self.center*other.center,radius)

    __rmul__ = __mul__


def operators(n,detected,weight):
    """Hermitian even-spin operators with integral per-string Gram matrices."""
    for h in range(detected+1):
        for p in range(detected+1-h):
            if (h+p)%2 or h==p==0:
                continue
            matrix = [[0]*(n+1) for _ in range(n+1)]
            for w in range(n+1-h):
                coefficient = weight[w]*prod(n-w-r for r in range(h))*(2*w+h-n)**p
                matrix[w+h][w] += coefficient
                matrix[w][w+h] += coefficient
            yield (h,p,0), matrix
            if h:
                # All entries represent their imaginary coefficients in this case.
                yield (h,p,1), [[coefficient*(-1 if w<v else 1)
                                  for v,coefficient in enumerate(row)]
                                 for w,row in enumerate(matrix)]


def dot(x,y):
    return sum(a*b for a,b in zip(x,y))


def matrix_vector(matrix,vector):
    return [dot(row,vector) for row in matrix]


def pad(word,n=N):
    return [word[w//2] if w%2==0 else 0 for w in range(n+1)]


def real_jacobian(word,n=N,detected=4):
    """Rows scaled by the squared norm, columns real then imaginary pivots."""
    first = pad(word,n)
    second = first[::-1]
    weight = [comb(n,w) for w in range(n+1)]
    gram_first = [a*b for a,b in zip(weight,first)]
    gram_second = gram_first[::-1]
    norm = dot(first,gram_first)
    labels, result = [], []
    zero = [0]*(n-1)
    for (h,p,imag),operator in operators(n,detected,weight):
        assert all(operator[i][j] == (-1)**(i+j+imag)*operator[n-i][n-j]
                   for i in range(n+1) for j in range(n+1))
        f = matrix_vector(operator, first)
        g = matrix_vector(operator, second)
        if imag:
            stencil = [zero+f[1:n], zero+g[1:n], g[1:n]+zero]
        else:
            # Subtract the norm response to the common scalar of this operator.
            scalar = dot(first,f)
            f = [norm*a-scalar*b for a,b in zip(f,gram_first)]
            g = [norm*a-scalar*b for a,b in zip(g,gram_second)]
            stencil = [f[1:n]+zero, g[1:n]+zero, zero+[-a for a in g[1:n]]]
        if imag:
            stencil = [[norm*a for a in row] for row in stencil]
        for kind,row in enumerate(stencil):
            labels.append((h,p,imag,kind))
            result.append(row)
    return labels, result


def check_rank(center,radius,invert,n=N,detected=4,rows=ROWS):
    word = [Ball(center[0])] + [Ball(q,radius) for q in center[1:]]
    labels,matrix = real_jacobian(word,n,detected)
    assert len(labels)==3*sum(2*j+1 for j in range(2,detected+1,2))
    assert len(rows)==len(set(rows))==2*(n-1)
    selected = [[v if isinstance(v,Ball) else Ball(v) for v in matrix[i]] for i in rows]
    midpoint = [[v.center for v in row] for row in selected]
    row_widths = [sum(v.radius for v in row) for row in selected]
    inverse = invert(midpoint)
    return max(dot([abs(a) for a in row],row_widths) for row in inverse)


def quadrupole(center,radius,n):
    word = pad([Ball(center[0])] + [Ball(q,radius) for q in center[1:]],n)
    weight = [comb(n,w) for w in range(n+1)]
    norm = sum(m*a*a for m,a in zip(weight,word))
    z = sum(Q((2*w-n)**2,4)*m*a*a for w,(m,a) in enumerate(zip(weight,word)))
    xy = sum(weight[w]*(n-w)*(n-w-1)*word[w]*word[w+2] for w in range(n-1))
    total = Q(n*(n+2),4)*norm
    x = Q(1,2)*(total-z+xy)
    y = Q(1,2)*(total-z-xy)
    assert norm.center>norm.radius
    for op in (x,y,z):
        ratio = op.center/norm.center
        width = (op.radius+abs(ratio)*norm.radius)/(norm.center-norm.radius)
        yield Ball(ratio,width)


def check_simple_quadrupole(center,radius,n=N,bounds=((38,40),(29,30),(31,32))):
    ratios = list(quadrupole(center,radius,n))
    for ball,(lower,upper) in zip(ratios,bounds):
        assert lower<ball.center-ball.radius and ball.center+ball.radius<upper
    return [float(ball.center) for ball in ratios]


def check_exact_distance(center,radius):
    word = pad([Ball(center[0])] + [Ball(q,radius) for q in center[1:]])
    gap = sum(m*(2*w-N)**5*a*a for w,(m,a) in enumerate(zip(WEIGHT,word)))
    assert gap.center+gap.radius < -160000


def main():
    project = Path(__file__).resolve().parents[2]

    from check_nineteen_moduli import CENTER_NUM, RADIUS, invert

    center = (Q(1),) + tuple(Q(q,10**16) for q in CENTER_NUM)
    assert all(abs(a-b)+RADIUS<Q(1,10**6) for a,b in zip(center,PUBLISHED))
    broad = check_rank(PUBLISHED,Q(1,10**6),invert)
    tight = check_rank(center,RADIUS,invert)
    assert broad<Q(26,100) and tight<Q(26,10**8)
    print("Transverse rank 36 throughout both exact boxes.")
    print("Rational inverse-perturbation bounds, displayed", float(broad), float(tight))
    print("Three distinct quadrupole eigenvalues at the certified seed, displayed",
          check_simple_quadrupole(center,RADIUS))
    check_exact_distance(center,RADIUS)
    print("A rank-at-most-five collective observable has nonzero logical leakage.")


if __name__ == "__main__":
    main()
