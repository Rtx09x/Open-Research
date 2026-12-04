# A general annihilator route and its first rigorous gate



Let C⊂V_j have dimension K≥2 and detect all intrinsic tensor operators of degree≤2t. Equivalently, products E†F of intrinsic errors of degree≤t have scalar compression to C. No purity, real-amplitude, parity, or anticoherence assumption is made.

## Holomorphic kernel bound
The spin-j irrep V_j has the polynomial realization on polynomials of degree≤n=2j. A represented spin operator of tensor degree≤s has a differential expression of order≤s. If the represented operator is nonzero, this expression is not the zero differential operator: an identically zero expression would act as zero on every polynomial. At an ordinary point where the highest nonzero derivative coefficient is nonzero, an order-r scalar ODE has local solution space of dimension≤r. Polynomial solutions inject into their local germs. Thus

    dim ker E ≤ s

for every nonzero represented operator E of tensor degree≤s. One must first discard enveloping-algebra expressions which represent zero, such as the Casimir relation.

This proves full rank of the intrinsic degree≤1 error Gram for every rank-two code. For s≥2, the kernel bound alone is NOT enough.

## Two tempting strengthenings are false
For n>4, E=J_z²−j² has kernel span{|j,j>,|j,−j>}. Every operator of tensor degree≤4 is banded by at most four Dicke steps, so its restriction to this kernel is diagonal. These restrictions do not span End(ker E).

The orthogonal cats (|j,j>±|j,−j>)/sqrt(2) have identical diagonal moments through degree4. Thus even distinguishing every pair of orthogonal pure states by their diagonal moments is false. Nevertheless the two-dimensional kernel is NOT a code: <cat+|J_z|cat−>=j. The missing condition is off-diagonal KL, not an information-completeness assertion.

## One-generator annihilators: elementary gate
Let A=a·J be a nonzero complex linear spin generator. It is either semisimple, with simple spectrum on V_j, or nilpotent, with one Jordan block. Suppose a nonzero polynomial q of degree≤t obeys q(A)C=0.

If A is semisimple, its kernel W=ker q(A) is spanned by k≤t eigenvectors. Lagrange polynomials h_i of degree≤k−1 isolate one eigenline on W. Thus h_i(A)|_C has rank≤1<K. KL applied to h_i(A)†h_i(A), degree≤2t, says its compression is scalar. A positive scalar matrix of rank<K must be zero, so h_i(A)C=0 for every i. Since Σ_i h_i(A)=I on W, this contradicts C≠0. This argument does not require a unitary eigenbasis.

If A is nilpotent, W=ker A^m for m≤t. On W the operator A^(m−1) has rank1; the same KL rank argument forces C⊂ker A^(m−1). Iteration gives C⊂ker A, a one-dimensional space, impossible.

Consequently the (t+1)×(t+1) KL Gram of I,A,…,A^t is positive definite.

## Bootstrap: a support bound, not the desired quadratic theorem
Let now p be any polynomial with p(A)C=0 (no initial degree restriction). The K(t+1) intrinsic vectors A^r c_alpha, 0≤r≤t, 1≤alpha≤K, have Gram G⊗I_K of rank K(t+1), by the preceding gate. All lie in ker p(A), since polynomials in A commute. Therefore

    dim ker p(A) ≥ K(t+1).

For a nonzero represented p(A), semisimplicity or the single-Jordan-block property gives dim ker p(A)≤deg p. Hence no one-generator polynomial annihilator has degree<K(t+1). For a rank-two code, the union of its Dicke support along every real spin axis has size at least2t+2; the analogous invariant subspace support statement holds for complex axes.

This does NOT show that the full (t+1)²-dimensional intrinsic error Gram is nonsingular. Multiaxial polynomial annihilators remain uncontrolled, and even full rank would only give the conditional volume bound n+1≥K(t+1)², not the conjectured3t²+3t+1. The useful next mathematical question is whether any multiaxial kernel can contain a rank-two quantum anticlique for all degrees≤2t, not whether its compressed operator system is informationally complete.
