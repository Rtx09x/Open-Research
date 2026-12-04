# Clipping the one-band density with conjugate roots

There are exact permutation-invariant codes correcting $t$ arbitrary errors for all sufficiently large integers $t$, with leading length coefficient strictly below $3.79311$. The argument combines a regular one-band equilibrium, finite positive population polynomials, and the uniform phase-leverage test. The construction uses a fixed finite set of root positions and multiplicity rates, with the choices justified by strict inequalities and convergence. It gives no numerical onset radius.

## The target density and length

Fix $A=149/500$, $h=\sqrt{1-A^2}$ and $c=24999999/100000000<1/4$. Set
$$
u_0(x)=2\operatorname{atanh}x+\frac{2h^2x}{1-x^2},\qquad
\rho_0(x)=\frac2\pi\left(\arctan\frac{\sqrt{A^2-x^2}}h+
                    \frac{h\sqrt{A^2-x^2}}{1-x^2}\right),\quad |x|\le A .
$$
Extend $\rho_0$ by zero. This is the unmodified one-band density with mass $2A^2$. It is even and strictly decreasing on $(0,A)$. Define the even, nonnegative Lipschitz function
$$
\eta(x)=(\rho_0(x)-c)_+,\qquad \beta=\frac12\int\eta(x)\,dx.
$$
The clipped density $\rho_*=\rho_0-\eta$ has mass $\gamma_0=2A^2-2\beta$ and strict cap $\rho_*\le c$. The support of $\eta$ is contained in $[-6/25,6/25]$, strictly inside $[-A,A]$.

Use $\Phi(s)=\frac2\pi[s\arctan(Y/h)+A^2\arctan(hs/Y)]$ with $Y=\sqrt{A^2-s^2}$. Direct differentiation gives $\Phi'(s)=\rho_0(s)$. Thus if $s_*$ is the unique positive root of $\rho_0(s)=c$, then $\beta=\Phi(s_*)-cs_*$. An outward-rounded bisection certifies $\beta<1/50$ and
$$
\frac{4h^2}{(1-\beta)^2}<\frac{379311}{100000}=3.79311.
$$
The coefficient is approximately $3.793109705599493$. This calculation uses a closed antiderivative, so no numerical quadrature is needed.

## Moving the roots off the real line

For fixed $\varepsilon>0$, a continuum of conjugate roots gives the analytic half-slope
$$
u_\varepsilon(x)=u_0(x)-\int
     \frac{x-s}{(x-s)^2+\varepsilon^2}\eta(s)\,ds.
\tag{1}
$$
Fix a trial half-width $B$ near $A$ and write $Y_B(x)=\sqrt{B^2-x^2}$ on its band. In the divided-difference formula of the transfer lemma, the change of prefactor for this field is
$$
F_{B,\varepsilon}(x)-F_{B,0}^{\rm raw}(x)=
-\int\eta(s)\operatorname{Re}
       \frac{1}{(x-s-i\varepsilon)\sqrt{(s+i\varepsilon)^2-B^2}}\,ds
\tag{2}
$$
for every real $x\in[-L,L]$, with the branch of the square root asymptotic to its argument. The change in mass is
$$
m_\varepsilon(B)-m_0(B)=
-\int\eta(s)\left[1-\operatorname{Re}
       \frac{s+i\varepsilon}{\sqrt{(s+i\varepsilon)^2-B^2}}\right]ds.
\tag{3}
$$
To see both identities, treat one rational term $a/(x-z)$ in the half-slope. Its divided difference integrates to $a/[(x-z)\sqrt{z^2-B^2}]$, and its mass is $a[1-z/\sqrt{z^2-B^2}]$. Combining conjugate pairs gives (2)–(3).

Uniformly for $B$ in a fixed small neighborhood of $A$ and $s$ in the root support,
$$
\frac1{\sqrt{(s+i\varepsilon)^2-B^2}}
   =-\frac{i}{Y_B(s)}+O(\varepsilon).
$$
The error and its $B$ derivative are uniform, since all the poles stay a positive distance from the band edges. Equation (3) is therefore $-2\beta+O(\varepsilon)$, with derivative $O(\varepsilon)$ for its correction to the raw mass. The raw mass is increasing with positive derivative at $A$. Hence there is a width $B_\varepsilon=A+O(\varepsilon)$ for which the mass is exactly $\gamma_0$.

With $P_\varepsilon(v)=\varepsilon/[\pi(v^2+\varepsilon^2)]$, the change to the density for a fixed trial $B$ is
$$
-\;Y_B(x)\biglP_\varepsilon*(\eta/Y_B)\bigr
       +O\bigl(\varepsilon\log(1/\varepsilon)\bigr),\qquad |x|\le B.
\tag{4}
$$
Extend $\eta/Y_B$ by zero beyond its compact support. The error bound in (4) uses the uniform integral bound for $|x-s-i\varepsilon|^{-1}$. Since $\eta/Y_B$ is uniformly Lipschitz for $B$ near $A$, the Poisson convolution differs from it uniformly by $O(\varepsilon\log(1/\varepsilon))$. This follows by integrating the Lipschitz bound against $P_\varepsilon$ on distances up to one and using boundedness on the tail. It includes the corners where the clipping begins and ends. Thus at the moving width $B_\varepsilon$ the density, extended by zero beyond its band, converges uniformly to $\rho_*$. The raw densities similarly converge uniformly by their explicit formula and $B_\varepsilon\to A$.

On any region bounded away from the root support, the change (2) to the prefactor itself is $O(\varepsilon)$. Indeed the limiting reciprocal square root is purely imaginary and the other reciprocal tends uniformly to a real function there. The raw prefactor is strictly positive uniformly on $[-L,L]$, for $L<1$ and $B$ near $A$, as is seen directly from the positive rational-mixture formula for the unmodified field. Choose a compact interval strictly inside the band that contains the root support in its interior. On that interval the limiting clipped density has a positive minimum. The uniform density limit makes $F_{B_\varepsilon,\varepsilon}$ positive on the interval. On its complement the prefactor bound makes it positive all the way through both band edges and both voids. This verifies the one-band regularity hypothesis of the transfer lemma, including its strict exterior variational signs. The bound $\max\rho_*<1/4$ likewise persists for all sufficiently small fixed $\varepsilon>0$.

## Finite rational root data and exact code phases

At a sufficiently small fixed rational height $\varepsilon$, the integrands in (1)–(3) and the relevant band mass derivative are continuous uniformly on the compact sets used above. Approximate the symmetric root measure by a finite symmetric atomic measure with rational positions and positive rational masses $m_s$, each within $|s|\le6/25$. Let its total be $2\beta'$. This can approximate $\eta(s)\,ds$ arbitrarily well, preserving strict positivity of the divided-difference prefactor, strict density cap, and the strict upper bound on the length coefficient. In solving the mass equation after this approximation use the target mass $\gamma_0'=2A^2-2\beta'$, which is continuous in the atomic weights. The positive mass derivative and the positivity of the prefactor persist.

Set
$$
\nu=\frac{\beta'}{1-\beta'},\qquad
\gamma=\frac{2(A^2-\beta')}{1-\beta'},\qquad
R_s=\left\lfloor \frac{m_s}{2(1-\beta')}t\right\rfloor,\quad
R=\sum_s R_s,\quad M=t+R .
$$
The population polynomial is $q(y)=\prod_s[(y-s)^2+\varepsilon^2]^{R_s}$, applied to the coordinate $(i-M-1/2)/M$. Reflection symmetry is exact because the paired rates are equal. Its degree is $2R$, so the alternating binomial populations on the $2M+2$ weights satisfy all diagonal moments through $2t$. The gap is $g=2t-\lfloor\gamma t\rfloor>t$ for large $t$. Only the shift $g$ requires phases, at degree $d=\lfloor\gamma t\rfloor=\gamma_0'M+O(1)$. The limiting unmodified half-slope coefficient of $x/(1-x^2)$ is $(2-\gamma)/(1+\nu)=2h^2$ exactly. The limiting shaped contribution is (1) with the finite atomic measure because each factor enters the edge product twice. The analytic weight hypothesis of the transfer lemma applies on $[-0.90,0.90]$ with a fixed, sufficiently thin complex neighborhood.

For completeness, the outer nodes $|x|\ge0.80$ have vanishing leverage. The inward interpolation uses nodes $j_0-(d+1)-s$, $0\le s\le d$, on the positive tail. Their nearest and farthest coordinates exceed $0.44$ and $0.08$ respectively for all large $M$, using $\gamma_0'<2A^2$. At positive $x\ge0.44$, the limiting half-slope is bounded below by
$$
(2+2h^2)x-\frac{0.04}{x-0.24}.
$$
The mass bound and rational inner-tail test in the checker show that four times this bound exceeds $21/5$.

On the intervening positive compact interval, the limiting ideal half-slope $u_0-H\eta$ is strictly positive. Here $Hf(x)=\operatorname{PV}\int f(y)/(x-y)\,dy$. The unmodified half-slope equals $H\rho_0$ on the band and exceeds it in the right void. Consequently $u_0-H\eta\ge H\rho_*$ for all positive $x$. An even nonincreasing compactly supported density $f=\rho_*$ has
$$
Hf(x)=\int_0^\infty\frac{f(x-s)-f(x+s)}s\,ds>0\qquad (x>0).
$$
The integrand is nonnegative by evenness and monotonicity, and strictly positive on some interval because $f$ is positive in the band and vanishes outside it. The Hölder continuity of $f$ gives continuity of this integral on positive compacts. The analogous regularized Hilbert transform of the Lipschitz $\eta$ converges uniformly, with error bounded by $\pi\varepsilon\operatorname{Lip}(\eta)$ after subtracting the paired integrals. Thus choosing sufficiently small $\varepsilon$ and then sufficiently close rational root data preserves the positive compact slope. Farther out, $x\ge3/4$, the finite derivative in the parity coordinate has the direct lower bound
$$
-\frac{d}{dj}\log W\ \ge\ \frac{8xM}{M+1}
-\frac{4\sum_s m_s+o(1)}{x-0.24-1/(2M)}.
$$
The infinite factorial factor gives the first term, the other factorial factor is nonnegative in this derivative, and the last term bounds the root corrections. This also exceeds $21/5$ uniformly for all large $M$. Hence in the outer-tail interpolation the weight increases inward, and the target-to-nearest weight ratio is at most $\exp[-21(d+1)/5]$. The earlier Lagrange estimate makes its leverage at most $2^{6d+2}\exp[-21(d+1)/5]$, which tends to zero. Reflection handles the negative tail.

The transfer lemma now supplies maximum leverage strictly below $1/2$ in the central region of both parities at every sufficiently large $t$. This gives the unit phases and therefore the exact codes. As $n=(2M+1)g$, the leading length is $2(1+\nu)(2-\gamma)=4h^2/(1-\beta')^2<3.79311$. The first failed diagonal moment is degree $2t+1$, by the alternating binomial identity and the nonzero leading coefficient of $q$. The codes have exact distance $2t+1$.
