# Harmonic measure and the constant-shift Hermite contour barrier

On the minimal alternating binomial grid, no strict logarithmic-potential separation for the single Hermite interpolant with a constant correction can reach a leading length coefficient of \(91/25=3.64\). This holds for arbitrary sets of simple physical nodes and arbitrary placements of additional conjugate or doubled zeros, even along varying grids and contours. It is a barrier for this particular sufficient criterion. In particular it leaves room for changing the binomial populations, using cancellation in the contour integral, or constructing the positive interpolant in a different way.

For a fixed core and fixed degree budget, weighted equilibrium also characterizes the best placement of the free zeros for every contour simultaneously. In that fixed-core problem, freely placed complex zeros confer no advantage over real doubled zeros in the core.

## The nodal measures

Use the coordinates \(w\) and \(y=w^2\) of the Hermite construction. For a positive measure \(\nu\) in the \(y\)-plane, write \(V_\nu(y)=\int\log|y-\zeta|\,d\nu(\zeta)\). On the minimal grid \(M=t\), let \(a=\lim g/M\), so the length coefficient is \(2a\). The population quotient has limiting logarithmic potential
\[
 U_a(w)=\int_1^\infty \log|1-w^2/u^2|\,du+a\log|1-w^2|.
\]
The base \(y\)-node count per unit \(M\) is the push-forward of \(dw/2\) from \([0,1]\). If all physical nodes are doubled, the nodal potential minus \(U_a\) is
\[
 D_{\rm all}(w)=2J_1(w)-2+\pi\,\operatorname{Im}w-a\log|1-w^2|,
 \qquad
 J_l(w)=\operatorname{Re}\big[(l+w)\log(l+w)+(l-w)\log(l-w)\big],
\]
with branches and limits taken from the upper half-plane.

Let \(K\subset[0,1]\) be a measurable set containing the macroscopic simple-node core, in the \(w\) coordinate. The comparison must protect the sign-changing intervals in this core. The limiting density of retained simple nodes is at most \(dw/2\) there. We may formulate the most permissive problem by taking all nodes in \(K\) simple and adding a positive free measure \(\nu\). Indeed, if only some of the physical zeros on \(K\) were simple, add the difference of their measures back to \(\nu\). This recovers exactly the same potential and total degree. With \(c=|K|\), the cap on the total nodal degree is \(a-1\) per unit \(M\). Hence
\[
 D(w)=D_{\rm all}(w)
      -\frac12\int_K\log|w^2-u^2|\,du+V_\nu(w^2),
 \qquad
 \nu(\mathbb C)\le\lambda=a-2+c/2 .
\tag{1}
\]
In particular \(c\ge4-2a\). The measure \(\nu\) may be any finite positive measure in the \(y\)-plane. For noncompact support use the normalized kernel \(\log|y-\zeta|-\log^+|\zeta|\). The proof bounds potential differences, so subtracting this root-dependent constant has no effect. An atom at infinity contributes zero. The proof uses only mass and positivity, without a reality or reflection constraint.

The strict exponential comparison of the constant correction requires the exterior contour minimum of \(D\) to exceed its core supremum. Every enclosing contour intersects the negative \(y\)-axis at \(y=-h^2\) for some \(h>0\). It therefore suffices to exhibit, for every \(h\), a probability measure on \(K\) whose average of \(D\) exceeds \(D(ih)\). The witnesses have finite logarithmic energy and are absolutely continuous with respect to \(1_K(w)\,dw\) in the \(w\) coordinate, so the argument also applies to an essential supremum.

## A quantile test independent of the shape of the core

For \(0<b<1\), let \(D_b(w)\) be the nodal field with simple physical nodes on \([0,b]\), doubled nodes on \((b,1]\), and no free zeros. Then
\[
 D_b(w)=2J_1(w)-\tfrac12J_b(w)-2+b
        +\tfrac\pi2\operatorname{Im} w-a\log|1-w^2|.
\tag{2}
\]
Fix a tail mass \(0<\delta<c\) and put \(b=c-\delta\). Use the increasing quantile \(x(s)=\inf\{x:|K\cap[0,x]|\ge s\}\) for \(0<s<c\). It satisfies \(x(s)\ge s\) and \(x(s')-x(s)\ge s'-s\) for \(s'>s\). The latter follows from the Lebesgue distribution function being \(1\)-Lipschitz. The quantile carries Lebesgue measure on \((0,c)\) to \(1_K(w)\,dw\), so all pushed-forward arcsine probabilities used below are absolutely continuous with respect to that measure.

At a quantile \(x=x(s)\) with \(b\le s<c\), the real kernel
\[
 L_x(u)=\log\frac{h^2+u^2}{|x^2-u^2|}
\]
is increasing for \(0<u<x\) and positive for \(u>x\). There are \(s\) units of core measure below \(x\), so moving that measure as far left as possible gives
\[
 \int_K L_x(u)\,du \ \ge\ \int_0^s L_x(u)\,du .
\tag{3}
\]
We keep the portion from \(b\) to \(s\) with its correct sign, as it can contribute negatively when \(x^2>2b^2\).

For a test quantile interval \(I\) of length \(\ell\), suppose \(x(s)\ge B\) there. Push its arcsine probability forward by \(s\mapsto x(s)^2\), calling the resulting measure \(\omega\). The map expands distances by at least \(2B\). For every complex \(\zeta\), choose \(s_0\) in the closed interval \(I\) corresponding to the real coordinate \(\operatorname{Re}\zeta\), using the quantile across a jump if needed. The same expansion gives
\[
 |x(s)^2-\zeta|\ge |x(s)^2-\operatorname{Re}\zeta|\ge 2B|s-s_0|
\]
apart from the one quantile \(s_0\). Integrating and using the constant interval arcsine potential gives \(V_\omega(\zeta)\ge\log(B\ell/2)\). This also proves finite logarithmic energy. If \(x(s)^2\le C\) throughout the test interval and \(k=B\ell/2\), we get for every free root \(\zeta\)
\[
 \log|-h^2-\zeta|-V_\omega(\zeta)
 \ \le\ \log\frac{h^2+C+k}{k}.
\tag{4}
\]
Use the global bound on \(V_\omega\) if \(|\zeta|\le C+k\). Otherwise use \(V_\omega(\zeta)\ge\log(|\zeta|-C)\) and monotonicity of \((h^2+r)/(r-C)\) for \(r>C\). This is the estimate that controls all complex placements at once.

For a test on a portion of the last \(\delta\) quantiles with \(x(s)\le X\), (3) may be strengthened using
\[
 \int_0^s L_x(u)\,du
 \ \ge\ \int_0^b L_x(u)\,du
       +(s-b)\log\frac{h^2+b^2}{X^2-b^2}.
\tag{5}
\]
It follows by bounding the kernel pointwise on \([b,s]\), without assuming the last logarithm is positive.

## The two-case bound and interval calculation

A test uses parameters \(\delta,\tau,p\), with \(X=c+\tau<1\) and \(0<p<1\). At least one of the following cases holds.

- The first \(p\delta\) of the last \(\delta\) quantiles have \(x(s)\le X\). Their arcsine mean is \(b+p\delta/2\). In (4) use \(C=X^2\), \(k=bp\delta/2\). Combining (3) through the first inequality, (4), and (5) bounds the axis margin by
  \[
  D_b(ih)-m_b
  +\lambda\log\frac{h^2+X^2+k}{k}
  -\frac{p\delta}{4}\log\frac{h^2+b^2}{X^2-b^2},
  \tag{6}
  \]
  where \(m_b\) is a lower bound for \(D_b(x)\) on \(x\ge b\). The averages are finite even when the test support reaches one. The remaining core measure satisfies \(1-x(s)\ge c-s\), which makes the physical logarithmic singularity integrable against the test arcsine measure.
- The last \((1-p)\delta\) quantiles have \(x(s)\ge X\). In (4) use \(C=1\), \(k=X(1-p)\delta/2\). If \(X^2\le2b^2\) and \(D_b'(X)>\delta X/(X^2-b^2)\), the real lower bound, including the possible negative kernel tail in (3), is \(D_b(X)\). The derivative check establishing this bound is given below. The resulting axis bound is \(D_b(ih)-D_b(X)+\lambda\log[(h^2+1+k)/k]\).

There is also a test with the whole last \(\delta\) quantiles and no split, using \(C=1\), \(k=b\delta/2\), and \(m_b\) as in the first case.

For the real lower bounds, write
\[
 P(x)=2\log\frac{1+x}{1-x}+\frac{2ax}{1-x^2}.
\]
It is increasing, and \(D_b'(x)=P(x)-\tfrac12\log[(x+b)/(x-b)]\) for \(b<x<1\), so \(D_b\) is strictly convex there. Integrating \(D_b'(b+v)\ge P(b)-\tfrac12\log(1+2b/v)\) and minimizing that primitive gives
\[
 m_b=D_b(b)+b\log(1-e^{-2P(b)}).
\tag{7}
\]

For the high and unsplit tests, the kernel contribution from \(b\) to \(s\), divided by two, is at least
\[
 -E(x),\qquad E(x)=\frac{\delta}{2}\max\left(0,\log\frac{x^2-b^2}{b^2}\right),
\tag{8}
\]
with \(E(b)=0\). This follows since \(u\in[b,s]\) with \(s\le x\) and \(h^2\ge0\). The function \(E\) vanishes up to \(x=\sqrt2 b\), and beyond that threshold its derivative \(\delta x/(x^2-b^2)\) is positive and decreasing. In the high test the calculation verifies \(X^2<2b^2\) and \(D_b'(X)>\delta X/(X^2-b^2)\), so \(D_b-E\) increases on \([X,1)\) and is bounded below by \(D_b(X)\). In the unsplit test the calculation verifies
\[
 P(b) > \tfrac12\log\frac{\sqrt2+1}{\sqrt2-1}+\frac{\sqrt2\delta}{b}.
\]
If \(\sqrt2 b<1\), this ensures \(D_b'(\sqrt2 b)>E'(\sqrt2 b+)\), and thus \(D_b-E\) increases beyond \(\sqrt2 b\). Below that threshold (7) applies without any subtraction. If \(\sqrt2 b\ge1\), (7) already applies everywhere. This proves the lower bound \(m_b\) for the unsplit test, whose axis bound is \(D_b(ih)-m_b+\lambda\log[(h^2+1+k)/k]\).

The bounds reduce to scalar maximization on the negative axis. The variable part has the form
\[
 B(h)=D_b(ih)+\lambda\log(h^2+q)-T\log(h^2+b^2),
 \qquad q\ge b^2,\quad T\ge0 .
\]
Use \(J_l(ih)=l\log(l^2+h^2)-2h\arctan(h/l)\). For \(h\ge1\), \(B\) decreases when \(2\lambda<a\), because
\(\pi/2-4\arctan h+\arctan(h/b)\le0\) and
\(\lambda/(h^2+q)\le 2\lambda/(h^2+1)\). For \(0\le h\le1\) its second derivative is bounded above by
\[
 -\frac4{1+h^2}+\frac{b+2\lambda+2T}{b^2+h^2}.
\]
It is strictly negative if \(b+2\lambda+2T<\min(4b^2,4)\). A tangent at any point of \([0,1]\) therefore bounds it above. The calculation chooses an approximate tangent center by floating-point arithmetic and then uses only outward-rounded interval arithmetic to bound the tangent at both endpoints and verify all required inequalities. It covers \(9/25\le c\le1\), including cores arbitrarily close to the full sampling interval.

At \(a=91/50\), the uniform strict axis obstruction prevents the contours at every core size and placement. The same statement for smaller \(a\) follows by adding a free atom of mass \(91/50-a\) at \(y=1\). It uses precisely the added degree budget and cancels the change in the population potential \(a\log|1-w^2|\) at every test point. These atom placements are even correction zeros; no sign restriction on \(\nu\) is needed for the obstruction.

## Moving finite nodes and contours

Consider any sequence of the actual minimal grids with \(g/M\to a\le91/50\). Use the parity that contains \(w=0\), since the construction must work for that parity. Any contour enclosing its physical nodes must intersect the negative \(y\)-axis. For that parity let \(\Omega_M(y)\) be any monic nodal polynomial of degree at most \(s_e\). It must vanish at each physical node. All odd-multiplicity zeros on the positive real line are assumed physical, as holds when the free zeros are conjugate pairs or doubled real zeros. A possible odd zero at \(y=0\) is already physical.

Start from double multiplicity at each physical node, remove one copy from each physical node of odd multiplicity, and place the remaining even extras into the free measure. The normalized counting measure \(\sigma_M\) of the removed copies in \(w\) has all weak limits \(\sigma=f(w)\,dw\) with \(0\le f\le1/2\) by the mesh. The combined degree budget gives \(\sigma([0,1])\ge2-a\). For convergence of free zeros on the Riemann sphere, use the normalized kernel
\[
 k(w,\zeta)=\log|w^2-\zeta|-\log^+|\zeta|,
 \qquad k(w,\infty)=0.
\]
On either the axis or the real core this normalization adds a constant independent of \(w\) to the original field. Denote the resulting finite field by \(\widehat D_M\), including the factor \(1/M\) in front of the finite log products.

Let \(\chi_M(w)\) be the indicator of \(\Omega_M(w^2)<0\) on \([0,1]\). In any interval with \(N\) odd physical roots, at least \((N-2)/2\) internal consecutive-root gaps have negative sign. They have width at least \(2/M\) in \(w\), and even real zeros inside a gap remove only isolated points. Thus every weak-star limit \(j\) of \(\chi_M\) satisfies \(j(w)\ge f(w)\) almost everywhere. This is the link between sign at finite nodes and the limiting simple-node density, even for rapidly alternating multiplicity patterns.

After taking subsequences for these measures, the fields \(\widehat D_M\) converge in \(L^1([0,L])\) for each fixed \(L<1\). For the nodal terms, truncate \(k\) from below. The truncated kernel is continuous on compact sets including \(\zeta=\infty\), so weak convergence is enough. The truncation excess in \(L^1(dw)\) is uniformly \(O(e^{-B/2})\) for clipping at \(-B\). In fact \(k\ge-\log2\) when \(|\zeta|\ge2\), and for bounded \(\zeta\) the set \(|w^2-\zeta|<r\) has length at most \(\sqrt{2r}\). The physical term converges uniformly on these real compacts by the product formula. The resulting limit has the form (1) on the measurable set \(K=\{f>0\}.\) If the density is less than \(1/2\) on \(K\), moving the difference into the free measure implements exactly the reduction preceding (1).

Put \(\alpha_M=\sup_{w<1:\,\chi_M(w)=1}\widehat D_M(w)\). Along any subsequence for which \(\alpha_M\to\alpha<\infty\), its defining inequality and \(L^1\) convergence imply \(\int_0^L\chi_M(D-\alpha)_+\,dw\to0\). The weak-star limit then gives \(D\le\alpha\) almost everywhere on \(K\). The same argument with any constant replacing \(\alpha\) shows that \(\alpha_M\) cannot tend to \(-\infty\), since \(K\) has positive measure and the limiting field is locally integrable. A limit \(\alpha=+\infty\) only strengthens the obstruction when the axis fields stay bounded above.

If a contour crossing has \(h_M\to h<\infty\), upper semicontinuity of the normalized log kernel gives \(\limsup \widehat D_M(ih_M)\le D(ih)\). This follows by the same truncation argument, retaining the upper bound from a fixed cutoff and then decreasing the cutoff to the exact potential. The physical product is uniformly convergent on a fixed bounded imaginary interval. If \(h_M\to\infty\), the normalized nodal term is at most \((\deg\Omega_M/M)\log(1+h_M^2)\), whereas the physical infinite product alone has log per unit \(M\) at least \((h_M-1)\log2-O(M^{-1})\). Indeed its factors with denominator at most \(h_M\) have magnitude at least two before squaring, and there are at least \(M(h_M-1)/2-O(1)\) of them. Thus \(\widehat D_M(ih_M)\to-\infty\).

Every subsequential comparison is consequently bounded above by the strictly negative continuum axis margin, or tends to \(-\infty\). The potential separation fails uniformly in the asymptotic sense even if the real or complex free roots, the simple physical nodes, and the contours vary at every radius. The same argument permits degree budgets with an \(o(M)\) excess, which drop out of (1).

## The optimal free measure for a fixed core

Suppose the squared core \(E\) is a regular compact subset of \([0,1)\), for example a finite union of closed nondegenerate intervals. Fix its physical multiplicity pattern. Let \(D_0(y)\) be the resulting baseline field, with no free zeros, and fix an added zero mass \(\lambda>0\). On \(E\), \(D_0\) is continuous. The weighted logarithmic equilibrium of mass \(\lambda\) maximizes
\[
 \int\!\!\int\log|y-z|\,d\nu(y)\,d\nu(z)+2\int D_0(y)\,d\nu(y)
 \quad \text{over positive measures on }E .
\]
Equivalently apply the usual unit-mass equilibrium theorem with external field \(-D_0/\lambda\), then multiply the measure by \(\lambda\). If \(\nu_*\) is the optimizer and \(C_*=\sup_E(D_0+V_{\nu_*})\), the weighted equilibrium condition gives equality to \(C_*\) on the support of \(\nu_*\). For any other positive measure \(\nu\) of the same mass, placed anywhere in the plane, put \(C_\nu=\sup_E(D_0+V_\nu)\). Thus \(V_\nu-V_{\nu_*}\le C_\nu-C_*\) on the support of \(\nu_*\). The logarithmic domination principle extends the inequality throughout the plane. Hence the normalized field for \(\nu_*\) pointwise dominates every other normalized field and attains the best margin on every proposed contour.

For a point \(z\) outside \(E\), one can see the movement of free zeros directly. Sweep \(\delta_z\) onto \(E\) by harmonic measure, denoting the swept measure by \(\omega_z\). With our sign convention for \(V\),
\[
 V_{\omega_z}(y)-V_{\delta_z}(y)=g_{\mathbb C\setminus E}(y,z)-g_{\mathbb C\setminus E}(z,\infty).
\]
The Green kernel vanishes on \(E\) and is nonnegative outside. Moving the zero to its swept measure therefore improves every exterior-to-core potential comparison. This argument preserves total mass. A mass on a real interval can be approximated by double real dummy zeros of the same asymptotic mass. Log potentials converge uniformly on compact exterior contours, and the uniform upper bound on the core follows by bounded-log truncation and then monotone convergence for the sup on the compact core. Strict margins survive this discretization whenever the degree budget has positive slack.
