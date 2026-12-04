# Whole-pencil support and angular constraints

A doublet correcting three arbitrary qubit errors at length at most 37 must occupy **at least ten Dicke weights on every collective axis**. The new exclusion is for nine occupied weights and covers arbitrary complex phases. It combines a general projective shift inequality, an odd-radius Chebyshev argument, and a rational chord inequality for the collinear logical case. The supplied scalar bounds leave lengths 33 through 37.

For arbitrary supports, the projective shift inequality below becomes weak as the support grows. Uniform sign variation by itself cannot bridge that gap. Generic non-codes can satisfy all the requisite sign-count tests simultaneously on all axes and throughout the logical pencil with \(n\) only linear in the tested cutoff. No numerical code search was used.

## Set-up and the projective shift inequality

Let \(k=2t\), \(S\) be the set of occupied normalized Dicke rows in one collective axis and \(L=|S|\). Write \(c_w\in\mathbb C^2\) for the column of logical row coefficients, \(G_w=c_wc_w^*\) and \(H_{uv}=(c_uc_v^*)_0\), with subscript zero denoting traceless part. The diagonal and band moment descriptions  agree with Vandermonde interpolation. In particular put

\[
V_s(x)=\prod_{w,w+s\in S}(x-w),\quad
m_s=\#\{w:w,w+s\in S\},\quad p_s=m_s-k+s-2 .
\]

For \(s>0\) with \(m_s>0\), the traceless edge data are \(H_{w,w+s}=R_s(w)/(V_s'(w)W_s(w))\), where \(\deg R_s\le p_s\) and \(W_s(w)=\sqrt{(n-w)_{\underline s}(w+s)_{\underline s}}>0\). The polynomial representation follows from all moments through degree \(k-s\). Every edge is nonzero because a nonzero rank-one matrix cannot be scalar. The diagonal numerator \(\mathbf v(x)\) is the real Pauli vector of \(R_0\), with \(\deg\mathbf v\le p_0=L-k-2\). Each occupied row direction is

\[
\mathbf n_w=\operatorname{sgn}(V_0'(w))\,\frac{\mathbf v(w)}{\|\mathbf v(w)\|}.
\]

The following use of the edge matrices imposes more than their scalar squared magnitudes. One may first divide a scalar polynomial gcd from \(\mathbf v\); this can change the sign in the last formula but leaves the direction up to sign.

**Projective shift inequality.** If the resulting real \(\mathbf v\) has degree \(d\) and \(Q(x)=\mathbf v(x)\cdot\mathbf v(x)\) is not a square over \(\mathbb C\), then every nonempty detected positive shift satisfies

\[
\boxed{\quad m_s\ge2(k-s)+4-2d.\quad} \tag{1}
\]

Write \(R_s(x)=\mathbf h(x)\cdot\boldsymbol{\sigma}\) with complex polynomial \(\mathbf h\). At each shift start \(x\), multiply the physical edge by \(V_s'(x)W_s(x)\) and write its rank-one lift as \(E=\tau I+\mathbf h(x)\cdot\boldsymbol{\sigma}\). The two endpoint range equations \((\mathbf n_x\cdot\boldsymbol{\sigma})E=E\) and \(E(\mathbf n_{x+s}\cdot\boldsymbol{\sigma})=E\) give \(\mathbf n_x\cdot\mathbf h=\mathbf n_{x+s}\cdot\mathbf h=\tau\) by taking traces. Rank one gives \(\tau^2=\mathbf h\cdot\mathbf h\). Thus

\[
(\mathbf h\cdot\mathbf v)^2-Q(\mathbf h\cdot\mathbf h),\qquad
(\mathbf h\cdot\mathbf v(\,\cdot+s))^2-Q(\,\cdot+s)(\mathbf h\cdot\mathbf h)
\tag{2}
\]

both vanish at all \(m_s\) starts. Their degrees are at most \(2p_s+2d\). They cannot both vanish identically. Otherwise a nonzero \(\mathbf h\cdot\mathbf h\) would make \(Q(x)/Q(x+s)\) a rational square. The finite nonempty set of odd-multiplicity roots of a nonsquare \(Q\) cannot be invariant under translation by \(s\ne0\). If \(\mathbf h\cdot\mathbf h=0\) identically, both dot products in (2) vanish identically. The cross product \(\mathbf v(x)\times\mathbf v(x+s)\) is nonzero on a real open interval, since otherwise the projective map of \(\mathbf v\) would be rational and periodic, hence constant. Constancy would make \(Q\) a square. On that interval the two orthogonalities put \(\mathbf h\) on the complex line spanned by a nonzero real vector. Its bilinear self-product vanishes only for the zero vector, contradicting \(R_s\ne0\). This proves \(m_s\le2p_s+2d\), hence (1).

For instance, if the least gap occurs at \(s\le k\), then \(m_s\le L-1=k+1+p_0\), so \(2s\ge k+3-p_0-2d\). This is a conditional span restriction for arbitrary supports. At full support \(p_0=n-k-1\), so the bound can become vacuous before giving a length law. Norm-square polynomials also occur algebraically, such as \((2x,1-x^2,0)\) with squared norm \((1+x^2)^2\); the nonsquare hypothesis cannot be dropped from the argument in (2).

## An affine refinement at the first support above the minimum

Now take \(L=k+3\). If the diagonal Pauli axes are not all the same unoriented line, \(\mathbf v\) is affine with independent constant and linear parts. Choose a logical basis in which it lies in the \(xz\) plane, and normalize its complex coordinate by \(Q_1(x)=x-z_0\) with \(\operatorname{Im}z_0\ne0\). Then each row has a real unit spinor up to phase, represented by \((\cos\alpha_i,\sin\alpha_i)\) at \(w_i\), where

\[
e^{2i\alpha_i}=\epsilon_i\,Q_1(w_i)/|Q_1(w_i)|,\qquad
\epsilon_i=(-1)^{L-1-i}.
\]

For a positive shift \(s\le k\), put \(N_s(x)=Q_1(x)Q_1(x+s)\), \(D_s(x)=\overline{N_s(\bar x)}\) and \(R(x)=\operatorname{Re}(Q_1(x+s)\overline{Q_1(x)})\) on the real line. Let \(A=Z+iX,\ B=Z-iX,\ C=R_{s,12}-R_{s,21}\), where \(Z=(R_{s,11}-R_{s,22})/2\) and \(X=(R_{s,12}+R_{s,21})/2\). At an edge the normalized real spinor outer product has \(Z=\cos(\alpha_i+\alpha_j)/2,\ X=\sin(\alpha_i+\alpha_j)/2,\ C=\sin(\alpha_j-\alpha_i)\), up to a common nonzero complex factor. Consequently the three polynomials

\[
F=N_s B^2-D_s A^2,\qquad
G=N_s(2AB-C^2)-2R A^2,\qquad
H=D_s(2AB-C^2)-2R B^2
\tag{3}
\]

vanish at all starts. For the second formula, use \(2AB-C^2=\cos(2(\alpha_j-\alpha_i))/2\) and \(\cos(2(\alpha_j-\alpha_i))=\epsilon_i\epsilon_j R(x)/|N_s(x)|\), with the square of the common factor on both sides. The first polynomial is nonzero because \(N_s/D_s\) has four distinct simple zeros and poles in total, so it is not a rational square.

All three degrees are at most \(2p_s+2\), and the identity \(D_sG-N_sH=2RF\) precludes \(m_s=2p_s+2\). Indeed the three polynomials would then be constant multiples of \(V_s\), while \(D_s,N_s,R\) are linearly independent. To see independence, center \(y=x-\operatorname{Re}z_0+s/2\), and put \(b=\operatorname{Im}z_0\). The difference \(D_s-N_s\) is a nonzero linear term, and \(R-(D_s+N_s)/2=2b^2\). This would force all multiples zero. Hence

\[
m_s\le 2p_s+1,\qquad m_s\ge2(k-s)+3 . \tag{4}
\]

Since \(m_s\le2t+2\), the minimum gap is at least \(t+1\). Therefore every detectable positive shift connects only consecutive occupied rows.

## Odd-radius exclusion of the smallest candidate shift

**Theorem.** If \(L=2t+3\), \(t\ge3\) is odd, and the diagonal axes are noncollinear, the minimum gap is at least \(t+2\), hence \(n\ge(2t+2)(t+2)\).

Suppose \(s=t+1\) occurs. Equation (4) forces \(m_s\ge2t+1\), so its starting indices are all \(2t+2\) eligible adjacent indices or all but one. As the sign of \(\operatorname{Im}Q_1(x)\) is constant, choose a continuous argument \(\phi(x)\) valued in one open half-plane angle interval, and define

\[
\mathcal L(x)=\sqrt{|Q_1(x)Q_1(x+s)|}\,
 \exp\bigl(i(\phi(x)+\phi(x+s))/2\bigr).
\]

Then \(\mathcal L(x)^2=N_s(x)\) and \(\mathcal L(x)/x\to1\) at both real infinities. The \(2t\) real functions \(x^\ell\operatorname{Re}\mathcal L,\ x^\ell\operatorname{Im}\mathcal L\) for \(0\le\ell<t\) form a strict Chebyshev system on the whole real line. To prove this, a nonzero real combination is \(\operatorname{Re}(P\mathcal L)\), with \(P\) complex polynomial of degree at most \(t-1\). The nonzero real polynomial

\[
\operatorname{Im}(P^2 N_s)=2\operatorname{Re}(P\mathcal L)\operatorname{Im}(P\mathcal L)
\]

has degree at most \(2t\). It is nonzero by the nonsquare ratio \(N_s/D_s\). When it has degree \(2t\), the leading coefficient of \(P\) has both parts nonzero, and \(\operatorname{Im}(P\mathcal L)\) has opposite end signs because \(t\) is odd. Its real zero supplies at least one root counted with multiplicity beyond the distinct zeros of the real part, even if the two parts share that zero. Thus the real part has at most \(2t-1\) distinct zeros in every case.

For a strict Chebyshev system of \(m\) real functions on \(\mathbb R\), any nonzero real coefficient string annihilating evaluations of all its functions has at least \(m\) sign changes, after dropping zeros. If it had fewer, choose one separator in each sign-change gap and put all remaining \(m-1\) test zeros outside the node range. The determinant of the \(m-1\) evaluations at test zeros together with one variable evaluation is a member of the span that changes sign at precisely those zeros. Indeed ordered \(m\)-point determinants are continuous, nonvanishing, and have constant sign. The variable-column permutations give alternating signs. A suitable overall sign makes all summands of the annihilation sum positive, a contradiction.

At a shift start \(x=w_i\), let \(y=w_{i+1}=x+s\), so the row axes have signs \(\epsilon_i,-\epsilon_i\) relative to the affine directions. For some \(\rho_i\in\{\pm1\}\),

\[
e^{i(\alpha_i+\alpha_{i+1})}=\rho_i i\mathcal L(x)/|\mathcal L(x)|,\qquad
\sin(\alpha_{i+1}-\alpha_i)=\rho_i\epsilon_i\gamma_i,\quad
\gamma_i=\cos((\phi(y)-\phi(x))/2)>0 .
\]

The second formula follows by subtracting \(e^{2i\alpha_i}\) from \(e^{2i\alpha_{i+1}}\) and dividing by \(2i e^{i(\alpha_i+\alpha_{i+1})}\). Absorb \(\rho_i\) into the complex physical edge coefficient, including its nonzero amplitude and \(W_s(x)\). Choose one real phase projection of all such coefficients that avoids zeros. The two symmetric moment equations through degree \(k-s=t-1\) mean that these real projected weights divided by \(|\mathcal L(x)|\) annihilate the Chebyshev system. Their signs thus change at least \(2t\) times. The skew-moment weights have those same signs multiplied by \(\epsilon_i\), since \(\gamma_i>0\). If all starts are present, this alternating multiplication leaves at most one change. If one start is missing, the first sequence strictly alternates and the \(\epsilon_i\)'s have at most one repeated sign, again leaving at most one change. But the \(t\) skew polynomial moments require at least \(t\) changes. This contradiction proves the theorem.

## The collinear nine-row case at radius three

At \(L=k+3\) with collinear diagonal axes, one logical rotation makes supports disjoint and the signed probabilities proportional to \(q(w_i)/V'_0(w_i)\) for a real affine \(q\) nonzero on \(S\). Labels alternate except for at most one repeated pair at a sign change of \(q\). Each label has \(t+1\) or \(t+2\) rows. If the minimum gap were at most \(t\), any oriented crossing group for that gap has at most \(t+1\) edges because one label has only that many nodes and the shift is injective. It would need \(k-s+2\ge t+2\). A same-label minimum gap is also impossible because every minimum-gap pair is adjacent and at most one such pair is same-label. Thus minimum gap is at least \(t+1\). Only adjacent detectable pairs remain. A repeated-label gap, if present, must then be at least \(k+1\), since the one same-logical traceless edge cannot satisfy even the zeroth moment.

Now let \(t=3\), \(n\le37\). If there is a repeated label, the seven crossings each cost at least four and the repeat costs at least seven. There are at most two spare units of length. A crossing gap of five needs three in its orientation, and a crossing gap of six needs two. Neither count fits the budget, so all seven crossings have gap four. Their orientations alternate as one travels the sorted list of crossings, giving counts four and three. Each orientation needs four, a contradiction.

Without a repeat, the eight crossing gaps alternate orientations. Some gap is four, since eight gaps of five already cost 40. Its orientation must use four such gaps. The other orientation either also has four such gaps or has minimum gap five. In the latter case the width budget allows at most one gap six and no larger gap, and one gap six in that orientation is impossible. Thus only the uniform four-grid of span 32 and alternating gaps four and five of span 36 remain.

Reflecting the axis if needed, use the orientation of gap-four edges at even starting indices. Its four starting nodes \(x_j=x_0+jh\), \(j=0,1,2,3\), have \(h=8\) or \(9\) and pair all support nodes except the right endpoint \(U\). Four sources at shift four are exactly the moment minimum, so their squared magnitudes after dividing by squared source barycentric weights must be equal. Factoring the physical barycentric weights gives, up to one common factor,

\[
\frac{g_j\,|q(x_j)q(x_j+4)|}{D_j},\quad
g_j=\frac{(n-x_j)_{\underline 4}(x_j+4)_{\underline 4}}
{(U-x_j)(U-x_j-4)},\quad
D_j=\prod_{i\ne j}((x_j-x_i)^2-16).
\]

For equally spaced sources \(D_0=D_3>D_1\). The product \(|q(x)q(x+4)|\) is positive and log-concave on \([x_0,x_3]\) because the strictly alternating case has \(q\) of constant nonzero sign throughout the occupied span. Also \(g_1^3>g_0^2g_3\) in every possible placement with \(n\le37\). The smallest of the 24 exact ratios is \(243128481839474/3805111333125>63\). Thus the numerator at \(x_1\) exceeds the geometric chord, in particular the smaller endpoint numerator, while its denominator is smaller. Equal adjusted magnitudes are impossible.

The noncollinear theorem requires \(n\ge40\) at nine weights and \(t=3\). The collinear rational chord argument completes the exclusion through 37. Combining with the known eight-weight exclusion gives the claimed minimum support of ten on every axis.

## What rotation can force

Let \(L_w\) be the physical Dicke eigenline over the collective axis sphere \(S^2=\mathbb{CP}^1\). The weight-\(w\) eigenline is the symmetric tensor product of \(n-w\) copies of the tautological line and \(w\) of its orthogonal complement, so \(c_1(L_w)=-(n-2w)\). On a pencil with full support on every axis, projection into the logical plane gives a nowhere-zero map of \(L_w\) into that plane. Its resulting projective row-direction map \(b_w:S^2\to\mathbb{CP}^1\) has degree \(n-2w\). The coincidence index of \(b_w,b_v\) is \(2(n-w-v)\), using the diagonal class of \(S^2\times S^2\). For \(b_w\) and the orthogonal-line map of \(b_v\) the index is \(2(v-w)\), since taking the orthogonal line is the target antipodal map. Thus, for each \(w\ne v\), an axis with two orthogonal row lines exists, and an axis with equal lines exists whenever \(w+v\ne n\). Without full support, the determinant section still has a zero when \(w+v\ne n\), although an occupied row can disappear there.

These forced coincidences need not stack. At a fixed axis, a zero row places the pencil in a coordinate hyperplane, of complex codimension two in \(\operatorname{Gr}_{\mathbb C}(2,n+1)\). Two prescribed different row alignments also have complex codimension at least two on the locus with no zero rows. For overlapping pairs this is the rank-one condition on three rows, and for disjoint pairs it is two independent determinants. Varying the axis restores just two real dimensions. The incidence sets therefore project to measure-zero sets of pencils. Generic pencils have full support on every axis and no axis that aligns two different pairs at once. This is a quantitative obstruction to deducing a sparse axis solely from rules about the topology of the logical row directions.

## Uniform sign variation is too weak even with all rotations

**Proposition.** There is an absolute \(c>0\) such that for all large \(n\), some non-code logical planes have at least \(cn\) sign changes in each of the following sequences, simultaneously over all collective axes:

- The rank-one row evaluations against every nonzero traceless Hermitian logical test on the diagonal band.
- Every real phase projection of the complex row-pair evaluations against every nonzero logical test on each positive band \(s\le n/2\).

Here the sequence is indexed by all admissible starting weights, and zeros are dropped when counting sign changes. Positive factorial weights on the entries do not affect the statement. It follows that the moment sign-count conditions alone cannot imply an unrestricted quadratic lower law.

For a proof choose an \((n+1)\times2\) matrix \(G\) with independent standard complex Gaussian coordinates. At each fixed collective rotation its rows remain independent two-dimensional complex Gaussians. With probability tending to one, \(\tfrac12(n+1)I\preceq G^*G\preceq2(n+1)I\). Orthonormalize the columns. A unit-norm traceless Hermitian logical tester becomes, up to an irrelevant positive scale, a Hermitian \(H\) whose positive and negative eigenvalues have absolute values between \(1/2\) and \(2\). For positive bands a unit-norm arbitrary complex tester, with its phase absorbed, becomes a complex \(H\) with \(1/2\le\|H\|\le2\). This follows by the congruence \(H=(n+1)(G^*G)^{-1/2}A(G^*G)^{-1/2}\) on the good Gram event.

For fixed axis, \(H\), and band, a uniformly positive probability gives robust opposite signs at a pair of consecutive starting weights. On the diagonal, put two rows in small balls about unit eigenvectors of the two signs. For \(s\ge2\), the consecutive starts give four distinct independent rows. Put their values close to singular directions of \(H\) that give positive and negative evaluations. For \(s=1\) there are three rows with the middle shared. Choose its unit vector with overlaps at least \(1/\sqrt2\) with both a top left and top right singular vector, by phasing and adding those vectors. Then both \(H\) and \(H^*\) applied to it have norm at least \(1/(2\sqrt2)\). The other two rows can be placed near normalized output vectors with the signs chosen independently. Uniform small ball radii work because \(\|H\|\le2\), giving a uniform positive sign margin and Gaussian probability. For \(s\ge2\), two candidate four-row sets conflict only when their starts differ by a difference of two offsets in \(\{0,1,s,s+1\}\). Hence at least a fixed fraction of all candidate starts can be chosen with disjoint sets, by a greedy packing. For \(s=0,1\) use intervals of two or three rows. There are linearly many independent robust events uniformly in \(s\le n/2\).

The probability of fewer than a suitable fixed fraction of successes is exponentially small in \(n\) by the elementary binomial tail bound. The tensor-power representation has operator Lipschitz constant at most \(n\) in the single-spin unitary matrix norm. On the Gram event the row norms are at most \(\sqrt{2(n+1)}\). Hence polynomial-size nets with meshes of order \(n^{-2}\) on the collective rotations and \(n^{-1}\) on the bounded logical testers preserve the robust signs by taking small enough absolute mesh constants. Union bounds over the nets and all bands preserve positive probability, since their combined sizes grow only polynomially. This proves the simultaneous assertion after orthonormalization. Finally, \(G^*J_zG\) being proportional to \(G^*G\) is a proper algebraic condition on the Gaussian preframe. For instance columns at two distinct Dicke weights violate it, so the condition has measure zero. The selected planes may therefore fail the very first scalar compression while retaining all the sign changes.

The information lost in this relaxation is the common magnitudes and cross-band phases of a single physical pencil. They are exactly what the projective shift argument uses at low support. Extending that coupling to dense supports remains the obstacle.

### Exact chord calculation
