# Polynomial filtering forces multiscale occupation of every logical word

Let a symmetric rank-two code exactly correct arbitrary errors on \(t\) qubits. The excitation number \(N\) refers to any fixed collective axis. Write \(u>0\) for the universal constant in the individual-word moment theorem, decreasing it if needed. Every unit word in every exact radius-\(r\) code has centered moment root of order \(2r\) at least \(ur^2\) for every \(r\ge1\) after a possible reduction of \(u\). Indeed the theorem already supplies the bound for large \(r\). For the finitely many smaller radii, choose a logical word vanishing on the level nearest the chosen center. Its centered moment root is at least \(1/2\), and that moment is common to the entire code.

## Deleting levels and reweighting them

For every collective polynomial operator \(A\) of degree at most \(s<t\) in the spin generators, its restriction to the code is a scalar multiple of an isometry or is zero. Indeed \(A^*A\) has degree at most \(2s\) and compresses to a scalar. If the scalar is positive, the image code corrects \(r=t-s\) errors in the same symmetric spin. For every collective test \(D\) of degree at most \(2r\), the parent test \(A^*DA\) has degree at most \(2t\). Collective tests of degree at most \(2r\) span the required symmetric error tests. In particular, for every unit original word \(f\) and every real \(c\),
\[
 \langle f,A^*|N-c|^{2r}A f\rangle
 \ \ge\ (ur^2)^{2r}\langle f,A^*A f\rangle
\]
for every \(r\ge1\). This holds also for a zero image. The filter and the axis measured afterward may be chosen separately.

For a monic polynomial \(A=p(N)\) of degree at most \(t\), the image cannot vanish. Otherwise the entire code would be supported on at most \(t\) of its roots. Interpolation on those roots realizes each individual row projector on the code with degree below \(t\). Each projector has rank-at-most-one compression and hence, by scalar detection, zero compression. Their sum is identity on the code, a contradiction. A nonzero constant polynomial is immediate.

Deleting any \(s\) chosen levels therefore leaves every individual word with diameter at least \(2u(t-s)^2\) for every \(s<t\). The factor two comes from centering at the midpoint of the surviving extrema. Equivalently, if an interval of width \(L\) contains all but \(s\) occupied levels, then \(L\ge 2u(t-s)^2\) for \(s<t\). This count alone permits the levels to gather in two narrow, widely separated clusters.

## A lower bound for weighted monic polynomial norms

Consider any sequence \(t\to\infty\), of axes and individual unit words \(f\). Suppose the occupied width of each word is at most \(Ct^2\), with \(C\) fixed. The physical length may be arbitrarily larger. Center at the smallest occupied level \(w_0\), scale \(X=(N-w_0)/(Ct^2)\), and let \(\mu\) be its probability distribution in \(f\), supported on \([0,1]\). For monic complex polynomials set
\[
 E_d(\mu)=\inf_{\deg p=d,\ p\ \mathrm{monic}}\|p\|_{L^2(\mu)} .
\]
If \(d/t\to\alpha\) with \(0<\alpha<1\), then
\[
 \boxed{\displaystyle
 \liminf E_d(\mu)^{1/d}\ \ge\
 \kappa_\alpha(C):=
 \frac12\left(\frac{u(1-\alpha)^2}{C}\right)^{1/\alpha}.}
 \tag{1}
\]
The estimate is uniform over the words and axes. Here \(u\) comes from the individual moment theorem.

Take any monic \(p\) of degree \(d\), put \(r=t-d\), and write \(b_t=ur^2/(Ct^2)\), with limit \(b=u(1-\alpha)^2/C\). Choose \(0<\delta<b\) and \(0<\theta<1\). Partition \([0,1]\) into a bounded number of intervals of length at most \(2\theta\delta\). One has probability at least \(m>0\), depending only on \(\theta,\delta\). Write \(x_0\) for its midpoint, and let the exterior consist of the support points with \(|x-x_0|\ge\delta\).

First project each complex root of \(p\) onto the real interval \([0,1]\). This can only decrease the absolute value on that interval. Put \(R=\delta/\sqrt{2}\). For each resulting root \(y\) with \(|y-x_0|<R\), replace it by
\[
 z=y+i\sqrt{R^2-(y-x_0)^2}.
\]
Leave every other root where it is. The resulting monic polynomial \(P\) still has degree \(d\), and every root is at distance at least \(R\) from \(x_0\). For exterior \(x\) the moved factor obeys
\[
 \frac{|x-z|^2}{|x-y|^2}
 =1+\frac{\delta^2/2-(y-x_0)^2}{(x-y)^2}\le2 .
\]
Indeed \(|x-y|\ge\delta-|y-x_0|\), and \((\delta-s)^2-(\delta^2/2-s^2)=2(s-\delta/2)^2\). Consequently
\[
 |P(x)|\le 2^{d/2}|p(x)|\quad\hbox{on the exterior},\qquad
 |P(x)|\ge[(1/\sqrt2-\theta)\delta]^d\quad
 \hbox{when }|x-x_0|\le\theta\delta ,
\]
where we take \(\theta<1/\sqrt{2}\). Complex filters are covered by the \(A^*DA\) identity.

The degree-\(d\) filter \(P(X)\) turns \(f\) into a radius-\(r\) word with probability law \(\nu=|P|^2\mu/\int |P|^2d\mu\). The moment theorem and \(|x-x_0|\le1\) give
\[
 b_t^{2r}\le \int |x-x_0|^{2r}d\nu
 \le \delta^{2r}+\frac{2^d\|p\|_{L^2(\mu)}^2}
 {m[(1/\sqrt2-\theta)\delta]^{2d}} .
\]
This finite inequality proves positivity of the monic norm. Subtract \(\delta^{2r}\), rearrange and take the power \(1/(2d)\). The lower limit of \(E_d(\mu)^{1/d}\) is at least \((1/\sqrt 2-\theta)\delta b^{(1-\alpha)/\alpha}/\sqrt2\). Let \(\theta\downarrow0\) and \(\delta\uparrow b\). Since \(1+(1-\alpha)/\alpha=1/\alpha\), (1) follows.

## Number of intervals, capacity and Jacobi coefficients

Fix \(0<\lambda<\kappa_\alpha(C)\). For all sufficiently large \(t\), every union \(U\) of \(1\le k\le d\) scaled intervals of radius at most \(\varepsilon\le1\) satisfies
\[
 \mu([0,1]\setminus U)\ \ge\
 \lambda^{2d}-\varepsilon^{2\lfloor d/k\rfloor}.
 \tag{2}
\]
Project the interval centers to \([0,1]\), repeat their \(k\) monic linear factors \(\lfloor d/k\rfloor\) times, and fill out degree \(d\) with powers of \(x\). Each factor is bounded by one, and every point of \(U\) has one of the center factors bounded by \(\varepsilon\). Applying (1) to this polynomial gives (2).

For \(k\le d/2\), \(\lfloor d/k\rfloor\ge d/(2k)\). Thus whenever \(\log(1/\varepsilon)\ge4k\log(1/\lambda)\), the right side of (2) is at least \(\lambda^{2d}/2\) for all sufficiently large \(t\). At a physical interval radius proportional to \(t\), every individual word of width at most \(Ct^2\) requires at least a constant times \(\log t\) intervals to capture all but \(\lambda^{2d}/4\) of its probability. At general scales the lower bound on a full support cover is of order \(\min\{t,\log(1/\varepsilon)\}\) when the latter diverges.

Every Hausdorff limit \(S\subset[0,1]\) of the scaled individual supports has logarithmic capacity at least \(\kappa_\alpha(C)\). To see this using the monic Chebyshev definition of capacity, fix any monic \(q\) of degree \(j\) and apply (1) to \(q^{\lfloor d/j\rfloor} x^{d\bmod j}\). Along the convergent subsequence \(\max_{\mathrm{supp}\,\mu}|q|\to\max_S|q|\), giving \(\max_S|q|^{1/j}\ge\kappa_\alpha(C)\) for every \(q,j\). Taking the Chebyshev constant proves the claim. This holds also for limits of compact sets of levels carrying all but \(\exp[-\omega(t)]\) probability. Indeed a fixed \(q\) is bounded on \([0,1]\), so the discarded contribution to the squared norm of its high power remains \(\exp[-\omega(t)]\).

If \(a_1,\ldots,a_d\) are the positive off-diagonal entries from orthonormalizing \(1,X,\ldots,X^d\) in \(L^2(\mu)\), their product equals \(E_d(\mu)\). This follows by comparing leading coefficients in consecutive multiplication-by-\(X\) recurrences. Equation (1) therefore also bounds the geometric mean of the first \(\alpha t+o(t)\) recurrence coefficients. The multiscale spread and capacity constraints leave the established unrestricted physical-length bound unchanged.

The support and covering conclusions also apply after deleting any \(s\le(1-\sigma)t\) occupied levels, with fixed \(\sigma>0\), provided that the *surviving* width is at most \(Ct^2\). Indeed the surviving word is a polynomially filtered exact word of radius \(r\ge\sigma t\) and width at most \((C/\sigma^2)r^2\). This allows arbitrarily distant deleted outliers even when the original occupied width exceeds every fixed multiple of \(t^2\). The probability in this trimmed version is the probability of the filtered word.
