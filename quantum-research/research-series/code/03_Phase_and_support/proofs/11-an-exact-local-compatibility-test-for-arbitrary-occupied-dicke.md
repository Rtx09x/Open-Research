# An exact local compatibility test for arbitrary occupied Dicke levels

Let \(S\subseteq\{0,\ldots,n\}\) be any proposed union of occupied Dicke weights. Fix \(0\le k<n\). A symmetric two-dimensional code on precisely this support detects all errors on \(k\) sites if and only if the polynomial, edge and triangle conditions below are feasible. For correction of \(t\) arbitrary errors use \(k=2t\). The statement includes arbitrary complex codes and arbitrary orientations of their logical axes. It reduces to independent univariate nonnegative interpolation at minimum support. In general the shared logical directions and their phases impose additional equations.

## Polynomials for each physical separation

For \(0\le s\le k\) define \(S_s=\{w\in S:w+s\in S\}\) and \(V_s(x)=\prod_{w\in S_s}(x-w)\). For every nonempty \(S_s\) require \(p_s=|S_s|-k+s-2\ge0\). Choose a traceless two-by-two matrix polynomial \(R_s\) of degree at most \(p_s\). Its coefficients must be Hermitian for \(s=0\) and may be complex for \(s>0\). For \(u\in S_s\), set
\[
 H_{u,u+s}=\frac{R_s(u)}
 {V_s'(u)\sqrt{(n-u)_{\underline s}(u+s)_{\underline s}}}.
\]
Require every displayed matrix to be nonzero. Empty edge groups impose no equations.

To see the origin of these conditions, let \(c_u\) be the two-component column of logical amplitudes in a normalized Dicke basis. A \(k\)-site matrix element at separation \(s\) tests the traceless parts of \(c_u c_{u+s}^*\) with the displayed square-root factor times a polynomial in \(u\). The available polynomials span all degrees through \(k-s\). The moment-null vectors on \(S_s\) have entries \(R(u)/V_s'(u)\) with \(\deg R\le p_s\), by Lagrange interpolation and dimension. This applies component by component, including conjugation relations at \(s=0\). A nonzero two-by-two rank-one matrix has nonzero traceless part. These facts give the conditions above.

## Recovering the scalar parts and matching phases

For \(u\in S\) set \(G_u=H_{uu}+\sqrt{-\det H_{uu}}\,I\) using the positive square root, and \(h_u=\operatorname{tr}G_u>0\). The two eigenvalues of a nonzero traceless Hermitian matrix are opposite, so this is its unique positive rank-one completion.

For every \(u<v\) in \(S\) with \(v-u\le k\), choose a scalar \(z\) satisfying \(z^2=-\det H_{uv}\) and set \(E_{uv}=H_{uv}+zI\). Impose
\[
 E_{uv}E_{uv}^*=h_vG_u,\qquad E_{uv}^*E_{uv}=h_uG_v.
\]
Finally for each \(u<v<w\) in \(S\) with \(w-u\le k\), impose
\[
 E_{uv}E_{vw}=h_v E_{uw}.
\]
All factors are explicit once the polynomials and rank-one choices have been fixed. The last relation is essential in a graph with triangles. Individual pairs can have consistent magnitudes and incompatible phases around a triangle.

For an actual code the equations hold with \(G_u=c_uc_u^*, E_{uv}=c_uc_v^*\). Conversely process the occupied weights in increasing order. At a weight with no earlier neighbor, choose any \(c_v\) with \(c_vc_v^*=G_v\). Otherwise choose its latest earlier neighbor \(u\) and define \(c_v=E_{uv}^*c_u/h_u\). The edge identities give \(c_vc_v^*=G_v\), \(c_uc_v^*=E_{uv}\). Every other earlier neighbor \(x\) of \(v\) is a neighbor of \(u\), because \(x<u<v\) and \(v-x\le k\). The triangle equation gives \(E_{xv}=E_{xu}E_{uv}/h_u=c_xc_v^*\). Induction therefore reconstructs a single set of logical columns on all of \(S\). Every separation satisfies the physical moments. In particular the degree-zero diagonal condition makes \(\sum_u G_u\) a positive multiple of the identity. After one common normalization, the words are orthonormal and obey the full error-detection equations. Disconnected components have independent scalar phases, which no tested separation observes.

This is a finite necessary-and-sufficient test at each length, alongside the explicit signature test for the unrestricted minimum. On dense supports, solving for consistent polynomials remains difficult.

## A rigidity consequence one level beyond the minimum support count

An unordered logical axis consists of a logical line and its orthogonal complement. The axis of a diagonal row is the pair of eigenspaces of \(H_{uu}\), so it is fixed by the projective direction of the real three-component traceless Hermitian matrix \(R_0(u)\). If those directions are not all the same, each particular axis occurs on at most \(p_0=|S|-k-2\) rows. Indeed, the cross product of the components of \(R_0(x)\) with any fixed axis is a vector polynomial of degree at most \(p_0\), and at least one component is a nonzero polynomial.

Suppose some positive separation has the smallest allowed number of pairs, \(|S_s|=k-s+2\). Then \(R_s\) is a nonzero constant matrix. Every traceless edge matrix at that separation is proportional to that matrix. Up to a nonzero factor its rank-one completions are \(M\) and \(M-\operatorname{tr}(M)I=-\operatorname{adj}(M)\). For \(M=ab^*\ne0\) the second completion has column space \(\ker M=b^\perp\) and its adjoint has column space \(a^\perp\), also when the two completions coincide. Consequently every endpoint has one of at most two unordered logical axes. The edges of one fixed positive separation are disjoint paths, so \(|S_s|\) edges use at least \(|S_s|+1\) distinct rows. We obtain
\[
 |S_s|+1\le 2p_0
\]
whenever the diagonal directions are not all collinear and that separation is saturated. At exactly \(k+3\) occupied rows, \(p_0=1\), and every present separation \(s\le k\) has at least \(k-s+3\) pairs in any code with noncollinear row directions. Codes with a common logical axis satisfy their own oriented moment constraints. This result narrows the nine-level possibilities for three errors.

There is a stronger count for any support size. Write \(A,B\) for the column lines of \(M,M^*\). If their unordered axes are different, an oriented edge has source and target lines \((A,B)\) or \((B^\perp,A^\perp)\). The set of possible source lines and the set of possible target lines are disjoint. Thus two fixed-\(s\) edges cannot meet, and each edge uses one distinct vertex on each axis. This gives \(|S_s|\le p_0\). If the two axes coincide, all endpoints lie on that one axis, giving \(|S_s|+1\le p_0\). In particular any saturated separation for a code with noncollinear row directions obeys \(s\ge k+2-p_0\).

The calculation uses a seven-qubit code before and after a collective rotation, with genuinely complex logical coefficients. It verifies the interpolating degrees and reconstructs the edge phases in both cases, including six triangles in the dense rotation. Deliberately reversing one edge sign passes its individual norm test and fails the triangle. A separate example has five noncollinear occupied rows and detects two-site errors.
