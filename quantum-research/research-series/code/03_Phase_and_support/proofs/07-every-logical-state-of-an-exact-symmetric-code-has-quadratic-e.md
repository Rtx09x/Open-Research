# Every logical state of an exact symmetric code has quadratic excitation spread

Let a two-dimensional complex subspace of \(\mathrm{Sym}^n\mathbb C^2\) exactly correct arbitrary errors on \(t\) physical qubits. In any collective measurement axis let \(N\) denote the excitation number, with possible values \(0,\ldots,n\). There is an absolute constant \(u>0\) such that for every sufficiently large \(t\), every total length \(n\), every real center \(c\), and **every unit logical word** \(f\),
\[
 \left(\langle f,|N-c|^{2t}f\rangle\right)^{1/(2t)}
 \ \ge\ u\,t^2 .
 \tag{1}
\]
In particular, the smallest interval containing the occupied weights of *each individual logical word* has width of order at least \(t^2\), uniformly over all axes. The order is attainable because existing exact codes have total length \(O(t^2)\). A separate reweighted bound for the joint support proves that the width of the whole plane, divided by \(t^2\), has liminf greater than 0.58797. The finite joint bound holds at every positive radius. The prefactor in (1) is smaller and unspecified. Width means the highest occupied number minus the lowest. The occupied weights may have holes. The high moment in (1) is not a variance bound.

## Why test a shorter spin?

Errors through rank \(k\) in \(\mathrm{Sym}^n\) move weights by \(q\) positions with \(|q|\le k\). On upward diagonal \(q\) their entries have the form \(L_{n,q}(w)p(w)\) with \(\deg p\le k-q\), where
\[
 L_{n,q}(w)^2=\prod_{j=1}^q(w+j)(n-w-j+1).
\]
Indeed \(J_+^q p(N)\) gives exactly those entries, their adjoints give the downward diagonals, and the dimensions add to \((k+1)^2\). Error detection through \(k=2t\) means every such test compresses to a scalar on the logical plane. In particular \(\langle|N-c|^{2t}\rangle=m^{2t}\) is the **same** for every unit word, since the exponent is even.

Fix \(M=\lfloor t^2/3\rfloor,\ t'=\lfloor t/2\rfloor,\ k'=2t'\). A rank-two spin-\(M/2\) plane cannot have exponentially small residual through \(k'\) for large \(t\). Here is an elementary finite obstruction. Put \(d=k'+1\) and \(x_\ell=\ell(\ell+1)/M\). With \(f_\ell=(M!)^2/[(M-\ell)!(M+\ell+1)!]\), the normalized Gaussian-type spin weights of the three logical Paulis form a probability \(\nu\) with \(\mathbb E_\nu x\le2\), by the two exact finite spin moment identities. Since \(d(d+1)/M\ge3\), at least \(1/3\) of the mass occurs through \(k'\). Explicitly, the scalar normalization \(Z=\sum f_\ell a_\ell\ge f_0\) because the rank-zero scalar enumerator is one. The Pauli weight of rank \(\ell\) is \(f_\ell(M+1)\sum_i\|\Pi_\ell X_i\|_{\rm HS}^2/(4Z)\), and \(f_\ell\le f_0\). It follows that
\[
 \sum_{i=x,y,z}\|\Pi_{\le k'}X_i\|_{\rm HS}^2\ge 4/[3(M+1)].
 \tag{2}
\]
The parent length is at least \(M\) for all large \(t\), by the same moment inequality applied at exact distance \(2t+1\).

## Moving an interval and controlling the whole parent test

It suffices to consider \(0\le c\le n\), by projecting a more distant center onto this interval. Put \(H=\lfloor M/1024\rfloor\), and clamp a length-\(H\) interval \(I=[L,L+H]\) centered at \(c\) to integer endpoints in \([0,n]\). In particular every allowed weight with \(|w-c|\le H/3\) is in \(I\). Place an interval of the same width in \([0,M]\) with left margin \(L'\) by matching any small endpoint or centering it, as in the margin construction. The target margins never exceed the parent margins. A margin shorter than \(\lfloor(M-H)/2\rfloor\) is matched, eliminating its factor in the ratio.

Take any target operator of Hilbert–Schmidt norm one and ranks through \(k'\). Consider one diagonal \(q\), with \(0\le q\le k'\). For all large \(t\), \(H>4k'\). Use relative weight \(x=w-L\) and center \(x_0=(H-q)/2\). Let \(R(x)=L_{M,q}(L'+x)/L_{n,q}(L+x)\), and let \(T\) be the Taylor polynomial of \(R(x)/R(x_0)\) at \(x_0\) through degree \(r=2t-k'\). On \(|x-x_0|\le M/8\), every unmatched affine ladder factor has its root at distance at least \((M-q)/2\) from \(x_0\). The analytic normalized square-root ratio is therefore bounded in modulus by \(2^q\) there for all large \(t\): each linear ratio and its inverse are bounded by \(5/3<2\) when the argument has relative magnitude at most \(1/4+o(1)\), with \(2q\) ratios under a square root. A bound \(2^q\) also holds on the slightly smaller real window for the reciprocal. As \(H/2\le M/2048\), Cauchy's tail estimate gives
\[
 \left|R(x_0)T(x)/R(x)-1\right|\le e^{-\gamma t},\qquad 0\le x\le H-q,
 \tag{3}
\]
for an absolute \(\gamma>0\). At \(q=0\) take \(T=1\). The same bounds follow from the explicit disk calculation for the finite-diameter theorem.

If the target diagonal is \(L_{M,q}(w')p(w')\), form the parent test with entries
\[
 G(w+q,w)= L_{n,q}(w)R(x_0)T(w-L)p(L'+w-L).
\]
Its polynomial degree after removing the ladder is at most \(r+k'-q=2t-q\), so it is exactly detectable. On pairs in \(I\), (3) gives the target entries to relative error \(e^{-\gamma t}\). Crucially the growth of this same test **everywhere** is bounded independently of \(n\):
\[
 |G(w+q,w)|\le K^{2t}(1+|w-c|/M)^{2t},\qquad 0\le w\le n-q .
 \tag{4}
\]
Here \(K\) is an absolute constant, allowed to depend on the fixed number 1024. To see this, split off the following three factors.

1. \(L_{n,q}(w)/L_{n,q}(L+x_0)\). Each linear ladder factor at \(L+x_0\) is at least \((H-q)/2\ge H/3\). The ratio on the whole valid axis is bounded by \([K(1+|w-c|/M)]^q\).
2. \(T(w-L)\). Cauchy's coefficient bounds on radius \(M/8\) give \(2^q(8/M)^j\) for its centered coefficient of order \(j\). Thus it is bounded by \(2^q(r+1)[K(1+|w-c|/M)]^r\).
3. \(L_{M,q}(L'+x_0)p(L'+w-L)\). At integer nodes in the middle half of the target grid, the ladder there is at least \((M/5)^q\) for all large \(t\), while the center ladder is at most \((M+1)^q\). The unit-norm test gives a bound \(6^q\) on these polynomial values. For \(d=k'-q\ge1\) interpolate on \(d+1\) such integer nodes spaced by \(\lfloor M/(4d)\rfloor\ge M/(8d)\), beginning at \(\lceil M/4\rceil\). For every real target argument \(L'+w-L\), its distance to each node is at most \(K(M+|w-c|)\). The sum of the Lagrange denominator factors is \((8d/M)^d\,2^d/d!\). Hence the bound is \(6^q[K(1+|w-c|/M)]^d\), using \(d!\ge(d/e)^d\). A constant polynomial needs just one node.

The three growth exponents add to \(q+r+d=2t\). All exponential and polynomial prefactors fit into \(K^{2t}\) by increasing the absolute \(K\). Downward diagonals follow by adjoints, equivalently applying the same construction to the adjoint of the target test.

## Exact moment control of the discarded rows

If a valid pair \(w,w+q\) has either endpoint outside \(I\), both endpoints have distance at least \(\eta M\) from \(c\) for an absolute \(\eta>0\), since \(q\le t=o(H)\). The distances differ by at most \(t\) and are within a factor two. Thus (4) on these pairs is bounded by
\[
 K_1^{2t}\,|w-c|^t\,|w+q-c|^t/M^{2t}.
\]
For any two unit logical words the sum of the absolute matrix-element contributions from these pairs is at most \((K_1 m/M)^{2t}\): apply Cauchy–Schwarz to the two shifted lists weighted by their respective distances to the power \(t\). The common moment controls both lists. Summing over diagonals costs at most \(2k'+1\).

Assume \(m\le u' M\), where \(u'>0\) is sufficiently small and fixed. The preceding discarded sums are exponentially small. The norm of the part of every unit word outside \(I\) is at most \((m/(\eta M))^t\) by its moment. Project the encoding into \(I\), translate its rows into \(H_M\), then orthonormalize its two columns. The Gram matrix differs from identity by exponentially little uniformly over logical vectors. For the projected frame, every traceless compression coordinate of the target test is exponentially small. Indeed the corresponding parent test has exactly zero traceless compression, the discarded terms are exponentially small, and (3) controls the retained entries. On a single diagonal their error pairing is at most \(e^{-\gamma t}\) for any pair of unit words by Cauchy–Schwarz, since each target entry has modulus at most one. Summing the \(O(t)\) diagonals preserves exponential decay. Passing to the orthonormal frame adds at most an exponentially small error because the target test has norm at most one. This holds uniformly for every unit Hilbert–Schmidt target test, hence by duality all three projected Pauli norms through \(k'\) are exponentially small. This contradicts (2) and proves (1), with a changed constant comparable to \(u'/3\).

For the diameter of one individual word take \(c\) at the midpoint of its occupied extrema. Its \(2t\)-moment root is bounded by half its width. The quantitative constant for the whole plane uses direct unweighted transport on supported pairs and the stronger planar lower certificate. Codes at lengths \(O(t^2)\) give the matching upper order for both notions of spread.

For sequences satisfying \(n\le Ct^2\) with fixed \(C\), (1) forces a quantitative population away from the center in every word. For \(c\in[0,n]\) and \(0<a<u\), set \(p=\Pr_f(|N-c|>at^2)\). Splitting the moment over the two events gives
\[
 p\ \ge\ \frac{u^{2t}-a^{2t}}{C^{2t}}.
\]
Thus each sufficiently narrow macroscopic interval leaves at least \(\exp[-O_C(t)]\) probability outside it. The guaranteed probability can be small. This estimate concerns observed populations as well as their exact support.

The original minimum physical length has the wider asymptotic coefficient interval in the project record. The mechanism here is different: a narrow or sufficiently concentrated exact code would transfer into a short *approximately* correcting symmetric spin that already violates an elementary moment inequality.
