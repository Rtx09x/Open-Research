# Polynomial laws for the unrestricted symmetric-code minimum

Let \(n_{\min}(t)\) be the least physical length of a fully permutation-symmetric two-dimensional qubit code correcting arbitrary errors on up to \(t\) sites. The certified inputs are \(n_{\min}(1)=7\), \(n_{\min}(2)=19\), \(33\le n_{\min}(3)\le37\), \(n_{\min}(5)\le85\), a quadratic upper bound, and an asymptotic lower coefficient strictly larger than two.

**Claim.** If a single real-coefficient polynomial agrees with \(n_{\min}(t)\) at every positive integer \(t\), it must be

\[
P(t)=\frac{5t^2+9t}{2}.
\]

No polynomial agrees at every nonnegative integer \(t\).

**Proof.** The quadratic upper and lower growth bounds force any such polynomial to have degree two. Let \(x=n_{\min}(3)\). The first three values determine the quadratic exactly by finite differences:

\[
Q(t)=7+12(t-1)+(x-31)\frac{(t-1)(t-2)}2.
\]

| \(x\) | Forced polynomial | Certified consequence |
|---:|---|---|
| 33, 34 | $7+12(t-1)+(x-31)(t-1)(t-2)/2$ | The leading coefficient is 1 or 3/2, excluded by the asymptotic lower bound. |
| 35 | \(2t^2+6t-1\) | Its leading coefficient two contradicts the large-\(t\) lower bound. |
| 36 | \((5t^2+9t)/2\) | It requires 58 qubits at four errors and 85 at five errors. |
| 37 | \(3t^2+3t+1\) | Its value 91 at five errors contradicts the certified 85-qubit code. |

The remaining quadratic is integer-valued on the integers since \(5t+9\) is even when \(t\) is odd. Its value at zero is zero, while \(n_{\min}(0)=1\), since one qubit encodes a qubit and zero qubits have one-dimensional Hilbert space. This proves the claims.

**Scope of the remaining candidate.** The claim gives a necessary form. Whether \(P\) equals \(n_{\min}\) at every positive integer remains open. The reviewed unrestricted bounds allow \(P(t)\). In particular \(P(t)>(10^6/1813801)(2t+1)(2t+2)\) for \(t\ge1\), and the published analytic upper bound exceeds \(P(t)\) by \((3t-2)(t-1)/2\). At four errors the interval supplied here is \(52\le n_{\min}(4)\le59\). The lower endpoint combines the all-radius bound with the finite exclusions for lengths 50 and 51. The upper endpoint follows from the explicit 59-qubit center and the physical contraction test in the length-bounds manuscript. The locally 57-qubit attempts leave existence and exclusion unsettled. The remaining polynomial predicts 58, inside the certified interval.

The ordinary spin MacWilliams relaxation is exactly feasible for \(n=58\), distance nine. In its convention \(a_0=1,\ \sum a_i=59/2,\ D=(2M-I)a\), fix \(a_i=21253/10^6\) for \(i>0\) except the nine pivot entries \(19,21,23,35,40,47,52,56,57\) and the following overrides:

\[
(10^6a_{20},10^6a_{36},10^6a_{38},10^6a_{39},
10^6a_{48},10^6a_{49},10^6a_{50},10^6a_{51})
=(2186963,2201845,407495,1415337,775048,1224923,2990476,2087273).
\]

Solve \(\sum a_i=59/2,\ D_1=\cdots=D_8=0\) for the pivots. The exact rational solution has \(D_0=0\), \(a_i>1/50\) at every rank, and \(D_i>1/50\) for \(i\ge9\), using the factorial Racah matrix. An exclusion at 58 would require stronger constraints than this relaxation.

**All distances.** Let \(N(d)\) be the minimum length for distance at least \(d\), including even distances in the equivalent symmetric loss-detection problem. A polynomial valid at every integer \(d\ge2\) would give the preceding positive-\(t\) polynomial after substitution \(d=2t+1\). It would therefore be \((5d^2+8d-13)/8\). At every even \(d\) this value is fractional, contradicting integer length. Thus the all-distance polynomial law is impossible independently of the \(t=0\) convention.

## If a polynomial law starts only at a large error count

Even if no small-radius value is used, only three possible leading coefficients survive for an eventually polynomial minimum. Every second finite difference of this integer sequence is an integer. An eventual quadratic with leading coefficient \(a\) has constant second difference \(2a\). The certified asymptotic growth interval places \(2a\) strictly between four and eight. Consequently
\[
 a\in\{5/2,\ 3,\ 7/2\}.
\]
This conclusion also holds if one assumes merely that the second differences converge to a finite limit. A convergent sequence of integers is eventually constant, and summing constant second differences gives an eventual quadratic. This supplies a test for proposed asymptotic descriptions. A limiting size coefficient outside those three values would require nonconvergent second differences. The arguments establish neither eventual polynomial behavior nor convergence of the size ratio.

At any physical length at or below the remaining candidate, a minimally occupied axis must have repeated gaps with quantified frequencies.
