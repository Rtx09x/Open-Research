# Extra Dicke rows improve the all-radius symmetric-code upper bound

Let \(n_{\min}(t)\) be the smallest length of a two-dimensional permutation-symmetric code correcting arbitrary errors on \(t\) qubits. Then

\[
\limsup_{t\to\infty}\frac{n_{\min}(t)}{t^2}
\le \frac{4807803}{1250000}=3.8462424.
\]

This is a strict improvement over the previous \(2\sqrt{3+1/\sqrt 2}\approx3.85077\). It uses a positive diagonal polynomial on more than the minimum number of equally spaced Dicke rows. The extra rows give a degree budget that reduces concentration of the remaining error matrix elements. The method still uses only nearest-neighbor shifts and gives a modest change in the coefficient.

## Diagonal correction with a free polynomial

Fix
\[
\nu=\frac1{1000},\qquad \gamma=\frac{197}{2500},\qquad \eta=\frac3{400}.
\]
For integer \(t\ge1\), let \(R=\lfloor\nu t\rfloor\), \(M=t+R\), \(m=2M+1\), \(d=\lfloor\gamma t\rfloor\), \(g=2t-d\), and \(n=mg\). Logical word \(e\in\{0,1\}\) uses every physical Dicke row \(gi\) with \(i\equiv e\bmod2\), for \(0\le i\le m\). The common, unnormalized array of row probabilities is
\[
p_i=\binom mi\left(1+\frac{(i-M-1/2)^2}{\eta M^2}\right)^R.
\tag{1}
\]
The polynomial factor is strictly positive and has degree \(2R\). For any polynomial \(p\) of degree at most \(2t\), the alternating sum \(\sum_i(-1)^i p_i p(i)\) vanishes by the \(m\)-th finite difference, since \(2t+2R=m-1\). In particular the two normalization sums agree. This is the entire diagonal condition. More generally, any positive polynomial of degree at most \(m-2t-1\) in (1) gives the diagonal condition. This is the integer-grid case of the barycentric formula in the Structure reproduction archive. It also uses the root-multiplicity moment mechanism seen in Ouyang's polynomial constructions.

The spacing satisfies \(t<g\le2t\). Thus \(2g>2t\) and only adjacent grid rows enter an off-diagonal error compression. They connect distinct logical words, so the physical shift \(g\) gives two separate sets of moments, one for each parity of the lower endpoint. Put
\[
W_i=p_i p_{i+1}(n-gi)_g(gi+g)_g,
\qquad 0\le i\le 2M,
\tag{2}
\]
where \((x)_g=x(x-1)\cdots(x-g+1)\). Exact correction is equivalent to scalar phase cancellation of \(\sqrt{W_i}\) through degree \(d=2t-g\) on each parity. Indeed the Dicke partial trace at retained weights \(a,a+g\) gives the polynomials \((gi)_a(n-gi-g)_{d-a}\), \(0\le a\le d\). They form a basis of polynomials of degree at most \(d\) by triangular evaluation at physical start weights \(0,\dots,d\). Edge phases lift to the rows by traversing the path.

For a positive weight sequence \(W_{e+2j}\) on either parity grid, write \(\mathcal L_d(j)\) for evaluation leverage in degree at most \(d\), with weighted squared norm \(\sum_j W_{e+2j}|f(j)|^2\). The established phase lemma says that \(\max_j \mathcal L_d(j)<1/2\) implies exact unit phases. Its proof constructs a real positive semidefinite matrix supported on the moment kernel with diagonal one. Barycentric interpolation represents its Gram vectors as polynomials, and spectral factorization of their sum of squares produces one complex polynomial realizing the phases. This condition has a rational finite test since (2) is rational.

## The rescaled edge slope

Write \(x=i-M\), \(y=x/M\). For \(p_i=\binom mi\), the centered edge formula yields, up to normalization,
\[
\frac{W_{M+x}^{(0)}}{W_M^{(0)}}
=\prod_{r\ge1}\left(1-\frac{x^2}{(M+r)^2}\right)^2
  \prod_{v=1}^{g-1}\left(1-\frac{x^2}{(M+v/g)^2}\right).
\]
This follows by expanding the factorials in (2) and pairing centered factors. Restore (1) by multiplying by
\[
\left(1+\frac{(x-1/2)^2}{\eta M^2}\right)^R
\left(1+\frac{(x+1/2)^2}{\eta M^2}\right)^R,
\]
again with a harmless normalization at zero. These formulas extend \(\log W_i\) smoothly to real \(x\\) on \(\lvert x\rvert<M\) and to the grid endpoints. Define
\[
a=\frac{2-\gamma}{1+\nu},\qquad b=\frac{\nu}{1+\nu},\qquad
u(y)=2\operatorname{atanh} y+\frac{a y}{1-y^2}-\frac{2b y}{\eta+y^2}.
\tag{3}
\]
On each fixed compact subinterval of \((-1,1)\), the derivative of \(\log W_{M+My}\) with respect to \(y\), divided by \(M\), converges to \(-2u(y)\) together with its first derivative. For the infinite product, the derivative divided by \(M\) is
\(
-4y\,M^{-1}\sum_{r\ge1}[(1+r/M)^2-y^2]^{-1}
\).
The Riemann sum tends to \(\operatorname{atanh}(y)/y\) and can be differentiated once uniformly on those subintervals, since the functions and derivatives have integrable uniform tails. In the finite product the scaled denominators converge uniformly to one and \(g/M\to a\), giving \(-2a y/(1-y^2)\). The probability factor gives \(4b y/(\eta+y^2)\).

On parity \(e\), let \(\phi(j)=\log W_{e+2j}\), \(D(j)=\phi(j+1)-\phi(j)\), and \(h(j)=[1+\exp(D(j)/2)]^{-1}\). Uniformly on \(|y|\le3/4\), \(D(j)=-4u(y)+o(1)\), and \(M D'(j)=-8u'(y)+o(1)\). Consequently
\[
M h'(j)=u'(y)\operatorname{sech}^2u(y)+o(1).
\tag{4}
\]
The sign is positive there for sufficiently large \(t\), since \(u'(y)\ge 2-2b/\eta>0\). Reflection symmetry of \(W\) makes \(h(j)\ge1/2\) on the nonnegative side of the center and \(h(j)\le1/2\) on the negative side for integer nodes in the comparison windows. For the latter side \(x\le-1\), so the midpoint between \(x\) and \(x+2\) is nonpositive.

## Exact curvature and tail inequalities

Put \(C=929/250\). For \(|y|\le3/4\),
\[
u'(y)\operatorname{sech}^2u(y)< C.
\tag{5}
\]
The rational checker verifies the inequality with the following elementary bounds. In \(z=y^2\\),
\[
L(z)=2(1+z/3+z^2/5)+\frac a{1-z}-\frac{2b}{\eta+z}
\]
is positive and increasing. The Taylor series of \(\operatorname{atanh}\) gives \(|u(y)|\ge |y|L(z)\), so \(\cosh^2 u(y)\ge1+zL(z)^2+z^2L(z)^4/3\). On each rational subinterval of \(0\le z\le9/16\), the lower endpoint bounds this expression from below. The first two positive terms of
\[
u'(y)=\frac{2}{1-z}+\frac{a(1+z)}{(1-z)^2}
       +\frac{2b(z-\eta)}{(\eta+z)^2}
\]
increase in \(z\), and the last is maximal at \(3\eta\) or the nearest endpoint. The checker compares these rational bounds on 32,768 equal intervals and certifies a strict margin. It also checks that \(4u(29/100)>21/5>6\log2\) by the same lower bound for \(u\).

## Uniform leverage bounds

Use \(\kappa=269/1000\) and local windows of \(J+1\) parity nodes with \(J=\lfloor\kappa M\rfloor\). The exact comparisons are
\[
\kappa C<1,\qquad
\frac{\gamma}{\kappa(1+\nu)}<1-\frac1{\sqrt2}.
\tag{6}
\]

At a central target node \(j_0\) with \(|y_0|\le9/20\), shift the window so \((\ell+1)/(J+1)\) is closest to \(h(j_0)\), where \(\ell\) is the target's index in that window. The ratios stay uniformly away from zero and one by (3)–(4). For nonnegative \(y_0\), \(\ell\ge J/2-O(1)\), so the right endpoint in \(y\) is at most \(9/20+\kappa+o(1)\), and the left endpoint at least \(-2\kappa-o(1)\). Reflection gives the other bound. Both endpoints stay within \(|y|<3/4\). Compare with the Hahn weights on \(s=0,\dots,J\) with adjacent ratios
\[
\frac{\pi_{s+1}}{\pi_s}=\frac{(J-s)(J+\alpha-s)}{(s+1)(s+1+\delta)},
\qquad \alpha,\delta\ge0.
\]
Choose bounded offsets by matching the ratio at \(\ell\) exactly. The relative discrepancy before matching is \(O(J^{-1})\), and the factors \(J-\ell,\ell+1\) both have order \(J\), so one nonnegative offset alone is enough. The logistic transform of their square-root ratio has derivative at least \(1/(J+1+(\alpha+\delta)/2)\). This follows by writing the two square roots as \(\sqrt{s(s+c)}\) with shifted arguments, whose derivatives have magnitude at least one. By (4)–(6) that derivative is strictly above the physical derivative. Multiply the adjacent ratio comparisons on both sides of the target. This gives \(W_{e+2(j_0+s-\ell)}/W_{e+2j_0}\ge\pi_s/\pi_\ell\), so the physical leverage is at most the Hahn leverage.

For completeness, the Hahn difference operator with birth \(B_s=(J-s)(J+\alpha-s)\), death \(D_s=s(s+\delta)\), and detailed-balance weight \(\pi_s\) preserves polynomial degree. Its eigenvalues after dividing by \(J^2\) are \(-k(2J+\alpha+\delta+1-k)/J^2\) for \(0\le k\le J\), as seen from its action on the leading monomial. The leverage through degree \(d\) is therefore the spectral mass of the negative operator at that coordinate through the positive threshold \(d(2J+\alpha+\delta+1-d)/J^2\). Along any subsequence with \(\ell/J\to\lambda\), the conjugated symmetric tridiagonal operator near the target has limiting diagonal \(\lambda^2+(1-\lambda)^2\ge1/2\) and off-diagonal \(-\lambda(1-\lambda)\). A fixed power only sees a bounded number of nearby entries, so by its moments the coordinate spectral law tends to the arcsine law on this diagonal plus \(2\lambda(1-\lambda)\cos\Theta\) for uniform \(\Theta\in[0,\pi]\). The threshold tends to \(r(2-r)<1/2\), with \(r=\gamma/[\kappa(1+\nu)]\), so the mass below it is uniformly bounded away from \(1/2\).

At a right-tail target \(y_0\ge9/20\), extrapolate from parity nodes \(j_0-(d+1)-s\), \(0\le s\le d\). All these nodes are inward but remain on the positive side. Until the nearest of them, the scaled displacement stays above \(29/100\) for all large \(t\). The slope \(-\phi'(j)\) is at least \(21/5\) on the whole segment from the target to its nearest extrapolation node. Here the uniform derivative limit was only stated on compact subsets, so handle \(|y|>3/4\) directly. The infinite physical product contributes at least \(8yM\sum_{r\ge1}(M+r)^{-2}\ge8yM/(M+1)\) to \(-\phi'\), the finite physical product contributes a nonnegative quantity, and the probability factor subtracts at most \(8(R/M)/(y-1/(2M))\). Together these bounds give more than \(21/5\) for \(y\ge3/4\) and all sufficiently large \(t\). On the compact part use (3) and \(u'(y)>0\). All farther extrapolation nodes have at least the nearest node's weight, since the log profile decreases between them and the nearest node by the same derivative argument, with positivity of \(u\) on compact positive subintervals.

The Lagrange extrapolation coefficient sum in absolute value is at most \(2^{3d+1}\). For \(c=d+1\) each coefficient is bounded by \(\binom{c+d}d\binom ds\), by expanding the products of integer differences. Weighted Cauchy–Schwarz bounds the tail leverage by \(2^{6d+2}\exp[-(21/5)(d+1)]\to0\). The left tail follows by reflection.

## Exact code and scope

The two strict leverage bounds give exact phases for all sufficiently large \(t\), hence an exact physical code at \(n=(2t+2R+1)(2t-d)\). Its distance is exactly \(2t+1\), since inserting the diagonal monomial \(i^{2t+1}\) into the moment sum gives a polynomial of degree \(m\) with nonzero leading coefficient. Its alternating binomial sum is a nonzero multiple of \(m!\). At any finite \(t\), apply the exact Gram leverage test to (2), and use the ordinary binomial gnu code with spacing \(2t+1\) if the test fails. This defines an exact code at every radius without an explicit threshold for the improved branch.

At \(t=1000\), this prescription has \(R=1\), \(d=78\), and \(n=3{,}849{,}766\), with 2,004 occupied rows and exact distance 2,001. A finite interval calculation verifies both parity leverage conditions using the integer squared edge weights and 1,024-bit Arb arithmetic. Certified upper bounds on the maxima are 0.492641 and 0.494143.

This leaves open the optimum within the positive-polynomial family and a construction near the coefficient three. A separate degree obstruction shows that centered alternating uniform grids with sublinearly many extra occupied rows still require leading coefficient at least three, even with arbitrary positive diagonal polynomials.
