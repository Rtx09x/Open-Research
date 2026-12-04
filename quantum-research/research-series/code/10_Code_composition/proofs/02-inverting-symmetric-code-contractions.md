# Inverting symmetric code contractions

Write \(S_n=\operatorname{Sym}^n(\mathbb C^2)\). A plane detects through weight \(k\) if the compression of every operator on at most \(k\) sites is scalar. Its distance is at least \(k+1\). All contractions below act on fixed physical sites. Symmetry makes their positions irrelevant.

## A fixed axis leaves at most one phase

Fix a normalized length-\(m\) two-column encoding that detects through weight \(d-1\), and set \(n=m+1\), with \(1\le d\le m\). Express it in per-string row amplitudes \(a_w\) for \(0\le w\le m\). Rotate the desired projection spinor to \(|0\rangle\). A parent retracting to this child must have the same rows \(a_w\) and one extra row \(z\) at weight \(n\), after a common rescaling and aligning the logical frames. Set

\[
H=\sum_{w=0}^{m}\binom{n}{w}a_w^\dagger a_w.
\]

Parent normalization up to a common scalar is equivalent to

\[
z^\dagger z=\lambda_{\max}(H)I-H.
\]

Indeed \(\lambda I-H\) must be positive semidefinite of rank at most one, so \(\lambda=\lambda_{\max}(H)\). If \(H\) is scalar, the only possible tip is zero. Otherwise fix any row \(z_*\) with this prescribed outer product. Every candidate has \(z=\eta z_*\) for \(|\eta|=1\).

For candidate rows \(u\), including the tip, the retained \(d\)-site Gram blocks are

\[
G_{ab}=\sum_{j=0}^{n-d}\binom{n-d}{j}u_{a+j}^\dagger u_{b+j},\qquad 0\le a,b\le d.
\]

Scalarity of these blocks is equivalent to detection through weight \(d\). The blocks with both indices below \(d\) already agree with the child's \((d-1)\)-site blocks. For \(0\le i<d\) let \(D_i\) be the traceless part of the \((i,d)\) block with the tip zero, and put \(E_i=\operatorname{traceless}(a_{i+n-d}^\dagger z_*)\). The remaining upper off-diagonal conditions are

\[
D_i+\eta E_i=0 \quad (0\le i<d).
\]

The last diagonal block is then scalar because the weighted diagonal sum \(\sum_a\binom da G_{aa}\) is the parent norm matrix. Thus these conditions are necessary and sufficient. A nonzero entry of any \(E_i\) determines the sole phase candidate, which can be tested in every equation. If \(H\) is nonscalar and all \(E_i\) vanish, all the top \(d\) child rows vanish, since a rank-one matrix can only be scalar when it is zero. In this case every phase works if all \(D_i\) vanish. For scalar \(H\) the sole candidate uses \(z=0\).

There is an exact nontautological example from length six to seven. The unnormalized child has per-string rows \(a_0=(3,0)\), \(a_2=(0,1)\), and \(a_5=(1,0)\), with all other rows zero. Its logical norm squared is 15, and its distance is two. The unnormalized parent has \(H=\operatorname{diag}(30,21)\). Its two shift-two contributions to the upper off-diagonal block are 3 and the second coordinate of \(z\), forcing \(z=(0,-3)\). The resulting length-seven plane has distance three by an exact seven-row Gram check.

A second constructive case uses disjoint logical supports with signed child probabilities \(s_w\) and every pair of occupied weights separated by more than \(d\), including the prospective weight \(n\). The known parent rows carry signed probabilities \(n s_w/(n-w)\). For any polynomial \(Q\) of degree at most \(d\) write \(Q(w)=Q(n)+(w-n)R(w)\) with \(\deg R\le d-1\). The \(R\) contribution vanishes by the child moments. Placing a tip with signed probability \(-\sum_w n s_w/(n-w)\), using its sign to choose the logical word, cancels every remaining diagonal moment. Support separation makes all off-diagonal physical shifts through \(d\) vanish. Common normalization constructs an exact parent in this case.

## Two complementary children

Let \(D_i\) denote contraction with \(|i\rangle\). Suppose \(V_0,V_1\) are normalized symmetric child frames detecting through weight \(d-1\), with \(d\ge2\). They are the two conditional planes of a parent detecting through weight \(d\) precisely when one can find \(a,b>0\), \(a+b=1\), and a logical unitary \(W\) such that

\[
\sqrt{a}D_1V_0=\sqrt{b}D_0V_1W,
\qquad V_0^\dagger O V_1W\text{ is scalar for every }O\text{ on }d-1\text{ sites}.
\]

For necessity split the parent's first physical site and use the four first-site matrix units in KL. For sufficiency use \(V=\sqrt a|0\rangle\otimes V_0+\sqrt b|1\rangle\otimes V_1W\). The contraction identity makes it invariant under the swap of the first two sites. Symmetry of each child gives all adjacent transpositions on the remaining sites. The diagonal child KL and the cross equations give the parent's full \(d\)-site KL. The identity can be tested first by equality of the two further contraction planes. In that case the scalar contraction norms are positive and fix \(a,b\), and comparison of the normalized frames fixes \(W\).

Diagonalizing the parent's common one-site density gives orthogonal complementary children. If these are chosen as orthogonal subplanes of a common four-dimensional one-site detector, the cross compression of \(|1\rangle\langle0|\) vanishes, forcing the two further contraction planes to be orthogonal. This contradicts the required equality. The two children must therefore share a logical identification through a nontrivial cross-syndrome block.

There is a separate time-reversal restriction. Use \(\Theta_1|0\rangle=|1\rangle\), \(\Theta_1|1\rangle=-|0\rangle\), and the tensor power for each symmetric space. A time-reversal-invariant parent takes each contracted plane to its orthogonal-spinor contraction plane under time reversal. Those planes are disjoint because the one-site syndrome density is positive definite. More explicitly, their normalized mutual Gram is a scalar of modulus strictly below one by strict Cauchy–Schwarz for distinct spinors in the syndrome inner product.

Even an unrestricted parent detecting through weight two cannot have two complementary time-reversal-invariant children. Set \(A=D_0V\), \(B=D_1V\), \(P_i=D_iA\), \(Q_i=D_iB\), so \(P_1=Q_0\). If the children are invariant, write \(\Theta A=AJ_AK\) and \(\Theta B=BJ_BK\), with logical conjugation \(K\) and unitary \(J_A,J_B\). Since \(D_0\Theta=-\Theta D_1\) and \(D_1\Theta=\Theta D_0\), applying time reversal to the common block yields \(Q_1=-P_0J_AJ_B^{-1}\). Two-site KL makes both \(P_0^\dagger Q_1\) and \(P_0^\dagger P_0\) scalar, with the latter positive. Thus \(J_AJ_B^{-1}=\zeta I\) for \(|\zeta|=1\). The parent's per-string rows obey \(u_{w+2}=-\zeta u_w\), so its rank-two plane is spanned by the product powers of the two orthogonal spinors \(|0\rangle\pm\sqrt{-\zeta}|1\rangle\). Their one-site densities differ, a contradiction. Physical rotations preserve time-reversal invariance, so two rotated copies of an invariant seed are excluded as well.

## An axis-independent obstruction to all distance-increasing lifts

For \(u\in S_m\) write \(\mathcal A_k u\) for the span of states obtained by applying symmetrically compressed operators on \(k\) sites to \(u\). If a child plane \(C\subset S_m\) is obtained by contracting a parent detecting through weight \(k+b\) against any nonzero \(\alpha\in S_b\), then

\[
\dim(\mathcal A_k u)^\perp\ge b+1\qquad\text{for every nonzero }u\in C.
\]

To see this, lift a normalized \(u\) to the parent and choose its orthogonal logical partner \(\tilde u^\perp\). For every \(\beta\in S_b\) and every \(k\)-site operator \(E\), parent KL on the \(b+k\) sites gives

\[
\langle D_\alpha\tilde u,E D_\beta\tilde u^\perp\rangle
=\langle\tilde u,(|\alpha\rangle\langle\beta|\otimes E)\tilde u^\perp\rangle=0.
\]

The \(D_\beta\tilde u^\perp\) span a space of dimension \(b+1\). For proof, factor each nonzero binary form \(\beta\) into \(b\) spinors. Contraction against the symmetrized product equals consecutive one-spin contractions, up to a nonzero scalar. Each intermediate code detects the sites required for the next step because conditional projection lowers the guaranteed detection weight by at most one. That next contraction has scalar norm on the two-plane and cannot be zero since its kernel on the full symmetric space is one-dimensional. The successive nonzero scalar norms prove injectivity of \(\beta\mapsto D_\beta\tilde u^\perp\). This argument also proves that the original contraction can be used to lift any child logical frame.

In binary forms use \(u(x,y)=\sum_w\binom mw u_w x^{m-w}y^w\). Symmetrically compressed physical matrix units are proportional to degree-\(k\) monomial multiplication after degree-\(k\) differentiation. The orbit above is the column span of the matrix indexed by rows \(0,\ldots,m\) and columns \((a,c)\in\{0,\ldots,k\}^2\), with entries \(\binom{m-k}{j}u_{j+a}\) at row \(j+c\) in column \((a,c)\) for \(0\le j\le m-k\). The formula follows by differentiating \(k-a\) times in \(x\) and \(a\) times in \(y\), then multiplying by \(x^{k-c}y^c\). Thus vanishing of every minor of size \(m-b+1\) on **every** child word is a necessary extension constraint. Even for real-arithmetic questions this rank test can often be certified in a small residue field.

For the length-seven example, the first word is proportional to \(x^7+7x^2y^5\). Its second derivatives span \(3x^5+y^5,xy^4,x^2y^3\). Multiplication by the quadratics gives the six isolated weights \(0,1,3,4,5,6\) and one nonzero combination on weights \(2,7\). The orbit has dimension seven and its complement has dimension one. This excludes every distance-increasing symmetric projection lift of that exact seed for all \(b\ge1\).

For the explicit length-37 code in verify_37_stdlib.py, the analogous first-word orbit at \(k=6\) has dimension 37 and therefore also rules out every such lift. The accompanying checker imports the verified exact code and reduces its coefficient matrix modulo 41. The two radicals \(\sqrt5,J\) in the coefficient ring specialize to 13 and 15, satisfying their defining relations, and all rational denominators are units. Gaussian elimination over \(\mathbb F_{41}\) gives rank 37, a lower bound for the original rank. The exact six-site KL forces the complementary logical word to be orthogonal to the orbit, giving the matching upper bound. These are obstructions for the specified child planes. The rank condition allows other planes with larger orbit complements.
