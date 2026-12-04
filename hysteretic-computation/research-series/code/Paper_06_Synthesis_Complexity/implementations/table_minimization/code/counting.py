
from math import comb
from fractions import Fraction as Q

def face_bound(N,palette=None):
    if N<1:raise ValueError('Positive switch count required')
    S=N*(1<<N)+3;D=S*(S-1)//2
    P=N*(N+1)//2+3 if palette is None else N+palette+3
    faces=sum((1<<j)*comb(D,j) for j in range(min(P,D)+1))
    assignments=1 if palette is None else (palette+1)**(N*(N-1)//2)
    return (1<<N)*assignments*faces

def at_most_bound(N,palette=None):return sum(face_bound(n,palette) for n in range(1,N+1))

def anchored_probability_bound(k,N,palette=None):
    return min(Q(1),Q(at_most_bound(N,palette),1<<((1<<k)*k)))

def reduction_exponents(beta,c,epsilon):
    beta=Q(beta);c=Q(c);e=Q(epsilon)
    if not 0<e<1/beta:raise ValueError('Use 0<epsilon<1/beta')
    a=(4*(c+1)/e).numerator//(4*(c+1)/e).denominator+1
    structured=(c+1)/a
    ratio=1/beta-e
    threshold=1/beta-e/2
    assert structured<e/4
    assert structured+ratio<threshold
    assert beta*threshold<1
    return {'beta':str(beta),'c':str(c),'epsilon':str(e),'a':a,
            'structured_exponent':str(structured),'approximation_exponent':str(ratio),
            'threshold_exponent':str(threshold),'counting_exponent':str(beta*threshold)}
