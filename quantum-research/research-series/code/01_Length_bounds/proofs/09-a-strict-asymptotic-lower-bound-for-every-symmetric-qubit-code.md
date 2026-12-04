# A strict asymptotic lower bound for every symmetric qubit code

Let \(n_{\min}(t)\) be the least number of physical qubits for encoding one logical qubit in their fully symmetric subspace while correcting arbitrary errors on \(t\) positions. There is a universal \(c>0\) such that every such code on \(n\ge2\) qubits, of distance at least \(d\), satisfies
\[
                 (2-3c)n\ \ge\ d(d+1).
\]
The certified choice is \(c=17/100{,}000{,}000\) for every \(n\ge2\), improving to \(c=1/1{,}250{,}000\) for \(n\ge100\). In particular,
\[
 \boxed{\liminf_{t\to\infty}\frac{n_{\min}(t)}{t^2}
                  \ \ge\ \frac{5{,}000{,}000}{2{,}499{,}997}\ =2.00000240000288\ldots>2.}
\]
The earlier volume bound \(n_{\min}(t)\ge2(t+1)^2\) remains stronger at many finite radii. Together the two lower bounds apply wherever their respective hypotheses hold. No extrapolation from finite codes enters the argument. The derivation below gives a strict improvement in the leading coefficient. Its initial explicit size is very small.

## From error correction to an energy inequality

A spin-coherent state is the tensor power of a single qubit direction. Choose a stereographic coordinate \(z\) on the unit sphere. Overlaps of such states with the two logical basis vectors can be written as \(f(z),g(z)\), holomorphic polynomials of degree at most \(n\), divided by \((1+|z|^2)^{n/2}\). A choice of conjugate coordinate makes no difference to the energy. Put
\[
 p=\frac{|f|^2+|g|^2}{(1+|z|^2)^n},\qquad
 h=\frac{(2\Re(f\bar g),\,2\Im(f\bar g),\,|f|^2-|g|^2)}
            {(1+|z|^2)^n}.
\]
These are the coherent expectation of the code projector and of three logical Pauli matrices extended by zero to the other physical states, up to the immaterial sign of the second component. Pointwise \(|h|^2=p^2\).

Distance \(d\) forces scalar compression of every symmetrized operator through weight \(d-1\) onto the code. For each \(\ell\le d-1\), products of \(\ell\) single-site raising operators on distinct positions give the nonzero highest-weight collective operator \(J_+^\ell\) after symmetrization. Rotations span the irreducible spin-\(\ell\) operator space. Each traceless logical Pauli is therefore Hilbert–Schmidt orthogonal to every such rank, including rank zero. Taking a coherent expectation intertwines spatial rotations and carries operator rank \(\ell\) into the spherical harmonics of degree \(\ell\). Thus \(h\) has no components below spherical harmonic degree \(d\). In the unit sphere normalization the eigenvalues of the negative Laplacian are \(\ell(\ell+1)\). Consequently
\[
                    \int|\nabla h|^2\ge d(d+1)\int p^2. \tag{1}
\]

Away from shared zeros of \(f,g\), the unit direction \(h/p\) is the stereographic image of their ratio. Its energy density is twice the area dilation
\[
 J=(1+|z|^2)^2\frac{|f'g-fg'|^2}{(|f|^2+|g|^2)^2}.
\]
Direct differentiation with \(\Delta=(1+|z|^2)^2\partial_z\partial_{\bar z}\) gives \(\Delta\log p=J-n\). Hence
\[
 |\nabla h|^2=|\nabla p|^2+2p^2J
             =2np^2+2p\Delta p-|\nabla p|^2.
\]
The first and last expressions are smooth across the shared zeros, so the last equality extends there. Integrating by parts on the sphere gives the exact identity
\[
                 \int|\nabla h|^2
                      =2n\int p^2-3\int|\nabla p|^2. \tag{2}
\]

## Why two logical amplitudes force a positive energy deficit

For every nonzero pair of degree-\(n\) sections with \(n\ge2\), the infimum over all \(n\) and all pairs of
\[
             \frac{\int|\nabla p|^2}{n\int p^2}
\]
is strictly positive. This assertion does not require error correction or orthonormal logical vectors. Here is a compactness proof that also identifies the obstruction.

Suppose the infimum were zero. For each pair take a spherical cap of angular radius \(2\arctan(1/\sqrt n)\) where the ratio of the two cap integrals is at most the global ratio. Such a center exists by averaging the integrals over all rotated centers. Rotate that cap to zero and change coordinates to \(w=\sqrt n\,z\), so the cap is the unit disk. In two dimensions the Dirichlet integral is unchanged by conformal coordinates. The mass integral times \(n\) becomes \(4\int P^2(1+|w|^2/n)^{-2}\,d^2w\), where \(P(w)=p(w/\sqrt n)\) after rotation. Scale the two polynomials by a common factor so the ordinary disk average of \(P^2\) is one. The ordinary disk Dirichlet energy tends to zero. Poincaré's inequality and \(P\ge0\) imply \(P\to1\) in disk \(L^2\).

On that disk write \(|F_n|^2+|G_n|^2=(1+|w|^2/n)^n P\). The right side is uniformly bounded in \(L^1\), since the weight is at most \(e\). Holomorphic mean-value estimates yield local uniform bounds on \(F_n,G_n\). Pass to a subsequence converging uniformly on smaller disks. Along another subsequence either \(n\to\infty\) or \(n\) is a fixed integer \(n_0\ge2\). The limiting holomorphic pair must satisfy
\[
 |F(w)|^2+|G(w)|^2=e^{|w|^2}\quad\text{or}\quad
 |F(w)|^2+|G(w)|^2=(1+|w|^2/n_0)^{n_0}
\]
on the disk interior, by local convergence and the \(L^2\) limit. Expand \((F,G)=\sum_{j\ge0}v_jw^j\), with \(v_j\in\mathbb C^2\). The right side is radial. Comparing the coefficients of \(w^j\bar w^k\) shows \(v_0,v_1,v_2\) are pairwise orthogonal. The coefficients of \(1,|w|^2,|w|^4\) are strictly positive in either limit, so all three vectors are nonzero. This is impossible in \(\mathbb C^2\). The finite-dimensional Gram obstruction is related to Calabi's local criterion for Kähler immersions.

Applying this uniform deficit in (2), then using (1), proves the theorem. For \(d=2t+1\) take the liminf after dividing by \(t^2\). The explicit proof replaces the compactness step by estimates on the first three Taylor vectors. For \(n=1\) the full qubit pair gives constant \(p\), explaining the lower domain endpoint \(n=2\). The exact 37-qubit code has energy fraction about 0.04097225. It bounds the strength of any one universal, all-length energy constant used in isolation. The distance-seven problem requires more structure than that single statistic.
