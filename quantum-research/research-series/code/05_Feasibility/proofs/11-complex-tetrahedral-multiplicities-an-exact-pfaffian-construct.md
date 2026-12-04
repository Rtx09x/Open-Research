# Complex tetrahedral multiplicities: an exact Pfaffian construction interface



## 1. Retain the complex multiplicity rather than imposing Kramers symmetry

At n=3t(t+1)+1, let Q=t(t+1)/2 and m=Q+1. Choose the time-reversal-real intertwiner basis S_a from the accompanying calculation. Its Gram is a positive real matrix G; one may whiten it, but no square roots are needed below. A complex vector z=x+iy determines S(z)=sum_a z_a S_a, with S(z)†S(z)=(z†Gz)I₂.

Time reversal on the code multiplicity conjugates z. A nonzero multiplicity defines a Kramers-invariant code exactly when x,y are real-linearly dependent, equivalently z is real up to a global phase. Schur isotypic uniqueness ensures this is a statement about the code plane, not just the chosen frame.

For odd tensor ranks, the reduced traceless logical coefficients are real symmetric Hermitian forms A_r. For even ranks, they are i times real skew-symmetric forms B_r. The full reduced KL system is therefore

    x^T A_r x+y^T A_r y=0,             odd half,
    x^T B_r y=0,                       even half.        (1)

There are at most Q independent forms in each half; the delivered exact calculation attains Q in each half for t1–4. This follows from the same tetrahedral vector multiplicity count sum_(s=1)^t s=Q for ranks2s−1 and2s. In particular, imposing only the odd real system is valid for real z, but not an unrestricted complex-multiplicity parametrization.

## 2. Odd multiplicity dimension gives exact non-Kramers even-half seeds

Suppose m is odd and at least3. There are at most m−1 skew forms B_1,...,B_(m−1). Pick any nonzero coefficient vector c and set B(c)=sum_r c_r B_r. Odd skew-symmetric matrices are singular, so choose nonzero real x in ker B(c). The m−1 rows x^T B_r have the nontrivial dependency c and therefore rank at most m−2. Their common kernel has dimension at least2 and contains x. Choose y in this kernel but not parallel to x. Then every even equation in(1) is satisfied exactly, but the code is not Kramers.

This is an even-half seed, NOT a code: the odd equations remain. For m odd here, equivalently t≡0 or3 mod4, it proves that the even half cannot by itself force the real/Kramers restriction uniformly.

On the rank-(m−1) locus of B(c), choose x(c) as its signed maximal Pfaffian cofactors. This is a polynomial kernel vector, homogeneous of degree(m−1)/2. Then compute the common kernel of x(c)^T B_r; generically it has dimension2, but rank-jump strata must be retained. The direction of y modulo x, together with its real scale, gives a structured real-algebraic way to satisfy the entire even half before solving the odd half. Non-generic strata and the x,y-dependent boundary must not be silently discarded.

the accompanying calculation independently reconstructs all physical2t-erasure skew matrices from the rational intertwiner basis and supplies exact linear combinations for every row. It finds rational nonparallel seeds for t3,n37,m7 and t4,n61,m11, with x^T G y=0, all even rows exactly zero, and explicitly nonzero odd residuals. Thus no numerical near-zero is being called a code.

## 3. A contrasting exact rigidity at t2

For t2,n19,m4, the three delivered skew forms have Pfaffian pencil

    Pf(B(c))=91[363 c0²+376 c1²+96 c1 c2+744 c2²].    (2)

This is strictly positive for every nonzero real c; its symmetric coefficient matrix has leading principal minors

    33033, 1130257128, 75892677981120.

Hence every nonzero B(c) is invertible. For any nonzero x, the three vectors B_r x are linearly independent: a dependency would give B(c)x=0. They span x-perp, and the even equations force y to be parallel to x. Thus **every valid complex-multiplicity code in this specified n19 defining-irrep family is Kramers-real up to a global phase**. This does not classify all unrestricted19 codes or every possible tetrahedral irrep embedding. The t1,m2 single skew form has the same elementary implication.

The t2 property therefore cannot simply be extrapolated to t3/t4: the odd-dimensional skew-pencil argument gives exact non-real seeds for the even equations there. It does not prove that a full non-Kramers code exists at those lengths.

## What would turn this interface into an existence theorem

One must solve the remaining odd symmetric forms on the exact Pfaffian/kernel parametrization, or prove a special geometric/topological principle that forces a solution while retaining singular strata. Generic dimension counting, a mixed PSD solution, or singularity of B(c) alone does not suffice. This route changes the real/Kramers restriction instead of merely retuning phases in the already bounded sparse-binomial family.
