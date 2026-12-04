# Exact exclusion of tetrahedral covariance at 57 qubits

There is no tetrahedrally covariant four-error permutation-invariant code on 57 qubits. The proofs cover all three binary tetrahedral spinorial representations and allow arbitrary complex amplitudes. The central minus identity acts as minus identity on any odd-length symmetric plane, so its two-dimensional tetrahedral action is one of those three irreducibles. Octahedral and icosahedral covariance at length 57 are excluded by restriction to a tetrahedral subgroup. At length 61 the defining sector contains the independently certified positive witness.

## Integer defining covariance and physical forms

Use per-bit-string amplitudes. The axial quaternion generators put the first word on even Dicke weights and make the second word its reflection, since \(n\equiv1\pmod4\). The remaining generator \(q_3\) has spinor \((1-i)\left(\begin{smallmatrix}1&-i\\1&i\end{smallmatrix}\right)/2\). Its symmetric matrix at row \(v\), column \(w\) is

\[
(1-i)\sigma\,2^{-(n+1)/2}(-i)^w K_w(v),\qquad
K_w(v)=\sum_j(-1)^j\binom vj\binom{n-v}{w-j},
\qquad \sigma=(-1)^{(n-1)/4}.
\]

This follows by expanding the tensor power for a fixed output string of weight \(v\). The first-column defining covariance constraint is therefore the real integer matrix

\[
\sigma(-1)^{w/2} K_w(v)-2^{(n-1)/2}\bigl(\delta_{vw}+\delta_{v,n-w}\bigr),\qquad w\text{ even}.
\]

In a real basis the second-column equation follows by applying physical and logical time reversal to the first. The two antiunitaries square to minus one, and their combined action on intertwiners is coefficient conjugation. The equations extend complex-linearly. The octahedral normalizer's axial quarter turn separates the coefficients into weights 0 and 2 modulo 4. The complete kernel has dimension \(5+4=9\) at length 57 and \(6+5=11\) at length 61.

The direct eight-site equations are equality of the diagonal logical blocks and vanishing of the cross blocks. If \(L_{a,u}\) is the matrix mapping coefficients to the per-string amplitudes of logical word \(u\) starting at physical weight \(a\), their coefficient matrices use \(L_{a,u}^{\mathsf T}\operatorname{diag}(\binom{n-8}{j})L_{b,v}\). The factors from the normalized eight-site Dicke basis are nonzero. The integer verifier splits the forms by transpose and by conjugation with the normalizer sign matrix. There are six symmetric and four skew diagonal-block forms and four symmetric and six skew off-block forms. This is the exact 20-dimensional physical row span over the rationals.

## Quartic certificate in the defining sector

For transpose \(\tau=+1\) use the real symmetric physical matrix \(F\) and symmetric real multiplier \(L\). For transpose \(\tau=-1\) use the Hermitian matrices \(iF,iL\). In either case the contribution to the Hermitian operator on the symmetric square of the coefficient space is the restriction of \(\tau F\otimes L\). For a feasible nonzero coefficient vector \(c\), its value on \(c\otimes c\) is zero because it factors and the first factor is a physical equation.

Each pair \(F,L\) has matching normalizer parity. Thus the restriction of their summed tensor products splits into real symmetric blocks of sizes 25 and 20. The verifier constructs them exactly from the frozen basis and integral multipliers and checks all 45 positive leading principal minors by fraction-free elimination. The positive definite sum contradicts the zero expectation. Floating-point optimization proposed the integer multipliers.

## The two conjugate twists

The two other spinorial irreducibles multiply the defining action by mutually conjugate order-three characters. It suffices to exclude the twist with \(\omega=(-1+i\sqrt3)/2\) on the nonaxial generator. Physical and logical time reversal turn an intertwiner for this twist into one for the other twist. Physical time reversal preserves the detection equations, since it is coefficient conjugation followed by an identical rotation of every qubit.

Put the first-word amplitudes in a rephased basis, using \(x_w\) at \(w\equiv0\pmod4\) and \(i\sqrt3 x_w\) at \(w\equiv2\pmod4\). Substitute into the first-column equation derived above, with the term \(U+V\) multiplied by \(\omega\). Splitting the coefficients in the basis \((1,i\sqrt3)\) gives an integer matrix. Its frozen kernel has ten independent columns. Rank of the full covariance equations at a split prime bounds the complex intertwiner dimension above by ten. Hence the frozen basis spans the entire space with ten arbitrary complex coefficients.

The second column follows from the Krawtchouk identity \(K_{n-w}(v)=(-1)^vK_w(v)\). For the reflected word \(V_w=U_{n-w}\) it gives
\[
\bigl(D_n(q_3)V\bigr)_v=-i(-1)^v\bigl(D_n(q_3)U\bigr)_v.
\]
This turns the first-column expression \(\omega(1-i)(U+V)/2\) into the required second column \(i\omega(1-i)(-U+V)/2\). The checker independently evaluates the physical and logical generator matrices for both columns and both conjugate twists after modular reduction.

Each raw physical coefficient matrix is real or purely imaginary in the rephased basis. For a same-word matrix, the fixed retained weight difference determines whether the two occupied weights agree modulo 4. For a cross matrix the sum of the two original first-word labels determines the same test. A common imaginary factor can therefore be dropped before splitting by transpose. Exact rational row ranks confirm the full span consisting of 12 symmetric and eight skew matrices. The same quartic argument gives one real symmetric block of size 55 with every leading principal minor positive in exact arithmetic.
