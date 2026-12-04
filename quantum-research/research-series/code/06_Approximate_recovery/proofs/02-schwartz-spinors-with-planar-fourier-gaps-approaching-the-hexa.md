# Schwartz spinors with planar Fourier gaps approaching the hexagonal value

For each \(0<\rho<\sqrt{4\pi/\sqrt3}\), there exist two orthonormal Schwartz wavefunctions whose Bargmann spinor \((F_0,F_1)\) has all three traceless Husimi components Fourier-supported outside \(|\xi|<\rho\). Each weighted squared amplitude is integrable. The planar gap condition therefore permits decaying profiles arbitrarily close to the hexagonal gap. The construction concerns the planar necessary condition. The finite-spin equations add a separate global requirement.

More generally, every bounded weighted spinor with gap \(\rho\) can be regularized to a Schwartz doublet with any smaller gap. Thus optimization over arbitrary bounded weighted planar spinors has the same gap supremum as optimization over orthonormal one-mode oscillator codes. The proof appears below.

## Exact supports of the Weyl matrix elements

Use position coordinate \(x\) and the Weyl convention
\[
(W(u,v)\psi)(x)=e^{iv(x-u/2)}\psi(x-u).
\]
Fix \(a>0\), take a nonzero \(\varphi\in C_c^\infty((-\epsilon,\epsilon))\) of norm one with \(2\epsilon<a\), and choose a nonzero smooth periodic function \(b\) supported in the arc \((-\delta,\delta)\) of \(\mathbb R/(2\pi\mathbb Z)\), with \(2\delta<\pi\). Expand \(b(\theta)=\sum_j c_j e^{ij\theta}\). Form
\[
\psi_e(x)=\sum_{j\equiv e\pmod2}c_j\,\varphi(x-ja),\qquad e=0,1.
\]
The coefficients decay superpolynomially and the translated supports are disjoint. Thus both \(\psi_e\) are Schwartz and orthogonal to each other.

In \(\langle \psi_e,W(u,v)\psi_f\rangle\), write \(d=j-k\) for the difference between the index of a bump in the bra and in the ket. With \(x=ja+y\), the factor excluding the coefficient pair and the lattice-character factor is
\[
I_d(u,v)=e^{-ivu/2}\int_{\mathbb R}\overline{\varphi(y)}e^{ivy}\varphi(y+da-u)\,dy,
\]
which vanishes unless \(|u-da|\le 2\epsilon\). It is independent of \(j\) for fixed \(d\). The remaining sum over \(j\equiv e\) is
\[
\sum_{j\equiv e\pmod2}\bar c_jc_{j-d}e^{ijva}
=\tfrac12\bigl[S_d(va)+(-1)^eS_d(va+\pi)\bigr],\qquad
S_d(\theta)=\sum_j \bar c_jc_{j-d}e^{ij\theta}.
\]
All sums converge absolutely. As a periodic function, \(S_d\) is the convolution, with normalized Haar measure, of \(\overline{b(-\theta)}\) and \(e^{id\theta}b(\theta)\). Hence its support lies in \([-2\delta,2\delta]\) modulo \(2\pi\), uniformly in \(d\).

The bra and ket parities impose \(d\equiv e-f\pmod2\). Thus each off-diagonal matrix element is supported within the closed \((2\epsilon,2\delta/a)\) coordinate boxes about the points \((da,\pi k/a)\) with odd \(d\). For the difference of the two diagonals, \(d\) is even and the terms with \(S_d(va)\) cancel, leaving only odd \(k\). Therefore all traceless entries are supported in boxes about
\[
\bigl(a\mathbb Z\times (\pi/a)\mathbb Z\bigr)
\setminus\bigl(2a\mathbb Z\times (2\pi/a)\mathbb Z\bigr).
\]
In particular the norms of \(\psi_0,\psi_1\) coincide and are nonzero. At \(u=v=0\), each norm squared is \(S_0(0)/2=\sum_j|c_j|^2/2\), since \(S_0(\pi)=0\). Divide both by the common norm.

## Triangular covariance and the Husimi convention

The rectangular logical lattice just obtained has area \(\pi\). A real determinant-one linear map \(S\) sends it to a triangular lattice of area \(\pi\) with shortest length \(L=\sqrt{2\pi/\sqrt3}\). It can be implemented by a unitary \(U\) preserving Schwartz functions and satisfying \(U W(u,v)U^{-1}=W(S(u,v))\). This follows directly by factoring \(S\) into dilations and shears with quarter-turn conjugations. Dilation \(\psi(x)\mapsto\lambda^{-1/2}\psi(x/\lambda)\) sends \((u,v)\) to \((\lambda u,v/\lambda)\), chirp multiplication by \(e^{i\beta x^2/2}\) sends it to \((u,v+\beta u)\), and Fourier transform sends it to \((v,-u)\). The traceless Weyl entries of the transformed pair are supported on the images of the boxes. Their distance from zero is at least
\[
L-\|S\|\sqrt{(2\epsilon)^2+(2\delta/a)^2}.
\]
The box widths can be arbitrarily small and strictly positive.

For the Bargmann transform
\[
(B\psi)(w)=\pi^{-1/4}\int_{\mathbb R}e^{-x^2/2+\sqrt2 xw-w^2/2}\psi(x)\,dx,
\qquad (T_c G)(w)=e^{-\bar c w-|c|^2/2}G(w+c),
\]
direct substitution gives \(B W(u,v)B^{-1}=T_{(-u+iv)/\sqrt2}\). In the ordinary angular Fourier convention \(e^{-i\operatorname{Re}(\bar\xi w)}\), the Husimi matrix satisfies
\[
\int_{\mathbb C}\frac{d^2w}{\pi}\,e^{-|w|^2-i\operatorname{Re}(\bar\xi w)}\overline{F_e(w)}F_f(w)
=e^{-|\xi|^2/8}\langle F_e,T_{-i\xi/2}F_f\rangle.
\]
For polynomials, this follows from the Fock reproducing kernel \(e^{z\bar w}\). Projecting the exponential multiplier times \(F_f\) gives \(e^{-i\bar\xi z/2-|\xi|^2/4}F_f(z-i\xi/2)\). Projection composed with the unit-modulus multiplier is bounded, as is the stated magnetic translation operator, so the identity extends to all Fock vectors by density. Thus \(|\xi|=\sqrt2|(u,v)|\) in the support statement. Taking \(\epsilon,\delta\) sufficiently small proves the claimed gap. The weighted total Husimi probability is bounded by the Fock reproducing estimate and has finite integral. It vanishes at infinity since normalized evaluation of any fixed Fock polynomial does, and polynomials are norm dense with evaluation norms uniformly one after the Gaussian factor. Hence these examples also admit the maximum normalization used in the planar limit.

The Fourier gap also means exact scalar compression of all Weyl operators with \(|(u,v)|<\rho/\sqrt2\). Differences of two displacements in the disk of radius \(\rho/(2\sqrt2)\) lie in the scalar-compression disk, so this supplies exact correction for errors drawn from the smaller disk.

## Regularization of any bounded weighted spinor

Let the entire functions \(F,G\) satisfy \(|F(w)|^2+|G(w)|^2\le C e^{|w|^2}\), with at least one nonzero, and suppose their traceless Husimi field has a positive Fourier gap in the sense of tempered distributions. Their Bargmann coefficients in the normalized basis \(w^j/\sqrt{j!}\) obey \(|b_j|\le C'(1+j)^{1/4}\) by Cauchy's estimate on \(|w|=\sqrt j\) and Stirling's formula. The corresponding Hermite expansions define tempered Schrödinger distributions. Their finite Hermite truncations converge distributionally because coefficients of Schwartz tests decay faster than every power of \(j\), by repeated application of the oscillator Hamiltonian. The analogous estimate with a separate oscillator in each variable shows convergence of the tensor products of the two one-variable expansions.

For such inverse Bargmann distributions \(f,g\), define the distributional Weyl entry \(\chi_{fg}(u,v)\) by the linear change of variables \((x,y)=(s+u/2,s-u/2)\) in \(\bar f(x)\otimes g(y)\) followed by the partial Fourier transform in \(s\) with sign \(+ivs\). This agrees with \(\langle f,W(u,v)g\rangle\) for Schwartz vectors. The Gaussian relation between Husimi and Weyl entries above extends distributionally to this setting. In fact, for finite Bargmann truncations \(F_N\), the bound on \(b_j\) and Cauchy–Schwarz give uniformly
\[
e^{-|w|^2/2}|F_N(w)|\le C'\sum_{j\ge0}(1+j)^{1/4}\sqrt{\Pr(X=j)}\le C''(1+|w|^2)^{3/2},\qquad X\sim\mathrm{Pois}(|w|^2).
\]
For the last step split off the square-summable factor \((1+j)^{-1}\) and use the third Poisson moment. This uniform polynomial bound and local convergence imply convergence of the Husimi products in distributions. The Weyl entries converge by tensor-product convergence and continuity of the linear change and partial Fourier transform. Multiplication by the Gaussian passes to the distributional limit. The Gaussian is nonzero on every compact set, so a Husimi gap \(\rho\) implies a Weyl gap \(r=\rho/\sqrt2\) for all traceless entries.

Take a smooth real approximate-identity bump \(a_\epsilon\) supported in the Weyl displacement disk of radius \(\epsilon\), and set \(A_\epsilon=\int a_\epsilon(u,v)W(u,v)\,du\,dv\). Its integral kernel is
\[
K_\epsilon(x,y)=\int a_\epsilon(x-y,v)e^{iv(x+y)/2}\,dv.
\]
It is Schwartz in \((x,y)\), by compact support in \(x-y\) and integration by parts in \(v\). Hence \(A_\epsilon\) maps tempered distributions into Schwartz functions. For Schwartz inputs, the Weyl law expresses the Weyl entry of \((A_\epsilon f,A_\epsilon g)\) as an average of \(\chi_{fg}(z-x+y)\) times smooth Weyl phases and \(\overline{a_\epsilon(x)}a_\epsilon(y)\). This identity extends to the tempered inputs by the finite Hermite truncations. On the left they converge after Schwartz smoothing, as can be seen from the rapid Hermite coefficient decay of the kernel. On the right they converge distributionally. More explicitly, testing against a smooth compactly supported function of \(z\) gives a smooth compactly supported test of \(\chi_{fg}\) whose support lies within \(2\epsilon\) of the original test support. The same identity acts on all four matrix entries. It follows that the transformed traceless Weyl entries vanish in the disk \(|z|<r-2\epsilon\).

The operators \(A_\epsilon\) converge to the identity on distributions in the weak topology, by strong continuity of Weyl translations on Schwartz tests. For sufficiently small \(\epsilon\) the transformed pair is nonzero. The Weyl gap at zero makes its two norms equal and their mixed inner product zero. A common rescaling gives an orthonormal Schwartz pair. Taking \(2\epsilon<r-\rho'/\sqrt2\) preserves any prescribed smaller Husimi gap \(\rho'<\rho\). Conversely every orthonormal oscillator pair is a bounded weighted Bargmann spinor by the reproducing estimate. This establishes equality of the two gap suprema. The resulting oscillator formulation fits the displacement-error setting of the continuous MacWilliams identities.

As a direct upper bound on the common supremum, away from common spinor zeros the holomorphic ratio yields \(\Delta\log p=4(J-1)\) with \(J=|FG'-GF'|^2/(|F|^2+|G|^2)^2\), and \(\lvert\nabla(h/p)\rvert^2=8J\). This gives \(|\nabla h|^2=8p^2+2p\Delta p-|\nabla p|^2\), extending by continuity across zeros. For the Schwartz pair integration by parts gives \(\int|\nabla h|^2=8\int p^2-3\int|\nabla p|^2\). Fourier support gives \((\rho')^2\int p^2\le\int|\nabla h|^2\), hence \(\rho\le\sqrt8\) since \(\rho'\) can approach \(\rho\). This is the planar form of the basic spin energy bound.

## Quantitative planar upper bound from Laguerre signs

Write \(z=(u,v)\) for real Weyl displacement coordinates, and set
\[
A(z)=|\operatorname{Tr}(P W(z))|^2,\qquad
B(z)=\operatorname{Tr}(P W(z)P W(z)^*),
\]
where \(P\) projects onto an orthonormal Schwartz doublet. For \(\sigma(z,\zeta)=v\zeta_u-u\zeta_v\), write \(\mathcal F_\sigma a(z)=(2\pi)^{-1}\int e^{i\sigma(z,\zeta)}a(\zeta)\,d^2\zeta\). Weyl Plancherel gives \(B=\mathcal F_\sigma A\). Indeed, the characteristic map \(C\mapsto\operatorname{Tr}(W(\zeta)^*C)\) preserves the Hilbert–Schmidt pairing with measure \(d^2\zeta/(2\pi)\), by the midpoint coordinate change and ordinary one-dimensional Plancherel on the integral kernel of \(C\). Conjugation by \(W(z)\) multiplies the characteristic by \(e^{i\sigma(z,\zeta)}\). Apply the pairing to \(P\) and \(W(z)PW(z)^*\).

Use \(x=|z|^2/2=|\xi|^2/4\). The Husimi Fourier relation gives total-density Fourier power proportional to \(e^{-x}A(z)\). The sum of the three traceless Fourier powers is proportional, by the orthonormal Pauli basis divided by \(\sqrt2\), to \(e^{-x}(2B(z)-A(z))\), with the same proportionality constant. These are nonnegative infinite-volume densities on the \(z\) plane. For each \(j\ge0\), the radial function \(e^{-x}L_j(2x)\) is a \(\mathcal F_\sigma\) eigenfunction with eigenvalue \((-1)^j\). To see the sign, sum the Laguerre generating function as
\[
(1-s)^{-1}\exp\bigl[-|z|^2(1+s)/(2(1-s))\bigr].
\]
Its two-dimensional Gaussian transform replaces \(s\) by \(-s\). The transform is self-adjoint in the present convention, and the identity for \(j=0\) gives equal positive masses for the two weighted powers. Push these measures forward to the \(x\) coordinate and normalize to probabilities \(\mu,\nu\). Their exact relation is
\[
\mathbb E_\nu q=\mathbb E_\mu (2T-I)q,\qquad T L_j(2x)=(-1)^j L_j(2x).
\]
For a Husimi gap \(\rho'\), \(\nu\) is supported on \(x\ge (\rho')^2/4\).

Thus any rigorously verified polynomial with \(q>0\) on \([D,\infty)\) and \((2T-I)q<0\) on \([0,\infty)\) gives \(\rho\le2\sqrt D\) for every bounded weighted spinor. If \(\rho>2\sqrt D\), the smoothing theorem supplies a Schwartz doublet with intermediate gap and the two strictly opposite signs contradict its moment identity. The degree-17 sign certificate verifies both inequalities at \(D=1813801/10^6\). Its exact rational Bernstein rectangles include the limiting face \(5000/n=0\), where \(E_j=L_j(2x)\) and the constant witness coefficients apply directly. The coefficient search used numerical optimization and the verification uses rational arithmetic. Together with the Schwartz construction, this bounds the common gap supremum by
\[
2\sqrt{\pi/\sqrt3}\ \le\ \rho_*\ \le\ 2\sqrt{1813801/10^6}.
\]
The angular interval is approximately \([2.69354737417720,\,2.69354858875796]\).

## Exact gaps exclude uniformly exponential spatial localization

The Schwartz construction gives finite moments of every polynomial order. Indeed \(e^{-|w|^2/2}|(B\psi)(w)|\) is, up to a constant, the modulus of the time-frequency transform of \(\psi\) with a Gaussian window, which is Schwartz before taking the modulus. An exponential moment is impossible for any nonzero planar spinor with a positive Fourier gap. In fact, if \(\int e^{\alpha|w|}p(w)\,d^2w<\infty\) for some \(\alpha>0\), then \(|h_i|\le p\) makes each \(\widehat h_i\) analytic in the tube \(|\operatorname{Im}\xi|<\alpha\). Vanishing on an open real disk forces vanishing identically on the real plane by real analyticity. This contradicts \(|h|=p\) for a nonzero pair.

There is a direct necessary nonlocalization condition on any exact spin sequence with \(\liminf d_n/\sqrt n>0\). Rotate a coherent maximum to the north pole and let \(f_{n,j},g_{n,j}\) be the two amplitudes of normalized Dicke row \(j\) in that frame. Put \(m_{n,j}=(|f_{n,j}|^2+|g_{n,j}|^2)/p_{\max,n}\), where \(p_{\max,n}\) is the maximum coherent probability of the code plane. Then for every \(a>0\),
\[
\sum_{j=0}^{n} e^{a\sqrt j}m_{n,j}\longrightarrow\infty.
\]
Indeed, suppose the sum is bounded by \(C\) on a subsequence. After taking a planar limit, let \(v_j\in\mathbb C^2\) be the spinor's \(j\)-th Taylor coefficient. The factor \(\binom{n}{j}j!/n^j\to1\) at every fixed \(j\) and Fatou give \(\sum_j e^{a\sqrt j}j!\|v_j\|^2\le C\). Cauchy–Schwarz yields
\[
p(w)\le C e^{-|w|^2}\sum_{j\ge0}\frac{e^{-a\sqrt j}|w|^{2j}}{j!}
=C\,\mathbb E e^{-a\sqrt X},\qquad X\sim\mathrm{Pois}(|w|^2).
\]
Splitting at \(X=|w|^2/2\) bounds the right side by \(C(e^{-a|w|/\sqrt2}+e^{-|w|^2/8})\), using the elementary Poisson lower-tail Chernoff bound. This gives an exponential moment and contradicts the nonzero planar limit. The argument applies to any choice of maximizing rotation and logical basis.

## Effective exclusion of high ramification at thick points

Suppose a planar holomorphic pair has total weighted probability \(p\le1\), and its three traceless components have gap \(\rho>0\). At a point \(p(w_0)\ge\varepsilon_0>0\), magnetically translate to zero and rotate the logical basis so \(G(0)=0\) and \(|F(0)|^2\ge\varepsilon_0\). Take any radial nonnegative Schwartz \(k\) with \(\int k=1\) and Fourier support inside the gap. For instance, square the modulus of the inverse Fourier transform of a smooth radial bump supported in \(|\xi|<\rho/2\), then normalize. Equal weighted diagonal masses and angular Parseval give
\[
\int k(w)e^{-|w|^2}|G(w)|^2\,d^2w
=\int k(w)e^{-|w|^2}|F(w)|^2\,d^2w\ge\varepsilon_0 A,
\quad A=\int k(w)e^{-|w|^2}\,d^2w>0.
\]
Choose \(R\) with \(\int_{|w|>R}k(w)\,d^2w\le\varepsilon_0 A/2\). If \(G\) vanishes to order \(m\ge R^2\), apply the maximum principle to \(G(w)/w^m\) on the disk of radius \(\sqrt m\). The bound \(|G(w)|^2\le e^{|w|^2}\) gives \(e^{-|w|^2}|G(w)|^2\le(eR^2/m)^m\) on the smaller disk \(|w|\le R\). The weighted mass of \(G\) there must be at least \(\varepsilon_0 A/2\). This bounds \(m\) by \(\max(2eR^2,\log_2(2/(\varepsilon_0 A)))\). It also bounds the ramification order of the ratio \(G/F\) at every such point. This condition constrains high multiplicity at thick points. Simple branch points are compatible with it.
