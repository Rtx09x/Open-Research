# Exact negative four-spin Grassmann trials at lengths 35 and 36

For the \(h=2\) Grassmann criterion on \(S_{(2,2)}V\), both three-error lengths admit an actual sector density with strictly negative energy on every nonzero detected tensor rank. In particular no positive weighting of the squared detectable Hermitian errors can make this level certify either length. This is a limitation of the spectral test. Physical code existence at these lengths remains open. The exact calculation uses projected antisymmetric pair products and a 12-dimensional total-spin-zero Cartan block at each length.

## Cartan projection of an antisymmetric pair product

Write \(N=n+1\), \(C=FQ\) on two physical copies, and \(B=\frac14\sum_{a<b}C_{ab}\). Here \(Q\) may contain independent nonnegative weights on the detected ranks. For a decomposable unit bivector \(w\) with plane projector \(P_C\), the two within-pair marginals of \(w^{\otimes2}\) give \([\operatorname{Tr}(P_CT P_CT)-(\operatorname{Tr}P_CT)^2]/2\) each for one summand \(F(T\otimes T)\). Its four cross-pair marginals give \(\operatorname{Tr}(P_CT P_CT)/4\) each. Thus the symbol of \(B\) is \([2\operatorname{Tr}(P_CT P_CT)-(\operatorname{Tr}P_CT)^2]/4\), summed with the chosen weights. In particular a physical code gives zero.

Now let \(w\in\wedge^2V\) be an arbitrary unit eigenvector of \(C\) with eigenvalue \(v\), and let \(\rho=\operatorname{Tr}_2|w\rangle\langle w|\), \(p=\operatorname{Tr}\rho^2\). Project \(u=w_{12}w_{34}\) to the Cartan component via \(\psi=u-\phi\), where \(\phi=P_{\wedge^4 V}u\). Define \(U=\operatorname{Tr}[(\rho\otimes\rho)C]\), \(V_0=\operatorname{Tr}[(\rho\otimes\rho)Q]\). The exact Rayleigh formula is
\[
\frac{\langle\psi,B\psi\rangle}{\|\psi\|^2}
 = \frac{(1+2p)v+2U+V_0}{2+2p} .
\]

To see it, write the Slater expansion (w=\sum_i a_i\Omega_i\) in mutually disjoint orthonormal orbital pairs. Then \(\rho\) has eigenvalues \(a_i^2/2\), each twice, and the exterior projector places coefficient \(2a_i a_j/\sqrt6\) on the four-orbital determinant for each pair of distinct \(i,j\). Hence \(\|\phi\|^2=(1-2p)/3\). The two-pair partial trace of a four-orbital determinant splits into its six complementary matchings with amplitude \(1/\sqrt6\). For complement \(\Omega_j\), the first pair consequently has vector \((a_j/3)(w-a_j\Omega_j)\). Mixed orbital complements contribute only diagonal first-pair terms. Summing both contributions gives
\[
\langle\phi,C_{12}\phi\rangle=\tfrac19\big[v(1-4p)+4\operatorname{Tr}_{\wedge^2 V}((\rho\otimes\rho)C)\big].
\]
The trace on the right is \((U-V_0)/2\), since the exterior projector is \((I-F)/2\). All six pair terms have this same expectation on \(\phi\), while their sum on \(u\) is \(2v+4U\). The collective pair sum commutes with the exterior projector, so subtract these expectations and divide by \(4\|\psi\|^2\).

For physical pair spin \(J\) with \(n-J\) odd, the eigenvalue for a single rank \(r\) is \(v=-(-1)^r M_{rJ}\) in the spin Racah normalization. In the same convention the conjugation channel \(X\mapsto\sum_\mu T_{r\mu}XT_{r\mu}\) has eigenvalue \(M_{rs}\) on rank \(s\). Hence \(U=\sum_s M_{rs}\|\rho_s\|_{\rm HS}^2\) and \(V_0=\|\rho_r\|_{\rm HS}^2\). For the axial pair state \(|J,0\rangle\), \(\rho\) is diagonal with probabilities equal to the squared values of the normalized degree-\(J\) axial tensor polynomial on the uniform Dicke grid (0,\dots,n\). This follows by vectorizing the tensor times the linear matrix part of spin time reversal. The checker computes these polynomials by exact three-term orthogonalization.

The pure trial for odd \(n\) uses the maximally entangled skew spin singlet, with \(\rho=I/N\). At every even cutoff \(k\), its unweighted expectation is
\[
\frac{k(2(k+1)-N)}{2N(N+1)}.
\]
It is strictly negative for \(k>0\) and \(N>2(k+1)\), and equals \(-11/222\) at \((n,k)=(35,6)\). For even \(n\), the axial pair spin one gives \(\rho=J_z^2/\operatorname{Tr}J_z^2\) and \(p=9/(5N)-3/[5N(n/2)(n/2+1)]\). With \(k\) even and at least two, \(v=-(k+1)[1-2k(k+2)/(n(n+2))]/N\), \(V_0=p\), and \(U=\sum_{r=0}^k[M_{r0}/N+M_{r2}(p-1/N)]\). It gives exactly \(-5185/504222\) at \((36,6)\). It also gives a negative family at even \(n\ge12(k+1)\). Indeed \(U\le p(k+1)^2/N\) by \(\operatorname{Tr}(\rho T\rho T)\le\operatorname{Tr}(\rho^2T^2)\) and the collective identity \(\sum T^2=(k+1)^2I/N\). Substitution with \(p\le9/(5N)\) gives a strict negative numerator for \(k\ge2\).

## Actual scalar angular block

The four-spin singlet basis has one vector for each matched pair spin \(J=0,\ldots,n\), since the two paired copies must couple to total spin zero. Let \(d_J=2J+1\). In this basis, up to simultaneous sign choices, the transposition \(F_{23}\) has symmetric matrix
\[
\mathcal U_{rs}=\sqrt{d_s/d_r}\,M_{rs}.
\]
For an elementary derivation, use \(d_r^{-1/2}\sum_\mu\operatorname{vec}(T_{r\mu}R)_{12}\otimes\operatorname{vec}(T_{r\mu}R)_{34}\), with \(R\) the real linear part of time reversal. Contracting the swap (2\leftrightarrow3\) gives \((-1)^{r+s}\sum_{T,S}\operatorname{Tr}(STST)/\sqrt{d_r d_s}\). The spin channel eigenvalue evaluates the sum to \(d_s M_{rs}\). Rephase the basis by \((-1)^r\).

Restrict the input to antisymmetric pair spins \(A=\{J:n-J\text{ odd}\}\). Inside this matched pair space the compressed exterior projector is \((I-2\mathcal U_{AA})/3\). Indeed the exterior antisymmetrizer on \(\operatorname{Sym}^2(\wedge^2 V)\) reduces to \((I-F_{23}-F_{24})/3\) by grouping the three pair matchings, and the two crossed swaps have equal compressions. Thus \(\mathcal P=2(I+\mathcal U_{AA})/3\) is the actual Cartan projector there, of rank 12 at both lengths. For a trial \(x\) in its range the within-pair terms use \(x\), and the cross-pair terms use \(\mathcal U x\). In both, the pair energy is diagonal with values \((-1)^{n-J+r}M_{rJ}\). The relative factors of these terms in \(B\) are (1/2\) and (1\). In rational coordinates the recoupling matrix is \(M\), self-adjoint in the metric \(\operatorname{diag}(1/d_J)\). All projected trial norms and expectations are rational. No matrix on the full four-spin tensor space is needed.

## Exact mixing removes the freedom to reweight

The densities mix normalized projected pair products with the normalized Cartan projections of two explicit scalar angular seeds. Their rational masses sum to one. The maximum among their six **rankwise** energies is strictly below \(-21/10^4\) at 35 and \(-34/10^4\) at 36. The identity energy is exactly zero. The finder used a small numerical LP and a (12\times12\) eigenproblem, followed by rounding the masses and seed coordinates. The verification checks the exact projections, norms, rational masses and signs.

Collective \(SU(2)\) twirling of either density preserves all rankwise energies and keeps the density in the physical Cartan sector. Its real quadratic energy as a function of a single Hermitian detectable operator is invariant, so it acts by a scalar on each irreducible real tensor rank, with zero cross terms. For ranks 1 through 6 that scalar is the corresponding negative energy divided by \(2r+1\). Therefore the same twirled density has negative energy for any positive semidefinite weighting of detected Hermitian errors with a nonzero nonscalar part. Pure identity weighting leaves zero. The minimum eigenvalue is at most this density's energy. The obstruction consequently covers individual tensor weights and positive coupled weight matrices as well as invariant rank weights. Higher hierarchy levels require higher-copy sector states and are outside this argument.
