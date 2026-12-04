# What symmetric projection does to block composition

Three obstructions apply to using fixed finite symmetric codes as blocks. The strongest statement for repeated word products is exact at every length. For any two independent degree-\(m\) binary forms \(f,g\), every positive integer \(b\), and every nonzero common factor \(H\), the plane

\[
\operatorname{span}\{H f^b,H g^b\}
\]

has physical distance at most \(m\), independent of \(b\) and the degree of \(H\). More general logical superpositions of block products have a different defect. For a fixed seed plane of length \(m\ge2\), the symmetric block projection has an exponentially ill-conditioned Gram operator, whose logical tensor expansion reaches ranks linear in the block count. The exact all-radius lower bound separately rules out retaining fully multiplicative distance at the block-product length for any two of the certified \(t=5,\ldots,12\) Kramers seeds.

## 1. Physical low-rank tests after projection

Use the binary form representation of \(\operatorname{Sym}^m(\mathbb C^2)\) and statistical sphere measure \(d\omega\) of total mass one. Write \(f(\omega)\) for the coherent amplitude, defined up to phase with
\[
|f(\omega)|^2=\frac{|f(1,z)|^2}{(1+|z|^2)^m}
\]
in stereographic coordinate \(z\). The coherent resolution of identity gives \(\|f\|^2=(m+1)\int |f(\omega)|^2\,d\omega\). More generally the physical rank-\(\le k\) error space on the symmetric subspace equals the operators
\[
T_m(F)=(m+1)\int F(\omega)|\omega;m\rangle\langle\omega;m|\,d\omega,
\qquad F\in\bigoplus_{r=0}^k\mathcal H_r(S^2),
\]
for \(k\le m\). The coherent symbol map is equivariant and injective, since the monomials \(z^i\bar z^j\) recover the matrix entries. Its adjoint therefore gives this rank identification. On the physical side, operators on at most \(k\) qubits give ranks \(0,\ldots,k\); each such rank occurs because the highest spin raise is a nonzero sum of products on distinct sites. Thus any two normalized vectors in a code detecting these ranks have equal integrals of \(F\) against their coherent densities.

Projection onto the fully symmetric subspace from blocks of symmetric vectors multiplies the binary forms. Indeed the coherent bra of total length is already fully symmetric and factorizes across blocks. This highest-spin map is also the unique equivariant map up to scalar to that fully symmetric irreducible space, by the multiplicity-one maximal-spin summand. The unprojected product vector generally lies outside the fully symmetric space. If a tensor product of two block vectors were fully symmetric, the two one-site marginals \(\rho_1,\rho_2\) on different blocks would satisfy \(\operatorname{Tr}(\rho_1\rho_2)=1\) by swap symmetry. This forces the same pure one-site state in both blocks and hence coherent product blocks.

## 2. Repeated word products have bounded distance

Put \(A=|f(\omega)|^2\), \(B=|g(\omega)|^2\), and \(V=|H(\omega)|^2\) in the forms' respective degrees. The functions \(A,B\) are spherical polynomials of degree at most \(m\). Let \(Z_A=\int VA^b\,d\omega\), \(Z_B=\int VB^b\,d\omega\). Both are positive.

If the two-dimensional output plane detected physical ranks through \(m\), its two individually normalized displayed words would have equal expectation of
\[
F=\frac{A}{Z_A^{1/b}}-\frac{B}{Z_B^{1/b}}.
\]
This equality would hold even when the two displayed words are nonorthogonal, since any detected operator has scalar compression to the entire plane. But their expectation difference is
\[
\int V\left(\frac{A^b}{Z_A}-\frac{B^b}{Z_B}\right)
       \left(\frac{A}{Z_A^{1/b}}-\frac{B}{Z_B^{1/b}}\right)d\omega>0 .
\]
The integrand is nonnegative by strict monotonicity of the positive \(b\)-th power. It vanishes everywhere only if \(A,B\) are proportional, since a nonzero \(H\) vanishes at finitely many physical points. Proportional coherent intensities would make \(f,g\) proportional. For example, on an open set free of the zeros of \(g\), \(f/g\) would be holomorphic with constant modulus. This proves the distance bound. The same proof applies to any two distinct monomials \(f^i g^{b-i}\), \(f^j g^{b-j}\) of equal total degree, by extracting their common factor before applying the power test.

**Exact witness of distance loss.** The known seven-qubit code has binary forms proportional to
\[
f=x^7+7x^2y^5,\qquad g=7x^5y^2-y^7 .
\]
Squared normalized Dicke magnitudes are \((3/10,7/10)\) at weights \((0,5)\) and \((7/10,3/10)\) at weights \((2,7)\), respectively. The first and second weight moments agree, and the only detectable off-diagonal shift is \(2\), whose two crossings cancel. For \(f^3\) the unnormalized squared Dicke magnitudes at weights \(5j\) are \(\binom3j^2\,7^{2j}/\binom{21}{5j}\). Its excitation mean minus \(21/2\) is \(-7203/26210\). The \(g^3\) mean is reflected and the two supports are disjoint. Therefore the projected pair has distance one, despite exact parent distance three. In this example the parent pair and the cubed pair are both time-reversal pairs, so that symmetry does not repair the distance.

## 3. The full logical block Gram contains ranks linear in the block count

Fix an orthonormal seed pair \(f,g\) of degree \(m\ge2\). Let
\[
M_b:\operatorname{Sym}^b(\mathbb C^2)\longrightarrow\operatorname{Sym}^{mb}(\mathbb C^2)
\]
be polynomial substitution \(P(X,Y)\mapsto P(f,g)\). It is injective because \(f/g\) is a nonconstant rational function. Set \(G_b=M_b^*M_b\), the pullback of the output identity.

Write \(p=|f|^2+|g|^2\). At points with \(p>0\), the normalized evaluation on the seed defines a logical Bloch vector \(\varphi(\omega)\). It extends smoothly to the sphere after cancelling common factors of \(f,g\). Depending on coherent-amplitude conventions this is a rational sphere map or its complex conjugate. For a normalized logical Bloch direction \(\lambda\), the Husimi diagonal of \(G_b\) is
\[
Q_b(\lambda)=(mb+1)\int
\left[p(\omega)\frac{1+\lambda\cdot\varphi(\omega)}2\right]^b d\omega .
\tag{1}
\]
This is the norm-square of \(M_b\) on a logical coherent state, hence follows directly from the product of coherent amplitudes and resolution of identity.

The function \(p\) is nonconstant. If it were constant, the coefficient vectors of \(f,g\) in the unnormalized affine binary basis would satisfy
\[
|f(1,z)|^2+|g(1,z)|^2 =p(1+|z|^2)^m .
\]
Equating coefficients of \(z^i\bar z^j\) would give \(m+1\) nonzero mutually orthogonal vectors in \(\mathbb C^2\), impossible for \(m\ge2\).

Set \(P=\max p>0\), and \(K=\{\omega:p(\omega)=P\}\). The set \(K\) has area zero, since in an affine chart it is the zero set of a nonzero real polynomial after clearing denominators. The smooth map \(\varphi\) is Lipschitz on the compact sphere, so \(\varphi(K)\) is also a closed set of area zero. Choose a closed logical spherical cap \(U\) of positive radius with no intersection with \(\varphi(K)\). Compactness gives an \(\epsilon>0\) such that for all \(\lambda\in U\) and all \(\omega\),
\[
p(\omega)\frac{1+\lambda\cdot\varphi(\omega)}2\le P-\epsilon.
\]
Equality to \(P\) would require both \(\omega\in K\) and \(\varphi(\omega)=\lambda\). At any \(\lambda_0=\varphi(\omega_0)\) for \(\omega_0\in K\), the integrand base in (1) equals \(P\) at \(\omega_0\), so a neighborhood of area \(a>0\) has base at least \(P-\epsilon/2\). Consequently
\[
\frac{Q_b(\lambda_0)}{\sup_{\lambda\in U}Q_b(\lambda)}
\ge a\,q^b,\qquad q=\frac{P-\epsilon/2}{P-\epsilon}>1 .
\tag{2}
\]
Here \(P-\epsilon\) can be made positive by decreasing \(\epsilon\). In particular the condition number of \(G_b\) is at least \(a q^b\) by the Rayleigh quotient characterization.

Let \(r_b\) be the largest logical spin-tensor rank with nonzero coefficient in \(G_b\). Equivariance and injectivity of the coherent symbol make \(Q_b\) a spherical polynomial of degree \(r_b\). Restrict to a great circle through \(\lambda_0\) and the cap center, and choose an arc in \(U\) of some fixed length \(\delta\le\pi\). The restriction is a trigonometric polynomial of degree at most \(r_b\).

For any trigonometric polynomial \(T\) of degree \(r\ge1\),
\[
\sup_{\mathrm{circle}} |T|
\le (2\pi e/\delta)^{2r}\sup_{\mathrm{arc}}|T|.
\tag{3}
\]
Multiply by \(e^{ir\theta}\) to turn \(T\) into an ordinary polynomial of degree \(\le 2r\) in \(e^{i\theta}\). Interpolate at \(2r+1\) points equally spaced in angle on the arc. For \(d=2r\), the numerator of each Lagrange factor has magnitude at most \(2^d\) on the unit circle. For node \(j\), the denominator has magnitude at least \([2\delta/(\pi d)]^d j!(d-j)!\), by the chord-distance lower bound on an arc of length \(\le\pi\). Summation and \(d!\ge(d/e)^d\) give (3). Degree zero yields the same inequality with factor one.

Combining (2) and (3) proves the explicit fixed-seed lower bound
\[
r_b\ge\frac{b\log q+\log a}{2\log(2\pi e/\delta)}.
\]
Thus even the physical identity creates logical ranks of order \(b\). An arbitrary two-dimensional symmetric outer code on \(b\) qubits detects at most \(O(\sqrt b)\) logical ranks by the unconditional length bound. The usual concatenation argument based on pulling each physical error back into the outer code's guaranteed low-rank error space fails for this entire projection, already on its Gram. A specifically chosen outer plane could still make the high-rank Gram scalar and address the other pulled-back errors separately. This theorem does not exclude that mechanism or a code-dependent change of the logical metric.

## 4. Odd Kramers seeds cannot balance the weights on a fibre

The integrand in (1) uses \(p(\omega)^b\) to weight points in a projective fibre before applying the outer state. One might seek a seed with the same value of \(p\) at every preimage of every logical point, so that this factor can be handled entirely in the logical coordinate. There is an exact classification of the required maps. If \(p\) is constant on the fibres of \(\varphi\), then \(\varphi\) is the quotient of the round sphere by a finite rotation group of order \(\deg\varphi\). It is enough that the fibre equalities hold on one open disk of regular logical values.

To prove this, choose that disk away from the images of common zeros and use a holomorphic convention for \(\varphi=f/g\). A complex conjugation of the target makes no difference. Write \(p=P_0\circ\varphi\) on the preimages of this disk. The function \(P_0\) is positive and smooth there, by using a local inverse branch. For the round spherical Laplacian \(\Delta\) and the area Jacobian \(J_\varphi\),
\[
\Delta\log p=J_\varphi-m.
\]
In a stereographic coordinate \(z\) where \(g\ne0\), expand \(\log p=\log|g(1,z)|^2+\log(1+|\varphi|^2)-m\log(1+|z|^2)\). The first term is harmonic. The other two terms give the identity under \(\Delta=(1+|z|^2)^2\partial_z\partial_{\bar z}\). Conformal change of variables now gives
\[
J_\varphi(\omega)\bigl(1-(\Delta\log P_0)(\varphi(\omega))\bigr)=m.
\]
Thus the Jacobian is identical on every branch over the disk. The map between two inverse branches has Jacobian one and is conformal, so it is a local round-sphere isometry. It agrees with the unique rotation having the same image and oriented tangent frame at one point, by local uniqueness of geodesics. This rotation satisfies \(\varphi\circ R=\varphi\) globally by analytic continuation.

For a single regular value, this constructs rotations taking any chosen preimage to every preimage. A rotation fixing a regular preimage and satisfying \(\varphi\circ R=\varphi\) must be the identity by local invertibility there. The deck rotation group therefore acts freely and transitively on a regular fibre and has order \(\deg\varphi\). The ordinary rational map is its quotient: the quotient descends by the deck group and has degree one after dividing the total degree by the group order.

For an odd-length Kramers seed, the common divisor \(H\) of \(f,g\) has even degree because common roots come with equal multiplicities at antipodal pairs. Hence \(d=\deg\varphi=m-\deg H\) is odd. A finite odd-order subgroup of \(SO(3)\) is cyclic. For example, in the finite rotation quotient the Riemann–Hurwitz sum is \(2-2/d\), and each branch value of the odd group contributes \(1-1/e\ge2/3\). For \(d>1\) there must be exactly two branch values whose stabilizers both have size \(d\), so the group fixes a common axis. In axial coordinates the cyclic quotient is \(z\mapsto z^d\) up to an invertible Möbius transformation of the target. The coprime residual pencil is therefore \(\operatorname{span}\{x^d,y^d\}\), and the full seed is \(H\operatorname{span}\{x^d,y^d\}\). This has distance at most one by Section 2 applied to the degree-one forms \(x,y\). The same conclusion holds directly at \(d=1\).

Consequently a nontrivial odd Kramers detector has unequal \(p\)-values on almost every regular fibre. Equality on a positive-measure set would force the analytic branch differences to vanish identically on one disk, reducing to the impossible case just proved. This obstruction is specific to balancing the positive fibre weights, and it does not assume the outer code is known.

## 5. Full distance multiplication already violates the length bound

For a symmetric code of odd distance \(d\ge3\), the unconditional lower bound is \(n>200d(d+1)/363\). The certified regular Kramers lengths \(n=85,121,161,207,259,319,383,453\) at \(t=5,\ldots,12\) have \(n/d^2\le453/625\), with \(d=2t+1\). Any two such codes combined at the ordinary product length would have
\[
\frac{n_1n_2}{(d_1d_2)^2}
\le\frac{205209}{390625}<\frac{200}{363}.
\]
Thus no fully symmetric two-dimensional code at length \(n\le n_1n_2\) can achieve distance \(d_1d_2\), regardless of the operation producing it. This also rules out a universal unpadded symmetric analogue of ordinary distance-multiplying concatenation for these finite seeds.

## 6. A limited extension that is exact

There is a positive range where multiplication by a common ancilla has an elementary physical guarantee. Suppose a parent detects ranks through \(s\) and \(H\ne0\) has degree \(a\le s\). Then the image \(H C\) detects through \(s-a\). Indeed, a degree-\(\le s-a\) spherical test \(F\) pulls back to \(F|H|^2\), which has degree at most \(s\). The normalization Gram is a positive scalar by the same argument at \(F=1\). The proof also works with the whole degree-\(a\) ancilla space as a gauge subsystem, since \(\bar H_1 H_2\) in coherent normalization has degree at most \(a\), and its Gram on the ancilla is positive definite by multiplication with any nonzero parent word.

There is an exact distinction between a pure ancilla and a positive average. Let \(\Pi\) be the projector onto the maximum-spin summand of the parent tensored with the symmetric ancilla. The completely positive map
\[
\rho\longmapsto \frac{m+1}{m+a+1}\,\Pi(\rho\otimes I_{\operatorname{Sym}^a})\Pi
\]
is trace preserving, since the partial trace of \(\Pi\) over the ancilla is an equivariant scalar with trace \(m+a+1\). Its coherent diagonal is the parent coherent diagonal times the displayed constant, so it preserves all low-site marginal privacy of the parent. Its outputs are mixed, and correction against an output error requires the cross terms between distinct ancilla branches as well. These are the \(\bar H_1H_2\) tests above. The constant coherent symbol comes from averaging the entire ancilla space. No nonzero pure degree-\(a\) ancilla has a constant symbol for \(a\ge1\), since injectivity would make its rank-one projector proportional to the identity.

This guarantee decreases the detected rank budget as it increases the length. A fixed finite seed cannot gain unbounded distance by common ancilla multiplication, by the \(b=1\) case of Section 2. No all-radius upper bound at leading coefficient three follows from these block operations.
