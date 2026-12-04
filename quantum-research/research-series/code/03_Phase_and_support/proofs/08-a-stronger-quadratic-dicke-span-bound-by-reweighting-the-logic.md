# A stronger quadratic Dicke-span bound by reweighting the logical plane

For every sequence of exact symmetric logical qubits correcting \(t\to\infty\) arbitrary errors, in every sequence of collective axes, the joint occupied Dicke width \(h\) obeys
\[
                         \liminf h/t^2>0.58797 .
\]
Here the width is the largest occupied weight minus the smallest. There is no bound on the total physical length. The unweighted transfer gives the independent weaker coefficient \(0.47433699\). The improvement uses a positive diagonal rescaling before orthonormalizing the logical plane in a shorter spin.

## A common analytic weight for all error shifts

Let the plane be supported in \([L,L+h]\) in the source spin of length \(n\). Place a copy of this interval in the target spin of length \(M\), \(h<M\le n\), using the endpoint-matching rule in the unweighted proof. Denote the source margins by \(L,U=n-L-h\) and the target margins by \(L',U'\). Each target margin is at most its source counterpart. If a side is unmatched, its target margin is at least \(\lfloor(M-h)/2\rfloor\).

Write \(D=(M-2)/2\) and use the same coordinate \(z=(w-L-h/2)/D\) for every shift. In a pair of corresponding margins \((l',l)\), define \(a'=l'+h/2\) and \(a=l+h/2\). For an unmatched side these are both greater than \(D\). The normalized unshifted quotient is \((1\pm Dz/a')/(1\pm Dz/a)\), with plus on the left and minus on the right. On a matched side use the identically-one quotient even if either constant is zero. Let \(B(z)\) be the product of the two quotients. It has value one at zero and is positive on the occupied real interval when \(h/(M-2)<1\).

Fix \(0<H<\theta<1\) and use the construction when \(h/(M-2)\le H\). On \(|z|\le\theta\),
\[
                 1-\theta\le |B(z)|\le1+\theta.
\tag{1}
\]
On the real occupied interval the bounds improve to \(1-H\le B(z)\le1+H\). To verify (1), each factor has parameters \(0\le\mu\le\lambda<1\) in \((1\pm\lambda z)/(1\pm\mu z)\). Write \(z=r e^{i\phi}\), taking \(\cos\phi\ge0\) after interchanging the two signs if necessary. The plus factor has modulus between one and \(|1+z|\). For the minus sign the function \(j(b)=|1-bz|\) is convex on \([0,\lambda]\), so \(j(\mu)\le\max(1,j(\lambda))\). Thus the minus ratio is at least \(1-r\). If \(\cos\phi>r\), this function decreases throughout \([0,1]\), giving an upper bound of one for the minus ratio. Otherwise its minimum is \(|\sin\phi|\), and it decreases before this minimum and increases afterwards. The ratio is at most \(\max(1,|1-z|/|\sin\phi|)\). In that case
\[
 |1-z^2|^2/\sin^2\phi
 = (1-r^2)^2/\sin^2\phi+4r^2
 \le 1+3r^2\le(1+r)^2.
\]
Combining the two factors proves (1). This argument allows the two parameter pairs to differ and either factor to be identically one.

Use a target detection cutoff \(Q=2t'\), with \(t'=\lfloor pt\rfloor\) and \(0<p<1\). We will take \(M=\Theta(t^2)\). Choose \(0<v<1\), set \(u=vQ\) and rescale each logical row on the interval by the **same** positive weight
\[
                          D_w=B(z_w)^{-u/4}.
\]
This need not be uniformly bounded as \(t\) grows. No lower bound on the norm of a rescaled word is needed.

For shift \(0\le q\le Q\), let \(R_q(w)\) be the target/source ladder ratio. At shift zero take \(R_0=1\). At positive shift the ratio squared is the product in the unweighted proof. Normalize it at \(w_c=L+h/2\), defining its positive real value there by the uncancelled factors even when this center is outside the interval of admissible starts for the pair. Matched factors are canceled first. Every uncancelled root has distance at least \(D-q\) from the center; the ratio is positive there eventually since \(q=o(M)\). For all valid start pairs the effective ratio now is \(K_q(w)=D_w D_{w+q}R_q(w)\). It has a zero-free analytic extension to \(|z|\le\theta\), and uniformly there
\[
 \log\frac{K_q(w)}{R_q(w_c)}
      = \frac{q-u}{2}\log B(z)+O((q^2+u q)/M).
\tag{2}
\]
Use the log branches real at the center. For each normalized affine factor, its constant \(a'\) or \(a\) is replaced by \(a+j\) on the left, or by \(a-q+j\) on the right, \(1\le j\le q\). The change of the normalized slope is bounded by \(O(q/M)\), because the uncancelled constants exceed \(D\). The arguments of all these logarithms remain in a fixed disk around one of radius less than one. Hence the corresponding logarithms differ from the unshifted versions by \(O(q/M)\) each. Summing and taking the square root gives the \(O(q^2/M)\) error. Further, \(\log B(z+q/D)-\log B(z)=O(q/M)\), since the derivative is uniformly bounded on a slightly larger fixed disk. Multiplying by \(-u/4\) gives the second error term. At \(q=0\), (2) reads exactly \(\log K_0=-(u/2)\log B\); this test will control the logical Gram matrix.

## Chebyshev approximation and the Gram matrix

Choose \(R>1\) with \(H(R+R^{-1})/2<\theta\). On the Bernstein ellipse for \([-H,H]\) the real part bounds from (1)–(2) give a degree-\(m\) real polynomial approximating \(K_q\) to uniform relative error on the occupied start pairs of at most
\[
 C R^{-m}
 \max\left\{
 \left(\frac{1+\theta}{1-H}\right)^{(1-v)Q/2},
 \left(\frac{1+H}{1-\theta}\right)^{vQ/2}
 \right\}.
\tag{3}
\]
In obtaining this bound first divide by \(R_q(w_c)\), approximate by truncating the Chebyshev series, and restore this common constant. When \(q\ge u\), the modulus above on the ellipse is bounded using \(1+\theta\) and the lower real value using \(1-H\). For \(q<u\), the exponent is negative, so use \(1-\theta\) and \(1+H\) in the opposite roles. The error in (2) is bounded by a constant depending only on the fixed parameters and the lower bound for \(M/t^2\), so it changes (3) only by a constant factor. There is no use of a complex lower bound up to the unit circle.

Set \(m=2(t-t')\). If
\[
 2(1-p)\log R>
 p\max\left\{(1-v)\log[(1+\theta)/(1-H)],
              v\log[(1+H)/(1-\theta)]\right\},
\tag{4}
\]
the bound (3) is \(\epsilon=O(e^{-ct})\) uniformly in the shift. For a target tensor in a single shift of Hilbert–Schmidt norm one and spin rank at most \(Q\), its entries are the target ladder times a polynomial of degree at most \(Q-q\). Multiply the translated polynomial by the approximation just obtained. Its degree is at most \(2t-q\), so the resulting parent test is exactly detectable through rank \(2t\). Adjoint tests cover negative shifts. This construction includes the identity, where the diagonal entries are all one and no Hilbert–Schmidt normalization is needed.

Let \(F\) be the translated, rescaled frame and \(G=F^*F>0\). For a target single-shift operator \(T\) with entries of absolute value at most one, the approximation and exact parent detection give a scalar \(\lambda_T\) such that
\[
 |a^*(F^*TF-\lambda_T I)b|
       \le \epsilon\sqrt{a^*Ga}\sqrt{b^*Gb}.
\tag{5}
\]
Indeed the entrywise error on each occupied pair is at most \(\epsilon D_wD_{w+q}\). Cauchy–Schwarz on the shifted sequences of amplitudes gives (5), also for holes and for non-Hermitian tensors. With \(T=I\) the parent polynomial is real, so its scalar \(\lambda_I\) is real. Equation (5) gives
\((1-\epsilon)G\le\lambda_I I\le(1+\epsilon)G\), in particular \(\lambda_I>0\) and \(\|\lambda_I G^{-1}-I\|\le\epsilon\). For arbitrary \(T\) as above with \(\|T\|\le1\), put \(U=FG^{-1/2}\). Then \(\|U^*TU-\lambda_TG^{-1}\|\le\epsilon\), and \(|\lambda_T|/\lambda_I\le(1+\epsilon)/(1-\epsilon)\) follows by bounding the normalized compression by one. Thus \(U^*TU\) is within \(O(\epsilon)\) of \((\lambda_T/\lambda_I)I\), uniformly in \(T\). Exponentially large or small absolute weights in \(F\) cancel in this argument. Summing over a Hilbert–Schmidt orthonormal single-shift basis of the low-rank target tests costs at most a factor \(O(t)\) in the total Pauli residual.

## Certified coefficient

As in the unweighted transfer, (4) and the ellipse inequality imply
\[
                    \liminf h/t^2\ge H p^2 C_{\rm ap},
 \qquad C_{\rm ap}=16/g_*^2\ge4/1.813801.
\]
If a subsequence had a smaller span ratio, choose fixed \(C<C_{\rm ap}\) with \(Cp^2H\) strictly above it, and take \(M=\lfloor C(t')^2\rfloor\). The strict span slack ensures \(h/(M-2)\le H\); the original exact length has asymptotic lower coefficient at least \(C_{\rm ap}\), so \(M\le n\). The transported encoding with exponentially small residual contradicts the planar necessary condition at ratio \(C\).

One rational choice is \((H,\theta,p,v,R)=(0.52604,0.86412,0.711923,0.36151,2.94592)\). The standard-library checker encloses logarithms by the positive series for \(2\operatorname{atanh}[(x-1)/(x+1)]\). It verifies both strict margins in (4), the ellipse size, and the exact rational comparison \(4Hp^2/1.813801>0.58797\). The coefficient is certified without any optimality assertion.
