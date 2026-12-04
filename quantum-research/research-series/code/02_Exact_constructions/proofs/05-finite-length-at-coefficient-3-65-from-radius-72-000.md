# Finite length at coefficient 3.65 from radius 72,000

For every integer \(t\ge72{,}000\) the minimal alternating binomial grid gives an exact symmetric code of length
\[
 n=(2t+1)g\ \le\ (73/20)t^2,\qquad
 g=\text{largest odd integer at most }(73/40)(t-\tfrac12).
\]
For the original rounding to the largest odd integer at most \((73/40)t\), the same construction already works for **every \(t\ge70{,}000\)**, giving \(n\le(73/20)t^2+(73/40)t\). These are explicit sufficient onsets. The proof does not test individual radii or require that any smaller radius fail.

We use the notation and the analytic interpolation identities of the Hermite contour proof. The bound on the two-grid finite discrepancies below replaces all its limiting steps. Put \(M=t,\ a=73/40,\ c=1751/5000,\ b=13/40\) and \(\lambda=\exp(1.0315M)\). Let \(k=4\) in the sharper finite length prescription and \(k=3\) for the original rounding. In both cases
\[
 0<aM-(g-1)< k,\qquad g\le aM.
\]
In the first prescription \(n\le a(2M+1)(M-\tfrac12)<2aM^2\).

For either parity \(e\), the nonnegative representatives \(u=|i-M|/M\) have mesh \(2/M\) and first point zero or \(1/M\). There are at most \((M+2-e)/2\) representatives, of which at least \((cM-1)/2\) are at most \(c\). Hence \(\deg\Omega\le(1-c/2)M+5/2-e\). The allowed degree \(s_e=g-M-e-1\) is greater than \((a-1)M-k-e\). Their slope difference is \(1/10000\), so \(M/10000\ge5/2+k\) suffices in either branch.

## Nodal product

Write \(V(w)=\int_0^1\log|u^2-w^2|\,du-\tfrac12\int_0^c\log|u^2-w^2|\,du\). On each piece \([0,c]\) and \((c,1]\), the count of nodes through any point differs from the length traversed times \(M/2\) by at most one, including either endpoint convention just specified. Integration by parts for the discrepancy measure bounds the unnormalized quadrature error in a continuous piecewise absolutely continuous \(f\) by \(\sup|f|+\operatorname{Var}(f)\) per piece. The multiplicities are one and two respectively, so a common bound is multiplied by three.

For \(0\le w\le c\), clip each \(\log|u-w|\) and \(\log|u+w|\) from below at \(-\log M\). The clipped sum has absolute value at most \(2\log(2M)\). Its variation is at most \(3\log(2M)\), since the first distance decreases then increases, and the second increases. The positive excess in the continuum integral, multiplied by \(M\), is at most four: each clipped log has Lebesgue integral excess at most \(2/M\), and the continuum density of the nodal product is at most one. The discrete unclipped log can only be smaller. Therefore
\[
 \log|\Omega(w^2)|-MV(w)\le15\log(2M)+4 .
\]
The assertion at an exact root is immediate.

On either contour we may take \(\Re w\ge0\) by symmetry. Each distance \(|u\pm w|\) lies between \(1/100\) and 3 on the paths for \(0\le u\le1\). The absolute value of their summed log is at most \(2\log 100\), and its variation at most \(3\log 300\); \(|u+w|\) is monotone and \(|u-w|\) has at most one turn. Consequently on the two contours
\[
 \left|\log|\Omega(w^2)|-MV(w)\right|
 \le 3(2\log100+3\log300)<80 .
\]

## Both physical products

Use \(f_w(u)=\log|1-w^2/u^2|\). The infinite-product log in the exact parity formula is \(2\sum_{j\ge0}f_w(1+(1+e+2j)/M)\). Each sample lies in its successive cell of length \(2/M\) in \([1,\infty)\). Its deviation from \(M\int_1^\infty f_w(u)\,du\) is at most twice the total variation whenever that variation is finite. On the real core \(f_w\) increases from \(\log(1-w^2)\) to zero, giving error below one. Each finite-ladder term is at least \(f_w(1)\) there and \(g-1\le aM\). Since \(f_w(1)\le0\), the finite ladder log is bounded below by \(aM f_w(1)\). Writing \(D=V-U\) for the comparison potential from the main proof gives the full core error bound
\[
 \log|\Omega(w^2)/F(w^2)|\le MD(w)+15\log(2M)+6.
 \tag{1}
\]

On the contours, decompose \(f_w(u)=\log|u-w|+\log|u+w|-2\log u\) and clip only the first log from below at \(-\log M\). The clipping can increase the integral by at most \(2/M\), since \(|u-w|\ge|u-\Re w|\). On \([1,3]\) the variation of that term is at most \(2\log(5M)\); the monotone second term has variation at most \(\log5\), and the third at most \(2\log3\). On \([3,\infty)\) there is no clipping, \(|w|^2<6/5\), and
\[
 |f'_w(u)|\le \frac{2|w|^2}{u(u^2-|w|^2)}\le 3/u^3.
\]
The tail contributes at most \(1/6\) to the variation. All told the clipped variation is bounded by \(2\log(5M)+5\). Applying the cell estimate to the clipped function, the unnormalized upper error of the infinite product is at most \(4\log(5M)+12\). A contour zero of the original untruncated product only lowers its log.

The finite-ladder log is \(\sum_{v=1}^{g-1} f_w(1+v/(gM))\). Along a vertical contour segment \(|w|\ge1.01>1+1/M\), so \(f_w\) is nonincreasing throughout the short ladder:
\[
 f'_w(u)=\Re\frac{2w^2}{u(u^2-w^2)}\le0
 \quad\text{whenever }|w|\ge u.
\]
Indeed \(u^2\Re(w^2)-|w|^4\le0\) after rationalizing the denominator. Along the horizontal segment \(|u-w|\ge b,\ |u+w|\ge1\), so \(|f'_w(u)|\le2|w|^2/b<8\). The positive drift from all the offsets is bounded by \(8\sum_{v=1}^{g-1}v/(gM)=4(g-1)/M<8\). Finally \(|f_w(1)|<4\) on both contours. On a vertical segment \(|1-w^2|\ge 1.01^2-1>1/50\), and on a horizontal segment the lower bound \(b\) suffices; the upper bound is at most \(1+6/5\). Replacing \(g-1\) by \(aM\) costs at most \(4k\). Combining all contributions gives
\[
 \log|F(w^2)/\Omega(w^2)|
 \le -MD(w)+100+4k+4\log(5M)
 \tag{2}
\]
throughout both contours.

## Explicit positivity for every larger radius

The interval certificate gives \(D<-1.0344\) on the core and \(D>-1.0291\) on the contours. To bound the interior Hermite remainder on \(0\le y\le1.02^2\) use the larger contour; to bound the exterior interpolant on \(y\ge1.02^2\) use the smaller. For either path \(|w^2-y|=|w-\sqrt y||w+\sqrt y|\) is at least \(0.02\). This follows on the vertical edges from \(|L^2-y|\), and on the horizontal edge from \(b^2\). The length of either squared contour is at most \(2\sqrt{6/5}(2\cdot1.03+2b)<6\). The multiplier in the Cauchy estimate is therefore less than 60.

For \(M\ge70{,}000,\ k=3\), or \(M\ge72{,}000,\ k=4\), one has
\[
 \begin{aligned}
 0.0029M &>15\log(2M)+6+\log2,\\
 0.0024M &>100+4k+4\log(5M)+\log120 .
 \end{aligned}
 \tag{3}
\]
The differences are strictly increasing throughout both ranges. The finite calculation verifies (3) at their respective left endpoints and verifies the derivative inequalities. From (2) and the second inequality in (3), the contour integral coefficient is smaller than \(\lambda/2\). On the real core (1) and the first inequality give \(2\lambda|\Omega|/F<1\). These two facts yield positivity of \(H+\lambda\Omega\) on the core, on the remaining occupied interval, on the exterior range, and wherever \(F\ge0\) in their overlap, by the formulas in the main proof.

The only remaining points have \(1<y<(1+1/M)^2\) with \(F<0\). There \(|F|\le(3/M)^{g-1}<e^{-4M}\) and \(\Omega\ge(2/(gM))^2 e^{-2M}\ge M^{-4}e^{-2M}>e^{-4M}\). Here \(g-1\ge M,\ g\le2M,\ 2M>4\log M\) in both ranges. Finally \(\lambda/2>1\), so the positive correction dominates even there. This finishes the entire finite assertion.

## Finite onset of the sharper 3.6472 parameters

The same bounds also give \(n\le 3.6472t^2\) for every \(t\ge21{,}000{,}000\). Take \(a=1.8236,\ c=0.352805,\ b=0.322\) from the independent sharper contour certificate, retaining the two real crossings, and use the finite-length rounding with \(k=4\). The uniform constants (1) and (2) continue to apply: \(c<0.36\) keeps the core infinite-product discrepancy below one, and \(|w|^2<6/5,\ 2|w|^2/b<8\) still hold on the contours. The sharper interval calculation gives core upper \(-1.026380\) and contour lower \(-1.026357\). Choose \(\log\lambda/M=1.0263663\). The two linear margins replacing 0.0029 and 0.0024 in (3) are respectively 0.0000137 and 0.0000093. At the stated onset they clear (3) by more than 17.70 and 0.63 in natural log units. The degree slope slack is 0.0000025. The same calculation verifies the geometric constants, sharp contour bounds, degree count, finite inequalities and monotonicity. This threshold likewise claims no optimality.

## Three extra interpolation points at every radius from 32 million

For every integer $M=t\ge32{,}000{,}000$ there is an exact symmetric code with $n\le3.647t^2$. Use the three additional points and rates, $a=1.8235$, the largest odd $g\le a(M-1/2)$, and $\log\lambda/M=1.0261525$. Write $z_j=w_j^2$, $b_j=2\lfloor r_j M/2\rfloor$ and $\eta=10^{-8}$. On the core use $\ell_j(x)=\log\max(\eta,|x^2-z_j|)$. The sharp interval calculation proves the same core ceiling $-1.026165$ even with the three logs clipped in this way. The contour floor remains $-1.026145$.

Each $\ell_j$ is nonpositive on the core. Therefore $b_j\log|x^2-z_j|\le M r_j\ell_j+2|\log\eta|$, interpreting the zero-multiplicity factor as one. The entire additional discrepancy in (1) is at most $6|\log\eta|$. On the horizontal contour $|w^2-z_j|\ge b^2$, by factoring $w^2-z_j$. On a vertical edge the real crossing gives the lower bound $L^2-z_j$ by the same factorization. Everywhere on both contours the modulus is between $e^{-3}$ and $e^3$. The additional discrepancy in (2) is at most 18. Hence the modified core and contour inequalities are
\[
 .0000125 M>15\log(2M)+6+6|\log\eta|+\log2,\qquad
 .0000075 M>116+4\log(5M)+18+\log120.
\]
The calculation verifies them at 32 million with margins greater than 13.16 and 25.64, and verifies their monotonicity. Its same degree calculation now subtracts $\sum r_j$ from the available slack, leaving 0.000041 per unit $M$. On the possibly negative strip $y>1$, the extra product is at least $(1-c^2)^{M\sum r_j}>e^{-M}$. The full nodal product there exceeds $M^{-4}e^{-3M}>e^{-4M}$, which dominates the negative data as in the first proof. These checks establish positivity everywhere and include the finite rounding in the physical length.
