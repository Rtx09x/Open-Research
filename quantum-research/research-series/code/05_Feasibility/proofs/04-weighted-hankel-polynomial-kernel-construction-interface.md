# Weighted Hankel / polynomial-kernel construction interface

This is an exact reformulation, not an all-t construction. It keeps arbitrary complex codewords, binomial weights, and a general common marginal. An ordinary one-variable paraunitary-filter identity is insufficient.

Let normalized codewords have Dicke coefficients

    c_alpha(w)=sqrt(C(n,w)) q_alpha(w),   alpha=0,…,K−1.

For k erased qubits, L=n−k+1, define the (k+1)×L weighted Hankel matrix

    H_alpha[a,l]=sqrt(C(k,a)C(n−k,l)) q_alpha(a+l).

Then the exact k-erasure KL conditions are

    H_alpha H_beta†=δ_(alpha,beta) σ,

where σ is the common erased density matrix, Trσ=1. No condition σ=I/(k+1) is imposed. the accompanying calculation proves σ>0 when K≥2. This is different from assuming anticoherence/purity.

## Two-variable generating identity

Put h(z)_a=sqrt(C(k,a))z^a and define the K×L matrix polynomial

    Φ_(alpha,l)(z)=sum_a h(z)_a H_alpha[a,l]
      =sqrt(C(n−k,l)) sum_a C(k,a)q_alpha(l+a)z^a.

KL is equivalent, coefficient by coefficient in independent z and conjugate(w), to

    Φ(z) Φ(w)† = [h(z)^T σ conjugate(h(w))] I_K.

The equivalence uses independence of all monomials z^a conjugate(w)^b. Restricting to w=z on the unit circle keeps only sums along a−b diagonals and loses information.

### Exact counterexample to ordinary paraunitarity

Take n3,k1,C=span{|000>,|111>}. Retaining the prescribed binomial weights gives

    Φ(z) = [[1,0,0],[0,0,z]].

For every |z|=1, Φ(z)Φ(z)†=I₂, an ordinary paraunitary identity. But

    Φ(z)Φ(w)†=diag(1,z conjugate(w))

is not a scalar matrix for independent variables. The erased marginals are respectively diag(1,0) and diag(0,1), so the code fails even one-erasure KL. Thus a conventional orthogonal-filter construction does not suffice unless it enforces the full two-variable identity.

## Constant isometry factorization and the remaining constraint

Given σ>0, put U_alpha=σ^−1/2 H_alpha and vertically stack the U_alpha into a K(k+1)×L matrix U. KL is equivalent to

    U U†=I_(K(k+1)),   H_alpha=σ^1/2 U_alpha,

**together with weighted Hankel consistency**. Specifically, for0≤a<k and0≤l<L−1,

    H_alpha[a+1,l]/sqrt(C(k,a+1)C(n−k,l))
      = H_alpha[a,l+1]/sqrt(C(k,a)C(n−k,l+1)).

These local adjacent equalities propagate along every anti-diagonal, recovering a unique q_alpha(a+l). Conversely any positive definite trace-one σ and row isometry U satisfying these equations produce normalized orthogonal symmetric codewords with the desired erasure KL conditions. This is an exact existence interface, not a relaxation.

Whitening the row Gram without imposing these shift-consistency equations is invalid: an arbitrary row isometry is generally not a weighted Hankel matrix. This identifies the missing content in a generic filter-factorization analogy. The dimension condition L≥K(k+1) alone is far weaker than the conjectured quadratic length.

## Multiplication is not a simple orthogonal column extension

For homogeneous binary forms F=sum_w C(n,w)q_w x^(n−w)y^w and A=sum_r C(s,r)a_r x^(s−r)y^r, the product has

    q'_u = sum_r C(s,r)C(n,u−r)/C(n+s,u) a_r q_(u−r).

The n-dependent binomial ratio couples Hankel row and column indices; it is not generally a fixed right-isometry acting on every H_alpha. The exact tetrahedral invariant-multiplication counterexample in the accompanying calculation demonstrates failure already from7 to19. A successful recurrence must enforce both the two-variable kernel identity and the weighted shift relations, rather than dropping the weights or replacing σ by an isotropic matrix.
