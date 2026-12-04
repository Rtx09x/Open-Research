from fractions import Fraction as Q
from math import comb,factorial
def rectangle(n, t, u):
    a, b = t + u, t - u
    m = n + a - b
    mu = Q((b+1)*(n-b),2*t+2)
    beta = m+1-mu
    norm = factorial(a)*factorial(b)*comb(n+a+1,2*t+1)
    zeros = max(0,2*(a+1)*(b+2)-m)
    maxima = max(0,2*(a+2)*(b+1)-m-2)
    return mu,beta,mu*norm/(n+1),beta*norm/(n+1),zeros,maxima


def check_seven():
    # Aydin–Alekseyev–Barg normalized Dicke probabilities.
    f = {0: Q(3,10),5: Q(7,10)}
    g = {2: Q(7,10),7: Q(3,10)}
    for word in (f,g):
        for r in range(3):
            p = sum(weight*Q(comb(w,r)*comb(7-w,2-r),comb(7,2))
                    for w,weight in word.items() if w >= r and 7-w >= 2-r)
            assert p == Q(1,3)
    shift_two = [
        f[0]*g[2]*7*6*2*1,
        f[5]*g[7]*2*1*7*6,
    ]
    assert shift_two[0] == shift_two[1]
    first,second = rectangle(7,1,0),rectangle(7,1,-1)
    assert first[1]/first[0] == Q(5,3)
    assert second[1]/second[0] == Q(3,5)


