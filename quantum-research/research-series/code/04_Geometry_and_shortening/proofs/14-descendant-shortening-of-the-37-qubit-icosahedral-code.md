# Descendant shortening of the 37-qubit icosahedral code

Let \(C\) be the exact binary-icosahedral permutation-invariant code at length 37 and distance seven. For \(b=1,2\), let \(D_b C\) be the linear span of all its \(b\)-qubit contractions, a subspace of the remaining symmetric qubits. **No two-dimensional subspace of \(D_b C\) detects every six-site error.** This rules out arbitrary syndrome-dependent mixing and entangled two-qubit postselection within those contraction spans.

## The contraction span has a full syndrome algebra at low weight

Write \(S_b=\operatorname{Sym}^b\mathbb C^2\). On a fixed set of \(b\) lost qubits, \(D_\alpha\psi=(\langle\alpha|\otimes I)\psi\) for \(\alpha\in S_b\) and \(\psi\in C\). The jointly linear version is a map from the conjugate of \(S_b\) tensored with \(C\).

The parent Knill–Laflamme conditions give a common reduced state on any \(s\le6\) sites, with zero cross reduction between orthogonal logical words. Since the parent code is icosahedrally invariant, the common marginal commutes with the physical icosahedral rotations. The rank-\(\ell\) spin tensor representation has no icosahedral invariant for \(\ell=1,2,3,4\). For example, average
\(\chi_\ell(\theta)=1+2\sum_{m=1}^{\ell}\cos(m\theta)\)
over the five angle types \(0,\pi,2\pi/3,2\pi/5,4\pi/5\), with counts \(1,15,20,12,12\) respectively. The average is zero in each of these ranks. It follows that
\[
\rho_{2b}=\frac{\Pi_{\operatorname{Sym}^{2b}}}{2b+1},
\qquad
\rho_b=\frac{I_{S_b}}{b+1}.
\]
In particular, \(D_\alpha\psi\) identifies \(D_b C\) isometrically with \(\bar S_b\otimes C\) after a common factor \(\sqrt{b+1}\).

For an operator \(B\) supported on \(b\) surviving qubits, its compression to this descendant space has the form \(M_B\otimes I_C\). Indeed, its contractions are the parent matrix elements of \((|\alpha\rangle\langle\beta|)\otimes B\), an operator on \(2b\) sites. The marginal above gives its syndrome entries from \(\rho_{2b}\), up to a transpose and the common normalization.

As \(B\) ranges over operators on \(S_b\), these syndrome matrices span all of \(\operatorname{End}(\bar S_b)\). To see this, write the normalized maximally mixed symmetric marginal as the normalized sphere average of
\[
|\omega^b\rangle\langle\omega^b|\otimes|\omega^b\rangle\langle\omega^b|.
\]
The frame operator before transposition sends \(B\) to the sphere integral of \(Q_B(\omega)|\omega^b\rangle\langle\omega^b|\), where \(Q_B\) is its coherent diagonal symbol. Its Hilbert–Schmidt quadratic form on \(B\) is \(\int|Q_B|^2\). This is positive for nonzero \(B\), since the individual coherent monomials \(z^i\bar z^j\) recover every entry from that diagonal symbol. The map is therefore invertible.

A two-dimensional subspace of \(\bar S_b\otimes C\) detecting this full syndrome algebra must be a product of a fixed syndrome line and the whole \(C\). In an orthonormal basis of this putative subcode the two words have a common syndrome marginal \(\tau\), and the cross marginal is zero. For each positive eigenvalue of \(\tau\), the Schmidt decomposition supplies one orthonormal vector in \(C\) for each word. Cross reduction makes the two sets orthogonal. Thus \(2\operatorname{rank}\tau\le\dim C=2\), forcing rank one. Every possible shortened code in the descendant span therefore comes from a fixed pure-state projection onto some \(\alpha\in S_b\).

## A fixed pure projection cannot remove rank-seven leakage

Let \(\mathcal L_7\) be the parent's traceless logical compression map on its spin tensor space of rank 7. It is nonzero because the exact parent has distance seven. The projector \(A_\alpha=|\alpha\rangle\langle\alpha|\) on the \(b\) lost sites has a nonzero tensor component of rank \(b\). For \(b=1\) this follows from purity of a spin-half state. For \(b=2\), a spin-one Hermitian operator made of only ranks zero and one would, up to rotation, have eigenvalues \(1/3-\lambda,1/3,1/3+\lambda\). It cannot be a rank-one projector.

Test an operator of pure rank \(7-b\) on \(7-b\) surviving sites. Compressing after projection is equivalent to parent compression of \(A_\alpha\) times this operator on disjoint sites. Parent ranks through 6 are detected already. The only possible rank-seven contribution comes from the rank-\(b\) tensor of \(A_\alpha\) multiplied by the surviving rank-\((7-b)\) tensor. The top-rank map is the nonzero equivariant multiplication \(V_b\otimes V_{7-b}\to V_7\), as witnessed by multiplying the corresponding independent highest-weight raising operators on disjoint sites.

The resulting map
\[
V_b\longrightarrow \operatorname{Hom}(V_{7-b},\operatorname{End}_0 C)
\]
obtained by applying \(\mathcal L_7\) is nonzero by surjectivity of top-rank multiplication. It is equivariant for icosahedral rotations. The physical \(V_b\) restricts irreducibly to those rotations when \(b=1,2\); the same angle list yields character squared average one for both. Its nonzero map therefore has trivial kernel. In particular the rank-\(b\) tensor of \(A_\alpha\) leaves a nonzero obstruction for some surviving rank-\((7-b)\) input. Since \(7-b\le6\), the projection cannot give a distance-seven code.

This result concerns the specific exact 37-qubit icosahedral parent and its contraction spans. It does not constrain all possible parents or all possible 35- and 36-qubit code planes. The parent code and its exact rank-seven witness are in the independent Gram calculation.
