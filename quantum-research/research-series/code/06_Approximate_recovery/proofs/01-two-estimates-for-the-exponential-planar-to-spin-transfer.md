# Two estimates for the exponential planar-to-spin transfer

The exponential transfer uses a finite-order oscillator expansion at order \(m\) proportional to \(\sqrt n\). Two points in the argument have short independent checks. Denote by \(P_n\) the projection onto number levels \(0,\dots,n\), and let \(E_nY=P_nYP_n\).

**Uniform finite boundary and Taylor remainder.** Extend the normalized spin raising and lowering operators to the entire oscillator by
\[
 A_+=b^\dagger s(N/n),\qquad A_-=s(N/n)b,\qquad s(x)=\sqrt{(1-x)_+}.
\]
Both operators preserve \(P_n\) and its complement, including their action at the two adjacent number levels \(n,n+1\). Consequently compression of their nested commutators equals the nested commutators of the finite-spin operators, with no terms from across the boundary. The axial operator \(N-n/2\) likewise preserves both spaces. For the Taylor coefficients \(c_j\) of \(\sqrt{1-x}\) at zero, \(\sum_{j\ge0}|c_j|=2\). Uniformly on all \(x,y\ge0\) and \(k\ge1\),
\[
 \left|s(x)s(y)-\sum_{i+j<k}c_i c_jx^iy^j\right|
 \le 5\max(x,y)^k .
\]
If \(\max(x,y)\le1\), bound the omitted absolute coefficient sum by four. If \(\max(x,y)>1\), the exact product is bounded by one and the sum by four times the \((k-1)\)-st power of that maximum. At most two single-step ladder factors multiply this remainder in any matrix entry. All nonzero intermediate number indices are nonnegative and are within two steps of the entry indices. Hence the Hilbert–Schmidt remainder is bounded by
\[
 C^k n^{-k}\|(N_L+N_R+4)^{k+1}Y\|_{\rm HS}.
\]
Here \(N_L,N_R\) act on the left and right indices of \(Y\). The finitely many index shifts are absorbed in \(C^k\). Expanding this last power uses at most \(C^k\) oscillator words of length at most \(2k+2\), without commuting their factors. The axial commutator is exact of order \(1/n\); if \(k=1\) its omitted contribution satisfies the same bound.

**Why each divided correction costs \(2j\) primitive factors.** A coefficient of order \(j\) in the raising/lowering double commutator is a linear combination of nested commutators with two oscillator words of total length \(2j+2\). The same statement holds for the axial term at \(j=1\). Telescoping the commutator with a word of length \(k\) gives \(k\) terms, with one commutator by a single letter in each. In Weyl coordinates that commutator is multiplication by a linear coordinate. Left and right letter multiplications are linear combinations of coordinates and first derivatives. Thus in every term there are two designated coordinate factors. Move just those two to the left, using the constant commutator between a derivative and a linear coordinate. If either designated coordinate is lost, one other primitive factor is lost with it. The number of resulting terms, including expansions of the primitive linear combinations, is bounded by \(C^j\). Factoring out the surviving zero, one or two coordinates leaves a word of length at most \(2j\).

On the common closed support of the gapped Weyl sources the multipliers
\[
 z^\beta/(|z|^2/2-\lambda),\qquad |\beta|\le2 ,
\]
and all their derivatives satisfy uniform bounds \(C^{k+1}k!\), provided the spectral parameter stays a fixed distance below the squared gap. Indeed the complexified quadratic denominator has a uniformly zero-free polydisk of fixed positive radius about every support point, and grows quadratically at infinity. A smooth cutoff transitioning entirely inside the open zero disk contributes no derivatives on a nonzero source. In a seminorm controlling all primitive words of length \(k\) with scale \(A^k(J+k)!/J!\), product differentiation adds a bounded factor independent of \(k,J\) for \(A\) large enough. For terms where \(l\) derivatives hit the analytic multiplier, use \(\binom{k}{l}l!(J+k-l)!/(J+k)!\le1\) and a convergent geometric sum. These observations support the \(2j\)-slot loss in each divided correction; a \(2j+2\)-slot loss repeated in every recursion would not give the claimed square-root exponential.

The constants depend on a fixed positive gap slack. A compact displacement smoother whose number of convolution factors is proportional to \(m\) preserves this slack and the common logical Gram scalar. If every oscillator word through length \(2m+2\) on the smoothed frame is bounded by \((C m)^k\) times a fixed polynomial in \(m\), the full upper number tail obeys \(\|(I-P_n)f\|\le n^{-m}\|N^m f\|\le \operatorname{poly}(m)(C^2m^2/n)^m\). This is exponentially small in \(\sqrt n\) for \(m=\lfloor a\sqrt n\rfloor\) and sufficiently small fixed \(a>0\). The strong convergence of the compact smoothers to the identity keeps their Gram scalar bounded below. The polar correction after truncation has the same exponential accuracy.
