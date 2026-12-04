# A lower bound that survives changes to all row populations

Consider a permutation-invariant logical qubit correcting \(t\) arbitrary errors. On some collective spin axis, suppose the occupied excitation levels lie on a uniform grid of \(2t+2+o(t)\) consecutive slots, and in some logical basis the two words use alternate index parities. Arbitrary probabilities, complex phases and empty slots are allowed. Let the numbers of empty physical levels before and after this grid be \(P_L,P_R\); assume \(|P_L-P_R|=o(t^2)\). Then
\[
 \liminf_{t\to\infty} n/t^2 \ \ge\ 3.64638020 .
\]
Here the first and last slots can be taken to be the first and last occupied levels; the margins count the distances in excitation number to the endpoints \(0,n\). The total margin may grow quadratically. The restriction to alternate logical parities is an assumption for grids with extra rows. On exactly \(2t+2\) occupied rows it follows from the diagonal moment equations.

In particular a sequence in this architecture with a subsequential limiting coefficient strictly below \(3.64638020\) must use a number of extra slots proportional to \(t\) on that subsequence, assuming its margins satisfy the stated condition. Increasing the count by \(\sqrt{t}\), for example, leaves the same asymptotic barrier even with fully optimized probabilities. The known construction with a fixed positive fraction of extra rows gives the distinct upper bound \(3.64684\).

## Exact phase and population constraints

Write the largest index as \(2M+1\), so \(R=M-t=o(M)\). If needed append one formal empty final slot to make this index odd. Write \(P'_R=P_R-g\) in that case, and \(P'_R=P_R\) otherwise, so that \(n=(2M+1)g+P_L+P'_R\). This is an algebraic extension of the index list. An edge hitting the added slot always has zero amplitude.

The scalar diagonal moment kernel gives masses \(\binom{2M+1}{i}q((i-M-1/2)/M)\) up to normalization, with \(q\) a real polynomial of degree at most \(2R\), nonnegative on the slots. This follows by the alternating finite difference and equality of the dimensions of its polynomial family and the moment kernel; it includes masses zero at any missing rows. The support lower bound ensures \(R\ge0\). Define \(w=(i-M)/M,\ \delta=1/(2M)\), and \(B(w)=q(w-\delta)q(w+\delta)\), of degree at most \(4R=o(M)\). At all physical signed edge nodes \(B\ge0\). Positively rescale this nonzero polynomial to have supremum of its absolute value one on \([-1,1]\), absorbing the matching scalar in the interpolation polynomial.

In a putative sequence with \(n/t^2\) tending to a value \(\le 2A\), \(A=1.82319010\), take a subsequence with \(g/M\to a\). Here \(a\le A\), since \(t/M\to1\) and the formal change of margin is only one slot, and \(g\le 2t\) eventually. The adjacent-shift moments through \(d=2t-g\) on the parity \(e=M\bmod2\) give a polynomial \(p(w)\) of degree at most \(s=M-e-d-1\) via barycentric interpolation. If \(d\ge M-e\), that entire parity of edges must vanish; only \(o(M)\) of its \(M+1-e\) edges can hit missing slots, which is impossible. In particular \(a\ge1\). Put \(U=1+1/M\). After multiplying by a positive scalar, the polynomial \(H(w)=(1-w^2/U^2)|p(w)|^2\) is nonnegative for \(|w|\le1\) and satisfies
\[
  H(w)=I_M(w^2)B(w)L(w)
\]
at all signed nodes of this parity. Here \(I_M\) is the doubled infinite product in the padded data formula, and
\[
 L(w)=\prod_{v=1}^g(1+w/u_{L,v})(1-w/u_{R,v}),
 \quad
 u_{L,v}=1+(P_L+v)/(gM),\quad u_{R,v}=1+(P'_R+v)/(gM).
\]
At a formal or missing edge both sides vanish; all other equalities come from the physical binomial factors. Even for \(P'_R<0\), every denominator is positive eventually. The two families of denominators converge uniformly to the same \(b\ge1\), with \(ab\le A\). The proof uses only the necessary adjacent-shift equations.

For a fixed positive integer \(r\) and \(\lambda\in[-1,1]\), take the even part under \(w\mapsto-w\) of
\[
 H(w)\,B(-w)(1+\lambda w)^r .
\]
It gives a real polynomial in \(y=w^2\) of degree \(d_0\le s+1+2R+\lfloor r/2\rfloor\), with \(\limsup d_0/M\le a-1\). Its nodal data are
\[
 F_\lambda(w^2)=I_M(w^2) B(w)B(-w)
 \big[(1+\lambda w)^rL(w)+(1-\lambda w)^rL(-w)\big]/2.
\]
This is an entire function of \(y\). At any added real midpoint where both \(B(w)\) and \(B(-w)\) are nonnegative, the interpolant remains nonnegative. The same statements hold after multiplication by \((1-y)^j\) for any nonnegative integer \(j\), increasing the degree by at most \(j\).

## The family of divided differences

Let \(D=\lfloor M/2\rfloor+1\). If \(a<3/2\), use the \(D\) squared physical nodes \(y=(2i/M)^2\) only. Choose fixed \(\varepsilon>0\) sufficiently small that \(D-1>d_0+2\varepsilon M\) eventually.

If \(a\ge3/2\), select a leaf \([\ell,u]\) of the 23 certified intervals, with \(a\in[\ell,u]\). Begin with an even number \(N_0=(u-1+4\varepsilon)M+O(1)\) of nodes. Include the \(D\) physical nodes and the positive unsquared midpoints in the last \(N_0-D\) gaps, squared afterward. Choose fixed \(\varepsilon>0\) sufficiently small so that \(D<N_0<2D\). For \(c=4-2u-8\varepsilon\), the limiting unsquared node density is \(1/2\) on \([0,c]\) and one on \([c,1]\). Choose \(\varepsilon\) small enough also that
\[
 \inf_{c\le x\le1}D_{\ell,A/\ell,c}(x)>
 \sup_{h\ge0}D_{\ell,A/\ell,c}(ih).
 \tag{1}
\]
The previous interval certificate gives a strict inequality at \(\varepsilon=0\). Its comparison radius \(A/\ell>1\) ensures continuity through \(x=1\). The terms \(v\log|v|\) are continuous through zero, the interval \([c,1]\) varies continuously, and the axis supremum is on \([0,1]\) for all such \(c>1/4\). These facts prove persistence of (1).

Every added midpoint has \(w=(2j+1)/M\). Both \(i=M(1+w)\) and its reflection \(2M-i\) are integer start slots of the opposite parity. Consequently \(B(w)\) and \(B(-w)\) are nonnegative there, even when some masses are zero. This fact uses only the diagonal populations on the other parity; no off-diagonal phase equation from that parity is required. Also, each added point has even index in the increasing squared list since \(N_0\) is even and the inserted gaps are consecutive at the end. Its reflected Vandermonde coefficient \(1/\prod_{k\ne i}(v_i-v_k)\), \(v_i=1-y_i\), is positive. Use all \(N=N_0\) nodes, giving \(N-1>d_0+2\varepsilon M\) eventually. In the all-physical case set \(N=D\).

Let \(J=\lfloor2\varepsilon M\rfloor\), \(f_\lambda(z)=F_\lambda(1-z)\), and
\[
 G_\lambda(z)=\frac{z f_\lambda(z)}{\prod_i(z-v_i)}
             =\sum_{k\in\mathbb Z}\gamma_k z^k \qquad(|z|>1).
\]
Polynomial annihilation of all the interpolants times \(z^j\) gives, for \(0\le j\le J\),
\[
 \gamma_{-j}=(z^j f_\lambda)[v_0,\ldots,v_{N-1}]
 \ \le\sum_{\mathrm{midpoints}}\frac{|F_\lambda(y_i)|}{|\prod_{k\ne i}(v_i-v_k)|}.
 \tag{2}
\]
Indeed the contour integral for each coefficient gives the divided difference by residues. The physical-node data agree exactly, the polynomial's unknown contributions on the retained midpoints have the positive signs, and \(0\le v_i^j\le1\). With only physical nodes all these coefficients are zero.

## Why a whole band cannot cancel

Choose the reference ladder \(L_0(w)=\prod_v(1-w^2/\bar u_v^2)\) with \(\bar u_v=1+(\max(0,\lfloor(P_L+P'_R)/2\rfloor)+v)/(gM)\). The two individual radius families differ from these by \(o(1)\) uniformly. Let \(G_0^*(z)=zI_M(1-z)L_0(\sqrt{1-z})/\prod_i(z-v_i)\), positive for \(z>1\). For real \(\rho>1\) write \(\mu(\rho)=d\log G_0^*(\rho)/d\log\rho\). It is the mean Laurent index after tilting its positive coefficients by \(\rho^k\). Its derivative in \(\log\rho\) is the variance. More explicitly, the law is \(1-N\) plus a sum of Bernoulli variables minus a sum of geometric variables. The physical factors of radius \(U_j>1\) have Bernoulli means \(\rho/(U_j^2-1+\rho)\), and the nodes have geometric means \(v_i/(\rho-v_i)\).

On the compact range \([1+10^{-4},100]\) the variance is at most \(CM\) for an absolute constant. The endpoint estimates in the centered proof give \(\mu(1+10^{-4})<-10M\), \(\mu(100)>2M\) eventually. The small mandatory nodes are untouched. On a slightly enlarged compact range within \((1,\infty)\) the same variance bound applies with an enlarged \(C\). As \(\rho\) varies where
\(-5\varepsilon M/4\le\mu(\rho)\le-3\varepsilon M/4\), its log ranges over an interval of length at least \(\varepsilon/(2C)>0\).

Within this interval choose \(\rho\) such that \(|B(ih)|\ge e^{-o(M)}\), \(h=\sqrt{\rho-1}\). To justify this without assumptions on the zeros, the resulting imaginary interval for \(ih\) has length bounded below, lies in a fixed disk, and \(\sup_{[-1,1]}|B|=1\). For degree \(m\), Lagrange interpolation on \(m+1\) equally spaced points of a segment of length \(L\) bounds the polynomial on any fixed disk by its maximum on the segment times \((2eK/L)^m\), with \(K\) an upper bound on distances from that disk to the interpolation points. This follows by summing the cardinal denominators \(m^m/(L^m j!(m-j)!)\). Apply it once to the imaginary segment for the lower bound and once to \([-1,1]\) for the upper bound \(e^{o(M)}\) on every fixed disk. The constant-polynomial case is immediate.

At this \(\rho\), \(B(ih)B(-ih)=|B(ih)|^2\), and \(|L(ih)|/L_0(ih)=e^{o(M)}\) by uniform proximity of the radii. Choose \(r\) once so that \(2r\arctan(1/100)>2\pi\). Some \(\lambda\in[-1,1]\) makes \((1+i\lambda h)^rL(ih)\) positive real, with modulus at least \(|L(ih)|\). Therefore \(G_\lambda(\rho)\ge G_0^*(\rho)e^{-o(M)}>0\).

For all \(z\) on circles of radius \(p\) in the enlarged compact range,
\[
 |G_\lambda(z)|\le G_0^*(p)e^{o(M)}
 \tag{3}
\]
uniformly. Indeed the centered infinite factors as functions of \(z\) have nonnegative coefficients. Each centered ladder pair at \(z\) has modulus at most its positive value at \(p\), which is at least one. Replacing it by its asymmetric pair has additive cost \(o(1)\) uniformly on those circles, hence multiplicative cost \(e^{o(M)}\) after all factors. The numerator polynomials cost \(e^{o(M)}\) by the preceding norm bound. Each absolute reciprocal node factor is largest on the positive real axis. These bounds do not divide by a complex ladder factor, which could vanish.

Apply Cauchy's coefficient inequality from (3) at \(\rho e^{\eta}\) to \(k>0\) and at \(\rho e^{-\eta}\) to \(k<-J\), for small fixed \(\eta>0\). Taylor bounding \(\log G_0^*(\rho e^{\pm\eta})\) by its tangent plus \(CM\eta^2/2\), the two geometric tail sums give
\[
 \sum_{k>0\ \mathrm{or}\ k<-J}|\gamma_k|\rho^k
 \ \le\ G_0^*(\rho)\exp[-\kappa M+o(M)]
\]
for some \(\kappa>0\), since \(\mu(\rho)\) is separated from both boundaries by at least \(3\varepsilon M/4-O(1)\). Thus the real sum of the \(J+1\) central coefficients weighted by \(\rho^k\) is at least \(G_0^*(\rho)e^{-o(M)}\). Some \(\gamma_{-j}\ge G_0^*(\rho)e^{-o(M)}\) because \(0<\rho^{-j}\le1\) and the number of terms is linear. This conclusion allows any one particular coefficient to vanish.

With no midpoints this contradicts (2). Otherwise the logarithm per \(M\) of \(G_0^*(\rho)\) is bounded below by \(-\sup_h D_{\ell,A/\ell,c}(ih)-o(1)\). The log per \(M\) of the midpoint sum in (2) is bounded above by \(-\inf_{x\in[c,1]}D_{\ell,A/\ell,c}(x)+o(1)\). For the axis bound use the centered comparison from the padded proof. For the real bound, on compact subsets of \([0,1)\) each asymmetric ladder pair converges uniformly in log to \(\log(1-w^2/b^2)\). If \(b>1\) this holds through 1. If \(b=1\), one of the two factors has absolute value at most \(1-w+o(1)\) on a short endpoint interval; the other is uniformly bounded. This gives an arbitrarily negative ladder log per \(M\) near 1, in either orientation. The factor \(B(w)B(-w)\) is bounded by one there. Comparing \(a\ge\ell,\ b\le A/\ell\) now gives the asserted one-sided ladder bounds. The nodal derivative potential still converges uniformly at retained midpoints: clip the log singularity at a fixed scale, use weak convergence of the node measure, then remove clipping by the unchanged \(1/M\) spacing and omit the self factor.

## Finite control

With \(t=22,\ M=23,\ g=35,\ n=1645\), and \(q(x)=1/20+x^2\) in the scaled row coordinate, the 18-node test on the central edge parity is inconclusive at \(j=0\). At \(j=1\), the same nodes and populations give a strictly positive signed physical sum, between \(20\cdot10^{-9}\) and \(21\cdot10^{-9}\) after normalization. It certifies exclusion of this finite design. The test checks all 45 diagonal moments exactly.
