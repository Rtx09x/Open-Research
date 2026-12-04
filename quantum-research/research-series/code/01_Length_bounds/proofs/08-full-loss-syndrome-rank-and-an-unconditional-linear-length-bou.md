# Full loss-syndrome rank and an unconditional linear length bound

## Theorem

Let C be a K-dimensional complex subspace of Sym^n(C²), with K≥2. If C corrects erasure of k physical qubits, then its common k-qubit marginal is positive definite on Sym^k(C²). Equivalently, the homogeneous degree-k loss-syndrome Gram matrix has rank k+1. Consequently

    n−k+1 ≥ K(k+1),
    n ≥ (K+1)k+K−1.

For one logical qubit correcting arbitrary t physical-qubit errors, k=2t erasures are correctable, so

    n ≥ 6t+1.

At t1 this is sharp (the known7-qubit symmetric code). At t2/t3 it is weaker than the separately certified finite bounds19/35, and it does not imply3t²+3t+1.

## Normalized loss realization

Identify Sym^n(C²) isometrically with degree-n homogeneous binary forms in the normalized Fock basis

    |D_n^w> ↔ x^(n−w)y^w / sqrt((n−w)! w!).

The Kraus operators for tracing out s symmetric qubits are

    E_(s,a)=sqrt(C(s,a)/(n)_s) ∂x^(s−a)∂y^a,
    0≤a≤s,

where (n)_s=n(n−1)…(n−s+1). Acting on the w-th basis vector gives squared coefficient

    C(s,a)(w)_a(n−w)_(s−a)/(n)_s
      = C(s,a) C(n−s,w−a)/C(n,w),

the ordinary Dicke partial-trace coefficient. These nonzero diagonal Kraus rescalings do not change whether their Gram matrix is singular. Lower s≤k erasures are also correctable.

## Minimal annihilator proof

If any loss Gram through order k were singular, positivity would give a nonzero homogeneous constant-coefficient differential operator q(∂x,∂y), of some degree≤k, annihilating every vector of C. Choose such an operator of minimal degree r. A nonzero constant cannot annihilate C, so r≥1.

Every homogeneous binary polynomial factors over C. Thus q=D R, where D is a nonzero directional derivative of order1 and R is homogeneous of order r−1. Since qC=0,

    R(C) ⊂ ker[D: Sym^(n−r+1)(C²)→Sym^(n−r)(C²)].

A linear change of variables turns D into ∂x. On fixed-degree homogeneous binary forms its kernel is exactly the one-dimensional span of y^(n−r+1). Hence rank(R|C)≤1.

The (r−1)-erasure Knill–Laflamme conditions apply to every linear combination of order-(r−1) loss Kraus operators, including R. Therefore

    (R|C)†(R|C)=λ I_C,  λ≥0.

Its rank is either0 or K. Since K≥2 while rank(R|C)≤1, λ=0 and RC=0. This contradicts the minimality of r (including r1, when R is a nonzero constant). Thus no singular loss Gram can occur.

## Dimension consequence

For orthonormal logical vectors c_alpha, the k-loss vectors E_(k,a)c_alpha have Gram G_k⊗I_K. The positive-definite G_k has rank k+1, so these vectors span K(k+1) dimensions. They all belong to Sym^(n−k)(C²), whose dimension is n−k+1. This proves the inequality.

The common erased marginal is G_k up to a transpose/conjugation convention, so it has the same rank. No purity, real amplitudes, time-reversal symmetry, parity ansatz, or nondegeneracy assumption was imposed.

## Why this does not settle the quadratic conjecture

The homogeneous loss space has dimension k+1 and maps between different particle-number sectors. The intrinsic collective-spin degree≤t space has dimension(t+1)² and preserves particle number. A multiaxial intrinsic operator is not a constant-coefficient homogeneous binary derivative, so the linear factor/minimality argument does not apply to it. The full physical Pauli error-image space is different again. These three error spaces must not be interchanged.

the accompanying calculation verifies37,874 exact coefficient cases and Kraus completeness as a convention control; the displayed algebraic normalization identity supplies the all-n proof. No finite computation is used to infer the all-t theorem.
