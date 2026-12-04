# Shifted roots improve the symmetric-code upper coefficient

The positive diagonal polynomial construction admits a profile with two pairs of shifted roots. It gives
\[
\limsup_{t\to\infty}\frac{n_{\min}(t)}{t^2}
\le \frac{1920490463}{500000000}=3.840980926 .
\]
The phase existence step uses the earlier Hahn-window criterion. The shifted polynomial changes the weight profile to which that criterion applies.

## Exact profile and amplitudes

Use the rational parameters
\[
(\nu_1,c_1,\eta_1)=\left(\frac7{12500},\frac{163}{2000},\frac{207}{100000}\right),
\qquad
(\nu_2,c_2,\eta_2)=\left(\frac{43}{20000},\frac{123}{4000},\frac{211}{50000}\right).
\]
Put \(\nu=\nu_1+\nu_2\), \(R_\ell=2\lfloor\nu_\ell t/2\rfloor\), \(R=R_1+R_2\), \(M=t+R\), \(m=2M+1\), and \(\gamma=847/10000\). Let \(d=\lfloor\gamma t\rfloor\), \(g=2t-d\) and \(n=mg\). Define
\[
q(x)=\prod_{\ell=1}^2
\left[
\left(\left(\frac{x}{M}-c_\ell\right)^2+\eta_\ell\right)
\left(\left(\frac{x}{M}+c_\ell\right)^2+\eta_\ell\right)
\right]^{R_\ell/2}.
\]
This is even, strictly positive on the real line, and has degree \(2R\). On the alternating supports \(w_i=gi\) take unnormalized probabilities
\[
p_i=\binom mi q(i-M-1/2),\qquad 0\le i\le m .
\]
Diagonal moments through degree \(2t\) agree by the alternating binomial identity, since \(2t+2R=m-1\). For the shift \(g\), the squared edge weights are \(W_i=p_i p_{i+1}(n-gi)_g(gi+g)_g\), as in the previous construction. Since \(g>t\), no other nonzero shift survives detection. Sufficient phases on each parity are by strict weighted-polynomial leverage below \(1/2\) through degree \(d\).

## Limiting profile

Set \(y=(i-M)/M\), \(a=(2-\gamma)/(1+\nu)\), \(b_\ell=\nu_\ell/(1+\nu)\), and
\[
u(y)=2\operatorname{atanh}y+\frac{ay}{1-y^2}
-\sum_{\ell=1}^2 b_\ell\left[
\frac{y-c_\ell}{\eta_\ell+(y-c_\ell)^2}
+\frac{y+c_\ell}{\eta_\ell+(y+c_\ell)^2}
\right].
\]
The unmodified edge product gives the first two terms by the centered factorial expansion. The shifted factors enter the edge weights at \(y-1/(2M)\) and \(y+1/(2M)\). Differentiating their logarithms and using \(R_\ell/M\to b_\ell\) shows that \(M^{-1}\partial_y\log W\) and its first derivative converge uniformly on every compact subinterval of \((-1,1)\) to \(-2u\) and \(-2u'\). In the parity coordinate \(i=e+2j\), set \(\phi(j)=\log W_{e+2j}\) and \(h(j)=[1+\exp((\phi(j+1)-\phi(j))/2)]^{-1}\). The derivative comparison is therefore
\[
M h'(j)=u'(y)\operatorname{sech}^2u(y)+o(1)
\]
uniformly on \(|y|\le3/4\). The profile is strictly increasing because \(u'\ge2-\sum_\ell 2b_\ell/\eta_\ell>0\). The uniform second-derivative convergence makes the finite log weights strictly concave there for all sufficiently large \(t\). They are even in \(i-M\), so the midpoint of an adjacent step determines the sign of its log-ratio on that interval.

## Rational checks and windows

Take \(\kappa=1443/5000\), \(C=433/125\), and use \(J=\lfloor\kappa M\rfloor\) in the Hahn windows. The exact checker verifies
\[
\max_{|y|\le3/4}u'(y)\operatorname{sech}^2u(y)<C,\qquad
\kappa C<1,\qquad
\frac{\gamma}{(1+\nu)\kappa}<1-\frac1{\sqrt2}.
\]
For the curvature check, \(u\) is odd and increasing, so on each rational interval one bounds \(\cosh^2u\) from below at its left endpoint using the positive Taylor terms of \(\operatorname{atanh}\) and \(\cosh^2\). The derivative contribution of one shift, written as \(b_\ell(z-\eta_\ell)/(\eta_\ell+z)^2\) with \(z=(y\pm c_\ell)^2\), has its maximum at \(z=3\eta_\ell\) or the nearest available endpoint. Thus all the bounds are rational. The 32,768 intervals give a strict numerator margin above \(0.00249\).

Use central cutoff \(|y_0|\le9/20\). The previous matched-index geometry keeps its windows in \(|y|<3/4\) because \(9/20+\kappa<3/4\) and \(2\kappa<3/4\). On the positive side the target's matched index is at least \(J/2-O(1)\) by reflection and the increasing profile, with the mirrored bound on the negative side. The inequality \(\kappa C<1\) guarantees the local Hahn adjacent-ratio domination with bounded offsets. The degree ratio then gives a uniform central leverage bound below \(1/2\) by the prior local tridiagonal spectral calculation.

For a tail target \(y_0\ge9/20\), use the same inward nodes \(j_0-(d+1)-s\), \(0\le s\le d\). The nearest selected node is asymptotically above \(y=7/25\), and the farthest stays strictly on the positive side. On the compact portion up to \(y=3/4\), the checker gives \(4u(7/25)>21/5\). For \(y\ge3/4\), the infinite centered factor alone contributes at least \(8yM/(M+1)\) to \(-\phi'(j)\). The finite centered factor contributes nonnegatively. The shifted factors subtract at most
\[
\frac{8(R/M)}{y-\max_\ell c_\ell-1/(2M)} .
\]
The resulting lower bound is strictly greater than \(21/5\) for all sufficiently large \(t\). The farther interpolation nodes have weight at least that of the nearest node by positivity of \(u\) on the interior compact portion and the same outer bound. The original Lagrange estimate gives vanishing tail leverage, since \(6\log 2<21/5\). The other tail follows by reflection.

Thus both parity phase systems succeed for all sufficiently large \(t\). The first failed diagonal moment is \(2t+1\), since multiplying by that monomial makes the alternating-binomial polynomial have degree exactly \(m\) and nonzero leading coefficient. The improved branch therefore has distance exactly \(2t+1\). The length coefficient is \(2(1+\nu)(2-\gamma)=1920490463/500000000\). As before, a finite exact leverage test and the usual binomial fallback define an exact construction at every integer radius, without an explicit onset for the improved branch.

## Finite control at one thousand errors

At \(t=1000\), the shifted prescription gives \(R_1=0\), \(R_2=2\), \(g=1916\), \(d=84\) and \(n=3{,}841{,}580\). One even-parity leverage exceeds \(1/2\). The fixed-point construction underlying the phase lemma still succeeds by testing its row sums directly.

Write \(P\) for the weighted-polynomial projector, \(Q=I-P\) and \(q_j=Q_{jj}>0\). Define \(B_{jk}=Q_{jk}^2/q_k^2\) for \(j\ne k\), with zero diagonal. If every row sum is strictly below one, \(u\mapsto\mathbf 1-Bu\) is a contraction of the unit cube into itself. Its fixed point is strictly positive, and \(Q\operatorname{diag}(u_j/q_j^2)Q\) is positive semidefinite with diagonal one. The same barycentric spectral factorization yields physical phases.

Choose \(q_{\rm good}=51/100\). Treat any coordinate without a certified bound \(q_k\ge q_{\rm good}\) as exceptional. Idempotency gives the following upper bound for each row sum:
\[
\frac{q_j(1-q_j)}{q_{\rm good}^2}
+\sum_{\substack{k\ {\rm exceptional}\\k\ne j}}
P_{jk}^2\left(q_k^{-2}-q_{\rm good}^{-2}\right).
\]
The 1,024-bit outward-rounded calculation evaluates this bound for every coordinate on both parities. The bounds are respectively below \(999293/10^6\) and \(993424/10^6\). This certifies both phase systems and exact distance 2,001 at the stated finite length.
