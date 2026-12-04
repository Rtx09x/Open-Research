# A support structure theorem and exact minima for maximally sparse symmetric codes

## 1. Definitions and results

Let C ⊆ Sym^n(C²) be a two-dimensional code correcting arbitrary errors on t unknown qubits. Fix a collective quantization axis and write an orthonormal logical basis in the normalized Dicke basis |D_w^n⟩, 0≤w≤n.

The **Dicke support of the code** is the set of weights with a nonzero row in its two-column encoding matrix, equivalently the weights where the code projector has a nonzero diagonal. Its size L does not depend on the logical basis. It does depend on the collective axis; all the results below apply after any choice of that axis.

**Theorem S1 (unrestricted support structure).** Every such code has L≥2t+2. If L=2t+2, then after a logical basis change:

1. the two logical vectors have disjoint supports, each of size t+1;
2. their supports alternate in increasing Dicke weight;
3. their squared amplitudes are uniquely determined by the support positions, up to the common normalization;
4. every adjacent support gap exceeds t, and every two-step gap therefore exceeds 2t.

No reality, Kramers/time-reversal, regularity, or preassigned disjoint-support assumption is made.

A code with exactly 2t+2 support weights will be called **maximally sparse**, solely in this support sense. This does not mean a sparse parity-check code or a sparse hardware circuit.

**Theorem S2 (exact finite subclass minima).** The least physical lengths of maximally sparse two-dimensional symmetric t-error-correcting codes are

\[
 \boxed{n_{\mathrm{support}=2t+2}(1)=7,\qquad
 n_{\mathrm{support}=2t+2}(2)=21,\qquad
 n_{\mathrm{support}=2t+2}(3)=43.}
\tag{1}
\]

The t=2 and t=3 lower bounds include finite exact rational exclusions documented below; the matching constructions belong to the published Aydin–Alekseyev–Barg family. These are NOT the unrestricted minima. In particular, previously known 19- and 37-qubit codes are not counterexamples to (1): they require a larger Dicke support in every collective axis.

Consequently, any three-error code of length 35, 36 or 37 must use at least nine distinct Dicke weights. This does not exclude such a code or require nine physical qubits; it is a statement about components in a symmetric-state expansion.

## 2. Diagonal error correction forces a vector-polynomial structure

For each occupied weight w_i, write its 2×2 positive rank-one contribution to the logical compression of a diagonal physical operator as

\[
 M_i=\tfrac12(p_i I+\mathbf r_i\cdot\boldsymbol\sigma).
\]

Here p_i>0, r_i∈R³, and rank one gives |r_i|=p_i. Orthonormality means Σ_i M_i=I.

Let W be the excitation-number operator. W^ℓ is a sum of operators supported on at most ℓ physical positions. Correctability of t errors implies scalar compression of every operator supported on at most 2t positions. Therefore

\[
 \sum_i w_i^\ell\mathbf r_i=0,\qquad 0\leq\ell\leq2t.
\tag{2}
\]

The Vandermonde matrix at L distinct weights has column rank L when L≤2t+1. Equation (2) would then imply r_i=0 for every i, contradicting |r_i|=p_i>0. Hence L≥2t+2.

More generally, put

\[
 \lambda_i=\frac1{\prod_{j\ne i}(w_i-w_j)}.
\]

The kernel of the moment matrix in (2) consists exactly of evaluations

\[
 r_i^{(u)}=\lambda_i P_u(w_i),\qquad
 \deg P_u\leq L-2t-2,\qquad u=x,y,z.
\tag{3}
\]

To prove this, polynomial interpolation shows Σ_i λ_i Q(w_i)=0 for deg Q≤L−2. Thus the indicated vectors lie in the kernel. Their dimension L−2t−1 equals its dimension, proving completeness.

Equation (3) is an exact parameterization of the **diagonal** correctability constraints. To reconstruct a diagonal-compatible isometry, choose three real polynomials satisfying the degree bound with P(w_i)≠0, set p_i=|λ_i||P(w_i)|, scale all three polynomials so Σ_i p_i=2, and choose rank-one spinors for M_i. Each spinor has an independent phase. Equation (2) then makes the columns orthonormal and all diagonal compressions scalar. The remaining off-diagonal error conditions must still be imposed; this is not by itself a quantum-code construction.

## 3. At minimum support, disjointness and alternation are forced

When L=2t+2, the vector polynomial in (3) is constant: r_i=λ_i v for one nonzero v. All Bloch vectors therefore lie on the same line. A single logical basis rotation puts that line on the z axis. Each M_i is then diagonal rank one, so only one logical amplitude is nonzero at that weight.

For increasing w_i, the signs of λ_i alternate. Thus the logical labels alternate as well, with t+1 weights in each. Writing

\[
 p_i=c\,|\lambda_i|,
 \qquad c=\left(\sum_{i\ \mathrm{even}}|\lambda_i|\right)^{-1},
\tag{4}
\]

gives unit norm for both logical states because Σ_i λ_i=0. Only their phases remain free.

This proves the first three statements of S1. It also shows why enumerating supports and exact forced magnitudes in Section 6 covers every complex maximally sparse code, not only real or disjoint-support searches.

## 4. Short cross-support gaps are impossible

Fix a positive shift δ≤2t and one logical orientation. The compressed operators J_+^δ W^ℓ, 0≤ℓ≤2t−δ, must have zero off-diagonal logical entries. Here J_+=Σ_j σ_+^(j); each such operator is a sum of terms supported on at most δ+ℓ≤2t positions.

If the relevant support pairs have starting weights u_1,...,u_L, their conditions have the form

\[
 \sum_{j=1}^{L} A_j\eta_j u_j^\ell=0,
 \qquad 0\leq\ell\leq 2t-\delta,
\tag{5}
\]

where |η_j|=1 and

\[
 A_j^2=p(u_j)p(u_j+\delta)
              (n-u_j)_{[\delta]}(u_j+\delta)_{[\delta]}>0.
\tag{6}
\]

A Vandermonde matrix makes (5) impossible if L≤2t−δ+1. There are at most t+1 pairs in either logical orientation, since a source logical state has only t+1 occupied weights. Thus δ≤t is impossible whenever even one such pair exists.

Every adjacent ordered support pair belongs to opposite logical states, so every adjacent gap is at least t+1. Two adjacent gaps sum to at least 2t+2>2t. Consequently, for all relevant δ, only adjacent support pairs can contribute. Same-logical reduced off-diagonal entries vanish automatically.

There are t+1 even-indexed gaps and t odd-indexed gaps. The same rank count sharpens every odd-indexed gap to at least t+2. Hence any maximally sparse code has support span at least

\[
 (t+1)(t+1)+t(t+2)=2t^2+4t+1.
\tag{7}
\]

This span bound is not a new unrestricted length lower bound; it is used to make the finite enumeration complete.

## 5. Exact necessary tests for a support pattern

For each gap δ≤2t and each logical orientation, collect its L starting weights u_j. Put d=2t−δ and s=L−d−2. If s<0, the pattern is impossible by the Vandermonde rank argument.

Otherwise the full complex nullspace of (5) is

\[
 A_j\eta_j=\mu_j P(u_j),\qquad
 \mu_j=\frac1{\prod_{k\ne j}(u_j-u_k)},\qquad \deg P\leq s.
\tag{8}
\]

Thus the positive rational numbers

\[
 B_j=A_j^2/\mu_j^2
\]

must be values of |P(x)|², a real polynomial of degree at most 2s that is nonnegative on the whole real axis.

The checker accepts only the following exact obstructions:

* If s=0, unequal B_j are impossible.
* A nonzero divided difference of order greater than 2s is impossible.
* If s=1 and the uniquely forced quadratic has negative leading coefficient, is a nonconstant linear polynomial, or has positive leading coefficient and positive discriminant, it cannot be |P|² on the real line.
* For d=0, the original zeroth-moment equation requires a polygon with side lengths A_j. A largest length strictly exceeding the sum of the others is impossible. Rational square-root enclosures certify every use of this strict inequality.

These are necessary conditions; a pattern surviving them is not automatically a code. The upper controls in Section 7 are established separately.

## 6. Complete exact finite exclusion

For each physical length n, enumerate every nonnegative addition to the alternating minimum gap list

\[
 t+1,t+2,t+1,t+2,\ldots,t+1
\]

whose sum does not exceed n. Enumerate every possible starting offset as well. Thus no translation or support position is omitted. First reject patterns with too few equal gaps to satisfy the rank condition. For every remaining support, reconstruct (4), (6), and the tests in Section 5 using exact fractions.

The executed exhaustive ranges are:

| t | All lengths requiring enumeration | Supports examined after gap-rank pruning | Outcome |
|---:|---:|---:|---|
| 2 | 17–20 | 16 | all excluded |
| 3 | 31–42 | 1,257 | all excluded |

Every shorter length is excluded directly by (7). For t=1, (7) already requires n≥7.

The complete finite record is `../certificates/sparse_support.json`, and the self-contained calculation is `../certificates/sparse_support.py`. It rebuilds the supports and rational magnitudes rather than trusting the stored verdicts. It does not use numerical optimization, a floating-point residual, Kramers symmetry, a regularity hypothesis, or a guessed codeword.

The t=3 checks reject 75,070 gap patterns before constructing their translated supports, then issue one exact obstruction for each of the 1,257 remaining translated supports. A certificate is an obstruction to a whole phase family on that support, not a sample of phase choices.

## 7. Matching known constructions and a full reduced-state check

For t=1,2,3, take

\[
 n=4t^2+2t+1,\qquad
 w_j=2tj+\mathbf1\{j\geq t+1\},\qquad 0\leq j\leq2t+1.
\tag{9}
\]

All adjacent gaps equal 2t except the central one, which is 2t+1. Use the forced barycentric magnitudes (4). The support and magnitudes are invariant under reflection w↦n−w. For every noncentral edge, choose its phase opposite to the phase of its reflected edge. Choose the central edge phase arbitrarily. The support-edge graph is a path, so these independent edge phases integrate to consistent vertex phases.

Diagonal moments through degree 2t vanish by the barycentric identity. Same-logical gaps exceed 2t. The only possible reduced off-diagonal cross terms have gap 2t and hence require only the zeroth moment. Reflection pairs cancel them; the central edge is beyond the error window. These are therefore exact codes.

A separate implementation, the accompanying calculation, constructs normalized amplitudes with exact symbolic square roots and forms the full 2t-qubit reduced Gram matrices. It verifies equality of the diagonal reduced states, zero reduced logical coherence, and unit norms at n=7,21,43.

These upper constructions are not claimed as new. They match the published Aydin–Alekseyev–Barg construction at g=2t, m=t, δ=2t. Together with Section 6, they prove the subclass minima (1).

## 8. Consequences and what is still open

The sharp conclusion for three errors is:

> A code using only the minimum eight Dicke weights cannot fit into fewer than 43 physical qubits. Any 35-, 36-, or 37-qubit code must use a larger support, in every collective axis.

This does not establish the unrestricted three-error minimum. It does not contradict the existing 37-qubit construction. It is a quantified tradeoff between physical length and the complexity of the symmetric-state expansion.

The vector-polynomial representation (3) remains valid for larger supports, including singular and symmetry-breaking codes. Solving the additional off-diagonal equations globally is still necessary. No all-t optimal length, all-t maximally sparse minimum, or asymptotic coefficient for unrestricted codes is established here.
