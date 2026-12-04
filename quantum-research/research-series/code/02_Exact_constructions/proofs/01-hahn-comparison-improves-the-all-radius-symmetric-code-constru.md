# Hahn comparison improves the all-radius symmetric-code construction

Put
\[
\beta=1-\frac1{\sqrt2},\qquad
\gamma_{\rm H}=2-\sqrt{3+\frac1{\sqrt2}}.
\]
For each fixed \(0<\gamma<\gamma_{\rm H}\), set \(d=\lfloor\gamma t\rfloor\) and \(g=2t-d\). For every sufficiently large integer \(t\), an exact two-dimensional fully permutation-symmetric code corrects \(t\) arbitrary qubit errors at \(n=(2t+1)g\). In particular,
\[
\limsup_{t\to\infty}\frac{n_{\min}(t)}{t^2}
\le 2\sqrt{3+\frac1{\sqrt2}}
=3.8507696795\ldots<\sqrt{15}.
\]
The simple choice \(\gamma=7/100\) gives leading coefficient \(3.86\). The same supports as the earlier minimal alternating grid suffice. The improvement comes from comparing the edge weight to a wider Hahn window and measuring its orthogonal-polynomial spectral projector.

## 1. Physical code and leverage

Set \(m=2t+1\). Logical word \(e\) uses weights \(gi\) with \(i\equiv e\pmod2\), with squared Dicke amplitudes \(\binom mi/2^{m-1}\). Since the signed binomial difference kills all moments of degree at most \(2t\), diagonal Knill–Laflamme holds. The gap \(2g>2t\) excludes all within-word off-diagonal errors and all nonadjacent cross edges. For the remaining adjacent edges set, up to a common factor,
\[
A_i^2=\binom mi\binom m{i+1}(n-gi)_g(gi+g)_g,\qquad 0\le i\le2t .
\]
As in the physical reduction, exact correction follows if on each parity separately there are phases \(\eta_j\) such that
\[
\sum_j a_j\eta_j p(j)=0\quad(\deg p\le d),\qquad
a_j=A_{e+2j}/A_t,\quad |\eta_j|=1.
\]
The phase choices lift along the support path to phases of the codewords themselves.

Write \(W_j=a_j^2\). The leverage of degree-\(\le d\) polynomials at a node is
\[
\mathcal L_{W,d}(j)=
\sup_{p\ne0,\,\deg p\le d}
\frac{W_j|p(j)|^2}{\sum_k W_k|p(k)|^2}.
\]
A strict upper bound of \(1/2\) for every node gives the phases. For completeness, let \(Q\) project onto the orthogonal complement of the weighted polynomial span and \(q_j=Q_{jj}>1/2\). A positive semidefinite matrix of diagonal one and range in this complement is
\[
X=Q\operatorname{diag}(u_j/q_j^2)Q .
\]
The diagonal equations are \(u+Bu=\mathbf1\), with \(B_{jj}=0\) and \(B_{jk}=Q_{jk}^2/q_k^2\) otherwise. All row sums of \(B\) are strictly less than one because \(\sum_{k\ne j}Q_{jk}^2=q_j(1-q_j)\le1/4\). Thus \(u\mapsto\mathbf1-Bu\) is a contraction of the unit cube and its fixed point is strictly positive.

If there are \(L\) nodes and \(b_j=1/\prod_{k\ne j}(j-k)\), the vectors in the complement are precisely \((b_j q(j)/a_j)_j\) with \(\deg q\le L-d-2\), by the barycentric moment identity and dimension. A real factorization of \(X\) gives real polynomials \(q_s\) of that degree with \(\sum_s q_s(j)^2=(a_j/b_j)^2\). The sum of squares is nonnegative on the real line and hence is \(|q(x)|^2\) there for a single complex polynomial \(q\) of degree at most \(L-d-2\). This follows by splitting conjugate root pairs and halving each even real-root multiplicity. The phases \(\eta_j=b_jq(j)/a_j\) have the required moments.

## 2. Physical square-root ratio slope

For centered real displacement \(x\), the positive extension of the normalized magnitude \(a(x)=A_{t+x}/A_t\) is
\[
a(x)=\prod_{\nu\ge1}(1-x^2/(t+\nu)^2)
\prod_{v=1}^{g-1}(1-x^2/(t+v/g)^2)^{1/2},\qquad |x|\le t.
\]
Let \(S\) be the sum of squared inverse denominators counted with powers \(1\) and \(1/2\). Integral comparison gives
\[
\frac{1}{t+1}+\frac{g-1}{2(t+1)^2}\le S
\le\frac1t+\frac{g-1}{2t^2}\le\frac{2-\gamma/2}{t}.
\]
In particular \(S\ge15/(8t)\) for all sufficiently large \(t\), since \(\gamma_{\rm H}<2/25\). Put \(\phi(q)=2\log a(e+2q-t)\) and \(y=(e+2q-t)/t\). Differentiating the products gives
\[
|\phi'(q)|\ge15|y|,\qquad
0\le-\phi''(q)\le\frac{32-8\gamma}{t}B(y),\qquad
B(y)=\frac{1+y^2}{(1-y^2)^2}.
\]
The slope points toward the center. It is also bounded uniformly on every fixed compact subinterval of \(-1<y<1\), since \(|\phi'|\le16|y|/(1-y^2)\).

The needed logistic transform is now that of the **square root** of the adjacent ratio,
\[
h(q)=\frac1{1+\exp(D(q)/2)},\qquad D(q)=\phi(q+1)-\phi(q).
\]
Uniformly on step intervals inside \(|y|\le3/4\),
\[
0\le h'(q)\le\frac{4-\gamma}{t}+O(t^{-2}). \tag{1}
\]
In fact \(h'=-D'/(8\cosh^2(D/4))\). With \(y_0\) the midpoint displacement, \(D=\phi'(q+1/2)+O(t^{-1})\) and \(-D'\le(32-8\gamma)(B(y_0)+O(t^{-1}))/t\). The error is uniform because \(B\) and the derivative of \(\cosh^{-2}\) are bounded in this calculation. Finally,
\[
B(y)\le1+13y^2\le\cosh^2(15y/4),\qquad |y|\le3/4 .
\]
The first inequality follows from \((B(y)-1)/y^2=(3-y^2)/(1-y^2)^2\le624/49<13\), and the second from \(\sinh^2(s)\ge s^2\). This proves (1).

## 3. Local Hahn windows

Fix
\[
\frac{\gamma}{\beta}<\kappa<\frac1{4-\gamma},
\qquad M=\lfloor\kappa t\rfloor .
\]
This is possible since \(\gamma(4-\gamma)<\beta\). Also \(\kappa<13/50\). Consider a target node \(j_0\) with \(|e+2j_0-t|\le9t/20\). Choose \(\ell\in\{0,\ldots,M-1\}\) so that \((\ell+1)/(M+1)\) is closest to \(h(j_0)\). The latter stays a fixed positive distance from both endpoints \(0,1\), so the approximation is \(O(1/M)\) uniformly and \(\ell/M\) is bounded away from both endpoints for large \(t\).

The window is \(j_0-\ell,\ldots,j_0+M-\ell\). All its displacements lie strictly within \(|y|<3/4\) for large \(t\). Indeed for nonnegative target displacement, symmetry and monotone decay of \(a\) give \(h(j_0)\ge1/2\) and \(\ell\ge M/2-O(1)\). The window then lies between displacements \(-2\kappa-O(t^{-1})\) and \(9/20+\kappa+O(t^{-1})\). For negative target displacement, the target numerator \(e+2j_0-t\) is an integer at most \(-1\). The midpoint of the first step is nonpositive, giving \(h(j_0)\le1/2\) and the reflected bounds.

Use the positive Hahn weights on \(s=0,\ldots,M\) specified by
\[
\frac{\pi_{s+1}}{\pi_s}
=\frac{(M-s)(K-s)}{(s+1)(L-M+s+1)},
\qquad K=M+\alpha,\quad L=M+\delta,
\]
where \(\alpha,\delta\ge0\) are bounded real offsets chosen to match the ratio at \(s=\ell\) exactly. For \(K=L=M\) the weight is proportional to \(\binom Ms^2\). If \(\rho\) is the desired ratio \(W_{j_0+1}/W_{j_0}\) divided by the symmetric Hahn ratio \(((M-\ell)/(\ell+1))^2\), then \(\rho=1+O(1/M)\) by the choice of \(\ell\). For \(\rho\ge1\), choose \(\alpha=(M-\ell)(\rho-1)\), \(\delta=0\). For \(\rho<1\), choose \(\alpha=0\), \(\delta=(\ell+1)(\rho^{-1}-1)\). These choices are uniformly bounded and give exact matching.

For real \(0\le s\le M-1\), write \(A=M-s,\ B=s+1,\ A'=\sqrt{A(A+\alpha)},\ B'=\sqrt{B(B+\delta)}\). The Hahn square-root logistic transform is \(h_\pi(s)=B'/(A'+B')\). Differentiation gives
\[
h_\pi'(s)\ge \frac1{A'+B'}\ge\frac1{M+1+(\alpha+\delta)/2}.
\]
For the first inequality, the derivatives of \(\sqrt{x(x+c)}\) with respect to \(x\) are at least one when \(c\ge0\). For the second, \(\sqrt{x(x+c)}\le x+c/2\). This derivative is strictly above the bound in (1) for large \(t\), since \(\kappa<1/(4-\gamma)\). Thus \(h_\pi(s)-h(j_0+s-\ell)\) increases and is zero at \(\ell\). Multiplying the adjacent-ratio comparisons on both sides yields
\[
\frac{W_{j_0+s-\ell}}{W_{j_0}}\ge\frac{\pi_s}{\pi_\ell},
\qquad 0\le s\le M.
\]
Dropping the nodes outside the window therefore bounds the physical leverage by the Hahn leverage \(\mathcal L_{\pi,d}(\ell)\).

## 4. Hahn spectral probability has a uniform gap below one half

This calculation needs only the elementary Hahn difference operator. Set
\[
B_s=(M-s)(K-s),\qquad D_s=s(L-M+s).
\]
The operator
\[
(\mathcal D f)(s)=B_s(f(s+1)-f(s))+D_s(f(s-1)-f(s))
\]
is self-adjoint in \(\ell^2(\pi)\) by detailed balance. It preserves degree. On the leading term of a polynomial of degree \(k\), its eigenvalue is \(-k(K+L+1-k)\), by expanding both differences. These eigenvalues are distinct for \(0\le k\le M\), and the corresponding eigenvectors are the orthogonal polynomials of those degrees. Thus the degree-\(\le d\) leverage at \(\ell\) is the spectral probability of a value at most \(d(K+L+1-d)/M^2\) for the real symmetric Jacobi matrix \(H=-\mathcal D/M^2\) conjugated by multiplication with \(\sqrt\pi\). Its diagonal and adjacent entries are \((B_s+D_s)/M^2\) and \(-\sqrt{B_sD_{s+1}}/M^2\). This is the finite Hahn difference equation.

Along any subsequence with \(\ell/M\to\lambda\), the entries at fixed displacements from \(\ell\) tend to
\[
a=\lambda^2+(1-\lambda)^2,\qquad -b=-\lambda(1-\lambda)
\]
on the diagonal and adjacent diagonals. A moment of fixed order at coordinate \(\ell\) sums the products of entries along all closed nearest-neighbor paths, allowing diagonal steps. These converge to the moments of \(a+2b\cos\Theta\) with uniform \(\Theta\in[0,\pi]\). If a boundary is at bounded distance then \(b=0\), so all contributions with adjacent steps vanish and the same statement holds. Bounded spectral supports, also immediate from the eigenvalues above, give weak convergence.

The threshold tends to
\[
\tau=(\gamma/\kappa)(2-\gamma/\kappa)<1/2,
\]
since \(\gamma/\kappa<\beta\). The limiting law has no atom at \(\tau\). For \(b>0\), \(a\ge1/2\) and \(2b\le1/2\), so its probability of being at most \(\tau\) is at most \(\Pr(\cos\Theta\le2\tau-1)<1/2\). When \(b=0\) that probability is zero. By subsequential compactness the bound is uniform among the central windows.

## 5. Tails and the all-radius recipe

For a right-tail target with displacement at least \(9t/20\), choose the \(d+1\) inward nodes \(j_0-(d+1)-s\), \(0\le s\le d\). They stay to the right of center for all sufficiently large \(t\), since \(\gamma<2/25\). On the segment to the nearest selected node, displacement divided by \(t\) is at least \(7/25\) for all sufficiently large \(t\). Thus \(-\phi'\ge21/5\) and the physical outer-to-inner weight ratio is at most \(\exp[-(21/5)(d+1)]\) for every selected node. The coefficient absolute sum of the Lagrange extrapolation for \(p(j_0)\) from these nodes is at most \(2^{3d+1}\), by the binomial bound in the prior comparison. Explicitly, with \(c=d+1\), each coefficient is at most \(\binom{c+d}d\binom ds\). Weighted Cauchy–Schwarz then bounds the leverage by
\[
2^{6d+2}\exp[-(21/5)(d+1)]\longrightarrow0
\]
since \(6\log2<21/5\). Reflect to treat the other tail.

The strict central and tail gaps give maximum leverage below one half on both parities at every sufficiently large \(t\). Section 1 gives actual unit phases and therefore an exact code. At these supports, the first unmatched diagonal moment is degree \(2t+1\), so the resulting distance is exactly \(2t+1\).

The argument does not require an explicit onset. At any integer radius, one can test the exact rational physical weights for the strict leverage criterion using the existing Gram test and algebraic phase reconstruction. If it fails, use the ordinary gnu spacing \(2t+1\), for which cross edges are out of range and the same binomial moment identity suffices. This specifies a valid construction at every radius, and the shorter branch is guaranteed throughout the asymptotic tail. A single adaptive recipe can test every integer slack \(0\le d\le\lfloor2t/25\rfloor\) and take the largest one that passes, with the same fallback. For every fixed \(\gamma<\gamma_{\rm H}\), it eventually achieves at least \(\lfloor\gamma t\rfloor\), so this one recipe gives the displayed limiting coefficient. No priority claim is made for the quantitative comparison.

## Finite example

At \(t=200,d=14\), the construction uses \(n=154786\) qubits and has exact distance 401. The independent interval checker builds the integer physical weights and verifies every leverage inequality in 384-bit outward Arb arithmetic. Certified upper bounds on maximum leverage are \(0.497378\) and \(0.489299\) on the two parities.
