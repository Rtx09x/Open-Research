# A rank-two convexification obstruction at 35 qubits

At length 35, a convex combination of two Kramers encodings with orthogonal ranges satisfies all the six-site detection equalities in a shared logical basis. Their four-dimensional physical support contains **no** two-dimensional code detecting through rank six, including non-Kramers planes. Thus a rank-two positive relaxation of the joint compression constraints can report zero detection residual at 35 with no code anywhere in the support of the reported point. The exact 37-qubit Kramers code gives a rank-one zero for the same relaxation. The construction leaves the existence of an exact 35-qubit code open.

## Two frames and one exact mixed zero

Use normalized Dicke states with $J_z|m\rangle=m|m\rangle$ and $\Theta|m\rangle=(-1)^{n/2+m}|-m\rangle$, extended anti-linearly. Set

\[
(m_0,m_1,m_2,m_3)=(7,11,23,35)/2,\qquad
b_i=-\frac{1}{m_i\prod_{j\ne i}(m_i^2-m_j^2)},\qquad
p_i=\frac{|b_i|}{\sum_j|b_j|}.
\]

The $b_i$ alternate in sign starting positive. Lagrange interpolation on the four nodes $m_i^2$, taking the cubic coefficient of each interpolated polynomial of degree at most two, gives $\sum_i(-1)^i p_i m_i^k=0$ for $k=1,3,5$. Set $\lambda=p_0+p_2=8503/14790$ and $\mu=p_1+p_3=6287/14790$. Take isometries $E=(e,\Theta e)$ and $F=(f,\Theta f)$ with orthogonal ranges and set

\[
e=\sqrt{p_0/\lambda}\,|m_0\rangle+\sqrt{p_2/\lambda}\,|m_2\rangle,
\qquad
f=\sqrt{p_1/\mu}\,|-m_1\rangle+\sqrt{p_3/\mu}\,|-m_3\rangle.
\]

Each frame's four rows have gaps greater than six, so every detectable nonzero shift compresses to zero. The axial rank-at-most-six operators are polynomials in $J_z$ of degree at most six. Even powers give scalar compressions in each frame. Odd powers give opposite diagonal entries within each frame, and their weighted sum is zero by the three moment identities. Thus for every rank-at-most-six Hermitian $T$,

\[
\lambda E^\dagger T E+\mu F^\dagger T F\in\mathbb R I_2.
\]

Equivalently, the completely positive trace-preserving map $\rho\mapsto\lambda E\rho E^\dagger+\mu F\rho F^\dagger$ gives the same six-site marginal for every logical input. Its Choi matrix has rank two because the two vectorized frames are independent. The checker verifies the marginal equalities directly from the six-site binomial factors as well as through the collective moments.

## No code anywhere in the support

Let $Q=\operatorname{im}E\oplus\operatorname{im}F$ and use these two frames in that order. Both intertwine physical time reversal with logical $J(a,b)=(-\bar b,\bar a)$. Write $X=J_+^2+J_-^2$ and $Y=i(J_+^2-J_-^2)$. The only cross-frame weight pairs within shift five are an edge $m_0\to m_1$ and its reflection. The reversal signs on $e$ are negative, and those on $f$ are positive. Consequently the cross blocks are

\[
E^\dagger X F=A i\sigma_y,\qquad E^\dagger Y F=-A i\sigma_x,\qquad
E^\dagger\{J_z,X\}F=9A\sigma_x,
\]

where $A>0$ is the ladder coefficient of this edge times the positive amplitudes $\sqrt{p_0p_1/(\lambda\mu)}$. All three operators have zero diagonal rail blocks.

**Kramers planes.** The compression of $J_z$ to $Q$ is $\operatorname{diag}(\alpha\sigma_z,-\beta\sigma_z)$, with $\alpha=3220/773>0$ and $\beta=35420/6287>0$. Let $O=\{J_z,X\}$ and $\|B\|_0^2=\operatorname{Tr}(B^\dagger B)/2$. Both operators are time-odd, so their compressions to a Kramers line are traceless. Every such line in $Q$ has a Kramers frame $V=\sqrt{t}\,E+\sqrt{1-t}\,FU$, where $0\le t\le1$ and $U\in SU(2)$. In fact the two coordinate blocks of a Kramers isometry each intertwine $J$ and hence are nonnegative multiples of an $SU(2)$ matrix. A logical frame change makes the first block a multiple of the identity.

Set $q=|U_{11}|^2$, with indices starting at one. The Pauli inner product of $\sigma_z$ and $U^\dagger\sigma_z U$ is $2q-1$. The squared norm of $\sigma_x U+U^\dagger\sigma_x$ is at least $4q$, from its two off-diagonal entries. Therefore

\[
\begin{aligned}
\|V^\dagger J_z V\|_0^2
  &=(t\alpha-(1-t)\beta)^2+4t(1-t)\alpha\beta(1-q),\\
\|V^\dagger O V\|_0^2
  &\ge 4(9A)^2t(1-t)q,\\
\|V^\dagger J_z V\|_0^2+\frac{\alpha\beta}{(9A)^2}\|V^\dagger O V\|_0^2
  &\ge (t\alpha+(1-t)\beta)^2\ge \alpha^2>0 .
\end{aligned}
\]

The lower bound is attained at the first rail $E$. Thus these two operators alone exclude every Kramers line in $Q$, with an exact gap for their weighted squared residual.

**Other planes.** The traceless time-even compressions of $X,Y,J_z^2$ to $Q$ are independent. The first two have independent cross blocks and $J_z^2$ has unequal diagonal rail means, with difference $-53918424/4859851$. Every non-Kramers plane in the quaternionic two-plane $Q$ has full time-reversal hull $Q$. If it were a code, the time-even hull condition would limit the real span of traceless time-even compressions to dimension two. In the canonical frame for the candidate and its reversal, the even Hermitians expand in real symmetric rail matrices tensored with the logical identity and imaginary antisymmetric rail matrices tensored with each of the three logical Paulis. The candidate has nonzero expectation of the imaginary antisymmetric rail matrix. Its scalar compression therefore kills all three Pauli coefficients, leaving only two traceless real symmetric rail directions. The three observed directions contradict this condition.

Let $\mathcal W_Q$ be the set of joint traceless compression arrays in a single frame, over Kramers isometries supported on $Q$. The example gives $0\in\operatorname{conv}\mathcal W_Q$ and $0\notin\mathcal W_Q$. Two atoms suffice even with orthogonal physical ranges. The gap above persists for a single frame while the averaged residual vanishes exactly.
