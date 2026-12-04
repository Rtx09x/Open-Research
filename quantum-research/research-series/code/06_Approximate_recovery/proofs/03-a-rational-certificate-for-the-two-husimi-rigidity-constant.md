# A rational certificate for the two-Husimi rigidity constant

For a pair of spin sections of degree $n$, at least one nonzero, let $p$ be the sum of their squared pointwise norms on the unit round sphere. Write
$$
 \delta=\frac{\int_{S^2}|\nabla p|^2}{n\int_{S^2}p^2}.
$$
The disk coefficient argument gives
$$
 \delta>\frac{1}{1\,250\,000}\quad(n\ge100),\qquad
 \delta>\frac{17}{100\,000\,000}\quad(n\ge2).
$$
The constants apply to all complex pairs, with or without common zeros. The checker uses exact fractions and directed bounds on square roots and exponentials.

## Local normalization and a disk Poincaré estimate

For $x=R^2>0$, average over spherical caps of stereographic radius $R/\sqrt n$. For each center let $E_{\rm cap}$ and $M_{\rm cap}$ be the Dirichlet energy and squared mass inside its cap. Integrating each over centers multiplies its global integral by the same cap area. Hence some cap has $E_{\rm cap}/M_{\rm cap}\le n\delta$. Its mass is positive by analyticity of the nonzero section pair.

Rotate its center to the origin, rescale to the unit Euclidean disk and normalize the density $P$ so $\mathbb E_D P^2=1$, where $\mathbb E_D$ is uniform area probability. Let $C=\mathbb E_D P\ge0$. The round area factor is $(4x/n)(1+x|\zeta|^2/n)^{-2}\le4x/n$ and the Dirichlet integral is conformally invariant. In the new normalization,
$$
 \mathbb E_D|\nabla P|^2\le4x\delta,\qquad
 M(\zeta)=\|F(\zeta)\|^2=W(\zeta) P(\zeta),\qquad
 W=(1+x|\zeta|^2/n)^n,
$$
where $F$ is a holomorphic polynomial with values in $\mathbb C^2$.

The Neumann Poincaré constant on the unit disk is at most $3/10$. Here is a direct bound sufficient for the proof. For the radial Fourier mode $g(r)$, its weighted mean minimizes the squared distance over constants. Compare to $g(1)$ and use
$$
 |g(r)-g(1)|^2\le \log(1/r)\int_r^1 |g'(s)|^2s\,ds.
$$
Integrating against $r\,dr$ and using $\int_0^1 r\log(1/r)\,dr=1/4$ bounds radial variance by one quarter of radial energy. For a nonzero angular mode, its energy bounds the quadratic form with operator $\mathcal L=-\partial_r^2-r^{-1}\partial_r+r^{-2}$. Use the positive function
$$
 \phi(r)=r-(5/12)r^3+(1/20)r^5,\quad
 \phi'(1)=0,\quad
 \mathcal L\phi-(10/3)\phi=r^3(17/90-r^2/6)\ge0 .
$$
Integration by parts after writing the mode as $\phi(g/\phi)$ bounds its energy below by $(10/3)$ times its squared mass. The boundary term at zero vanishes since each nonzero smooth angular mode is $O(r)$, and the one at one vanishes by $\phi'(1)=0$. Summing angular modes proves the claimed Poincaré bound. It gives
$$
 \|P-C\|_{2,D}\le\sqrt{(6/5)x\delta},\qquad
 C=\sqrt{1-\|P-C\|_{2,D}^2}\le1.
$$

## Six shifted Hilbert estimators

Write $F(\zeta)=\sum_j a_j\zeta^j$ and $G_{ij}=a_i^\dagger a_j$. Its leading $3$ by $3$ Gram matrix has rank at most two. A constant $P$ would instead give a diagonal Gram with first entries $C$, $Cx$, and $Cx^2(n-1)/(2n)$. We use enough accuracy to separate these two possibilities.

For an entry $G_{i,i+k}$ with $0\le i\le i+k\le2$, choose estimator degree $D\ge i$ and squared inner radius $v=u^2\in(0,1)$. Define $H_{ab}=1/(a+b+k+1)$ for $a,b=0,\ldots,D$ and
$$
 L_i(s)=\sum_{b=0}^D (H^{-1})_{ib}s^b,\qquad
 \mathcal T(M)=u^{-2i-k}\int_0^1\!\int_0^{2\pi}
 e^{-ik\theta}s^{k/2}L_i(s) M(u\sqrt{s}\,e^{i\theta})\frac{d\theta}{2\pi}\,ds.
$$
The extra factor $s^{k/2}$ is necessary: the Fourier coefficient already carries one power $s^{k/2}$. Expanding the integral gives
$$
 \mathcal T(M)=G_{i,i+k}+\sum_{j>D}G_{j,j+k}v^{j-i}m_j,\qquad
 m_j=\sum_{b=0}^D\frac{(H^{-1})_{ib}}{j+b+k+1}.
$$
Here $m_j=\mathbf1_{j=i}$ for $j=0,\ldots,D$. Its denominator as a rational function is $\prod_{b=0}^D(j+k+b+1)$ and its numerator has degree at most $D$. Thus interpolation gives
$$
 m_j=(-1)^{D-i}K
    \frac{\prod_{0\le\ell\le D,\,\ell\ne i}(j-\ell)}
         {\prod_{b=0}^D(j+k+b+1)},\qquad
 K=\frac{\prod_{b=0}^D(i+k+b+1)}{i!(D-i)!}.
$$
The residue at $j=-i-k-1$ also gives $(H^{-1})_{ii}=K^2/(2i+k+1)$. These formulas avoid numerical inverse matrices.

Set $\varepsilon$ to a rational upper bound on $\sqrt{(6/5)xc}$ under the assumption $\delta\le c$. The Euclidean area-probability $L^2$ loss upon restriction to radius $u$ is at most $u^{-1}$, and $W\le e^{xv}$ there. The Cauchy–Schwarz noise bound is therefore
$$
 |\mathcal T(M-CW)|\le N_{i,k}:=
 \frac{\varepsilon e^{xv}K}{\sqrt{2i+k+1}\,v^{(2i+k+1)/2}} .
$$

## One-sided diagonal bounds and the off-diagonal coefficient tail

For each diagonal choose $D=i+1$. Then every $m_j$ in the unknown tail is negative. Since $G_{jj}\ge0$, solving the estimator for $G_{ii}$ leaves the unknown tail with favorable sign. Let $w_j$ be the coefficients of $(1+xs/n)^n$. They obey $0\le w_j\le x^j/j!$. With $\lambda_0=1$, $\lambda_1=x$ and $\lambda_2=x^2(n-1)/(2n)$, it follows that
$$
 G_{ii}\ge C\lambda_i-N_{i,0}-T_i,\qquad
 T_i=\sum_{j>D}\frac{x^j}{j!}v^{j-i}|m_j| .
$$
Put $\gamma_i$ equal to the lower bound on $\lambda_i$ at the prescribed minimum $n$ and use $C_{\rm lo}=1-\varepsilon^2\le C$. This gives the certified lower diagonal masses
$$
 l_i=\max(0,C_{\rm lo}\gamma_i-N_{i,0}-T_i)\le G_{ii}.
$$

For each off-diagonal the target is radial, so its entire Fourier component is zero. To handle the actual tail, put $b_j=\|a_j\|/\sqrt{j+1}$. Orthogonality of angular powers gives $\sum b_j^2=\mathbb E_D M$. Since $P=C+(P-C)$ and $W\le e^{x|\zeta|^2}$, this mass is at most
$$
 B=\frac{e^x-1}{x}+\varepsilon\sqrt{\frac{e^{2x}-1}{2x}} .
$$
For $j>D$, the first sequence in Cauchy–Schwarz can omit every known coefficient through $D$ and the shifted sequence can omit those through $D+k$. Consequently
$$
\begin{aligned}
 |G_{i,i+k}|&\le N_{i,k}+ \sqrt{B_D B_{D+k}}\,
 \sup_{j>D}\left[\sqrt{(j+1)(j+k+1)}v^{j-i}|m_j|\right],\\
 B_a&=B-\sum_{j=0}^{\min(a,2)} l_j/(j+1).
\end{aligned}
$$
The subtracted masses account for much of the bound at small radius, while the unknown tails remain controlled by Cauchy–Schwarz.

For both types, the checker uses the displayed exact formula for $m_j$ through $j=64$. At larger $j$, each of the $D$ numerator factors is at most $j$, so $|m_j|\le K/(j+k+D+1)$. The off-diagonal supremum beyond the cutoff is at most $K v^{65-i}$. The diagonal sum beyond the cutoff is at most
$$
 K v^{-i}\frac{(xv)^{65}/65!}{1-xv/66}.
$$
All these bounds remain valid for finite degree $n$, where higher coefficients are zero.

## Rank contradiction and constants

Scale the leading Gram matrix by $\operatorname{diag}(\gamma_i^{-1/2})$ on both sides. Its diagonal lies above $C_{\rm lo}-E_{ii}$, where $E_{ii}=(N_{i,0}+T_i)/\gamma_i$. The absolute values of its off-diagonals lie below the corresponding off-diagonal bounds divided by $\sqrt{\gamma_i\gamma_{i+k}}$. Write these entrywise bounds as the symmetric nonnegative matrix $E$.

For a positive vector $z$, any quadratic form of $E$ on nonnegative coordinates is bounded by $\max_i (Ez)_i/z_i$ times the squared norm. This follows by applying $2|w_iw_j|\le(z_j/z_i)|w_i|^2+(z_i/z_j)|w_j|^2$ to each pair. Therefore the scaled Gram is positive definite if $\max_i (Ez)_i/z_i<C_{\rm lo}$. This contradicts rank at most two.

| Minimum $n$ | $c$ | $x=R^2$ | Comparison vector $z$ | Largest weighted row bound | $C_{\rm lo}$ lower bound |
| ---: | ---: | ---: | :--- | ---: | ---: |
| 100 | $8\times10^{-7}$ | $9/10$ | $(4/25,16/25,1)$ | $0.960389351$ | $0.999999135$ |
| 2 | $1.7\times10^{-7}$ | $3/4$ | $(3/25,7/12,1)$ | $0.958989073$ | $0.999999846$ |

The six estimator radii and degrees for each row of this table are recorded in the certificate output. Exponential upper bounds use a 32nd Taylor sum plus a geometric remainder. Square-root upper bounds use integer square roots on a rational scale. All inequalities are checked before the displayed values are rounded.

Combined with the sphere identity and the disappearance of ranks at most $2t$ in traceless logical symbols, the $n\ge100$ constant gives $(2t+1)(2t+2)<(2-3/1{,}250{,}000)n$. In particular the leading lower coefficient for symmetric two-dimensional codes is at least $4/(2-3/1{,}250{,}000)=2.00000240000288\ldots$.
