from fractions import Fraction as Q
from functools import lru_cache
from math import factorial
@lru_cache(None)
def macwilliams(n):
    """Published terminating factorial sum, with b=2 M a."""
    f = tuple(factorial(k) for k in range(2*n+2))
    return [
        [sum(Q((-1)**h*(2*r+1)*f[u+h]*f[r+h]*f[n-h],
               f[u-h]*f[r-h]*f[n+1+h]*f[h]**2)
             for h in range(min(r, u)+1)) for u in range(n+1)]
        for r in range(n+1)
    ]


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


