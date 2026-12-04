# Why dimension and moment maps do not force a Kramers code

For odd length \(n=2q-1\), spin time reversal squares to \(-1\), so the physical space \(V=\operatorname{Sym}^{n}\mathbb C^2\) can be regarded as \(\mathbb H^q\). A Kramers code is a line in \(\mathbb HP^{q-1}\). Put \(R=2t-1\) and \(p=t(2t+1)\). Multiplying the time-reversal-odd Hermitian spin multipoles of ranks \(1,3,\ldots,R\) by the complex scalar \(i\) gives a real \(p\)-dimensional subspace \(W_t\subset\mathfrak{sp}(q)\). Write \(\mu_A(v)=v^\dagger A v\in\operatorname{Im}\mathbb H\) for a unit vector \(v\). Time-reversal-even compression is already scalar on a quaternionic line. Thus this code problem asks for \(\mu_A(v)=0\) for every \(A\in W_t\).

## The bundle has no Euler obstruction at the proposed lengths

Under a change of frame \(v\mapsto va\), \(\mu_A\) transforms by \(\mu_A\mapsto\bar a\mu_A a\). The \(p\) triplets are therefore a section of \(E^{\oplus p}\), where \(E=\operatorname{ad}(L)\) is the oriented real rank-three adjoint of the tautological quaternionic line. Since \(H^3(\mathbb HP^{q-1};\mathbb Z)=0\), the Euler class of \(E\) vanishes. Euler multiplicativity gives \(e(E^{\oplus p})=0\), including when \(3p\) is divisible by four.

The stronger direct obstruction to this proof strategy is a nowhere-zero section of that very bundle. On \(\mathbb H^q\) take the \(q\) quaternionic skew-Hermitian operators \(A_j\) acting by left multiplication by \(i\) on coordinate \(j\) and zero elsewhere. On unit vectors,
\[
\mu_{A_j}(v)=\bar v_j i v_j,\qquad
\sum_{j=1}^{q}|\mu_{A_j}(v)|^2
=\sum_{j=1}^{q}|v_j|^4\geq q^{-1}.
\]
For \(p\ge q\), extend these operators to \(p\) linearly independent operators when needed. The gap persists under sufficiently small perturbations of the operators. This is a counterexample to forcing a common zero from the bundle, the variational sum of squares, and the favorable equation count. For \(t\ge2\), the regime \(n\le3t^2+3t+1\) has \(q\le p\).

The distinction between vanishing Euler class and existence of a nonvanishing section matters in general. A single \(E\) on \(\mathbb HP^{q-1}\), with \(q>1\), has no nonvanishing section. A section would split off a real line leaving an oriented two-plane with Euler class zero since \(H^2=0\). That would make \(p_1(E)=0\), yet \(p_1(E)=-4c_2(L_{\mathbb C})\ne0\). The explicit \(p\ge q\) construction above rules out any non-equivariant bundle obstruction for the sum in the regime of interest.

## The effective rotation-equivariant Euler class vanishes too

The physical \(SO(3)\)-equivariant bundle is \(\operatorname{Hom}_{\mathbb R}(W_t,E)\), with rank-one spin multipoles supplying a rank-nine summand. To analyze it, use the physical spin lifts and quaternionic frames together. They act on the unit sphere through
\[
\Gamma=(SU(2)_{\mathrm{physical}}\times Sp(1)_{\mathrm{frame}})/\langle(-1,-1)\rangle
\simeq SO(4).
\]
The frame group acts freely with quotient \(\mathbb HP^{q-1}\). Thus the sphere homotopy quotient by \(\Gamma\) models the projective-space homotopy quotient by the effective rotation group. The above rank-nine summand pulls back from the \(\Gamma\)-representation \((\mathbf3,\mathbf3)\), which is \(\operatorname{Sym}^2_0(\mathbb R^4)\) for the standard \(SO(4)\) representation.

The diagonal sign subgroup \(D\cong(\mathbb Z/2)^3\) of \(SO(4)\) fixes the three-dimensional space of trace-free diagonal quadratic forms, so the top Stiefel–Whitney class restricts to zero. Restriction \(H^*(BSO(4);\mathbb F_2)\to H^*(BD;\mathbb F_2)\) is injective. Under restriction \(w_2,w_3,w_4\) become the elementary symmetric functions of four sign characters with sum zero. They are algebraically independent since the three independent sign characters are integral over their image, each satisfying the monic fourth-degree characteristic polynomial. The summand's mod-two Euler class is therefore zero universally. Its integral Euler class is two-torsion because its rank is odd, and zero reduction makes it divisible by two. The integral cohomology of \(BSO(4)\) has no four-torsion, so this Euler class is zero. The product formula also kills the Euler class of the full physical equivariant constraint bundle.

This calculation does not decide higher equivariant obstructions or zeros for the specified physical section.

## The equations are restricted hyperkähler moments

The coordinate example comes from a genuine linear hyperkähler action of \(U(1)^q\). Its zero level is just the origin. The sum-of-squares minimum on the unit sphere is positive. In complex coordinates for one quaternion, the holomorphic moment equation is \(zw=0\), and the real equation is \(|z|^2-|w|^2=0\). Nonzero holomorphic zeros therefore do not supply nonzero real zeros. The compact group can even be chosen to have exactly dimension \(p\) in the regime above. Replacing a coordinate circle by \(Sp(1)\) adds two dimensions. For an odd difference \(p-q\), replace two coordinate circles by an \(SU(2)\) standard complex block on \(\mathbb H^2\), adding one dimension. The real off-diagonal generator in that block imposes \(\operatorname{Im}(\bar v_1v_2)=0\), so \(v_2=\lambda v_1\) with real \(\lambda\) if \(v_1\ne0\). The imaginary off-diagonal generator forces \(\lambda=0\), and the diagonal generator then forces \(v_1=0\). If \(v_1=0\), the diagonal generator forces \(v_2=0\) directly. Hence all product blocks have zero level only at the origin.

In a genuine linear hyperkähler action with \(p\) generators, a nonzero regular zero requires \(q\ge p+1\). The orbit tangent \(U=\mathfrak g v\) has real dimension \(p\) at a regular zero, since a generator annihilating \(v\) kills each of its differential rows. Moment-map equivariance makes \(U\) isotropic for all three symplectic forms at level zero. Hence \(U,IU,JU,KU\) are mutually orthogonal. Their sum is perpendicular to the quaternionic line \(v\mathbb H\), since \(v^\dagger A v=0\) for every generator. Counting dimensions gives \(4q\ge4p+4\).

The physical constraints at \(t\ge2\) evade this regularity bound because \(W_t\) is a linear subspace of generators. It is not closed under the Lie bracket. In the complexified algebra,
\[
[J_+^a,[J_-,J_+^b]]=2ab\,J_+^{a+b-1}.
\]
Taking \(a=b=R\) gives a rank beyond the cutoff when \(n\ge4t-3\). Taking \(b=3\) and repeatedly increasing odd \(a\) produces every higher odd-rank highest-weight operator up to \(n\), since rank-one rotations generate all weight components within each rank. The complexification of \(\mathfrak{sp}(q)\) is \(\operatorname{Sym}^2 V\), with each odd rank \(1,3,\ldots,n\) once. Thus the Lie closure is all of \(\mathfrak{sp}(q)\), and closing the equations would force \(v=0\). For any nonzero \(v\), \(A=v i v^\dagger\) is a generator with \(v^\dagger A v=\|v\|^4 i\ne0\).

In fact the Lie algebra normalizer of \(W_t\) in \(\mathfrak{sp}(q)\) is exactly physical \(\mathfrak{su}(2)\) when \(t\ge2\) and \(n\ge4t-3\). The normalizer is rotation-invariant and therefore a sum of odd ranks by multiplicity one. Ranks above \(R\) fail by commutation with rank one. Every rank \(3\le a\le R\) fails by the displayed commutator with \(b=R\). At a regular physical code, the projective rotation orbit has dimension three. If a physical generator preserves the line infinitesimally, its zero moment implies it annihilates \(v\), which would make the differential deficient. Thus the count \(4q-4\ge3p+3\) is a necessary regularity condition and correctly accounts for the rotation directions.

These arguments establish why the equation count, ordinary or rotation-equivariant Euler classes, and genuine hyperkähler reduction cannot provide the proposed existence proof. They supply neither an inductive extension nor a rigorous all-\(t\) upper coefficient of three.
