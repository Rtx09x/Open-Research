# Kramers-real binary-tetrahedral existence reduction

This is an all-t **restricted construction interface**, not an existence theorem or a lower bound. The real nonlinear system may have no nonzero solution. Novelty is unconfirmed. The binary-tetrahedral family and its complex multiplicity count are prior work: Manes–Subramanian–Jiang, arXiv2610.00561v1, Supplement VI.4–VI.5. Their companion optimizer explicitly uses complex multiplicity vectors (the accompanying calculation, lines125–126 and147–152 at commit20cfba3901ac37f898161c76152cb67ad92fb8ea). No companion code or pickle was executed here.

## An exact real structure

Put Q=t(t+1)/2 and n=6Q+1. Let G=2T act on V=Sym^n(C²), and let H=C² be its defining irrep. Both carry commuting antiunitary time reversals θ_V,θ_H with square−I. On Hom_G(H,V),

    J(S)=θ_V S θ_H^−1

is an antilinear involution. Its fixed space is a real form of the complex intertwiner space. The defining-irrep multiplicity is (n+5)/6=Q+1: the central classes contribute4(n+1) to the character inner product, the sixteen noncentral elements with nonzero defining character contribute16, and division by24 gives the formula.

Choose a real orthonormal basis S_a of this fixed space. Schur's lemma and the real structure give S_a†S_b=δ_ab I₂. Every nonzero real vector x defines the normalized intertwiner S(x)/||x|| and a two-dimensional code invariant under time reversal. Thus the parameter space is RP^Q rather than the unrestricted complex multiplicity CP^Q.

For any Hermitian rank-r spin tensor, time reversal acts as (−1)^r. Compression to a Kramers doublet preserves that parity. On Hermitian2×2 operators, time reversal fixes just the scalar part and negates all three traceless Pauli components. Therefore **every even-rank tensor automatically has scalar compression** in this restricted family. This is not anticoherence: its scalar part need not vanish.

For odd r=2s−1, the only nontrivial G representation shared with End(H) is the tetrahedral vector irrep. Its multiplicity in spin-r tensors is

    [(2r+1)−χ_r(π)]/4 = (r+1)/2 = s.

Consequently the remaining KL conditions through rank2t are at most Σ_(s=1)^t s=Q real homogeneous quadrics in Q+1 real variables. At t=1,2,3,4, the delivered exact calculation shows these Q equations are independent and span every reduced-Gram KL equation. No independence assertion is needed for the all-t sufficiency of imposing all the displayed odd-rank constraints.

## A rational Krawtchouk realization

Take generators iσ_z,iσ_x and

    g = (I+iσ_x+iσ_y+iσ_z)/2
      = [[1+i,1+i],[-1+i,1−i]]/2.

Write a code column as Σ_w sqrt(C(n,w)) q_w |D_n^w>. Let p=(n−1)/2 modulo2. The Q8 intertwining and the real structure are exactly the familiar real parity/reversal conditions:

    q_w real, q_w=0 unless w≡p mod2;
    second column = (−1)^p reversal(first column).

Thus this real tetrahedral family is a linear subfamily of the parity/reversal construction, not a new unrestricted parametrization. With

    K_w(r)=Σ_a (−1)^a C(r,a)C(n−r,w−a),

the remaining g-intertwining condition is the explicit Gaussian-integer linear equation, for each0≤r≤n,

    (1+i)^n i^r Σ_(w≡p) K_w(r) q_w
       = 2^(n−1)[(1+i)q_r+(−1+i)(−1)^p q_(n−r)].

It follows by expanding (a x+c y)^(n−w)(a x−c y)^w and the binomial-duality identity for Krawtchouk coefficients. Real and imaginary parts produce an integer matrix with a rational (Q+1)-dimensional kernel. Substituting any rational kernel basis into the binomial partial-trace KL equations gives rational quadrics without square roots or arbitrary numerical representation gauges.

## What has and has not been checked

the supplementary derivation independently constructs unitary spin rotations and numerical intertwiners, checks isometries and all even-rank compression cancellations at n7,19,37,61. It is a numerical convention control.

the accompanying calculation instead constructs the Gaussian-integer Krawtchouk equations, their exact rational nullspace, and every k=2t reduced-Gram diagonal difference and cross polynomial. the accompanying calculation records the integer intertwiner basis, Q primitive quadrics, and exact linear combinations for every KL row. These are exact restricted reductions, **not root certificates**.

The all-t barrier is now concrete: prove that these particular Q quadrics have a nonzero real common zero, or find a t for which they do not. Generic equation counting, traceless matrices, or a feasible mixed multiplicity density matrix do not establish a pure real solution. Even a failure in this subfamily would not refute the unrestricted length conjecture; a successful all-t construction would prove its upper-bound half only.

The already certified37 code has nonzero quadrupole and therefore is not invariant under any rotated tetrahedral group. Tetrahedral invariance forces a scalar second moment because the rotation vector representation is irreducible. The present family is accordingly a distinct existence route, not an assertion that all exact codes are tetrahedral or anticoherent.

## Two concrete failed shortcuts
At t2 the exact system eliminates to495z⁴+20412z³−300762z²+2122484z+26571867. the accompanying calculation uses stdlib rational Sturm arithmetic to prove it has exactly two real roots, but only one gives positive auxiliary amplitude squared. The real projective solution set has two points; the complete intersection is not totally real. Consequently an all-roots-real argument is false already here.

The standard degree6 tetrahedral invariant F6=xy(x⁴−y⁴) gives a tempting degree recurrence: multiplying a t-code by F6^(t+1) reaches the next proposed length. the supplementary derivation disproves the uncorrected version at the first step: the exact7 code times F6² remains tetrahedral but has all three n19 reduced KL quadrics nonzero. A corrected recurrence or a different all-t construction remains possible.
