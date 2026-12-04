# Three distinct components of the thirty-seven-qubit code space

At length 37 the space of complex symmetric doublets correcting three arbitrary errors is disconnected. It contains **two isolated icosahedral collective-rotation orbits**, exchanged by time reversal, and at least one other component containing a smooth nine-real-dimensional family of Kramers-invariant code planes. The latter family has six real parameters modulo collective rotations. The shortest unrestricted length remains between 35 and 37.

## Rank 145 makes the icosahedral orbit locally rigid

Take the explicit binary-icosahedral frame \(f,g\) in the project. It has even-weight amplitudes in \(f\), and \(g_w=f_{37-w}\). These are per-computational-string amplitudes. The exact checker verifies a common positive norm, orthogonality, six-site detection, and a nonzero seven-site leakage. All physical rotations here act identically on the 37 qubits.

Use all \(4\cdot38=152\) real frame coordinates. Define the six-site matrix entries up to positive Dicke factors by
\[
 G_{uv}(a,b)=\sum_{j=0}^{31}\binom{31}j\overline{u_{a+j}}v_{b+j},
 \quad 0\le a,b\le6.
\]
Impose the 49 real entries of the Hermitian difference \(G_{ff}-G_{gg}\), all 98 real and imaginary entries of \(G_{fg}\), and one fixed combined norm. The trace of the first two matrix equalities also fixes mutual orthogonality and equality of the word norms. Thus these 148 real equations cut out precisely the desired frames at the specified positive norm.

Their Jacobian at the given frame has rank 145. Derivatives are linear in the real and imaginary amplitudes, lying in \(\mathbb Q(\sqrt5,\sqrt\beta)\), where \(\beta=169722475/17824653081\). The exact verifier differentiates the matrix entries directly, then reduces modulo the following split primes. The embeddings respect the real and imaginary coordinate formulas separately, and all denominators are invertible.

| Prime | Image of \(\sqrt5\) | Image of \(\sqrt\beta\) | Jacobian rank |
|---:|---:|---:|---:|
| 1009 | 244 | 295 | 145 |
| 1031 | 213 | 115 | 145 |
| 1069 | 518 | 274 | 145 |

The exact factorization \(\beta=139(1105/133509)^2\) makes \(\sqrt5\) and \(\sqrt\beta\) independent quadratic generators, so the listed root pairs give valid reductions. Each selected modular rank witnesses a nonzero characteristic-zero minor. The seven independent tangent directions from collective \(SU(2)\) rotations and logical \(U(2)\) frame changes furnish the reverse rank bound. To justify independence, a continuous stabilizer of a protected plane would have a generator \(J_u\) preserving it. Detection makes its two-dimensional restriction scalar, impossible for the simple spectrum of \(J_u\). Hence the joint orbit has dimension seven.

The 145 independent equations cut out a smooth seven-dimensional manifold near the code frame by the implicit function theorem. The seven-dimensional joint orbit fills a neighborhood in that manifold. All nearby code frames belong to the orbit. Passing to planes removes the frame freedom. The rotation orbit is open in the code space by equivariance, closed by compactness, and connected, so it is a connected component.

## Its reversed plane supplies a second isolated component

Let \(P\) denote the plane projector, \(\Theta\) spin time reversal and \(P'=\Theta P\Theta^{-1}\). Even support and linear reversal give a scalar expression for the normalized overlap,
\[
 \frac{\operatorname{Tr}(P P')}{2}
   =\frac{\left|\sum_w\binom{37}{w}f_w^2\right|^2}
   {\left(\sum_w\binom{37}w |f_w|^2\right)^2}
   =\frac{3888719}{43669824}.
\]
The final equality is evaluated exactly in the amplitude field. In particular \(P'\ne P\). A rotation preserving either plane forms part of a finite group by the generator argument above. The stabilizer contains the rotational icosahedral group \(A_5\). The finite rotation-group classification then gives equality. Since time reversal commutes with every collective rotation, the stabilizers of \(P\) and \(P'\) are identical. A rotation taking one to the other would normalize this copy of \(A_5\). Its normalizer in \(SO(3)\) preserves the twelve poles of the fivefold axes and hence is \(A_5\) itself. All its elements preserve \(P\), a contradiction. Time reversal preserves the code conditions and is a homeomorphism, so \(P'\) also gives an isolated rotation orbit.

For any Kramers-invariant rank-two plane \(Q\), the Hilbert–Schmidt triangle inequality and time-reversal invariance imply
\[
 \|P-Q\|_{\rm HS}\ge\tfrac12\|P-P'\|_{\rm HS}
 =\sqrt{1-3888719/43669824}>0.95 .
\]
The same separation holds after every collective rotation.

## A separate nine-dimensional local family

The real parity-and-reversal 37-qubit code is Kramers-invariant: it has a real even-weight word and its reversed odd-weight partner. The verifier uses the historical root center rounded to 25 decimal places and independently proves existence on the resulting box. It requires no external archive or optimization software.

In the quaternionic chart near this seed, \(\mathbb HP^{18}\) has 72 real dimensions. Even-rank Hermitian operators compress to scalars automatically. The odd protected rank-one, rank-three and rank-five Hermitians number \(3+7+11=21\), and their logical traceless compressions give 63 real residuals. On the real even-weight slice only 18 survive. The same integer shift-and-power construction used at nineteen gives all these residuals.

With maximum-coordinate box radius \(10^{-18}\), the 18-variable inverse-Jacobian correction at the rational center is less than \(4.6\times10^{-26}\), and the contraction factor is less than \(1.6\times10^{-8}\). These bounds prove a unique exact real even-weight solution in the box. A 63-by-63 minor of the full quaternionic differential remains invertible throughout it, with the same upper bound on the inverse perturbation. The implicit function theorem then gives nine real dimensions of code planes in the Kramers locus, and six after quotienting by rotations with finite stabilizers. Since the seed is real, complex conjugation restricts the local chart to 36 real parameters and the target to 33 real residuals. The restricted differential remains surjective by equivariance. This gives three real plane parameters and four ordered real-frame parameters near the seed in the Kramers locus.

A separate exact transverse-rank check gives all 72 normal directions for the even-rank KL equations, so every nearby unrestricted code belongs to this Kramers family. The unrestricted real ordered-frame dimension is therefore four near this seed. Its rotational stabilizer is the Klein four group, and generic nearby planes have trivial rotational stabilizer.
