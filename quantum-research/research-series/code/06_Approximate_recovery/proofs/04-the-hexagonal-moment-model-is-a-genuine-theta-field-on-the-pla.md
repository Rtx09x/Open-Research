# The hexagonal moment model is a genuine theta field on the plane

The triangular coarse/fine Laguerre model has an exact realization as the Fourier powers of a two-dimensional lowest-Landau-level theta space on a flat torus. Its reciprocal gap is \(\pi/\sqrt3\) in the spherical scaling variable used for the asymptotic lower bound. The exact realization is local to planar geometry. The elementary obstructions below rule out direct periodic, geometric translation, and elliptic-descent transfers to the finite spin sphere. They leave open constructions without these exact symmetries.

## 1. A rank-two theta field

Regard \(w\in\mathbb C\) as the rescaled stereographic coordinate, with Bargmann weight \(e^{-|w|^2}\). Let \(\Lambda=\mathbb ZA+\mathbb ZB\) have oriented area \(\operatorname{Im}(\bar A B)=2\pi\). Define magnetic translations on holomorphic functions by
\[
(T_aF)(w)=e^{-\bar a w-|a|^2/2}F(w+a).
\]
They satisfy
\[
T_aT_b=e^{i\operatorname{Im}(\bar a b)}T_{a+b}.
\]
Let \(\mathcal T\) consist of entire functions fixed by \(T_A\) and \(T_B\). These functions are equipped with the Bargmann inner product over one fundamental cell, using normalized Lebesgue area on the cell. Products of the two functions with the Bargmann weight are periodic, so this definition is independent of the chosen cell.

For a direct dimension calculation, rotate coordinates so \(A=a>0\), and write \(B=a\tau\) with \(\operatorname{Im}\tau>0\). For \(G(z)=e^{-a^2 z^2/2}F(az)\), the translation conditions become
\[
G(z+1)=G(z),\qquad G(z+\tau)=e^{-4\pi i z-2\pi i\tau}G(z).
\]
The Fourier series of \(G\) has coefficients \(c_m\) with \(c_{m+2}=e^{2\pi i(m+1)\tau}c_m\). Thus \(c_0,c_1\) determine all coefficients, and their Gaussian decay gives entire convergence. The space \(\mathcal T\) is exactly two-dimensional.

The half-period translations preserve it, are unitary, and satisfy
\[
T_{A/2}^2=T_{B/2}^2=I,\qquad
T_{A/2}T_{B/2}=-T_{B/2}T_{A/2}.
\]
They therefore act as logical Pauli operations up to basis. Every full-lattice translation is the identity on \(\mathcal T\) in this convention. Every other half-lattice translation is a traceless unitary. This is the ordinary theta-group representation on a degree-two line bundle.

## 2. Exact Fourier amplitudes and the triangular gap

Choose an orthonormal basis \(F_0,F_1\) of \(\mathcal T\) and form the rank-one matrix field
\[
M_{\alpha\beta}(w)=e^{-|w|^2}\overline{F_\alpha(w)}F_\beta(w).
\]
Write \(p=\operatorname{Tr}M\) and \(h_j=\operatorname{Tr}(\sigma_jM)\). Then \(|h|^2=p^2\) pointwise. Let
\[
\Lambda^*=\{\xi\in\mathbb C:\operatorname{Re}(\bar\xi\lambda)\in2\pi\mathbb Z
\ \forall\lambda\in\Lambda\}.
\]
For a reciprocal vector \(\xi\in\Lambda^*\), put \(a_\xi=-i\xi/2\). The area \(2\pi\) implies \(a_\xi\in\frac12\Lambda\), and \(a_\xi\in\Lambda\) exactly when \(\xi\in2\Lambda^*\).

The Fourier coefficient matrix at \(\xi\) is
\[
\widehat M(\xi)_{\alpha\beta}
=e^{-|\xi|^2/8}\langle F_\alpha,T_{a_\xi}F_\beta\rangle_{\rm cell}. \tag{1}
\]
Here is a contour proof with no oscillator truncation. For an entire \(F\), write \(F^\#(v)=\overline{F(\bar v)}\). Complexify the integrand to the holomorphic two-form
\[
e^{-wv-i(\bar\xi w+\xi v)/2}F_\alpha^\#(v)F_\beta(w)\,dw\wedge dv.
\]
It is periodic under \((w,v)\mapsto(w+\lambda,v+\bar\lambda)\) for \(\lambda\in\Lambda\), by the theta multipliers and reciprocal condition. Integrate first on \((w,v)=(w,\bar w)\) over the real cell. Deform that cell to \((w+a_\xi,\bar w)\); Stokes applies because the form is closed, and the two pairs of side integrals cancel by periodicity. The factor involving \(v\) from the Fourier exponential cancels the shift of \(wv\). The remaining factor is \(e^{-|\xi|^2/8}\) times the integrand of the magnetic translation matrix entry. The Jacobian \(dw\wedge d\bar w\) is a fixed constant times area on both cells. This proves (1).

At \(\xi\in2\Lambda^*\), the trace has squared Fourier magnitude \(4e^{-|\xi|^2/4}\) and all three traceless components vanish. At \(\xi\in\Lambda^*\setminus2\Lambda^*\), the trace vanishes and the sum of the three squared traceless magnitudes is \(4e^{-|\xi|^2/4}\). The latter follows because the translated operator is a traceless unitary on the theta doublet. The two total Fourier powers agree by Parseval and \(|h|=p\).

The relation to spherical scaling is \(x=|\xi|^2/4\), since the unit-sphere local metric at \(w=\sqrt n\,z\) is asymptotic to \(4|dw|^2/n\), and degree \(\ell\) corresponds to \(x=\ell(\ell+1)/n\). Hence the normalized radial powers are precisely
\[
\mu=\frac1Z\sum_{\lambda\in\Lambda^*}e^{-|\lambda|^2}\delta_{|\lambda|^2},
\qquad
\nu=\frac1Z\sum_{\lambda\in(\Lambda^*/2)\setminus\Lambda^*}
e^{-|\lambda|^2}\delta_{|\lambda|^2},
\]
where \(Z\) is the common normalization. If \(\Lambda\) is triangular of area \(2\pi\), so is \(\Lambda^*\), and the shortest reciprocal vector has squared length \(4\pi/\sqrt3\). The traceless spectral gap is therefore \(\pi/\sqrt3\). This identifies the limiting coarse/fine model with an actual rank-one Bloch matrix field and holomorphic local geometry, in addition to its scalar moment identities.

## 3. What fails under direct transfer to the sphere

**Polynomial sections cannot carry this exact translation symmetry.** A finite spin pair has total Husimi density
\[
p_{\rm spin}(z)=\frac{|f(z)|^2+|g(z)|^2}{(1+|z|^2)^n},\qquad \deg f,\deg g\le n.
\]
It has a finite limit at \(|z|\to\infty\), the sum of the squared degree-\(n\) coefficients. If it has any nonzero stereographic translation period \(a\), then \(p_{\rm spin}(z)=p_{\rm spin}(z+ja)\) forces it to equal that same constant everywhere. For a nonzero pair and \(n\ge2\), this is impossible. Coefficients of \(z^r\bar z^s\) in a constant-density identity would require \(n+1\) pairwise orthogonal nonzero coefficient vectors in \(\mathbb C^2\).

Even matching the two projective profiles exactly on an open affine patch, up to a common nonvanishing holomorphic gauge, would identify the rational ratio \(f/g\) with the nonconstant doubly periodic theta ratio. Analytic continuation would make a nonconstant rational function periodic, which is impossible by its finite degree.

**Geometric coherent-state stabilizers have no two-dimensional translation group.** A spin unitary preserving every coherent ray acts projectively by a rotation. One can see this from
\[
|\langle u^{\otimes n},v^{\otimes n}\rangle|^2
=\left(\frac{1+x_u\cdot x_v}{2}\right)^n.
\]
The coherent-ray action preserves all Bloch dot products, so it is orthogonal on the sphere. Its action is also holomorphic on the Veronese curve, so it preserves orientation. The same overlap argument applies if a unitary only permutes a spanning finite coherent constellation: its permutation of the Bloch vectors belongs to \(O(3)\), even without a conclusion about its action elsewhere.

Commuting projective geometric actions consequently have at most one cyclic direction of unbounded order. Finite abelian groups in \(SO(3)\) are cyclic or Klein four; \(O(3)\) can only add a central sign. For two projectively commuting rotations in \(SO(3)\), distinct axes require orthogonal \(\pi\)-rotations. At any point \(x\) the sum of their squared chord displacements is at least four, since their axes are orthogonal. Thus two such rotations cannot both mimic small independent translations on the same tangent patch.

**The natural elliptic quotient preserves only two-torsion translations.** For the double cover \(\pi:E\to E/\{\pm1\}\cong\mathbb CP^1\), translation by \(a\) descends precisely when \(2a=0\) in \(E\). Indeed, preserving fibers would require \(\pi(z+a)=\pi(-z+a)\); a generic pair can be equal only through the inversion \(-z+a=-(z+a)\). These two-torsion maps give the Klein four action. Moreover, the pullback of the sphere's Fubini–Study area and curvature vanishes at the ramification points and is not the flat torus measure. A change of Hermitian metric to constant curvature changes the physical inner product. Thus descending a holomorphic theta pencil does not descend the flat magnetic Fourier selection rule for spherical Knill–Laflamme operators.

## 4. Why approximate local convergence cannot by itself certify a code

Taylor truncation of \(F_0,F_1\) at degree \(n\), inserted into \(f_\alpha(z)=F_{\alpha,\le n}(\sqrt n\,z)\), reproduces the theta field locally after allowing a common density scale, because the metrics converge on fixed \(w\)-disks. This local statement has no exact error-correction content. In fact the ideal periodic theta states do not have finite Bargmann norm over the whole plane. The spin norms of these raw truncations diverge, since the coefficient at fixed weight \(j\) contributes \(n^j |c_j|^2/\binom n j\to j!|c_j|^2\), and the infinite sum diverges. Normalizing these raw truncations therefore sends the field to zero on every fixed rescaled cap.

The usual Holstein–Primakoff convergence for fixed-degree errors also does not transfer the growing detection order. At oscillator number \(\ell\), the ratio of the matrix elements of \(n^{-k/2}J_+^k\) and \((a^\dagger)^k\) is
\[
\prod_{j=0}^{k-1}(1-(\ell+j)/n)^{1/2}.
\]
For \(k/\sqrt n\to\lambda>0\) and \(\ell/\sqrt n\to\mu\), it tends to \(e^{-\lambda^2/4-\lambda\mu/2}\). The dependence on \(\mu\) persists relative to the vacuum, so a single scalar rescaling does not produce a uniform replacement on that excitation range. Likewise finite oscillator Fock truncations cannot exactly correct all Weyl displacements in an open disk. Their cross Weyl characteristic is a polynomial times a Gaussian, so vanishing there would force it to vanish identically, contrary to injectivity of the Weyl transform for a nonzero rank-one operator. This oscillator observation does not prohibit finitely many spin moment equations from holding.

Finally, the full finite spin equations cannot be upgraded by a regular-submersion argument at the target coefficient. The real dimension of \(\mathrm{Gr}_{\mathbb C}(2,n+1)\) is \(4(n-1)\). There are \(3[(2t+1)^2-1]=12t(t+1)\) real traceless compression components through spin rank \(2t\). Full row rank at a code would require \(n\ge3t(t+1)+1\), even before accounting for rotational gauge. The hexagonal target \(n/t^2=4\sqrt3/\pi\) is below three, so any exact upgrade has to use additional dependencies or a singular mechanism.

The original GKP oscillator stabilizers and finite-spin Holstein–Primakoff constructions address displacement-noise correction in their prescribed settings. Those results motivate the exact local model here but give no conversion into growing exact finite-spin Knill–Laflamme constraints.
