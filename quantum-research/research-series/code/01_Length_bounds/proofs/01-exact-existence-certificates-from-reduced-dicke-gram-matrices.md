# Exact existence certificates from reduced Dicke Gram matrices

The Dicke-state Schmidt expansion and two exact reflection identities give the equations directly in normalized Dicke coordinates.

The following witnesses attain the minimum odd length allowed by full row rank in this Kramers ansatz. The last column is the local dimension of the solution space after quotienting by collective rotations and changes of logical frame.

| Correctable errors $t$ | Length $n$ | Exact distance | Local quotient dimension |
| ---: | ---: | ---: | ---: |
| 5 | 85 | 11 | 0 |
| 6 | 121 | 13 | 3 |
| 7 | 161 | 15 | 2 |
| 8 | 207 | 17 | 1 |
| 9 | 259 | 19 | 0 |
| 10 | 319 | 21 | 3 |
| 11 | 383 | 23 | 2 |
| 12 | 453 | 25 | 1 |

## Physical equations

Write $s=2t$, $m=n-s$, and use normalized Dicke coordinates indexed by Hamming weight. The two codewords are $u$ and $v$, where $v_w=(-1)^w\overline{u_{n-w}}$ and $n$ is odd. The norm equation $\sum_w|u_w|^2=1$ also normalizes $v$. Pairing terms $w,n-w$ in their inner product gives zero, so the code space has dimension two.

For an $n$-qubit Dicke state of weight $w$, partitioning the computational strings by their weights in the $s$ and $m$ qubits gives

$$
 |D^n_w\rangle=\sum_{a+r=w}\sqrt{\frac{\binom{s}{a}\binom{m}{r}}{\binom{n}{w}}}\,|D^s_a\rangle|D^m_r\rangle.
$$

For a vector $z$, put $A_z[a,r]=z_{a+r}\sqrt{\binom{s}{a}\binom{m}{r}/\binom{n}{a+r}}$. Define $D=A_uA_u^\dagger-A_vA_v^\dagger$ and $H=A_uA_v^\dagger$. These matrices represent the difference and cross term of the reduced codewords on $s$ qubits. Both operators are supported in the symmetric subspace. Requiring $D=H=0$ gives scalar compression for every operator supported on the retained $s$ qubits. Permutation invariance extends scalar compression to every support of size at most $s$. This is the detection condition for distance at least $s+1$ and the Knill–Laflamme condition for arbitrary errors on up to $t$ qubits.

The weight formula gives $A_v[a,r]=(-1)^{a+r}\overline{A_u[s-a,m-r]}$. Replacing $r$ with $m-r$ in the Gram sums and using that $n$ is odd gives

$$
 D_{s-b,s-a}=-(-1)^{a+b}D_{ab},\qquad H_{s-b,s-a}=-(-1)^{a+b}H_{ab}.
$$

For $D$, the transpose in the reflection follows from Hermiticity. For $H$, interchanging the factors in the summand produces the sign $(-1)^{n-a-b}$. Both anti-diagonals vanish since $a+b=s$ is even there. Thus the checker keeps the real diagonal and complex entries with $a\leq b$, $a+b<s$ for $D$, and all complex entries with $a+b<s$ for $H$. The $D$ block has $t(2t+1)$ real rows. The $H$ block has $2t(2t+1)$ real rows. With the norm equation, the row count is $3t(2t+1)+1$.

All expanded coefficients are integer sums of square roots of exact nonnegative rationals. The checker constructs them from integer binomial coefficients and encloses them with Arb. It may multiply the equations by blockwise lower triangular dyadic matrices to improve conditioning. The calculation verifies each matrix is triangular with nonzero diagonal, so all its row changes are invertible.

## Existence and regularity

Let $F$ denote the row-transformed quadratic equations, $x_0$ the stored real coordinate vector and $B$ the stored rectangular matrix. For $y\in\mathbb R^{\#\text{rows}}$, define $T(y)=y-F(x_0+By)$. Use the maximum norm on both spaces and let $b_i=\sum_j|B_{ij}|$. The checker obtains upper bounds $Y,Z,L$ on the following quantities. Each $c_{k,ij}$ is the coefficient of the single monomial $x_ix_j$ with $i\leq j$ in row $k$.

$$
 \begin{aligned}
 Y&\geq\|F(x_0)\|_\infty,\\
 Z&\geq\|I-DF(x_0)B\|_\infty,\\
 L&\geq\max_k 2\sum_{i\leq j}|c_{k,ij}|b_i b_j.
 \end{aligned}
$$

On $\|y\|_\infty\leq r$, a monomial's contribution to the row sum of $[DF(x_0+By)-DF(x_0)]B$ is bounded by $2|c_{k,ij}| b_i b_jr$. This also holds for squares. Therefore $T$ has Lipschitz constant at most $q=Z+Lr$ on the closed cube. It maps the cube to itself if $Y+qr<r$. Arb checks both $q<1$ and $Y+qr<r$ as strict interval comparisons. The contraction theorem produces an exact fixed point, whose image $x_0+By$ solves all the original Gram equations. Its $i$-th coordinate differs from the center by at most $rb_i$.

The bound $q<1$ also gives $\|I-DF(x_0+By)B\|_\infty<1$, so the original Jacobian has full row rank at the exact root. The local solution manifold has dimension $2(n+1)-[3t(2t+1)+1]$.

Two continuous groups generate six independent tangent vectors at every code in this odd-$n$ ansatz. The Kramers frame group changes $u$ to $\alpha u+\beta v$, where $|\alpha|^2+|\beta|^2=1$. Its three tangent vectors are $iu,v,iv$. Collective spin rotations give $iJ_xu,iJ_yu,iJ_zu$ and commute with time reversal. For any real spin axis, the corresponding collective generator is a sum of single-site observables. Scalar compression and time reversal imply its compression is zero. The collective tangents thus lie in the complex orthogonal complement of the code. A generator along a nonzero axis has only nonzero eigenvalues in the half-integer spin-$n/2$ representation, so the three collective tangents are independent. Quotienting by the six continuous symmetries lowers the local dimension by six, allowing a finite stabilizer. Any full-row-rank solution must therefore satisfy

$$
 2(n+1)\geq 3t(2t+1)+7.
$$

This bound applies to regular solutions of the odd-$n$ Kramers equations. It leaves open singular solutions and other code families.

## Exact distances

Let $D^{(k)}$ be the difference of the reduced states of the two logical basis vectors on the first $k$ qubits. The contraction checks imply distance at least $2t+1$. The exact distance test evaluates a component of $D^{(2t+1)}_{ab}$ in the normalized Dicke basis. It encloses every real and imaginary input coordinate by $[x_{0,i}-rb_i,x_{0,i}+rb_i]$, then evaluates the full Gram difference with exact binomial weights and complex Arb arithmetic. The parameter radius $r$ measures the cube in $y$. Multiplying by the $i$-th row norm of $B$ converts it to the allowed error in a physical Dicke coordinate.

For a real component, the supported Hermitian observable $|D^k_a\rangle\langle D^k_b|+|D^k_b\rangle\langle D^k_a|$ has expectation difference $2\Re D^{(k)}_{ab}$. For an imaginary component, use $i(|D^k_a\rangle\langle D^k_b|-|D^k_b\rangle\langle D^k_a|)$ to obtain $2\Im D^{(k)}_{ab}$. A nonzero difference violates scalar compression on $k=2t+1$ qubits and certifies distance exactly $2t+1$.

| Length $n$ | $k$ | Dicke entry $(a,b)$ | Component | Strict lower bound on magnitude |
| ---: | ---: | :--- | :--- | ---: |
| 85 | 11 | $(1,9)$ | Real | $2.518\times10^{-4}$ |
| 121 | 13 | $(0,13)$ | Imaginary | $3.959\times10^{-5}$ |
| 161 | 15 | $(0,15)$ | Real | $1.315\times10^{-5}$ |
| 207 | 17 | $(0,17)$ | Imaginary | $2.292\times10^{-6}$ |
| 259 | 19 | $(1,18)$ | Real | $4.603\times10^{-7}$ |
| 319 | 21 | $(1,20)$ | Imaginary | $1.156\times10^{-7}$ |
| 383 | 23 | $(0,23)$ | Real | $4.023\times10^{-8}$ |
| 453 | 25 | $(1,24)$ | Imaginary | $1.166\times10^{-8}$ |
