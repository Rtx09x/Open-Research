# An obstruction to exactifying separated spin packets

Let \(n/t^2\to C\in(0,\infty)\), set \(k=2t\), and let \(F(V)\) be the three traceless logical Pauli operators projected onto positive collective spin ranks through \(k\), in Hilbert–Schmidt orthonormal coordinates. Put \(\epsilon(V)=\max_a\|\Pi_{1:k}(V\sigma_a V^*)\|_{\mathrm{HS}}\). The exponentially small residual in the planar-to-spin construction can be paired with a local inverse only if the inverse has compatible conditioning. Two obstructions follow.

1. A superposition of any bounded number of rotated packets from the exponential transfer has exponentially small full-row Jacobian singular value, assuming subexponential assembly coefficients. This holds for the transfer's untruncated packets. For \(r\) growing, the bound below gives an inverse cost at least \(\exp(c t/r)\) in the indicated range.
2. For genuinely separated packets with hard or effectively hard cutoffs there is an actual neighborhood exclusion. Let the packets have width \(h\) and angular separation \(\delta\le1\). For a sufficiently large constant \(M_C\), if \(t\delta\ge M_C(\sqrt{h+1}+\log n)\), every isometric frame \(V\) obeys
   \[
     \epsilon(V)+\|V-W\|_{\mathrm{op}}
        \ge \exp[-K_C(\sqrt{h+1}+\log n)],
     \tag{A}
   \]
   where \(W\) is a normalized-coefficient superposition of those packet frames. When \(h=o(n)\), no family assembled this way achieves residual \(e^{-ct}\) or is within distance \(e^{-ct}\) of an exact solution for any fixed \(c>0\). The same conclusion holds for approximations to such sums with exponentially small frame errors.

These claims do not decide existence for encodings covering phase space with overlapping packets or with a different global structure.

## 1. First variation and a detector on an empty cap

For an isometry \(V\), let \(P=VV^*\). The horizontal tangent has \(V^*X=0\). With the real Hilbert–Schmidt metric the adjoint derivative is
\[
DF(V)^*(H_1,H_2,H_3)=2(I-P)\sum_a H_aV\sigma_a .
\tag{1}
\]
Let \(s_{\rm row}(V)=\min_{\|H\|=1}\|DF(V)^*H\|\), including zero if the map has a row dependence. If \(V\) differs by operator norm \(\tau\) from a sum of rotated frames supported on \(0,\ldots,h_i\) in their own axes, the approximate adjoint has rank at most
\[
4\sum_i(h_i+k+1).
\]
Indeed, positive spin ranks through \(k\) are rotation invariant, and a banded spin operator enlarges each individual support by at most \(k\) rows on each side, with no rows below zero. Projection by \(I-P\) cannot increase the dimension. Replacing \(V\) by this sum in (1) changes the map by norm at most \(2\sqrt3\,\tau\). All but the stated number of row singular values are at most \(2\sqrt3\,\tau\).

There is a bound even when this dimension count is inconclusive. Let \(N_\omega\) count excitations in axis \(\omega\), with its ground state at pole \(\omega\). Fix \(0<b<1\) and define the degree-\(k\) Chebyshev polynomial
\[
p_{k,b}(x)=
\frac{T_k((1+b-2x)/(1-b))}
     {T_k((1+b)/(1-b))}.
\]
It has \(p_{k,b}(0)=1\), modulus at most one on \([0,1]\), and modulus at most \(2e^{-k\alpha_b}\) on \([b,1]\), where \(\alpha_b=2\,\operatorname{artanh}\sqrt b\). Set \(A=p_{k,b}(N_\omega/n)\) and remove its scalar component. The resulting operator lies in positive ranks through \(k\), because a polynomial of degree \(k\) in total excitation number is a sum of collective operators through that rank. Its Hilbert–Schmidt norm is at least \((1-2e^{-k\alpha_b})/\sqrt2\), by comparing the entries at \(N=0,n\) even after subtraction of any scalar. The scalar part contributes nothing to (1). Applying this normalized test in one Pauli coordinate gives, when \(k\sqrt b\) is large,
\[
s_{\rm row}(V)\le K\bigl(\|\Pi_{N_\omega\le bn}V\|_{\rm op}+ e^{-2k\sqrt b}\bigr).
\tag{2}
\]
Thus a uniform subexponential right inverse requires that every fixed cap contain subexponentially large frame weight, in the sense that cap projection norms cannot decay like \(e^{-ct}\).

## 2. Separated cap projections

Write \(Q_a(h)=\Pi_{N_a\le h}\), and let \(\theta\) be the angular distance between ground poles \(a,b\). We have
\[
\|Q_a(h)Q_b(s)\|_{\rm op}
   \le 2^{h+s}\exp[-(3n/16)(1-\cos(\theta/2))].
\tag{3}
\]
To see this, insert the two excitation filters \(2^{-N_a}\) and \(2^{-N_b}\) between the projections. The inverses restricted to the projected blocks cost \(2^h\) and \(2^s\). Each filter is a tensor power of one qubit's \(B_j=I-\tfrac12 p_j\), where \(p_j\) is the projection onto its excited state. On one qubit,
\[
\|B_aB_b v\|^2=\|v\|^2-\tfrac34(\|p_bv\|^2+\|p_aB_bv\|^2).
\]
Also \(\|p_av\|^2+\|p_bv\|^2\le2(\|p_aB_bv\|^2+\|p_bv\|^2)\). The least eigenvalue of \(p_a+p_b\) is \(1-\cos(\theta/2)\). Taking the tensor power norm and restricting to the symmetric subspace proves (3).

Among \(r\) poles choose a pole \(\omega\) at angular distance at least \(\arccos(1-1/r)\) from all of them. The union of the \(r\) smaller caps covers at most half the sphere. Since \(1-\cos(\theta/2)\ge1/(4r)\) for these separations, (3) gives
\[
\|Q_\omega(h)Q_{\omega_i}(h)\|\le e^{-c n/r},
\qquad h=\lfloor n/(128r)\rfloor .
\tag{4}
\]
This applies to arbitrary arrangements of the original poles.

## 3. The same exponentially transferred packet has tails on every fixed macroscopic cap scale

In the exponential transfer, \(A_J\) has integral kernel
\[
K_J(x,y)=b_J(x-y)\widehat b_J(-(x+y)/2)
\]
up to fixed Fourier factors. Here \(b_J\) is a convolution of \(J\) uniform densities of radius \(a/J\) and one smooth probability bump of that radius. The transfer proof uses \(J\asymp\sqrt n\) and coarse growing-order word bounds. A sharper bound for lower moment orders follows from the exact characteristic function
\[
|\widehat b_J(\xi)|\le |\operatorname{sinc}(a\xi/J)|^J .
\]
For a fixed \(D\) and \(0\le q\le J/4\), Plancherel gives
\[
\|b_J^{(q)}\|_2\le D J^{1/4}(D\sqrt{J(q+1)})^q .
\tag{5}
\]
For details, substitute \(u=a\xi/J\). On \(|u|\le1\) bound \(|\operatorname{sinc}u|\le e^{-c u^2}\) and integrate \(u^{2q}e^{-2cJu^2}\) on the half-line. On \(|u|\ge1\), use \(|\operatorname{sinc}u|^{2J}\le \rho^J |u|^{-J}\) for a fixed \(\rho<1\). The tail integral is bounded by \(O(\rho^J)\) before rescaling. After rescaling, the extra relative factor \((J/(q+1))^q\) is bounded by \(D^{2q}\rho^{-J/2}\). This follows since \(x\log(1/x)+\tfrac12\log\rho<0\) near \(x=0\), and the remaining \(x=(q+1)/J\le1/3\) form a compact interval bounded away from zero. Absorb the last polynomial prefactor using the unused half of the exponential.

Mixed words of \(q\) coordinate and derivative letters satisfy the same bound after increasing \(D\). Put derivatives to the right and use the bounded support of \(b_J\). Terms with \(l\) commutators have total coefficient at most \(q^{2l}/l!\) and lose \(2l\) letters, so their sum costs at most a bounded \(\exp(O(q/J))\) factor relative to the bound. Fourier transform and the fixed linear change in the kernel cost only a fixed multiplier per letter. By Cauchy–Schwarz in the integral kernel, for a unit input \(f\) and \(1\le m\le J/8\),
\[
\|N^m A_J f\|_2\le D J^{1/2}(D Jm)^m.
\]
The norm tail above level \(h\) is therefore bounded by
\[
 D J^{1/2}\exp[-c\min(J,h/J)]
 \tag{6}
\]
when \(h/J\) is sufficiently large. Choose \(m\) to be the integer part of the minimum of \(J/8\) and \(h/(2DJ)\). The common normalization of the smoothed pair is bounded, and the final finite-spin orthonormalization has a bounded inverse Gram factor, so (6) holds for each transfer packet in its own frame. This tail estimate uses the same \(J\) for all cutoffs and does not modify the exponential transfer.

Now suppose \(V\) is a sum of \(r\) rotated such frames with \(2\times2\) coefficient matrices whose operator norms sum to \(B\). A final polar normalization can be included in those matrices. More generally allow an additional operator-norm approximation error \(\tau\). Equations (4) and (6) bound its frame into the otherwise empty cap. In the regime \(r\le t^{1-\eta}\) for fixed \(\eta>0\), (2) gives constants independent of \(r\) with
\[
s_{\rm row}(V)\ \le\
K\left[\tau+B\bigl(e^{-c n/r}+t^K e^{-c t/r}\bigr)+e^{-c t/\sqrt r}\right].
\tag{7}
\]
For bounded \(r\), subexponential \(B\), and \(\tau\) exponentially small, this excludes a right inverse of size \(e^{o(t)}\). For \(r\) growing and polynomial \(B\), the indicated \(\exp(c t/r)\) lower cost is compatible with a subexponential inverse. No conclusion about the relative residual and inverse exponents is needed for (7).

## 4. Actual neighborhood exclusion for well-separated narrower packets

Let \(W=\sum_{i=1}^r a_iW_i U_i\), where \(W_i\) are isometries supported on \(Q_{\omega_i}(h)\), the \(U_i\) are logical unitaries, and \(\sum_i|a_i|^2=1\). The sum \(W\) need not be exactly isometric. For a frame \(V\), write \(\tau=\|V-W\|_{\rm op}\). Assume \(t\delta\ge M_C(\sqrt{h+1}+\log n)\) and that the distinct packet centers are at distance at least \(\delta\le1\). For \(r=1\) take \(\delta=1\). The sphere packing bound gives \(r=O(\delta^{-2})\) when \(r\ge2\), so \(\log r=O(\log n)\) in this regime.

Pick the greatest coefficient, with \(|a_1|\ge r^{-1/2}\), and filter along its pole with \(A=p_{d,b}(N_{\omega_1}/n)\), where \(d=\lfloor t/2\rfloor\) and \(b=2^{-10}\delta^2\). Set \(a=h/n\). Eventually \(a\le b/4\). For \(0\le x\le a\), let \(\alpha(x)=\operatorname{arcosh}((1+b-2x)/(1-b))\). This is positive, \(\alpha(a)\ge c\delta\), and
\[
\Delta=\alpha(0)-\alpha(a)
   =\int_0^a\frac{dx}{\sqrt{(b-x)(1-x)}}=O(a/\delta).
\]
The filtered principal packet \(Y=a_1 A W_1U_1\) has least singular value at least \((2\sqrt r)^{-1}e^{-d\Delta}\) by the ratio of the two hyperbolic cosines. It is supported on the same first \(h+1\) levels. By (3), the other packets leak into \(Q_{\omega_1}(bn)\) with norm at most \(e^{-c n\delta^2}\). Outside that cap the filter has modulus at most \(2e^{-d\alpha(0)}\), and its operator norm is at most one on the full space. Thus
\[
D_*=\|AV-Y\|\le
 \tau+\sqrt r\bigl(2e^{-d\alpha(0)}+e^{-c n\delta^2}\bigr).
\tag{8}
\]
Relative to the principal packet's least singular value, the two geometric errors in (8) are \(O(r[e^{-c t\delta}+e^{-c n\delta^2+d\Delta}])\).

Detection is stable under this filtering at the reduced radius \(t-d\). For any Hermitian \(H\) of Hilbert–Schmidt norm at most one and ranks through \(2(t-d)\), the test \(A H A\) has ranks through \(2t\) and Hilbert–Schmidt norm at most one. The norm test \(A^2\) has rank at most \(2d\) and Hilbert–Schmidt norm at most \(\sqrt{n+1}\). These rank statements follow by multiplying physical operator spans, or from the degree bound for the number polynomial. With \(G=V^*A^2V\), put \(\lambda=\operatorname{Tr}(V^*AHAV)/\operatorname{Tr}G\), so \(|\lambda|\le1\). The traceless matrix \(V^*AHAV-\lambda G\) has norm at most \(K\sqrt n\,\epsilon(V)\) by the two detection tests. If \(D_*\le s_{\min}(Y)/2\), the isometry \(X=AV G^{-1/2}\) thus has
\[
\epsilon_{t-d}(X)\le K\sqrt n\,r\,e^{2d\Delta}\epsilon(V).
\]
Its projection orthogonal to the span of \(Y\) is at most \(D_*/s_{\min}(AV)\). If this is small, projecting and polar-normalizing \(X\) into that span gives an isometry \(Z\) with \(\|Z-X\|=O(D_*/s_{\min}(AV))\). Changing an isometry by this much changes its projected traceless Paulis in Hilbert–Schmidt norm by the same order.

The supported residual lower bound is \(\epsilon_{t-d}(Z)\ge\exp[-K_C(\sqrt{h+1}+\log n)]\) for \(h\le\eta_C n\) with sufficiently small fixed \(\eta_C\) and \(t-d\asymp t\). It follows directly by comparing the small rotation lower bound in equation (1) of the mesoscopic theorem with its degree-\(2(t-d)\) physical Taylor bound. That lower-bound argument uses only a positive limiting ratio \(n/(t-d)^2\). Combining the three bounds gives
\[
\begin{split}
 e^{-K_C(\sqrt{h+1}+\log n)} \ \le\ K\bigl[
  &\sqrt n\,r\,e^{2d\Delta}\epsilon(V)
    +\sqrt r\,e^{d\Delta}\tau\\
  &+r e^{-c t\delta}+r e^{-c n\delta^2+d\Delta}\bigr].
\end{split}
\tag{9}
\]
If \(D_*/s_{\min}(Y)\) is not small, (8) already forces the \(\tau\) term of this inequality to be bounded below. Under the hypothesis, \(d\Delta=O(h/(t\delta))=O(\sqrt{h+1}/M_C)\). Increase \(M_C\) so that \(a\le b/4\), \(h\le\eta_C n\), and the last two terms in (9) are eventually smaller than half its left side. The geometric terms permit this because \(t\delta\ge M_C(\sqrt{h+1}+\log n)\) and \(n\delta^2\asymp (t\delta)^2\). Absorb the normalization and polynomial factors into the exponent to get (A).

For example, with centers separated at scale \(r^{-1/2}\), the obstruction applies when \(h\le c_C n/r\) for sufficiently small fixed \(c_C\) and \(r=o(n/\log^2 n)\). It excludes a sparse ensemble of independently packed caps even if one hopes to cancel the individual packets' low spin leakage by choosing phases. The filtering retains enough protection to isolate a packet and access its own unavoidable logical signal.

## 5. The remaining exactification problem

A genuine delocalized exponential center with \(s_{\rm row}(V)=e^{-o(t)}\) would suffice at a coefficient where full row rank is possible. Indeed the Grassmann chart \(Z\mapsto(V+Z)(I+Z^*Z)^{-1/2}\), \(V^*Z=0\), has second derivative bounded by an absolute constant on a fixed Frobenius ball. The three projected Pauli maps keep this bound because the spin projections contract in Hilbert–Schmidt norm. Let \(B\) be a right inverse of the derivative, of norm \(s_{\rm row}^{-1}\). In the chart subspace \(Z=By\), the map \(y\mapsto y-F(V(By))\) is a contraction on a ball of radius \(2\|F(V)\|\) once \(O(\|F(V)\|\|B\|^2)<1/2\). An exponentially small residual and a subexponential right inverse meet this condition. The resulting correction has norm \(O(\|F(V)\|\|B\|)\).

The packet obstructions identify why a bounded number of known transfer centers cannot supply this hypothesis and why widely separated thin packets cannot supply even its approximate input. To progress by packet assembly, the effective supports must reach the occupied phase-space scale or have controlled overlap, and the full first variation must detect all remaining low spin directions. No new all-radius exact upper coefficient follows from these arguments.
