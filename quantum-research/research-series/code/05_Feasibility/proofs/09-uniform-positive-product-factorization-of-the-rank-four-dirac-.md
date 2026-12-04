# Uniform positive-product factorization of the rank-four Dirac link

## 1. Operators and the physical adjoint

Let `A=x^8+14x^4y^4+y^8`, `B=x^2y^2(x^4−y^4)^2`, and use the binary-form inner product

the supplementary derivation.

Write the supplementary derivation, the supplementary derivation. The following are **unnormalized** transvectants:

Here `(P,f)_r=Σ_i(−1)^i binom(r,i)(∂_x^(r−i)∂_y^i P)(∂_x^i∂_y^(r−i)f)` without factorial rescaling. For integer N≥5,

the supplementary derivation.                                      (1)

The dagger is the physical adjoint, not the raw polynomial coefficient transpose. The four diagonal operators X,Y are self-adjoint. Their definitions are pure even-rank Cartesian tensors, so no complex-state/reality restriction is required.

**Proof of (1).** Adjoint tensor covariance and multiplicity one identify K† with a scalar multiple of L for this real Cartesian A. Evaluate one nonzero entry: K applied to `x^(N−2)` has coefficient `−336(N−2)(N−3)(N−4)` at `x^(N−1)ythe supplementary derivationx^(N−1)y` has coefficient `6720(N−1)(N−2)(N−3)(N−4)` at `x^(N−2)`. Their ratio in the physical metrics is exactly (1). This also fixes the sign. Direct full-matrix binomial-metric checks below reject use of an ordinary transpose.

## 2. Explicit all-N products

Set the supplementary derivation and define

The identities on the entire physical spin spaces are

`K K† = δ_a I + β_a X_a − c X_a² + γ_a Y_a`,              (2a)

`K† K = δ_b I + β_b X_b − c X_b² + γ_b Y_b`.              (2b)

They hold for every integer N≥5, including low-spin cases where a high-rank operator vanishes. In the target octahedral branch `N=24k+14`, the spaces restrict to the equal `(k+1)`-dimensional scalar modules from phase3, and these same identities restrict without alteration.

The sole positive-N algebraic cancellation of a rank-six coefficient is `γ_a=0` at **N=24**. It is outside the target branch. `γ_b` never vanishes for N≥5. At small spins a rank-six tensor itself can be absent (Y_a if N<6; Y_b if N<8); do not confuse that triangular absence with the coefficient cancellation. All operators/ranks are present in the target branch.

## 3. Uniform proof by exact differential identities, not interpolation

For a homogeneous first argument P of degree p, input degree q, and the supplementary derivation, its affine operator is

`T_r(P;q)=Σ_(d=0)^r (−1)^(r−d) binom(r,d) (p−r+d)_d (q−d)_(r−d) P^(r−d)(z) ∂_z^d`,

where `(u)_v` is the falling factorial. This follows directly by collecting the homogeneous derivatives. Operator composition uses

`(a_i∂^i)(b_j∂^j)=Σ_(h=0)^i binom(i,h)a_i b_j^(h)∂^(i−h+j)`.

Take `A(z)=1+14z^4+z^8`, `B(z)=z²(1−z^4)²`, and use q=N or N−2 according to the displayed source degree. The leading coefficients of K,L,X are respectively `336A`, `6720A`, `1680A`, so the rank-eight cancellation is exactly

the supplementary derivation.

After removing the supplementary derivation, both compositions have zero coefficients of ∂^8 and ∂^7. Removing the following Y term leaves zero ∂^6 and ∂^5 coefficients; removing the following X term leaves only the stated scalar:

Every remaining derivative coefficient is identically zero in `Q[N,z]`. Multiplication by the supplementary derivation gives (2). The portable the accompanying calculation reproduces precisely these free-symbol cancellations, storing the factored coefficients in the accompanying calculation; N is not sampled and no rational interpolation is used. Its initial run took2.11s/52MiB.

## 4. Normalized 6j expression and explicit invariant couplings

This section pins the products to the earlier HS/Condon–Shortley conventions. Write

`T_AB^(LM)=Σ_(m,m') (−1)^(B−m') C(A,m;B,−m'|L,M)|A,m><B,m'|`.

For tensors coupled by ordinary CS coefficients, their product coefficient is

`[T_AB^(r) × T_BC^(s)]^(J) = (−1)^(A+C+J) sqrt((2r+1)(2s+1)) {r s J; C A B} T_AC^(J)`.

All square roots and phases are fixed by this definition. The even diagonal normalizations are

`T_jj(I_L)=d_L(d)(I_L,·)_L`,
the supplementary derivation, `d=2j`.

For the rank4 cross operator,

`T_ab(A)=c_K K`,
the supplementary derivation.

A polynomial Q of degree2J is represented as a spin-J vector by coefficients the supplementary derivation. Coupling the two copies of A gives exactly

and all other ranks vanish (odd ranks by exchange, rank2 by octahedral invariance). Call these four constants χ_J and the corresponding forms Q_J. For either sector j=a or b, with other spin j', the coefficient of `T_jj^(J)(Q_J)` in the **physical positive product** is

the supplementary derivation.             (3)

The coefficient in `X_j²` is

the supplementary derivation.          (4)

For J=0 convert the supplementary derivation; for J=4,6 use the diagonal factors above. Equations (3)–(4) therefore give the exact normalized 6j coefficients, while (2) is their fully simplified rational/finite-product form after eliminating rank8. The zero at N=24 is a genuine cancellation in that elimination, not an omitted channel.

Classical 6j definitions/factorial evaluation and coupling conventions are documented in NIST DLMF34.4 and the orthogonality/recoupling material in34.5–34.7. No novelty is claimed for the underlying angular-momentum product identity.

## 5. Genuine positivity and spectral consequences

On the entire spaces, the left sides of (2) are positive semidefinite. On the target equal-dimensional scalar modules, the separately established all-k invertibility of K makes them **positive definite**.

For k≥1, N≥38, set `η_s=−γ_s>0` and

the supplementary derivation.

Then

the supplementary derivation,
the supplementary derivation.                  (5)

Thus the second invariant generator is a concave quadratic in the first **minus a strictly positive cross-norm operator**. This is stronger structure than an invertible linear change of moment coordinates. For a unit vector w, writing `x=<X>`, `y=<Y>`, the exact relation is

`η_s y = δ_s+β_s x−c x²−c Var_w(X_s)−||K_s†w||²`,      (6)

where `K_a†=K†` and `K_b†=K`. In particular `η_s y < δ_s+β_s x−c x²`. No reality assumption on w is used.

Let s_min,s_max be the least/greatest singular values of K on these physical modules. Both products have the same positive spectrum and

the supplementary derivation.

By min–max this gives ordered eigenvalue enclosures for Y_s relative to the concave polynomial q_s(X_s). It is **not** an interlacing theorem between X_a and X_b: their known displacement retains a noncommuting rank6 term. The two positive polynomial pencils in (2) are unitarily equivalent through the polar unitary of K, but X_a and X_b alone are not thereby equivalent or ordered.

For k=0, N=14, γ_a>0, so the plus-sector inequality reverses: the supplementary derivation on its one-dimensional module. The minus upper bound still holds. At N=24, (2a) contains no Y_a and cannot solve for it.

## 6. Quantitative necessary conditions for scalar KL compatibility

For the normalized unit scalar components u,v of the Dirac code, suppose the complete interior rank4 equations hold. Let `x=<u|X_a|u>`, `y=<u|Y_a|u>`, `z_a=<u|X_a²|u>`, `z_b=<v|X_b²|v>`. The earlier recoupling normalizations give the square-root-free diagonal relation and fixed cross moment

`<v|X_b|v> = r4 x`, the supplementary derivation,

the supplementary derivation.

If the complete interior rank6 equations also hold, then

`<v|Y_b|v> = r6 y`, the supplementary derivation.

The rank4 and rank6 assumptions require detection through at least physical ranks5 and7 respectively; partial boundary channels cannot be substituted here. Put

the supplementary derivation.

Cauchy–Schwarz applied to the fixed cross moment and the two positive products gives the exact necessary inequalities

`δ_a+β_a x−c z_a+γ_a y ≥ h4 x²`,
`δ_b+β_b r4 x−c z_b+γ_b r6 y ≥ h4 x²`.                 (7)

The second uses the additional full rank6 diagonal relation; without it leave `<v|Y_b|v>` as its own variable. Since `z_a≥x²` and `z_b≥r4²x²`, useful two-moment relaxations are

`δ_a+β_a x+γ_a y ≥ (c+h4)x²`,
`δ_b+β_b r4 x+γ_b r6 y ≥ (c r4²+h4)x²`.               (8)

These are genuine necessary curved constraints on the two invariant moments. Equality in (7) is possible only under the relevant Cauchy equality condition; do not make those inequalities strict merely because K is invertible. Equations (8) are relaxations, not sufficient conditions for code existence. They do not remove purity, higher invariants, cross phases, or either boundary channel.

For reference, in unnormalized polynomial coordinates `f=grad_perp(g)+(x,y)h`, a fully constrained interior invariant of rank J≥1 gives

the supplementary derivation,

the supplementary derivation.

The cross normalization behind these cancellations is

the supplementary derivation.

It follows from the unit highest monomials and multiplicity one exactly as the rank4 normalization. J=0 supplies only the diagonal norm balance; there is no negative-order cross transvectant.

## 7. Controls and limitations

the accompanying calculation builds integer transvectant matrices directly on full monomial bases, independently of the affine differential-composition proof. It verifies both products, self-adjointness and the binomial-metric adjoint at N=5,6,8,10,13,14,24,38,62,86, including low-spin/exception controls. It also checks40 normalized 6j channels at N=13,14,24,38,62 and rejects the Euclidean-adjoint substitution. Initial runtime0.49s/51MiB. No numerical SVD, root search, or interpolation is used.

The uniform product identities supply the explicit positive factorization and inequalities (5)–(8). They do not exhibit a simultaneous pure-state solution or establish any new error-correction length/minimum. Classical transvectants and angular-momentum recoupling remain the source formalism; the purpose here is to evaluate the exact physical interface and preserve its noncommuting constraints.
