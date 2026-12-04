# Coherent erasure probabilities, including a Wronskian-conditioned minimum

Let a complex doublet in \(\mathrm{Sym}^n\mathbb C^2\) detect through rank \(k\), where \(2\le k<n\). Choose any physical spinor \(u\) and count its occupation \(W\) along that axis. The first \(k\) moments are common to all normalized logical words. In particular the common \(k\)-site erasure marginal satisfies \((n)_{\underline k}\langle u^{\otimes k},\rho_k u^{\otimes k}\rangle=\mathbb E (W)_{\underline k}\). Put
\[
 D(n,k)=\frac{2^{k-1}}{k!}-
 \sum_{\substack{0\le i\le k-2\\i\equiv k\pmod 2}}
 \frac{1}{i!(k-1-i)!(n-i)} .
\]
Every axis obeys \(\mathbb E (W)_{\underline k}\ge1/D(n,k)>k!/2^{k-1}\). This is exactly sharp for the problem of detecting all diagonal polynomials through degree \(k\) on a single axis. The earlier all-vector lower bound was one on this factorial scale for a coherent direction.

On an axis where some logical word has a double zero at the weight-zero endpoint, there is a stronger constraint. Every physical pencil at \(n\ge2\) has such an axis, because its nonzero Wronskian has degree \(2n-2\). At every Wronskian zero the first two logical coefficient rows are dependent, including the common-basepoint case.

| Length, \(k=6\) | Exact minimum for diagonal detection on an arbitrary axis | Exact minimum for diagonal detection with a double-zero word |
|---:|---:|---:|
| 35 | \(537075/21664\approx24.791\) | \(2056320/14503\approx141.786\) |
| 36 | \(587520/23771\approx24.716\) | \(1611225/11434\approx140.915\) |
| 37 | \(14245/578\approx24.645\) | \(12337920/88061\approx140.107\) |

The entries are factorial moments. Divide both columns by \((n)_{\underline6}\) to obtain physical probabilities. The extrema refer to the specified axial tests. Full correction on all axes may impose larger floors, and these inequalities do not alone settle the length interval.

## Each node can be omitted by a logical word

Denote the common degree-at-most-\(k\) expectation functional by \(\phi\). For every Dicke weight \(i\), some unit logical word has zero amplitude there, since evaluation is a linear functional on a plane. Let \(p^{(i)}\) be its weight distribution. The common moment \(M=\phi((W)_{\underline k})\) is positive. If it were zero all words would be supported on \(0,\ldots,k-1\); interpolation on these nodes would make each individual row projector compress to a scalar, impossible for nonzero rank-one rows on a plane.

Interpolate the constant one on nodes \(0,\ldots,k-1\) with fundamental Lagrange polynomials \(L_i(x)\). The distribution \(p^{(i)}\) has no mass at \(i\), while \(L_i\) vanishes at the other interpolation nodes. Hence
\[
 \phi(L_i)=
 \frac{(-1)^{k-1-i}M}{i!(k-1-i)!}
 \sum_{w=k}^n \frac{(w)_{\underline k}p^{(i)}_w/M}{w-i}.
\]
The weights in the sum are a probability law on the tail. For the positive signs bound the fraction by \(1/(k-i)\); for negative signs it is at least \(1/(n-i)\). Summing \(\sum_i\phi(L_i)=1\) proves \(1\le MD(n,k)\). The positive terms sum to \(2^{k-1}/k!\) by binomial parity.

Choose the \(k+2\) physical nodes \(0,1,\ldots,k,n\). Their signed barycentric weights \(z_x=1/\prod_{y\ne x}(x-y)\) annihilate every degree-at-most-\(k\) polynomial and alternate in sign. Take normalized positive and negative parts as the probabilities of two disjoint-support words. They detect all the required diagonal polynomials. For a node with positive sign in the Lagrange formula, the word omitting that node has all its tail mass at \(k\); for a negative sign it is at \(n\). This saturates every bound and proves exactness.

## Conditioning the circuit decomposition

A signed circuit on \(k+2\) ordered nodes is the one-dimensional Vandermonde nullspace with the barycentric coefficients above. Its normalized absolute values form a probability distribution. For any rank-two code's axial logical frame, the degree-\(k\) moment vector is a convex combination of these circuit moments. The additional double-zero condition allows only circuits omitting weight zero or weight one. More generally a word vanishing on an initial interval of weights permits at most one node of each circuit in that interval.

For a direct proof express each logical row effect as \(p_w(I+\mathbf n_w\cdot\boldsymbol\sigma)\), with \(\|\mathbf n_w\|=1\) at every nonzero row. Then \(p\) has the common moments and, for every real unit \(v\), \(z_w=p_w(v\cdot\mathbf n_w)\) lies in the signed Vandermonde nullspace. Within its closed sign orthant this vector is a nonnegative sum of sign-compatible circuit vectors. Indeed, intersect the cone with the unit \(\ell_1\) hyperplane; its vertices have one-dimensional column dependence (otherwise a nonzero tangent preserving normalization splits the point), and any minimally dependent set has exactly \(k+2\) nodes. Taking absolute values commutes with the sum in one orthant. Averaging \(|z_w|\) over \(v\) gives \(p_w/2\), so the normalized circuit populations generate \(p\) by convex combination. If one logical word vanishes on an initial interval, the nonzero rows there point to the same logical line; their signs in \(z\) agree. Two or more circuit nodes there would include consecutive alternately signed nodes, which is impossible. Conversely a circuit with at most one node there admits such a logical word by choosing the sign support omitting that node. Thus optimizing any axial linear moment can be restricted to these circuits. This gives the conditioned form of the population hull.

## Exact one-variable optimization for every length and order

Let \(s=0\) or 1 be a missing node of a circuit. Set \(I=\{0,\ldots,k-1\}\setminus\{s\}\), \(L(x)=\prod_{i\in I}(x-i)\), \(c_i=1/L'(i)\), and \(M_L=\phi(L)>0\). For any logical word omitting \(i\in I\), weighting its distribution on the tail by \(L(w)/M_L\) gives a probability law supported at \(k,\ldots,n\). Every one of these laws has the **same mean** \(z=\phi(WL)/M_L\), since \(WL\) has degree \(k\). Lagrange interpolation on \(I\) yields
\[
 \frac1{M_L}=\sum_{i\in I} c_i\,\mathbb E_i\frac1{W-i},\qquad
 \phi((W)_{\underline k})=(z-s)M_L .
\]
The function \(1/(w-i)\) is convex on the tail. Its expectation at fixed mean \(z\) is bounded above by the secant on \([k,n]\), and bounded below by linear interpolation on the two integer neighbors of \(z\). Use the upper bound for \(c_i>0\) and the lower bound for \(c_i<0\). At integer \(h\in[k,n]\) the resulting upper envelope for \(1/M_L\) is
\[
 B_s(h)=\sum_{c_i>0} c_i\left[\frac{n-h}{(n-k)(k-i)}+
                               \frac{h-k}{(n-k)(n-i)}\right]
      +\sum_{c_i<0}\frac{c_i}{h-i}.
\]
It is positive at every integer since it is at least \(\sum_i c_i/(h-i)=1/L(h)>0\), and is linearly interpolated elsewhere. On each unit interval \((z-s)/B_s(z)\) is a ratio of two affine functions with positive denominator, so its minimum occurs at an endpoint. Each circuit has two disjoint sign supports. Some sign support omits the tail node \(k\), and some sign support omits the tail node \(n\). Their size-biased tail means agree, so \(k+1\le z\le n-1\). This proves the lower bound \(\min_{h=k+1,\ldots,n-1}(h-s)/B_s(h)\).

At each interior integer \(k<h<n\) the displayed value is attained by the circuit on \(I\cup\{k,h,n\}\). Indeed the sign support omitting a positive-\(c_i\) node has tail support \(k,n\), while the sign support omitting a negative-\(c_i\) node has tail support \(h\). The common tail mean is \(h\), so all the secant and lower-envelope tests are equalities. Thus for every \(n\ge k+2\) the smaller of the two missing-node minima equals the exact conditioned optimum. For \(n=k+1\), the only possible full circuit includes both zero and one, so the conditioned problem is infeasible. At all three lengths the missing-zero minimizer is \(h=9\) and beats the missing-one minimizer \(h=8\), giving nodes \(1,2,3,4,5,6,9,n\). The exact verifier checks the bounds, the witness circuits, and small exhaustive controls.

## Interlacing across an erasure fiber

A further test uses the entire common marginal, including its phases. For \(b+1\le k\), let \(S_u q=\mathrm{Sym}(u\otimes q)\) on normalized symmetric tensors and put \(d=b+1\). The positive matrix
\[
 B_u=(n-b)\rho_b^{-1/2}S_u^*\rho_{b+1}S_u\rho_b^{-1/2}
\]
has eigenvalues \(\beta_1\le\cdots\le\beta_d\). In a consistent annihilation-coordinate convention the contraction Gram on a single word is \((n)_{\underline b}\rho_b\); one common transpose of the marginals just conjugates the spinor coordinates. Erasure correction makes the span of all \(b\)-fold contractions an isometric copy of \(\mathbb C^K\otimes\mathbb C^d\) after whitening this Gram. Compressing the surviving number operator on direction \(u\) gives \(I_K\otimes B_u\), because adding one annihilation on each side produces the \((b+1)\)-site contraction Gram. The full number spectrum on the surviving spin is \(0,1,\ldots,n-b\). Ordinary interlacing on the ends of each multiplicity block gives, simultaneously for all spinors,
\[
 Ki-1\le\beta_i(u)\le n-b+1-K(d-i+1),\qquad 1\le i\le d.
\]
For an axis-free consequence define \(e_d\) as the degree-\(d\) elementary symmetric polynomial of the eigenvalues. Then
\[
 e_d(\rho_{b+1})\ \ge\
 (d+1)\frac{d^d}{d!}\frac{\prod_{i=1}^d(Ki-1)}{(n-b)^d}\det\rho_b.
\]
The singular values squared of \(S_u\) are \(1/d,2/d,\ldots,1\) in its axial Dicke basis, and its image has orthogonal complement the coherent line \((u^\perp)^{\otimes d}\). Thus \(\det(S_u^*\rho_{b+1}S_u)\) equals \((d!/d^d)\) times the diagonal cofactor of \(\rho_{b+1}\) along that line. Averaging the coherent projectors gives \(I/(d+1)\), while the cofactor matrix has trace \(e_d(\rho_{b+1})\). Taking products of the lower interlacing inequalities and averaging proves the claim. This test retains the measured marginals; no physical length exclusion is attributed to it here.
