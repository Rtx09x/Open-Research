# Independent Hermite contour audit and finite exact construction

The bare binomial grid construction gives leading exact length coefficient **3.65**. The same mechanism at finite parameters gives an exact distance-2001 code on **3,659,829 qubits** for **1,000 arbitrary errors**. This saves **147,980 qubits** against the previously recorded 3,807,809-qubit witness. This is a finite upper bound, with no assertion of optimality.

## Uniform log products in the large-radius proof

Put \(w=(i-M)/M\) and \(y=w^2\). After dividing squared edge magnitudes by the parity barycentric square, the profile is proportional to

\[
F_{M,e}(w^2)=\prod_{j\ge0}\left(1-\frac{w^2}{(1+(1+e+2j)/M)^2}\right)^2
\prod_{v=1}^{g-1}\left(1-\frac{w^2}{(1+v/(gM))^2}\right).
\]

The centered binomial product has paired factors at \(M+1+r\) for every \(r\ge0\). Dividing by the even parity binomial square cancels those at \(M+2+2r\), and dividing by the odd parity square cancels those at \(M+1+2r\). This follows by applying the gamma product to the parity binomial, whose centered arguments are displaced by \((i-M)/2\). The unpaired finite factors are the two falling factorial ladders after cancelling their common \(M+1\) factor.

The scaled infinite-factor log converges uniformly from above on every bounded fixed contour, including its real exterior crossing. To see this, truncate \(u=1+(1+e+2j)/M\) at \(S\). The sum and integral tails on \(u>S\) are \(O(1/S)\) uniformly for bounded \(w\). On \([1,S]\) replace \(f(w,u)=\log|1-w^2/u^2|\) by \(\max(f,\log\eta)\). The clipped Riemann sum converges uniformly at fixed \(\eta\). For \(\Re w\ge0\) one has \(|u+w|\ge u\), hence \(|1-w^2/u^2|\ge |u-w|/S\). The total excess of the clipped integral is at most \(2S\eta\), by integrating \(\log(S\eta/|u-\Re w|)\) where it is positive. Reflection covers the other half. At a product zero the one-sided inequality holds with log value \(-\infty\). On the core \([0,c]\) there is no singularity and convergence is uniform in both directions. The finite ladder log is uniformly two-sided on core and contours, since all these sets avoid \(w=\pm1\).

For the interpolation nodal polynomial \(\Omega\), the distinct nonnegative \(|i-M|/M\) values have step \(2/M\). The simple multiplicities on \([0,c]\) and double ones outside it give limiting log \(\int_0^1\log|u^2-w^2|du-\frac12\int_0^c\log|u^2-w^2|du\). Convergence is uniform two-sided on the contours. It is uniform from above on the core, by clipping \(\log|u-w|\) and \(\log|u+w|\) separately, each with integrated excess at most \(2\eta\). Direct integration gives, with \(J_l=\Re[(l+w)\log(l+w)+(l-w)\log(l-w)]\),

\[
\int_1^\infty\log|1-w^2/u^2|du=-J_1(w),\qquad
\int_0^l\log|u^2-w^2|du=J_l(w)-2l+\pi\Im w
\]

in the closed upper half-plane. The first formula follows by differentiating off the cuts and normalizing at \(w=0\), then taking boundary limits using the same clipping estimate. The resulting potential is the one used in the construction proof. Independently calculationed interval bounds give core maximum below \(-1.03442039\) to displayed precision and contour minimum above \(-1.02900535\) to displayed precision. Their asserted rational margins are \(-1.033\) and \(-1.030\), respectively.

## Finite certificate at 1,000 errors

Use \(M=t=1000\), \(g=1829\), \(d=2t-g=171\) and \(n=2001g\). The population is exactly the alternating binomial array. Use core \(c=173/500\), top height \(13/40\), and positive real contour crossings \(1.01^2\) and \(1.03^2\) under the map \(w\mapsto w^2\). The common split is \(1.02^2\). The nodal polynomial degrees are 828 and 827, exactly the two allowed parity degrees. For the actual finite products the interval calculation verifies on both parities

\[
\sup_{0\le w\le c}\log|\Omega(w^2)/F_{M,e}(w^2)|<-1044,\qquad
\sup_{\text{both contours}}\log|F_{M,e}(w^2)/\Omega(w^2)|<1036.5.
\]

For the infinite product use the exact ratio \([\Gamma(A)^2/(\Gamma(A+Mw/2)\Gamma(A-Mw/2))]^2\), with \(A=(M+1+e)/2\). On each vertical contour, reflection at the second gamma factor replaces its reciprocal by \(\Gamma(1-B)\sin(\pi B)/\pi\), where \(B=A-Mw/2\). The inequality \(|\sin(\pi B)|\le e^{\pi|\Im B|}\) gives a usable upper bound even when the factor is zero. On the real core each finite ladder factor is at least \(1-w^2\). On the contours its modulus is at most the larger of \(|1-w^2|\) and \(|(1+1/M)^2-w^2|\), by convexity of the modulus and by dropping its denominator of size at least one. The checker evaluates the exact finite \(\Omega\) factors with outward-rounded balls and adaptively bisects until all intervals satisfy the rational ceilings.

The contour length in \(y\) is less than \((12/5)(2\cdot1.03+2b)\), since \(|2w|<12/5\). For the real target interval paired with each contour, factor \(|w^2-y|=|w-\sqrt y|\,|w+\sqrt y|\). This gives distance at least \(b^2\) on the top and \(L|L-1.02|\) on its right, and symmetry covers its left. These explicit constants bound the Cauchy prefactor. The resulting remainder relative to \(\Omega\) is less than one quarter of the chosen lift below. The core error plus lift stays less than \(F\) in magnitude. Beyond the core \(\Omega\ge0\). There the lift dominates the remainder, including outside the smaller contour. In the only possible negative real strip of \(F\), the finite factors obey \(|F|\le(3/M)^{g-1}\), whereas \(\Omega\ge(2/(gM))^2 e^{-2M}\) from arithmetic node distances. The finite scalar comparisons in the verifier show that these negative values are dominated too.

## Exact algebraic reconstruction

For parity zero the value and required derivative data of \(F\) at its interpolation nodes are rational. For parity one use the scaled function \(\pi^2F\) to make those data rational. In fact, at such a node \(Mw=|i-M|\) is an integer, both \(A\pm Mw/2\) are positive half-integers, and \(\Gamma(k+1/2)=\sqrt\pi(2k)!/(4^k k!)\). Thus the common \(\pi\)-power is the only nonrational factor in the values. For nonzero \(w\), the logarithmic derivative of the infinite part with respect to \(y=w^2\) is

\[
-\frac{M}{2w}\sum_{j=0}^{Mw-1}\frac1{A-Mw/2+j}.
\]

This follows from the digamma recurrence and is rational. The finite factors have rational derivatives as well. The node \(w=0\) is simple, so its derivative is unnecessary.

Form the Hermite interpolant of these rational data on each parity and add \(2^{1505}\Omega\) in parity zero and \(2^{1508}\Omega\) in parity one. The verifier checks these exact powers of two after accounting for the \(\pi^2\) rescaling. The resulting polynomials are real rational and nonnegative on the whole half-line. Composing with \(y=w^2\) and splitting conjugate roots gives exact complex factors of degrees 828 and 827. Restore the physical normalization by comparing squared magnitudes at any one node, multiply by the signed parity barycentric weights, and lift the two edge phase lists along the grid path. This yields exact angular cancellation. The alternating binomial populations cancel the diagonal tests through 2000 and fail at 2001 by the first nonzero finite difference. The code therefore has exact distance 2001.
