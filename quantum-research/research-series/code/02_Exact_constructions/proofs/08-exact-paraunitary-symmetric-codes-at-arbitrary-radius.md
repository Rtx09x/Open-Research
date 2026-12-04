# Exact paraunitary symmetric codes at arbitrary radius

For every positive integer \(t\), a finite real paraunitary polynomial pair gives a permutation-symmetric code correcting \(t\) errors. The construction uses unequal real rotations, superincreasing integer delays, and physical spacing \(2t+1\). The rotations enforce all diagonal moment conditions. The spacing removes shifts of size at most \(2t\). The resulting lengths grow at least exponentially in \(t\).

## Real rotations encode a binary Markov chain

For integers \(a_i>0\) with distinct subset sums, and correlations \(-1<\rho_i<1\), set
\[
D_a(z)=\operatorname{diag}(1,z^a),\quad
U(\rho)=
\begin{pmatrix}
\sqrt{(1+\rho)/2}&-\sqrt{(1-\rho)/2}\\
\sqrt{(1-\rho)/2}&\sqrt{(1+\rho)/2}
\end{pmatrix}.
\]
Define the polynomial column
\[
v(z)=D_{a_d}(z)U(\rho_{d-1})D_{a_{d-1}}(z)\cdots
U(\rho_1)D_{a_1}(z)\frac{(1,1)^{\mathsf T}}{\sqrt2}.
\]
The factors are unitary on the circle, so \(|v_0(z)|^2+|v_1(z)|^2=1\) there. The square matrix ending in any constant unitary with first column \((1,1)^{\mathsf T}/\sqrt2\) gives a full paraunitary extension.

A bit sequence \(b_1,\ldots,b_d\) contributes to the coefficient at \(i=\sum_j a_j b_j\), in output component \(b_d\). Distinct subset sums give exactly one contributing bit sequence there. The squared coefficient is the probability of the stationary binary Markov chain \(S_j=(-1)^{b_j}\) with \(S_1\) uniform and transition \(\Pr(S_{j+1}=v\mid S_j=u)=(1+\rho_j uv)/2\). In particular each output component has squared norm \(1/2\), and the two physical words use disjoint rows.

For the partial chain through step \(j\), let \(M_j(x)=\mathbb E e^{x\sum_{\ell\le j}a_\ell S_\ell}\), \(F_j(x)=\mathbb E S_j e^{x\sum_{\ell\le j}a_\ell S_\ell}\), and \(r_j=F_j/M_j\). These ratios are odd by global sign symmetry. Conditioning on the previous spin gives
\[
r_1=\tanh(a_1x),\qquad
r_j=\frac{\tanh(a_jx)+\rho_{j-1}r_{j-1}}
{1+\rho_{j-1}r_{j-1}\tanh(a_jx)}.
\]
The exponent \(\sum a_jS_j\) is an invertible affine change of the row index. The signed diagonal probabilities therefore have zero polynomial moments through degree \(2t\) precisely when \(r_d(x)=O(x^{2t+1})\).

## Induction with a new large delay

For each \(q\ge0\) construct a chain with \(d=q+1\) delays, all correlations nonzero, and the following properties.

- The coefficients of \(x,x^3,\ldots,x^{2q-1}\) in \(r_d\) vanish.
- Their square Jacobian in the \(q\) correlations is nonsingular.
- The coefficient of \(x^{2q+1}\) is nonzero.

At \(q=0\), take \(a_1=1\). Suppose the properties hold at \(q\), with old correlations \(\boldsymbol\rho\) and nonzero next coefficient \(B\). Prepend a delay \(A\) with correlation \(\sigma=\eta A^{-(2q+1)}\) to the old first spin. This replaces the old first-spin ratio \(\tanh(a_1x)\) by
\[
\frac{\tanh(a_1x)+\sigma\tanh(Ax)}
     {1+\sigma\tanh(Ax)\tanh(a_1x)}.
\]
Writing \(s=1/A\), the coefficients of \(\sigma\tanh(Ax)\) through order \(2q+1\) are polynomials in \(s,\eta\), since \([x^{2j+1}]\sigma\tanh(Ax)=\eta c_j s^{2q-2j}\) for \(c_j=[x^{2j+1}]\tanh x\). These \(c_j\) are nonzero. The recurrence from \(\tanh'=1-\tanh^2\) proves successive signs \((-1)^j\).

At \(s=0\), the only changed coefficient up to order \(2q+1\) is the last, which changes by \(\eta c_q\prod_i\rho_i\). The multiplier for a change of the highest coefficient is the product of the derivatives of the successive fractional maps at \(x=0,r=0\), including the initial derivative one. Set
\[
\eta_0=-\frac{B}{c_q\prod_i\rho_i}.
\]
The new \(q+1\) equations vanish at \((s,\boldsymbol\rho,\eta)=(0,\boldsymbol\rho_{\rm old},\eta_0)\). The Jacobian in \((\boldsymbol\rho,\eta)\) is block triangular with the previous invertible block and new diagonal entry \(c_q\prod_i\rho_i\ne0\). The implicit function theorem provides a solution for all sufficiently small positive \(s\), keeping all correlations strictly inside \((-1,1)\) and nonzero. Its Jacobian in the physical correlations is also nonsingular for \(s\ne0\).

The coefficient of \(x^{2q+3}\) along this solution is
\[
\eta(s)c_{q+1}s^{-2}\prod_i\rho_i(s)+O(1).
\]
Indeed only the newest degree-\((2q+3)\) input coefficient can diverge. All lower coefficients are bounded, and the highest one enters linearly with the same transfer multiplier as above. The displayed coefficient is nonzero for sufficiently small \(s\). Choose a sufficiently large integer \(A\) exceeding the sum of the old delays. This preserves distinct subset sums and completes the induction.

The proof yields a terminating exact search. At each stage enumerate integers \(A\) exceeding the sum of the old delays, and solve the truncated coefficient equations over the reals with the strict open conditions of the induction. The coefficients are rational polynomials of the correlations, so real algebraic root isolation can decide each instance and return an exact algebraic witness. The implicit function proof guarantees success.

## Physical embedding and exact checks

At target radius \(t\), take the \(q=t\) chain. Put \(g=2t+1\) and \(n=g\sum a_i\). For logical label \(e\), assign the coefficient \(\sqrt2[z^i]v_e(z)\) to Dicke weight \(gi\). The words are orthonormal by the disjoint supports and equal norms. Every nonzero physical shift of at most \(2t\) has zero compression from the spacing. The diagonal compressions are scalar through degree \(2t\) by the vanishing moments, which proves exact Knill–Laflamme correction. Scaling from physical columns by the common factor \(\sqrt2\) preserves the constant circle norm, now of value two.

For \(t=1\), delays \((2,1)\) and correlation \(-1/2\) give length \(9\). For \(t=2\), delays \((7,3,1)\) and correlations \((-1/21,-3/8)\) give length \(55\). The checker verifies the physical norms and all required signed diagonal moments exactly with rational arithmetic.

## A populated physical shift band

The same construction can enforce genuine angular cancellation. For \(t=1\) take the small delay \(s=2\), and for \(t\ge2\) take \(s=2t-1\). Scale the previous core delays by an integer \(G>2t+s\). Prepend first the small delay \(s\) and then a separator delay \(B\) that is a multiple of \(G\) and exceeds the sum of the scaled core delays. The transition from the small-delay bit to the separator bit has correlation zero. Write \(\sigma\) for the separator-to-core correlation. Padding all rows by \(M\) sets the physical length to
\[
n=2M+s+B+\sum_i G a_i .
\]
The physical columns remain paraunitary up to the normalization factor, since the padding only multiplies by a monomial. Each center \(w=M+B b_B+\sum_i G a_i b_i\) has an occupied pair at \(w,w+s\), both in the final logical sector. Distinct centers differ by at least \(G\), so \(s\) is the only possible nonzero detected shift.

Write \(S_B,S_{\rm last}\) for the separator and final spins. At shift \(s\) the cross compression is zero, and the trace-free diagonal compression at polynomial \(p\) is proportional to
\[
\mathbb E\!\left[S_B S_{\rm last}\,\kappa_s(w)p(w)\right],\qquad
\kappa_s(w)=\sqrt{(n-w)_s(w+s)_s}.
\]
Indeed, across the two small-delay paths the balanced first rotation contributes a product of opposite signs for \(b_B=0,1\), and all subsequent coefficients contribute their squared magnitudes. The expectation uses the Markov distribution starting at the uniform separator spin. Global bit flip sends \(w\) to \(n-s-w\), preserving \(\kappa_s\), the Markov weight, and \(S_B S_{\rm last}\). The centered first moment is therefore automatically zero. The only remaining angular equation is the constant moment, since \(2t-s\le1\).

Normalize its weight to \(\kappa_s(w)/M^s\). It is analytic near \(M^{-1}=0\) with value one, since each falling-factorial argument is \(M\) plus a fixed integer for each possible bit sequence. At this limit the angular constant is
\[
\mathbb E[S_B S_{\rm last}]=\sigma\prod_i\rho_i.
\]
At \(\sigma=0\) the diagonal moment function is the flat core function \(F_{\rm core}\) multiplied by \(\cosh(sx)\cosh(Bx)\), with the core argument scaled by \(G\). Its first \(t\) odd coefficients retain the invertible core Jacobian, since formal multiplication by a series with constant one and scaling the argument are invertible on these coefficient lists. The angular derivative in the core correlations is zero at \(\sigma=0\), while the derivative in \(\sigma\) is the nonzero product of core correlations. Thus the \(t+1\) diagonal and angular equations have an invertible square Jacobian. The implicit function theorem gives exact correlation values in \((-1,1)\) for sufficiently large integer \(M\). Real algebraic feasibility and enumeration of \(M\) again give a terminating exact search. The cancellation now uses populated edges and their actual Dicke factors.

A generic constant rotation of the two output columns gives nonzero individual cross-edge contributions, with the same vanishing traceless sum.

An exact small control has \(t=1,n=37,M=0,s=2,B=20\), and scaled core delays \((10,5)\). The zero degree-one diagonal moment sets \(\rho=-5/(10+20\sigma)\). For the angular condition, reflection reduces the first-spin possibilities to \(S_B=+1\), giving the scalar expression
\[
E(\sigma)=
\sum_{x,y\in\{\pm1\}}
y(1+\sigma x)(1+\rho xy)
\sqrt{(37-w)(36-w)(w+2)(w+1)},\qquad
w=5(1-x)+5(1-y)/2 .
\]
Exact rational enclosures give \(E(-1/100)>0>E(0)\). A real zero between them gives a legal algebraic \(\sigma\) and \(\rho\), with 16 occupied rows. The angular trace at degree zero vanishes as well, because it contains the single spin \(S_B\), which is odd under the same reflection.
