# Exponentially accurate recovery forces a quadratic excitation span

Consider an arbitrary symmetric encoding of one logical qubit, a unit logical word \(f\), any collective axis, and an interval \(I\subset[0,n]\) of excitation counts of width \(h\). Let \(p=\Pr_f(N\notin I)\). Write \(\delta\) for the optimal worst-case diamond error of a single recovery for the coherent span of weight-at-most-\(t\) physical errors, as in the operational theorem. There are absolute constants \(C,c>0\) such that, for all sufficiently large \(n,t\) with \(t\le n\) and every \(0\le h\le c\min(t^2,n)\),
\[
 p+\sqrt{\delta}\ \ge\ \exp\!\left[-C\sqrt{h+1}\log\!\left(2+\frac n{h+1}\right)\right]. \tag{1}
\]

At lengths \(bt^2\le n\le Bt^2\) with fixed \(0<b<B<\infty\), if \(\delta\le e^{-a t}\) for fixed \(a>0\), every individual word in every axis leaves probability \(e^{-o(t)}\) outside any interval of width \(o(t^2)\), in the sense \(\log(1/p)=o(t)\). In particular every word of such a code needs an occupied interval of width \(\Omega_{a,b,B}(t^2)\). A code whose word is entirely supported on a subquadratic interval may still have superpolynomially accurate recovery. The fastest possible recovery accuracy at any specified width remains open.

## Stable transfer to a shorter spin

Write \(X_i=V\sigma_iV^*\) for the three logical Pauli operators of the encoding. Let \(\epsilon=\max_i\|\Pi_{\le 2r}X_i\|_{\rm HS}\) for an integer radius \(r\le t\), chosen below. For each physical test \(G\) of spin ranks at most \(2r\), every logical Pauli coordinate \(|\operatorname{Tr}X_i G|\le\epsilon\|G\|_{\rm HS}\). For real diagonal \(D=|N-c_0|^{2r}\) and \(c_0\) the midpoint of \(I\), write the Hermitian logical compression as \(aI+v\cdot\sigma\). Its spectral range is \(2|v|\le\sqrt{3}\epsilon\|D\|_{\rm HS}\), since each component of \(2v\) is a Pauli coordinate. Therefore, simultaneously for all unit words \(g\),
\[
 \langle g,Dg\rangle
 \le (h/2)^{2r}+ n^{2r}(p+\sqrt{3(n+1)}\epsilon). \tag{2}
\]

We use the following quantitative implication of the one-word transport proof, equations (2)–(4). Put \(M=\lfloor r^2/3\rfloor\) and suppose \(n\ge M\). There exist absolute \(u,K>0\) such that, for all sufficiently large \(r\), at least one of the following holds:
\[
 \max_g\langle g,|N-c_0|^{2r}g\rangle^{1/(2r)}>uM,
 \qquad
 \epsilon (n+1)^3[K(1+n/M)]^{2r}\ge 1. \tag{3}
\]
For completeness, if the first inequality fails, apply the shorter-spin construction on its clamped width-\(\lfloor M/1024\rfloor\) interval. The discarded matrix elements, relative entry errors on the retained pairs, Gram error and subsequent orthonormalization cost \(O(r^j e^{-\gamma r})\) for absolute \(j,\gamma>0\), by the common upper moment bound; the estimate uses Cauchy–Schwarz on the two logical words separately. These construction and error bounds use no exact-detection hypothesis. The only changed step is the compression of the parent approximant. Its entries on the full spin are bounded by \([K(1+n/M)]^{2r}\) by equation (4) of that proof, hence its Hilbert–Schmidt norm is at most \((n+1)[K(1+n/M)]^{2r}\), increasing \(K\) if needed to combine diagonals. The parent contributes at most that norm times \(\epsilon\) to each Pauli coordinate. This bound is uniform over the unit Hilbert–Schmidt target tests through rank \(2\lfloor r/2\rfloor\). By duality one of the three target Pauli projections has norm at least \(2/(3\sqrt{M+1})\) by the finite-spin floor. The exponentially small transfer costs are less than half that value for all large \(r\). Absorbing the polynomial factors gives (3).

Choose \(r=\max(r_0,\lceil A\sqrt{h+1}\rceil)\) with \(r_0\) fixed sufficiently large and \(A\) fixed so that \(h/2\le u M/2\). Reducing \(c\) gives \(r\le t\) and \(2r\le 2\sqrt n\), hence \(M\le n\). In the first case of (3), equation (2) gives \(p+\sqrt{3(n+1)}\epsilon\ge(1-2^{-2r})(uM/n)^{2r}\). In the second case, the second bound in (3) applies directly. In either case,
\[
 p+\epsilon\ \ge\ (n+1)^{-4}[K'(1+n/M)]^{-2r}
\]
for an absolute \(K'\) enlarged if necessary. The physical rotation witness bound gives \(\epsilon\le C_0(r+1)^{5/4}n^{-1/2}\sqrt{\delta}\) with an absolute constant. Apply it at radius \(r\) using \(2r\le2\sqrt n\), then use the fact that every noise channel at radius \(r\) is allowed at radius \(t\). Since \(M\asymp h+1\), taking logarithms yields (1). The polynomial losses contribute \(O(\log n)\), absorbed because \(\sqrt{h+1}\log(2+n/(h+1))\gtrsim\log n\) on this domain (split at \(h+1=\sqrt n\)). When \(n=\Theta(t^2)\) and \(h=o(n)\), the exponent in (1) is \(o(\sqrt n)=o(t)\), proving the individual-word consequence. For exact codes the same proof directly gives (1) with \(\epsilon=\delta=0\).

## An explicit joint width at still higher accuracy

Suppose \(bt^2\le n\le Bt^2\). Let \(I_t\) be any intervals and let \(e_t=\|\Pi_{I_t^c} V\|_{\rm op}\) measure the largest omitted amplitude of an encoded unit word. If \(\sqrt\delta+e_t=\exp[-\omega(t)]\) (including exact zero), then their widths satisfy
\[
                  \liminf |I_t|/t^2>0.58797.
\]
Here width is the difference between endpoints, and \(\exp[-\omega(t)]\) means smaller than \(e^{-at}\) for every fixed \(a>0\) eventually. The interval is common to both logical words in this quantitative bound.

To see this, project the original frame into the interval and orthonormalize. Its change in operator norm is \(O(e_t)\), by polar normalization of the near-isometry. Each Pauli operator changes in Hilbert–Schmidt norm by \(O(e_t)\) since these differences have rank at most four. The projected frame thus has low-rank residual \(\epsilon'=\exp[-\omega(t)]\). The original near-exact encodings have asymptotic physical length coefficient at least \(C_{\rm ap}\), by the operational converse at every subsequential ratio below it. Use the same shortened length \(M\asymp t^2\), relative span \(H\), shift cutoff \(Q\) and fixed ellipse as in the reweighted proof. In particular \(M\le n\) on any allegedly violating subsequence. We check the only step where approximate detection incurs a loss.

Every parent test constructed there, over all unit Hilbert–Schmidt single-shift target tests, has Hilbert–Schmidt norm at most \(\exp(O_B(t))\). The same holds for the identity target used to control the Gram matrix. Indeed the degree-\(2t-Q\) Chebyshev approximant to the normalized ladder ratio has coefficients \(O(e^{K t})\) by its bound on the fixed ellipse. All allowed parent coordinates have bounded scaled argument because \(n/M=O_B(1)\). Chebyshev polynomials through degree \(2t\) at these arguments are bounded by \(\exp(O_B(t))\). The restored center ratio \(R_q(w_c)\) is at most one, since the smaller margins are in the target and equal factors were canceled. The remaining translated target polynomial on shift \(q\) is bounded by \((5/M)^q\exp(O_B(t))\) over the entire parent grid: interpolate it at \(Q-q+1\) separated middle-grid nodes of the target, as in the elementary extension estimate. Each target ladder there is at least \((M/5)^q\), and each target entry has magnitude at most one. The original ladder is at most \((n+1)^q\). These bounds and the number of grid entries give the claimed norm.

The parent residual adds an absolute \(O(\epsilon'\exp(O_B(t)))\) to the traceless compression error in inequality (5) of the reweighted proof. On the occupied interval its common positive diagonal row weights and their reciprocals are bounded by \(\exp(O(t))\) by \(1-H\le B(z_w)\le1+H\) in that proof. Thus the least eigenvalue of its Gram matrix is at least \(\exp(-O(t))\), uniformly for orthonormal projected source frames. The additional absolute error remains \(\exp[-\omega(t)]\) upon passing to the relative error in (5). The existing exponentially small interpolation error still gives a child residual smaller than every inverse power. The contradiction at \(M/(t')^2<C_{\rm ap}\) and the same certified constants follow.
