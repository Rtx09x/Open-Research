# Rectangular spinor obstruction for a flat corrected marginal

If a complex symmetric logical doublet corrects \(t\ge2\) arbitrary errors and its common \(2t\)-qubit marginal is maximally mixed on the symmetric irrep, then

\[
\boxed{n\ge 2(t+1)(t+2)-2.}
\]

In particular the flat branch is excluded at all three lengths 35, 36, and 37 for three errors. A quantitative extension excludes open neighborhoods of the flat branch at these lengths. The ordinary-plus-shadow bounds allow code candidates outside those neighborhoods. None of these results determines the unrestricted minimum.

## Rectangular probes and their spinor compression

Write \(V_n=\operatorname{Sym}^n(\mathbb C^2)\), \(N=n+1\), and let \(P\) project onto the logical doublet. Write \(\Pi_r\) for operator tensor rank and \(a_r=N\|\Pi_rP\|_{\rm HS}^2/4\). The \(2t\)-qubit marginal of \(P/2\) has exactly the same nonzero rank components through \(2t\), up to nonzero scalar factors, as \(P\). This follows either from the Schwinger raising-power adjoint test or from the strictly positive coherent form factors. Thus flatness of the corrected marginal is equivalent to \(a_1=\cdots=a_{2t}=0\). On that branch, detection makes the compression of every tensor through rank \(2t\) equal to its normalized ambient trace times the logical identity.

Use a Bargmann model, where creation is multiplication by \(x,y\) and annihilation is \(\partial_x,\partial_y\). For \(a+b=2t\), let \(\mathcal E_{a,b}\) be the operator space spanned by normal-ordered products of a degree-\(a\) multiplier and a degree-\(b\) constant-coefficient derivative. Its target is \(V_m\), \(m=n+a-b\). It has dimension \(d=(a+1)(b+1)\) and one copy of each spin \(|a-b|/2,\ldots,t\). To see injectivity of its coefficient parametrization, evaluate a rectangular operator between coherent powers on the same normalized one-spin direction in \(V_n\) and \(V_m\). The terms give independent bihomogeneous monomials of bidegree \(a,b\) in that direction and its conjugate, up to nonzero common factors. Clebsch–Gordan then gives the decomposition. In particular products \(E^*F\) for \(E,F\in\mathcal E_{a,b}\) have ranks at most \(2t\).

Regard \(\mathcal E_{a,b}\) as a Hilbert–Schmidt space. For a fixed orthonormal logical basis \(f_1,f_2\), flat detection makes

\[
E\otimes|\alpha\rangle\ \longmapsto\ \sqrt N\,E f_\alpha
\]

an isometry into \(V_m\). In particular \(u=0\), meaning \(a=b=t\), gives \(N\ge 2(t+1)^2\).

On \(V_m\oplus V_m\) the Schwinger rows

\[
D^-=(\partial_x,\partial_y),\qquad D^+=(-y,x)
\]

map to \(V_{m-1}\) and \(V_{m+1}\), respectively. They satisfy \((D^-)^*D^-+(D^+)^*D^+=(m+1)I\) by the two creation–annihilation commutation relations. In the coefficient domain \(\mathbb C^2_{\mathrm{spin}}\otimes\mathcal E_{a,b}\), apply them to the output of each operator. Denote the resulting operator-valued maps by \(A^\pm\) and the Hilbert–Schmidt Gram of \(A^-\) by \(T_0\). The spinor factor is chosen contragredient so these maps are equivariant, with highest basis element in the \(\partial_y\) slot for \(D^-\), hence the \(x\) slot for \(D^+\). The conditional physical Gram \(T^-\) on the coefficient domain tensored with the two-dimensional logical space is the Gram of \(\sqrt N(A^-E)f_\alpha\). Define \(T^+\) similarly.

By normal ordering and Euler's identity, \(A^-\) takes values in \(\mathcal E_{a,b+1}\). The lower normal-order term satisfies \(S_{a-1}\partial^b\subset S_a\partial^{b+1}\) on \(V_n\) by applying Euler after the \(b\) annihilations. The map \(A^+\) takes values in \(\mathcal E_{a+1,b}\). Thus \(T_0\) has at least \(b(a+1)\) zero and \(a(b+1)\) maximal eigenvalues \(m+1\). The remaining space is exactly the unique top spin

\[
j_*=(2t+1)/2,\qquad \dim V_{j_*}=2t+2.
\]

Indeed both maps are nonzero on this irreducible component, as is seen by applying either map to its highest vector. This puts the whole component strictly between the endpoints and exhausts the dimension left by the two kernel bounds. The trace of \(T_0\) is \(md\) since \(\partial_x^*\partial_x+\partial_y^*\partial_y=mI\). Its top-spin value and complementary value are therefore

\[
\mu_u=\frac{(b+1)(n-b)}{2t+2},\qquad
\beta_u=(m+1)-\mu_u=\frac{(a+1)(n+a+2)}{2t+2},
\quad u=a-t,\quad b=t-u.
\tag{1}
\]

These scalar input-space kernels are independent of the logical word. In the flat physical compression they give eigenvalues 0 and \(m+1\) with doubled multiplicities. The physical \(T^-\) and \(T^+\) have ranks at most \(m\) and \(m+2\) respectively and \(T^-+T^+=(m+1)I\). With \(s=t+1\), the top-spin space tensored with the logical pair must therefore contain at least

\[
L_u=[2s(s+1)-n-2u^2]_+ \ \text{zeros and}\quad
H_u=[2s(s+1)-n-2(u+1)^2]_+ \ \text{eigenvalues }m+1
\tag{2}
\]

of \(T^-\). The zero count is \(4d-m-2b(a+1)\) before taking its positive part, and the maximal count is \(4d-(m+2)-2a(b+1)\).

## A common rank-\(2t+1\) deviation

The physical Gram \(T^-\) differs from \(T_0\otimes I_{\rm logical}\) in the flat branch only by operator rank \(2t+1\). Indeed the products \((A^-E)^*(A^-F)\) have ranks at most \(2t+1\), and the lower ranks calibrate to their normalized traces. The remaining rank can occur only with both coefficient inputs in spin \(j_*\), since the other spins are at most \(j_*-1\).

After identifying all these top-spin representations with a common \(V_{j_*}\), the rank-\(2t+1\) map from \(\operatorname{End}(V_{j_*})\) into \(\operatorname{End}(V_n)\) is unique up to real scale, by equivariance, multiplicity one, and preservation of adjoints. More explicitly put

\[
\mathsf h_u=\|x^a\partial_y^b\|_{\rm HS}^2
=a!b!\binom{n+a+1}{2t+1}
\]

This norm follows by summing \((w)_{\underline b}(n-w+a)_{\underline a}\) and applying Vandermonde convolution. The highest unit input is the spinor highest vector times \(x^a\partial_y^b/\sqrt{\mathsf h_u}\). Its image under \(A^-\) is \(x^a\partial_y^{b+1}/\sqrt{\mathsf h_u}\). Under the same half-turn in every representation, the lowest input maps to \((-1)^{b+1}y^a\partial_x^{b+1}/\sqrt{\mathsf h_u}\). Their product in highest rank is exactly \((-1)^{b+1}J_+^{2t+1}/\mathsf h_u\), because \(x\) commutes with \(\partial_y\). Absorbing the sign independent of \(u\), the top-spin physical block has the form

\[
\mu_u I+(-1)^u\frac{N}{\mathsf h_u}\mathcal D(P),
\tag{3}
\]

where the Hermitian operator \(\mathcal D(P)\) on \(V_{j_*}\otimes\mathbb C^2\) is the same for all \(u\). It uses the actual logical compressions at rank \(2t+1\).

Write \(X_u=\mu_u\mathsf h_u/N\), extending to \(u=t+1\) by the factorial formula

\[
X_u=\frac{(t+u)!(t-u+1)!(n+t+u+1)!}
{N(2t+2)!(n-t+u-1)!}.
\]

Then \(\beta_u\mathsf h_u/N=X_{u+1}\). For \(u=-1\), a required zero of (3) forces \(\lambda_{\max}(\mathcal D)=X_{-1}\). For \(u=0\), positivity of the complementary Gram requires \(\lambda_{\max}(\mathcal D)\le X_1\). When \(n<2s(s+1)-2\), the count \(L_{-1}\) is positive. When \(N>2s^2\), \(X_{-1}>X_1\). Indeed \(X_{u+1}/X_u=\beta_u/\mu_u\), and the denominator minus numerator of the product of the ratios at \(-1,0\), after using \(N=n+1\), is

\[
(s+1)(N-s)(N-s-1)-(s-1)(N+s)(N+s-1)
=2(N-1)(N-2s^2)>0.
\]

These two requirements contradict each other. The ordinary-LP equality theorem excludes \(N=2s^2\) for \(t\ge2\). For \(t\ge3\) there is an independent equality-case argument from (2)–(3): at \(N=2s^2\) the offset \(u=1\) also requires both endpoints, and its ratio \(\beta_1/\mu_1\) is strictly larger than \(\beta_0/\mu_0>1\), so the two cannot correspond to the same two extrema up to a reciprocal. The one-error case permits the volume-equality length seven, and the same rectangular argument excludes flat lengths eight and nine.

The endpoint mechanism alone cannot go beyond the displayed flat bound. At \(n=2s(s+1)-2\), (2) only requires two zeros at \(u=0\) and two maximal eigenvalues at \(u=-1\). \(X_0\) is the minimum of the \(X_u\): the successive ratios increase with \(u\) for \(n>2t+1\), and the ratios at \(-1,0\) straddle one. For instance take the rank-\(2t+1\) operator \((|j_*\rangle\langle-j_*|+|-j_*\rangle\langle j_*|)\otimes Z_{\rm logical}\) multiplied by \(X_0\). Its extrema are \(\pm X_0\), each twice, and it satisfies every rectangular positivity and endpoint count. This is a feasible abstract common block for those conditions. Whether it comes from a physical logical plane is a separate constraint.

## Quantified nonflat exclusion

Put \(\alpha=\sum_{r=1}^{2t}a_r\), \(P_{\rm low}=\sum_{r=1}^{2t}\Pi_rP\), and denote the upper and negative lower endpoints of \(NP_{\rm low}/2\) by \(\epsilon_+,\epsilon_-\). Its trace is zero, and

\[
\epsilon_+^2+\epsilon_-^2\le N\alpha .
\]

At any \(t\)-error code, the logical compression of the low-rank part of an operator is scalar with value given by pairing with \(P/2\). Therefore the unwhitened physical \(T^\pm\) have the same high perturbation \(\pm(-1)^u N\mathcal D(P)/\mathsf h_u\) as before, with extra low-rank terms bounded by

\[
-\epsilon_- T_0^\pm\otimes I\preceq \Delta^\pm\preceq
\epsilon_+ T_0^\pm\otimes I,\qquad
T_0^+= (m+1)I-T_0,\quad T_0^-=T_0.
\]

These order bounds follow by testing \(P_{\rm low}\) against \((A^\pm E)^*A^\pm E\ge0\) and summing over the two logical components. The high part for \(+\) is the negative of that for \(-\) by the Schwinger identity, whose right-hand side has tensor ranks at most \(2t\). The rank upper bounds still hold for these unwhitened Grams, whether or not their coefficient maps are isometries.

Assume \(\epsilon_-<1\), which is automatic when testing a candidate with \(N\alpha<1\). At \(u=-1\), \(L_{-1}>0\) still means that \(T^-\) has more zeros than the universal zero subspace. If \(\lambda_{\max}(\mathcal D(P))<(1-\epsilon_-)X_{-1}\), its Loewner lower bound is strictly positive off that subspace, so no extra zero is possible. At \(u=0\), positivity of the Loewner upper bound for \(T^+\) gives \(\lambda_{\max}(\mathcal D(P))\le(1+\epsilon_+)X_1\). Cauchy–Schwarz now gives the necessary condition

\[
\boxed{\quad
\alpha\ge\frac{(X_{-1}-X_1)^2}{N(X_{-1}^2+X_1^2)}
\quad}
\tag{4}
\]

whenever \(2s^2<N\) and \(n<2s(s+1)-2\). If \(\epsilon_-\ge1\), the same weaker conclusion holds from \(N\alpha\ge1\).

At radius three the lower bounds from (4) are \(49/1046340\) at 35 and \(9/133829\) at 36. The ratios \(X_{-1}/X_1\) are \(124/117\) and \(44/41\), respectively. At 37 the ratio is \(935/861\). This excludes a closed flat face and a neighborhood of it, independently of time-reversal symmetry or any support restriction.

The Lloyd-square volume identity is too weak to push all candidates into this neighborhood. With \(L(r)=\sum_{j\le3}(2j+1)R_j(r)\), use its exact row \(C=2L^2-M^\mathsf T L^2\), so \(C\cdot a=0\). The tail coefficients \(r>6\) are nonnegative. Dividing \(-C_0\) by \(\min_{1\le r\le6}C_r\) gives upper bounds on \(\alpha\) of about \(0.962\) and \(1.449\). Moreover the exact ordinary-plus-shadow points with \(a_2\) caps have \(\alpha\) about \(0.0732\) and \(0.0964\), proving that these scalar constraints do not put the whole set inside (4)'s excluded neighborhoods.

## Physical controls and remaining scope

The exact seven-qubit one-error code has words supported on \((0,5)\) and \((2,7)\) with squared amplitudes \((3/10,7/10)\) and \((7/10,3/10)\). Its two-body diagonal probabilities are each \(1/3\), and its shift-two cross terms cancel by reflection with the published opposite signs. Thus this is a genuine flat positive control at \(N=2s^2\). The two endpoint ratios at \((u=0,u=-1)\) are \(5/3,3/5\), exactly reciprocal.

The algebraic 37-qubit code has maximally mixed symmetric marginals through five sites. Its six-site all-zero entry is \(41035/287232\ne1/7\), with purity \(3836623/26856192\). The first nonzero low-rank enumerator is \(a_6=18759/5274896\approx0.00355628\), from the common-marginal purity and the coherent attenuation factor. It therefore lies safely outside the excluded neighborhood.

These are zero- and small-low-multipole branches. The earlier exterior, separability, and compatible-swap tests do not supply the missing global implication from a general nonflat candidate to this neighborhood. The rectangular endpoint proof also gives a concrete obstruction to trying to strengthen the flat length threshold by more endpoint counts within the same total-operator-degree slice.

As a separate one-row branch control, the ordinary-plus-shadow cone at 36 implies \(\operatorname{Tr}(P\Theta P\Theta^{-1})/2<757/1000\). The objective is \(2\sum_r(-1)^ra_r/(n+1)\). The exact checker bounds it by a rational equality combination minus a nonnegative inequality combination, with the coefficient error charged against \(a\ge0,\ \sum a=N/2\). The certified upper value is about \(0.7569544863\). This extends the previous numerical rejection of the exactly time-reversal-invariant branch at 36. It does not constrain the surviving low-overlap range further.

Run the physical marginal controls, exact coefficient checks, and overlap dual with Python's standard library.
