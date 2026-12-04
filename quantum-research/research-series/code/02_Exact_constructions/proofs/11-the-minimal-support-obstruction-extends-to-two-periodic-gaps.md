# The minimal-support obstruction extends to two-periodic gaps

Consider a permutation-symmetric logical qubit correcting \(t\) errors on exactly \(2t+2\) occupied Dicke rows
\[
w_{2j}=b_0+jH,\qquad w_{2j+1}=b_0+jH+a,
\qquad j=0,\ldots,t,\qquad H=a+b,
\]
where \(a,b\) are positive integer gaps and \(b_0\ge0\). The length is \(n=b_0+tH+a+a_0\), with arbitrary final padding \(a_0\ge0\). The logical amplitudes are unconstrained. Every viable family satisfies
\[
\liminf_{t\to\infty} n/t^2 \ge \sqrt{251}/5 .
\]
In particular unequal alternating gaps cannot evade the known evenly spaced obstruction.

## Exact barycentric masses and curvature

Minimal-support diagonal rigidity fixes the normalized row populations up to common scale as \(p_i=|V'(w_i)|^{-1}\), where \(V(X)=\prod_i(X-w_i)\). The two logical supports alternate in a suitable basis. Put \(\alpha=a/H\in(0,1)\). Apart from a positive factor common to the rows, the reciprocals of the even and odd populations at index \(j\) are
\[
D_\mp(j)=
\Gamma(j+1)\Gamma(t-j+1)\,
\Gamma(j+1\mp\alpha)\Gamma(t-j+1\pm\alpha).
\]
The factor omitted here from the derivative values is \(H^{2t+1}/[\Gamma(\alpha)\Gamma(1-\alpha)]\). For example the distances from \(jH\) to the odd rows contribute \(\prod_{\ell=0}^{t}|j-\ell-\alpha|\) after scaling by \(H\). Splitting that product at \(\ell=j\) gives the even formula, and the odd formula reverses the two shifts.

Extend the populations positively to real \(j\in[0,t]\) with these Gamma products. For either population, the four trigamma terms in \(-\partial_j^2\log p\) have positive arguments with mean \((t+2)/2\). Convexity of \(\psi_1\), and \(\psi_1(x)=\sum_{\ell\ge0}(x+\ell)^{-2}\ge1/x\), give
\[
-\partial_j^2\log p \ \ge\ 8/(t+2).
\]
This estimate is uniform in \(\alpha\). It applies to the half sum of log populations on a gap-\(a\) edge, and to the half sum on a gap-\(b\) edge where the even population is evaluated at \(j+1\) and \(j\in[0,t-1]\).

Set \(s=\min(a,b)\), and use the orientation with gap \(s\), choosing either orientation if the gaps coincide. Its lower weights are \(x_j=x_0+jH\) on an interval of \(t\) or \(t+1\) nodes. The physical coefficient for each edge is
\[
W_j=\sqrt{p_i p_{i+1}(n-x_j)_s(x_j+s)_s}
\]
up to common normalization. Here \((x)_s\) is a falling factorial and \(i\) is the corresponding lower row index. Each paired log-factor derivative contributes
\[
\tfrac12 H^2\left[(n-x_j-\ell)^{-2}+(x_j+s-\ell)^{-2}\right]
\ge \frac{4H^2}{(n+s)^2},\qquad 0\le\ell<s,
\]
to the negative second derivative. The arguments are positive on the same real interval as the edge populations. In total
\[
-\partial_j^2\log W_j\ge 2K,\qquad
K=\frac4{t+2}+\frac{2H^2s}{(n+s)^2}.
\]

## Phase concentration and the asymptotic bound

The chosen gap \(s\) occurs only on adjacent rows, as every gap is at least \(s>0\). If it is detectable, the Vandermonde moment count needs at least \(2t-s+2\) edges in its orientation, while there are at most \(t+1\). Thus viability requires \(s>t\). The branch \(s>2t\) already has asymptotic coefficient at least four. Otherwise the necessary phase equations kill every polynomial of degree at most \(d=2t-s\) in \(j\).

Choose an integer mode \(j_0\) of the edge weights on this orientation. The first outward difference of \(\log W\) is nonpositive and each successive difference decreases by at least \(2K\). Consequently
\[
\log(W_{j_0+j}/W_{j_0})\le-K|j|(|j|-1).
\]
For \(r=\lfloor d/2\rfloor\), test the phase equations with the degree-\(2r\) polynomial \(\prod_{\ell=1}^r(1-j^2/\ell^2)\) about the mode. The prior entropy estimate bounds its absolute value at \(|j|>r\) by \(\exp((149/100)j^2/r)\). Hence with \(\delta=Kr\,r/(r+1)-149/100>0\), the necessary inequality is \(1\le t e^{-r\delta}\).

Suppose along a viable subsequence \(n/t^2\to C<\sqrt{251}/5\). Pass to limits \(s/t\to u\) and \(H/t\to h\). The span gives \(1\le u\le h/2\le C/2\), so \(C\ge2\) and \(r/t\to(2-u)/2>0\). The limiting decay exponent obeys
\[
\lim Kr\,\frac r{r+1}
=2(2-u)\left(1+\frac{h^2u}{2C^2}\right)
\ge F_C(u),\qquad
F_C(u)=2(2-u)\left(1+\frac{2u^3}{C^2}\right).
\]
Since \(u^2(3-2u)\le1\) for \(u\ge0\), the derivative of \(F_C\) is nonpositive when \(C\ge2\). Thus \(F_C(u)\ge F_C(C/2)=4-C^2/4>149/100\). This keeps \(\delta\) positively bounded below while \(r\) grows linearly, a contradiction.

If the padding is \(o(t^2)\), then \(n/(tH)\to1\), since \(a\le H\) and \(H>2t\). Along any subsequence with \(s/t\to u<2\), the actual exponent therefore simplifies to \(4-u^2\), whether or not \(H/t\) stays bounded. Thus even the smaller of the two gaps has \(\liminf s/t\ge\sqrt{251}/10\).

The same estimates exclude \(n\le3t^2\) for \(t\ge180\) in this class. For \(1<u=s/t\le3/2\), let \(S=K/4\). Then \(tS\ge1+2u^3/9-11/(4t)\) by \(H\ge2s\) and \(n\le3t^2\). Using \(r^2/(r+1)\ge(2-u)t/2-2\) gives \(K r^2/(r+1)\ge F_3(u)-39/(2t)\ge7/4-39/(2t)\). At \(t\ge180\) this makes \(\delta>1/7\), and \(t\exp(-t/28+1/7)<1\).

An exact rational check verified 900 barycentric derivative values against direct products for \(t=1,\ldots,12\) with equal and unequal gaps, including the gap ratios \(1:50\) and \(50:1\). It also checked the finite decay margin at \(t=180\).
