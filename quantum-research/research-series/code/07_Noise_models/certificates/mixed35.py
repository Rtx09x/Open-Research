from fractions import Fraction as F
from math import comb,isqrt,prod
s=[F(j,2) for j in (7,11,23,35)];p=[1/abs(x*prod(x*x-y*y for y in s if y!=x)) for x in s];p=[v/sum(p) for v in p];w=[int(F(35,2)+x) for x in s];upper=F(0);S=1<<192
for e in (0,1):
 I=list(range(e,4,2));rail=sum(p[i] for i in I);a=[sum(p[i]*comb(w[i],j)*comb(35-w[i],6-j) for i in I if j<=w[i] and 6-j<=35-w[i])/(rail*comb(35,6)) for j in range(7)];assert sum(a)==1;B=F(0)
 for v,y in zip(a,a[::-1]):z=v*y;B+=F(isqrt(z.numerator*S*S//z.denominator)+1,S)
 upper+=rail*(1+B)/2
assert upper<F(883281,10**6);print('Branch-revealed Bell fidelity < 0.883281; diamond error > 0.233438.')
