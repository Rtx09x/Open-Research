# Binary-form descendant ranks for unrestricted symmetric quantum codes

The results below hold for arbitrary complex codewords and apply without a covariance or nondegeneracy hypothesis. The ordinary-LP volume and equality arguments give the unconditional lower bound \(n\ge2(t+1)^2\) for \(t\ge2\). The descendant results add structural conditions without increasing that global bound. The unrestricted interval \(33\le n_{\min}(3)\le37\) and the general minimum conjecture remain open.

## 1. Pure contractions and common apolarity

Write \(S_m=\mathbb C[x,y]_m\) with the symmetric-tensor inner product, scaled in the Bargmann convention so that multiplication and differentiation are adjoints. For \(f\in S_n\), let \(D_b f\subset S_{n-b}\) be the span of its homogeneous constant-coefficient derivatives of order \(b\). For a code \(C\subset S_n\), use \(D_b C\) for the span across all words. Assume \(\dim C=K\ge2\) and that \(C\) detects arbitrary operators on any \(k\) qubits. For correction of \(t\) arbitrary errors, take \(k=2t\).

Every nonzero homogeneous constant-coefficient operator \(p(\partial)\) of degree \(b\le k\) is injective on \(C\). Indeed, erasure Knill–Laflamme makes \(p(\partial)^*p(\partial)\) compress to a scalar, so if the operator kills one nonzero logical vector it kills all of \(C\). Factor \(p=\ell q\) over \(\mathbb C\), with \(\ell\) linear. The image \(q(\partial)C\) lies in the one-dimensional kernel of \(\ell(\partial)\) in its target degree. The same scalar compression for \(q(\partial)^*q(\partial)\) makes that image have dimension zero or \(K\). Descend in degree to get a contradiction. The stronger quantitative bound \(\rho_b\succeq (K-1)^b/(n)_b\,I\) was established in the supplementary derivation.

Consequently \(\dim D_b f=b+1\) for every nonzero \(f\in C\) and \(b\le k\). For an orthonormal logical basis, its \(D_b\) spaces are mutually orthogonal and have the same coefficient Gram. Thus

\[
\dim D_b C=K(b+1),\qquad n-b+1\ge K(b+1).
\]

There is a stronger obstruction for a **common** apolar polynomial. If \(p(\partial)C=0\) and \(p\ne0\) has degree \(r\), commutativity also gives \(p(\partial)D_k C=0\). On any fixed degree, its nullity is at most \(r\). When the output degree is nonnegative this follows because the adjoint multiplication map is injective, and otherwise it follows by dimension. Therefore

\[
r\ge K(k+1). \tag{1}
\]

At rank two with \(k=2t\), no common constant-coefficient annihilator has degree at most \(4t+1\). This can be expressed by the Hilbert function of the simultaneous apolar ideal. The usual algebraic context for such ideals is described in Gałązka, Jung and Moon, arXiv:2611.32267.

## 2. Mixed-error kernels and Hilbert functions

Let \(\mathcal A_{a,b}=S_a\otimes S_b^*\) act on \(S_n\) by multiplication after differentiation. Its descendant space on \(f\) is \(B_{a,b}(f)=S_aD_b f\subset S_{n+a-b}\). If \(a+b\le k\), products \(E^*F\) from these rectangular operators are number-preserving normal-ordered spin operators of degree at most \(a+b\). Every normal-ordered term with \(j\) creators and \(j\) annihilators is a symmetric lift of an operator on \(j\) physical qubits. Thus KL makes the coefficient Gram of \(\mathcal A_{a,b}\) identical for every normalized word and zero between orthogonal words. In particular, an \((a,b)\) coefficient relation that kills one word kills the entire code.

Fix \(b\le k\) and consider the graded module of all polynomial syzygies that simultaneously annihilate the \(b\)-derivative rows of a basis of \(C\). Over \(\mathbb C(z)\), the derivative-row matrix after dehomogenization is equivalent, by an invertible triangular change of columns, to the ordinary jets through order \(b\). The latter have rank \(\min(K,b+1)\) by the nonvanishing Wronskian of independent polynomials. The syzygy module is graded free because it is the second syzygy of the image cokernel over \(\mathbb C[x,y]\), which has global dimension two. Its rank is \((b+1-K)_+\), and every homogeneous free generator has degree at least one by pure-derivative independence. If those degrees are \(\mu_i\), then for every nonzero logical word and \(a+b\le k\),

\[
\dim B_{a,b}(f)=(a+1)(b+1)-\sum_i(a-\mu_i+1)_+
\ge (a+1)(b+1)-a(b+1-K)_+. \tag{2}
\]

In particular, the full rectangular coefficient matrix is injective for \(b<K\). For \(K=2\), this yields four independent first-order descendants for every nonzero logical word. For \(b\ge1\), packing both orthogonal copies with (2) yields only \(n\ge3(a+b)+1\). The bound is useful for the small degree exactly but does not supply the desired quadratic coefficient.

For one form only, a more detailed Hilbert formula applies at every \(b\le k\), including when \(a+b>k\). Let \(H_b(f)=\gcd(D_b f)\). If \(f\) has a root of multiplicity \(e\), its multiplicity in \(H_b(f)\) is \((e-b)_+\). This follows from the local derivative jets. The syzygy module of the resulting \(b+1\) generators has free generator degrees \(\nu_1,\ldots,\nu_b\), with

\[
\sum_i\nu_i=n-b-\deg H_b(f).
\]

To see the last identity, divide all generators by the common factor. The remaining homogeneous ideal has finite colength, so the Hilbert numerator of its Hilbert–Burch resolution has a double zero at one. The derivative of the numerator gives the displayed sum. Thus

\[
\dim B_{a,b}(f)=n+a-b+1-\deg H_b(f)-\sum_i(\nu_i-a-1)_+. \tag{3}
\]

This identity records exactly which syzygy data could be used in a sharper dimension proof.

## 3. Asymmetric radii force high-degree rank defects in every logical word

Set \(\mathcal E_s=\mathcal A_{s,s}\) on \(S_n\), and \(R_s(f)=\dim\mathcal E_s f\). For \(s\le n\), \(\mathcal E_s\) is exactly the span of spin ranks \(0,\ldots,s\) and has dimension \((s+1)^2\). One way to see injectivity of its normal-ordered coefficient map is to take coherent diagonal symbols. They give the independent bihomogeneous monomials of bidegree \((s,s)\), multiplied by a common radial factor. Equivariance then identifies the rank decomposition. Normal ordering gives \(\mathcal E_r^*\mathcal E_s\subseteq\mathcal E_{r+s}\) when \(r+s\le n\).

Let \(f,g\) be any orthonormal logical pair. For \(r+s\le k\), KL gives \(\mathcal E_s f\perp\mathcal E_r g\). Consequently

\[
R_s(f)+R_r(g)\le n+1. \tag{4}
\]

For \(K=2\) the unconditional \(R_1=4\) gives \(R_{k-1}(f)\le n-3\) for every nonzero logical word. In particular a distance-seven code at length 35 or 36 requires every vector in its projective logical line to have order-five descendant rank at most 32 or 33, respectively. An unconstrained form can have rank 36 there. For example, a sum of six distinct coherent powers of degree \(n\) yields all six corresponding order-five derivative directions by Vandermonde. Multiplying each by \(S_5\) gives six spaces of dimension six. Their dual conditions are independent order-five jet conditions at six points, giving rank 36 at either length.

Formula (3) now shows, for every squarefree logical word at \(s=k-1\),

\[
\sum_{i=1}^{s}(\nu_i-s-1)_+\ge4 . \tag{5}
\]

Thus at least one high-degree derivative syzygy exceeds \(s+1\). If a logical line is basepoint-free, generic words on it are squarefree. After factoring a fixed base divisor, moving multiple roots occur only among the finitely many critical values of the ratio of two independent polynomials.

The equality of Grams gives an additional simultaneous constraint. Fix \(s\ge r\) with \(r+s\le k\). Choose operators \(T_1,\ldots,T_R\in\mathcal E_r\) so that \(T_i f\) and \(T_i g\) are matching orthonormal syndrome bases, where \(R=R_r(f)=R_r(g)\). For every \(E\in\mathcal E_s\), the two coefficient vectors of projections onto these bases agree:

\[
\langle T_i f,Ef\rangle=\langle T_i g,Eg\rangle,
\quad \langle T_i f,Eg\rangle=\langle T_i g,Ef\rangle=0 .
\]

Hence relative to fixed domain and codomain bases the matrix pencil \(E\mapsto E(f+zg)\) has block form

\[
\Gamma_s(z)=\begin{pmatrix}
I_R&0\\
z I_R&0\\
0&A+zB
\end{pmatrix}. \tag{6}
\]

The first columns are the \(T_i\). Subtract their corresponding projections from every other operator to obtain the second block of columns. The last row block lies in the orthogonal complement of both syndrome bases. Equivalently, each polynomial row \((T_i g)^*-z(T_i f)^*\) lies in the left kernel for all complex \(z\). Any approach examining the rank-deficient projective line can impose (6) along with the fact that \(\Gamma_s\) comes from the specified differential operators. At \(n=35,36\), \(s=5,r=1\), the residual pencil is respectively \(28\times32\) or \(29\times32\). Arbitrary pencils of those sizes can obey (6), so a proof must use the angular-momentum multiplication or the actual common low marginal to further constrain the residual pencil.

### Exact control at lengths 7 and 37

For both a selected logical basis word and its sum with the other word, modular rank gives the following profiles. The upper bounds from (4) and elementary operator dimension match every lower bound, so these ranks are exact.

| Certified control | Order \(s\) | Exact ranks |
|---|---|---|
| Seven-qubit Pollatsek–Ruskai code | 0 through 2 | \(1,4,7\) |
| Algebraic 37-qubit icosahedral code | 0 through 6 | \(1,4,9,16,25,34,37\) |

In particular, the 37-qubit code has the high-degree rank defect 2 at order five and saturates (4) with \(r=1\). Both tested words also have a full-rank pure derivative matrix through order 18, the largest order where injectivity is dimensionally possible at length 37. This certifies minimum apolar degree exactly 19 for both words. Their mixed-rank defect therefore coexists with maximal pure-derivative rank. A claim that a true codeword must have every mixed rank maximal would reject this known code.

the accompanying calculation builds all derivative matrices in the monomial basis and checks their ranks over small finite fields. The 37 code's degree-four coefficient field has a good reduction modulo 41, found directly from its coefficient table. A nonzero minor modulo that reduction is nonzero over the complex realization. The independent exact Knill–Laflamme verification is in the 37-code table's script.

## 4. Low Waring rank of a codeword forces a much longer code

**Theorem.** Suppose for some nonzero logical word \(f\) there is an apolar polynomial \(p(\partial)\) of degree \(k+1\), with \(r\) distinct linear factors over \(\mathbb C\). Then

\[
n\ge k+1+kr . \tag{7}
\]

In particular, if any logical word has ordinary binary Waring rank \(k+1\), necessarily the smallest possible Waring rank for a logical word, then \(n\ge(k+1)^2\). For correction of \(t\) arbitrary errors this becomes \(n\ge(2t+1)^2\).

**Proof.** We know \(\dim D_k f=k+1\). The entire space is in the kernel of \(p(\partial)\) on \(S_{n-k}\). This kernel also has dimension \(k+1\) by the adjoint multiplication argument, so the spaces coincide. If \(g\) is an orthogonal logical word, \(D_k g\) lies in the orthogonal complement of that kernel, which is the image of multiplication by the conjugate polynomial \(p^*\). Thus every derivative of \(g\) of order \(k\) is divisible by \(p^*\). A linear factor of multiplicity \(e\) in \(p^*\) must have multiplicity at least \(e+k\) in \(g\), since the minimum multiplicity among order-\(k\) derivatives is \((\operatorname{ord}g-k)_+\). Sum over the distinct factors to get (7).

If ordinary Waring rank is \(k+1\), a minimal decomposition has \(k+1\) distinct pure powers. A product of the distinct linear differential annihilators of those powers is squarefree and has degree \(k+1\), giving (7) with \(r=k+1\). A smaller Waring rank is ruled out by \(\dim D_k f=k+1\). This theorem restricts the algebraic types of individual words in a short code. Existence of a logical word of that rank does not follow from dimension alone, since a projective line can avoid the low-rank secant locus.

Two further restrictions follow from the Gram equality. When \(k\ge1\), a minimal apolar polynomial of degree \(k+1\) cannot have only one root. After a unitary choice of modes it would be \(\partial_y^{k+1}\), forcing \(f\) to have weight \(w\le k\) and, by the divisibility in the proof, forcing \(g\) to have weight \(w\ge2k+1\). The detectable number operator would then have different expectations. For \(k\ge2\), an apolar polynomial \(\partial_x^u\partial_y^v\) with \(u,v\ge1\) and \(u+v=k+1\) is also impossible. The support of \(f\) lies outside \([v,n-u]\), while that of \(g\) lies inside \([v+k,n-u-k]\). The detectable quadratic \((N_y-v)(N_y-(n-u))\) separates their expectations. In addition, two orthogonal logical words cannot both have apolar polynomials of degree \(k+1\). If they did, their order-\(k\) derivative spaces would be the respective apolar kernels. Each distinct apolar factor contributes a coherent power to its kernel. Orthogonality of the kernels would force the coherent directions of one to be perpendicular to every coherent direction of the other. In two modes this gives a single apolar root for each word, already excluded by number detection.

## 5. Two exact controls for tempting shortcuts

**Full derivative ranks, asymmetric orthogonality and matching spectra do not imply equality of the marginal.** For \(t\ge2\), take \(n=6t+1\) and two Dicke states of weights \(2t\) and \(4t+1\). For every \(b\le2t\), their derivative spaces have dimension \(b+1\) and are mutually orthogonal in their common target, since their Dicke support intervals are disjoint. Every nonzero vector in their pencil has full pure-derivative rank through \(2t\). The two basis words even have exactly matching spectra of all these marginals, because their weights reflect through \(n/2\). All asymmetric orthogonality tests in (4) hold on the named basis pair, because collective operators of order \(s,r\) move the weights by at most \(s,r\) and the weight gap is \(2t+1\). Nevertheless the number-operator means differ. The quadratic \((N_y-2t)(N_y-(4t+1))\) annihilates the entire pencil, where \(N_y=y\partial_y\). The example excludes replacing equality of the marginals in a shared physical basis by spectra, ranks and basiswise cross-orthogonality alone.

**A genuine code can have a nonseparable common two-body marginal.** For \(n=31\), put binomial weights on the four Dicke sites \(11,14,17,20\). The even support has squared amplitudes \((1/4,3/4)\) at \((11,17)\) and the odd support \((3/4,1/4)\) at \((14,20)\). The spacing three makes every reduced off-diagonal entry at two erasures vanish, and the alternating binomial identity matches all diagonal moments through degree two. This code corrects one arbitrary error. Its weight mean and variance are \(n/2\) and \(27/4\), respectively. Its common two-qubit marginal is Dicke-diagonal with \(p_1=(n^2-27)/(2n(n-1))\) and \(p_0=p_2=(1-p_1)/2\). Partial transpose on the physical two-qubit space has an eigenvalue \(p_0-p_1/2=-1/465\). Thus replacing the common marginal by a mixture of coherent products would discard valid codes.

The scalar and three-copy semidefinite bounds retain projection and Gram information beyond these rank tests. The determinantal approach isolates a concrete place to seek a new constraint: the residual pencil in (6) must arise from the same pair of homogeneous polynomials while their lower contraction Gram is shared. Rank counting by itself does not certify the conjectured coefficient. The Kramers Jacobian calculation also gives genuine solutions with more differential dependencies than the three physical rotations, so ordinary transversality cannot supply that missing step.

The shared-support Gram constraint converts the asymmetric rank obstruction into a rational two-copy linear matrix inequality. It is one route to testing the extra structure within the enumerator bounds.
