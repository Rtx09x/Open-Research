# Shared-support tests at 35 and 36 qubits

For three arbitrary errors, the shared-support constraints are **strictly implied by the ordinary-plus-shadow scalar enumerator constraints** at lengths 35 and 36. This holds for every tested radius parameter \(r=0,1,2,3\), including the stronger version that uses the largest possible descendant rank \(q=(r+1)^2\). Thus this particular cut cannot shrink any higher-copy relaxation whose projection obeys the baseline scalar constraints. The unrestricted minimum remains between 35 and 37.

## Exact uniform redundancy

Use \(M\) in the normalization \(b=2Ma\), and \(S_{uv}=(-1)^vM_{uv}\). The baseline scalar set is

\[
a\ge0,\quad a_0=1,\quad \mathbf1^Ta=N/2,\quad b=2Ma,\quad
b_u=a_u\ (1\le u\le6),\quad b_u\ge a_u\ (u\ge7),\quad Sa\ge0.
\]

The identity \(b_0=a_0=1\) follows from normalization. Denote these equality and inequality rows by \(Ea=e\) and \(Ga\ge0\). The uniform certificates use exactly these rows. They require neither an additional bound on \(a_2\) nor a three-copy condition.

For a chosen \(r,q\), put \(d=6-r\) and use a rational Chebyshev basis \(v(u)\in\mathbb Q^{d+1}\), with entries \(v_j(u)=T_j(2u(u+1)/(n(n+1))-1)\). The shared-support matrix in this basis is

\[
H(a)=\sum_{u=1}^n[2a_u+(2Ma)_u]v(u)v(u)^T-\frac{3q}{N-q}v(0)v(0)^T.
\]

Each certificate gives positive matrices \(P_i=F_iF_i^T\) in terms of rational factors, and rational symmetric equality multipliers \(D_j\). The checker rebuilds the affine decomposition

\[
H(a)=C+\sum_i (Ga)_i P_i+\sum_j (Ea-e)_jD_j+\sum_{u=0}^n a_uR_u .
\]

It computes the coefficient residuals \(R_u\) exactly using the terminating factorial expression for \(M\). The final residual has operator norm at most \(\varepsilon=(N/2)\max_u\|R_u\|_\infty\), where \(\|\cdot\|_\infty\) is the maximum absolute row sum. The checker verifies that \(C-\varepsilon I\) is strictly positive definite by exact LDL pivots. On the scalar set this proves \(H(a)\succ0\) uniformly. The certificate is valid independently of the numerical solver that proposed its coefficients.

| Length | Certified pairs \((r,q)\) | Largest residual, approximate | Smallest post-residual LDL pivot, approximate |
|---:|---|---:|---:|
| 35 | \((0,1),(1,4),(2,7),(2,9),(3,10),(3,16)\) | \(6.530\times10^{-5}\) | \(0.009996\) |
| 36 | \((0,1),(1,4),(2,7),(2,9),(3,10),(3,16)\) | \(6.347\times10^{-5}\) | \(0.009937\) |

The table reports decimal diagnostics of exact arithmetic. In particular \(q=9\) and \(16\) certify redundancy even if full intrinsic descendant rank at \(r=2\) and \(3\) were available. For a fixed radius, any smaller admissible \(q\) yields a larger matrix in positive semidefinite order.

## points and exact feasibility witnesses

Exact rational LDL also shows that every vector tested passes all four unconditional shared-support blocks, interpreting each stored decimal as the exact rational with that decimal expansion.

| Tested record | Scalar constraints exactly satisfied by stored vector | Smallest LDL pivot across shared-support blocks, approximate |
|---|---|---:|
| Length-35 baseline three-copy point | No | 27.612 |
| Length-36 baseline three-copy point, also stored in `colab_n36` | No | 29.679 |
| Length-35 direct logical-cone point from the full, nonfactored three-copy relaxation | No | 27.491 |
| Length-35 exact time-reversal scalar point | Yes | 29.189 |

The stored three-copy vectors are numerical solver outputs. Their exact shared-support positivity does not certify exact feasibility in the original higher-copy program. The exact time-reversal scalar point obeys the baseline scalar constraints and lies outside the separate stronger \(a_2\) bound.

A small scalar SDP with all four new blocks and the \(a_2\) caps proposed an interior point at each length. The vectors in the accompanying calculation were rationally projected onto the exact affine equalities, then checked against **all** baseline inequalities, the tighter \(a_2\) cap and the four strictly positive blocks. These are exact scalar feasibility witnesses at both lengths. They do not assert the existence of a code or of a higher-copy moment extension.
