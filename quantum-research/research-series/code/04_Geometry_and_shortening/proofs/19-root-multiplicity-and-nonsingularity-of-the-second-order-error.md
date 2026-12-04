# Root multiplicity and nonsingularity of the second-order error map

For an unrestricted three-error logical plane at \(n=35\), every nonzero logical word has root multiplicity at most **11**, everywhere on the physical projective line. The corresponding bound at \(n=36\) is **14**. Both statements include roots at infinity and all logical superpositions. A zero of order \(s\) means that, on the corresponding collective axis, the first \(s\) Dicke amplitudes of that word vanish.

Consequently the nine spin operators of ranks zero, one and two act linearly independently on every nonzero word at both candidate lengths. The same conclusion holds for all 15 operators in \(S_4D_2\) at length 35 and the 12 in \(S_3D_2\) at length 36. This excludes every candidate with a common second-order annihilator at these bidegrees, including pencils with common factors. The physical length interval remains 33–37.

## An axial constraint for a single logical word

Let \(N=n+1\), and choose normalized Dicke states along any collective axis. Write \(p_w\) for the weight probabilities of a normalized logical word \(f\). Use the real diagonal polynomials

\[
H_r(w)=\sum_{s=0}^r(-1)^s\binom rs\binom{r+s}s
                  \frac{\binom ws}{\binom ns},
\qquad v_r=\frac1N\sum_{w=0}^n H_r(w)^2.
\]

The degree-\(r\) diagonal operator with entries \(H_r(w)\) is pure tensor rank \(r\). The span of diagonal tensors through rank \(r\) consists of polynomials of degree at most \(r\) in the Dicke weight, by the spin ladder or by the diagonal monomials \(\binom{w}{s}\), \(s\le r\). Orthogonality to all lower polynomials singles out rank \(r\). The verifier checks the required orthogonality directly at the two lengths.

For \(r\le6\), detection makes \(\langle f,H_r f\rangle=\operatorname{Tr}(P H_r)/2\). The squared axial component cannot exceed the full tensor-rank weight \(a_r=N\|\Pi_r(P)\|_{\mathrm{HS}}^2/4\). In particular every real \(z\) gives a necessary affine inequality

\[
a_r\ge\frac{(\sum_w p_w H_r(w))^2}{v_r}
\ge\frac{2z\sum_w p_w H_r(w)-z^2}{v_r}.
\]

Put \(p_w=0\) for \(w<12\) at length 35 or \(w<15\) at length 36. The common spin enumerator obeys its ordinary-plus-shadow equations and inequalities. Append the probability normalization and the tangents \(z=j/32\) for \(-32\le j\le32\) and \(1\le r\le6\). Both resulting rational linear systems are infeasible. They use the baseline scalar constraints without any separate quadrupole cap or higher-copy information.

For an entirely rational verification, let the equalities and inequalities be \(Ex=e, Gx\ge b\) with \(x=(a,p)\ge0\). The stored equality multipliers \(u\) and nonnegative inequality multipliers \(v\) produce the row \(c=uE+vG\). The verifier checks the strict inequality

\[
 ue+vb\ >\ \tfrac{N}{2}\max_{i\in a}c_i+\max_{i\in p}c_i .
\]

The right-hand side bounds \(cx\) because \(\sum_i a_i=N/2\) and \(\sum_w p_w=1\). The rational gaps exceed 0.00203 and 0.00293, respectively. A physical rotation can send any root to the end of the Dicke ladder, giving the asserted uniform bounds.

## A pencil bound from the principal symbol

Let \(C\subset H^0(\mathbb P^1,\mathcal O(n))\) be any complex pencil and let \(M\) bound the maximum vanishing order of every nonzero word at every point. Suppose a nonzero holomorphic differential operator of order at most two, acting from \(\mathcal O(n)\) to \(\mathcal O(n+e)\), annihilates \(C\). Then

\[
\boxed{\ 2n-2\le (4+e)(M-1).\ }
\]

An operator of order zero or one cannot annihilate two independent functions, by the local uniqueness theorem at an ordinary point. Write the second-order operator on a trivializing chart as \(A(x)\partial_x^2+B(x)\partial_x+C_0(x)\). Its principal symbol is a nonzero section of \(T_{\mathbb P^1}^{\otimes2}\otimes\mathcal O(e)=\mathcal O(4+e)\).

At a physical point, choose a local pencil basis with vanishing orders \(a<b\), by canceling the leading coefficient if necessary. Its Wronskian has vanishing order \(a+b-1\). At an ordinary point of the differential equation the two independent solutions have orders 0 and 1. At a simple zero of \(A\) both orders cannot be positive. Indeed substituting the leading term of a solution of positive order \(j\) gives
\[
j[(j-1)A'(0)+B(0)]=0.
\]
This admits at most one positive value of \(j\). Thus \(a=0\) there and the Wronskian vanishes to order at most \(M-1\). At a higher-multiplicity zero of \(A\), \(a\le M-1, b\le M\), giving Wronskian order at most \(2(M-1)\). In all cases its vanishing order is at most \((M-1)\operatorname{ord}(A)\). The argument applies in the chart at infinity as well.

The Wronskian of two independent sections is a nonzero section of \(\mathcal O(2n)\otimes K_{\mathbb P^1}=\mathcal O(2n-2)\). Summing the pointwise inequality over all points gives the bound. The factorization includes ramification and basepoints in the same divisor.

## Consequences for error descendants

A member of \(S_aD_2\) multiplies a second derivative of a binary form by a degree-\(a\) form and sums over the derivative components. It acts from \(\mathcal O(n)\) to \(\mathcal O(n+a-2)\), with physical differential order at most two in a local coordinate. The map from coefficient tensors to operators on \(S_n\) is injective when \(n\ge2\). Indeed applying a coefficient tensor to all coherent powers \((ux+vy)^n\) factors out \(n(n-1)(ux+vy)^{n-2}\) and leaves its polynomial in \((x,y;u,v)\). A nonzero tensor produces a nonzero remaining polynomial.

When \(a+2\le6\), products \(E^*E\) are detectable on the code. Thus an operator in this class annihilating any single word would annihilate the entire pencil. At length 35 the Wronskian bound would require \(68\le(a+2)10\), impossible for every \(0\le a\le4\). At length 36 it would require \(70\le(a+2)13\), impossible for every \(0\le a\le3\). The resulting dimensions are exactly \(3(a+1)\) for every nonzero word in these ranges. In particular \(S_2D_2\), the complete order-two spin error space, has rank nine at both lengths. The common coefficient kernel at \((a,b)=(3,3)\) can therefore contain only operators of true order three, since any second-order map \(\mathcal O(n)\to\mathcal O(n)\) would violate the same Wronskian bound.

These necessary conditions constrain any singular solution. They give neither full rank for the 16-dimensional third-order spin error space nor an exclusion of a physical code at either candidate length.
