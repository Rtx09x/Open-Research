# One real univariate root determines the unrestricted symmetric-code minimum

For every integer \(t\ge1\) there is an explicit rational polynomial \(P_t(v)\) whose smallest real root \(v_*\) determines the unrestricted symmetric-code minimum by

\[
n_{\min}(t)=\left\lfloor v_*+\frac12\right\rfloor.
\]

The construction below uses exact polynomial arithmetic and univariate real root isolation. The critical polynomial of an individual \(p\)-coordinate chart has degree \(3^p\), compared with the \(5^p\) quotient dimension of the earlier sextic perturbation. A shifted quartic gives an a priori separating critical energy, and a recursively dehomogenized resultant calculation avoids building large multivariate elimination matrices. The exponential size remains prohibitive at the unresolved lengths 35 and 36. No quantum-code minimum at a new length is evaluated here.

## 1. Start from the bounded physical charts

Use the existing Wronskian charts. For each \(n\ge2\), they give \(4n-3\) choices of a frozen pivot and \(p=4n-4\) free real coordinates. In each chart let \(\Phi\in\mathbb Q[x_1,\ldots,x_p]\) be the nonnegative sum of squared physical Knill–Laflamme residuals, with degree at most four. Any zero in any chart is a genuine code. If a code exists at length \(n\), at least one chart has a witness within \([-1,1]^p\). This is the sole spin-specific input to the elimination. Use \(L=2t+1\) and \(U=(2t+1)^2\) as unconditional finite lower and upper cutoffs.

Fix a chart and put \(r_i=2^{-i}\), \(c=p+1\), and

\[
R(x)=\sum_{i=1}^{p}(x_i^4-4r_i^3x_i+3r_i^4),\qquad J_\eta(x)=R(x)+\eta\Phi(x).
\]

Each summand of \(R\) is nonnegative by the tangent-line inequality for \(x^4\) at \(r_i\), and \(R\) is coercive. On the cube,

\[
R(x)\le p+4\sum_i r_i^3+3\sum_i r_i^4
<p+\frac47+\frac15<c.
\]

If a zero of \(\Phi\) lies in the cube, every \(\eta>0\) gives some real critical point of \(J_\eta\) of value below \(c\), by taking its global minimum. Conversely, if there are real critical points with \(J_\eta<c\) for arbitrarily large \(\eta\), then \(R<c\) stays in a fixed bounded set and \(\Phi<c/\eta\). A convergent subsequence produces a zero. This reverse implication need not yield a point in the chosen cube, which is sufficient because any chart zero is a code.

## 2. The separating energy polynomial

The normalized gradient equations are

\[
G_i(x,\eta)=x_i^3-r_i^3+\frac{\eta}{4}\partial_i\Phi(x)=0.
\]

Write \(G_i^h\) for homogenization to degree three in variables \(x_0,x_1,\ldots,x_p\), and \(L_i=G_i^h|_{x_0=0}\) for the leading forms. Define the ordinary homogeneous resultants

\[
A(\eta)=\operatorname{Res}_{x_1,\ldots,x_p}(L_1,\ldots,L_p),\qquad
S(\eta,z)=\operatorname{Res}_{x_1,\ldots,x_p,x_0}
(G_1^h,\ldots,G_p^h,zx_0^4-J_\eta^h).
\]

Use the normalization \(\operatorname{Res}(x_1^{d_1},\ldots,x_m^{d_m})=1\) with the last variable of the product formula as the homogenizing variable. Any fixed overall resultant sign is immaterial to all root tests. Multihomogeneity gives

\[
D=3^p,\qquad
\deg_\eta A\le p3^{p-1},\quad
\deg_\eta S\le N=4p3^{p-1}+D,\quad
\deg_z S\le D.
\]

Indeed an individual cubic coefficient group has degree \(4\cdot3^{p-1}\) and the final quartic coefficient group has degree \(D\). In each group the coefficients have degree at most one in \(\eta\). The \(z\) parameter appears only in the last group. At any specialization where \(A(\eta)\ne0\), the critical system has \(D\) affine complex points counted with multiplicity, and Poisson's product formula gives

\[
S(\eta,z)=A(\eta)^4\prod_{\alpha}(z-J_\eta(x_\alpha)).
\tag{1}
\]

Here the product lists points with their intersection multiplicities. These are the standard projective resultant degree and dense Poisson product identities.

At \(\eta=0\), \(A=1\), and the \(D\) points are \(x_i=r_i\omega_i\) with \(\omega_i^3=1\). Their critical values are

\[
J_0(x)=3\sum_i16^{-i}(1-\omega_i).
\]

They are pairwise distinct. If two tuples first differ at \(i\), the magnitude of their difference there, up to the same factor of three, equals \(16^{-i}\sqrt3\). The sum of all later possible differences is at most \(16^{-i}\sqrt3/15\). Also \(|J_0(x)|\le6\sum_i16^{-i}<1\). Therefore \(S(0,z)\) has degree \(D\), nonzero discriminant, and \(S(0,c)\ne0\).

After clearing denominators, let \(B(\eta)\in\mathbb Z[\eta]\setminus\{0\}\) be the product of \(A(\eta)\), \(S(\eta,c)\), and the resultant in \(z\) of \(S\) and \(\partial_z S\). Let \(b_j\) be its coefficients and \(d_B\) its degree. Choose

\[
\eta_*=2+\sum_{j<d_B}|b_j|.
\]

The elementary Cauchy root bound implies \(B(\eta)\ne0\) for all real \(\eta\ge\eta_*\). On this whole ray all roots of \(S(\eta,\cdot)\) are simple and have fixed total degree \(D\). The number of real roots below \(c\) is constant. A root could cross \(c\) only at a zero of \(S(\eta,c)\), become nonreal only through a collision or escape on a bounded \(\eta\) interval only at a zero of the leading coefficient. These are all excluded. Every real root of \(S(\eta,\cdot)\) comes from a real critical point. A nonreal point with real energy would have a distinct complex conjugate point with the same energy and would give a repeated root in (1). Every real root is thus nonnegative, since \(J_\eta\ge0\) on \(\mathbb R^p\).

It follows from Section 1 that a chart with a cube witness has a real root of \(S(\eta_*,z)\) below \(c\). A real root below \(c\) gives such roots for arbitrarily large \(\eta\), and hence forces a genuine chart zero. Taking the union of the chart tests is exactly the code-existence test.

## 3. Explicit coefficient construction by series products

The resultants in Sections 2 and 3 need only their standard algebraic identities. The following coefficient procedure does not form a multivariate resultant matrix.

**A diagonal recursion.** Suppose \(F_i(x,\eta)=x_i^3-a_i^3+\eta Q_i(x)\) with positive rational constants \(a_i\). In the field \(\mathbb Q(\omega)\), \(\omega^2+\omega+1=0\), enumerate the starting tuples \(b_i=a_i\omega^{j_i}\), \(j_i=0,1,2\). For each tuple construct the unique formal solution to any prescribed precision. After coefficients below order \(s\) are known, evaluate the coefficient \(u_i=[\eta^s]F_i\) on that truncated solution and append \(-u_i/(3b_i^2)\) as the coefficient of \(x_i\) at order \(s\). The cubic constant terms give the diagonal factors \(3b_i^2\), and the other polynomial has a prefactor \(\eta\), so this exactly kills the remaining order. These power series represent all point branches over \(\eta=0\), by the ordinary simple-root implicit function theorem or its formal analogue.

**The infinity resultant.** More generally, let \(L_1,\ldots,L_q\) be homogeneous cubics in \(q\) variables with coefficients affine in \(\eta\) and \(L_i|_{\eta=0}=x_i^3\). Their resultant has parameter degree at most \(q3^{q-1}\). At \(q=1\) the resultant is simply the coefficient of \(x_1^3\). At \(q>1\) replace \(L_i\) for \(i<q\) by \(\widetilde L_i=L_i-L_q\) while retaining \(L_q\). Adding a constant multiple of a same-degree form to another preserves the resultant. One proof is that this invertible transformation preserves its irreducible common-root hypersurface, so it changes its defining polynomial by a constant. Evaluating on \(L_i=x_i^3\), including after the subtraction, gives the same value one by the product formula on the slice \(x_q=1\).

The dehomogenizations \(\widetilde L_i(x_1,\dots,x_{q-1},1)\) specialize to \(x_i^3-1\). Use the diagonal recursion to lift their \(3^{q-1}\) simple roots. Independently, recurse on the \(q-1\) forms \(\widetilde L_i|_{x_q=0}\), again with initial forms \(x_i^3\), to obtain their projective resultant \(A_{\rm lower}(\eta)\). Then compute

\[
A_{\rm lower}(\eta)^3
\prod_{\alpha}L_q(x_{\alpha,1}(\eta),\ldots,x_{\alpha,q-1}(\eta),1)
\quad\bmod\eta^{q3^{q-1}+1}.
\]

Poisson's formula identifies this with the requested resultant, and the degree bound means the truncated coefficients give it exactly. This recursively computes \(A(\eta)\).

**The critical energy.** Use the diagonal recursion on \(G_i\), with \(a_i=r_i\), through order \(N\). Multiply the factors in (1) over \(\mathbb Q(\omega)[\eta,z]/(\eta^{N+1})\), including \(A^4\). The truncation gives the complete polynomial \(S\) because of the \(\eta\)-degree bound. The coefficients are rational, as follows either from the resultants or from invariance of the products under \(\omega\mapsto\omega^2\). Thus there is a specified finite integer or rational coefficient algorithm from \(\Phi\), using only the simple reference system and univariate series arithmetic. The elimination of the physical unknowns requires no numerical choices.

## 4. Combine all lengths into one real polynomial

Define

\[
P_t(v)=
\prod_{n=L}^{U}\;\prod_{\text{charts at }n}
S_{n,\mathrm{chart}}\bigl(\eta_*,\,c(1-16(v-n)^2)\bigr).
\]

The constants \(\eta_*,c\) here are those for the indicated chart. Clear the rational denominators if integer coefficients are preferred. A real root of an individual factor gives a real energy root at most \(c\). Equality with \(c\) was excluded. Nonnegativity forces that root to lie within \([n-1/4,n+1/4]\). Conversely each real energy root in \([0,c)\) gives real roots of the factor within that interval. The existence of a code is thus exactly the presence of roots in the associated disjoint interval. The standard upper construction ensures that \(P_t\) has at least one real root. The leftmost root and integer rounding give the stated minimum. Ordinary rational Sturm isolation works after taking the squarefree part of the product if desired. For \(t=0\), \(n_{\min}(0)=1\) directly.

The coefficient algorithm removes multivariate ideal computation from the length test. The spectral degree at \(n=35\) is still \(3^{136}\) per chart, before forming the final product, and the practical three-error decision remains open.

## Exact controls

Four one-variable series reconstructions agree coefficient-for-coefficient with direct Sylvester resultants. The root count detects a singular zero and a cube-boundary zero, and it rejects an infeasible quartic and a distant zero outside the relevant sublevel. In two coupled variables the infinity resultant and the degree-nine energy polynomial at \(\eta=1\) agree with a direct formula and independent lexicographic elimination.
