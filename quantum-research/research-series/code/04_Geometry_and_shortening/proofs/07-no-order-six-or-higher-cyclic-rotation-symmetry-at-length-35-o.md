# No order-six or higher cyclic rotation symmetry at length 35 or 36

A two-dimensional fully permutation-symmetric code correcting three errors at \(n=35\) or \(n=36\) cannot be invariant under an identical rotation of order \(p\ge6\) in physical \(SO(3)\). The exclusion includes arbitrary complex codewords, either equal or distinct logical characters, and arbitrary zeros within the eligible Dicke supports.

Rotate the axis to \(z\). The eigenvalues on Dicke states are determined, up to a common phase, by their weights modulo \(p\). An invariant code decomposes into a logical character basis. If both characters are the same, its support lies in a single residue class with at most seven weights. Diagonal polynomials in the weight of degree at most six span every individual row projector on such a set. Each compression of one such projector has rank at most one. Scalar compression to a two-dimensional code forces it to be zero, which contradicts the sum over all projectors being the identity on the code.

For distinct characters, choose actual nonzero supports \(X,Y\) in the two distinct classes. The degree-six moment equations on the diagonal force the combined ordered support to have at least seven changes of logical label. Otherwise put one real polynomial root between each neighboring pair of opposite labels. Every signed weight in the resulting degree-at-most-six test has the same strict sign, contradicting its vanishing moment. In particular, the combined support contains at least eight points.

## Weight-shift tests

For any positive shift \(\delta\le6\), the band of operators \(J_+^\delta P(J_z)\), with \(\deg P\le6-\delta\), is detectable. Its basis matrix elements for lower weight \(w\) are proportional to \(P(w)\sqrt{(n-w)_\delta(w+\delta)_\delta}\), after an affine change of the polynomial variable. Here the factors are falling factorials. Use one band for each sign of the cross-logical weight difference. For a same-logical diagonal difference, use the combined edges from \(X\) and \(Y\) and count their appropriate opposite signs. Each band must have either no nonzero edges or at least \(8-\delta\) edges. Fewer would force every edge coefficient to zero by interpolation in degree \(6-\delta\).

Let \(M=|X|+|Y|\), and let \(q(w)\) be an arbitrary real polynomial of degree at most \(M-8\). Every signed diagonal solution has coordinates
\[
s_w=\frac{q(w)}{\prod_{v\in X\cup Y,\ v\ne w}(w-v)}.
\]
These vectors satisfy the first seven moments and have the dimension of the Vandermonde kernel. Recover the true probabilities by \(p_w=s_w\) on \(X\) and \(p_w=-s_w\) on \(Y\).

Now take a surviving weight-shift band of \(N\) nonzero edges with lower weights \(w_1,\ldots,w_N\). Its complex edge coefficients have the analogous form
\[
c_{w}=\frac{r(w)}{\prod_{v\ne w}(w-v)},\qquad
\deg r\le N+\delta-8.
\]
After taking squared absolute values, the quantities
\[
\left(\prod_{v\ne w}(w-v)^2\right)\,
(n-w)_\delta(w+\delta)_\delta\,p_w p_{w+\delta}
\]
are therefore samples of a real polynomial of degree at most \(2(N+\delta-8)\). Any interpolation relation expressing this necessary consequence is a homogeneous quadratic equation in the coefficients of \(q\). This step does not assume the edge phases are real or related across different bands. It uses only the reality of the weight variable and \(r(w)\overline{r(w)}\) being polynomial in it for real \(w\).

## Exact calculation

The script cyclic_support.py enumerates both residue classes and every possible nonzero-support subset for \(p=6,\ldots,n+1\). Larger orders give each character at most one weight. It first applies the sign-variation and shift cardinality tests. For eight-node supports it can compare ratios of rational weights directly. For the rest it constructs the homogeneous magnitude equations and reduces them modulo 211. All divisions precede by factors that are products of differences of distinct physical weights, so the denominators are nonzero modulo 211.

For each remaining pattern the verifier finds a degree at most seven at which monomial multiples of the quadratics span every monomial of that degree, by exact modular rank. This excludes nonzero projective solutions even over the algebraic closure of the prime field. Reduction is legitimate because the equations are homogeneous. Any characteristic-zero projective solution yields one over an algebraic extension of \(\mathbb Q\); rescaling by a coordinate of minimum valuation gives a nonzero solution on reduction at a prime above 211. That contradicts full rank.

Only the following order pairs have survivors of the combinatorial test. The magnitude equations exclude them all.

| Length | Order 6 | Order 7 | Order 8 | Order 9 | Order 10 |
|---:|---:|---:|---:|---:|---:|
| 35 | 13 | 7 | 5 | 5 | 3 |
| 36 | 30 | 10 | 8 | 8 | 5 |

The standard length-49 alternating support \(0,7,\ldots,49\), with rotation order 14, passes the necessary tests as a positive control. The exclusion concerns only rotationally invariant code planes of the indicated orders.
