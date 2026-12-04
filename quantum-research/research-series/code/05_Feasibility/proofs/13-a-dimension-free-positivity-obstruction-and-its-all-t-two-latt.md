# A dimension-free positivity obstruction, and its all-t two-lattice application

**Result.** For every integer t>=2 and every integer h>=2(t+1), the following odd two-lattice support admits no t-error-correcting code, even with its full allowed positive amplitudes and arbitrary complex phases:

    L=t+1, h>=2L, g=L, n=hL,
    W={hj,hj+g : 0<=j<L} union {hL}.

There are M=2t+3 nodes, alternating gaps t+1,h-t-1 (both greater than t), and the complete diagonal amplitude family is affine barycentric q. The n=36,t=3,nine-node gate is the L=4,h=9 special case. The result allows arbitrary spacing between the pairs, but fixes ambient length to the terminal support node n=h(t+1); extra ambient slack is not covered. This is an all-t **fixed-geometry obstruction**, not a general bound on symmetric quantum codes or all supports of size 2t+3.

The argument is conceptual: a one-dimensional physical phase kernel forces constant scaled moduli; a positive affine amplitude can only change those moduli monotonically; these physical base weights rise near one endpoint and fall near the other. No finite enumeration, optimizer, asymptotic approximation, or relaxed product matrix is used.

## 1. General one-dimensional-kernel monotonicity criterion

Assume the standing alternating-support setup with every adjacent gap greater than t, and use complete physical gap/direction groups rather than arbitrary subsets of their edges. Suppose full diagonal KL on that support has amplitude squares

    p_i=beta_i q(w_i), beta_i=1/|product_(r!=i)(w_i-w_r)|,

where q is affine and positive on the support. In particular q is positive on the entire convex hull of the support, because its minimum is at an endpoint.

Consider one gap-delta/directed-logical edge group. Its lower endpoints are x_0<...<x_(J-1), and its physical moment degree is D=2t-delta. Assume D=J-2, so the moment kernel has dimension one. Let

    mu_j=1/product_(r!=j)(x_j-x_r).

The complete moment kernel is z_j=u mu_j. The physical squared edge magnitudes therefore require

    B_j q(x_j)q(x_j+delta)=|u|^2,                    (1)
    B_j=beta_(i_j) beta_(i_j+1)
        * (n-x_j)_delta (x_j+delta)_delta / mu_j^2 >0.

The equality follows from the full Kraus-derived moment equations; it is not an extra model assumption. With nonzero amplitudes, u!=0.

Write q(x)=a+bx. Then

    d/dx [q(x)q(x+delta)] = b [q(x)+q(x+delta)].      (2)

Both factors are positive on the relevant interval, so the product is strictly increasing if b>0, strictly decreasing if b<0, and constant if b=0. Thus the sequence B_j in (1) must be monotone (in the opposite direction), or constant. In particular, if

    B_1>B_0 and B_(J-1)<B_(J-2),                    (3)

no positive affine q and no complex edge phases can satisfy physical KL. This criterion is dimension-free and applies to nonuniform lower-endpoint groups as well as arithmetic ones. It is necessary-only: monotone B does not establish existence.

For arithmetic lower endpoints x_j=x_0+hj, mu_j^2 differs from C(J-1,j)^2 by one common positive factor. One may therefore use scaled weights divided by C(J-1,j)^2, as below.

## 2. The entire odd two-lattice family has only affine amplitude freedom

For the displayed support, M=2L+1=2t+3 and k=2t=2L-2. The signed barycentric identity gives the complete diagonal solution

    p_i=beta_i q(w_i), deg q<=M-k-2=1.

The odd-M sign is sign(lambda_i)=(-1)^i, and the zeroth signed moment equates the two logical norms despite their unequal node counts. All support gaps exceed t, so only adjacent cross-logical transitions survive.

There are L edges of gap g=L, with lower endpoints hj, 0<=j<L. Their moment degree is k-g=L-2, precisely the one-dimensional case in section 1. The other gap h-L need not be considered: this first group alone will fail.

Put

    U_r=product_(a=1)^r (h^2 a^2-g^2), U_0=1.

A direct product of the two barycentric denominators gives the scaled physical base weight

    B_j = C * (h(L-j))_g (hj+g)_g
               / [(L-j)(h(L-j)-g) U_j U_(L-1-j)],    (4)

where C=1/[h^(2L-1)((L-1)!)^2 g^2]>0 is independent of j. Here B_j uses C(L-1,j)^2 in the denominator, rather than mu_j^2; the harmless overall constant does not affect monotonicity.

For clarity, the barycentric product behind (4) is

    |P'(hj)P'(hj+g)|
      = h^(2L-1) (j!)^2 (L-j)! (L-1-j)! g^2
        * (h(L-j)-g) U_j U_(L-1-j).

Dividing its reciprocal by C(L-1,j)^2 cancels the j-dependent factorials and leaves the denominator in (4). The physical ladder factors are exactly (n-hj)_g(hj+g)_g. Every factor is positive at the allowed nodes.

## 3. Exact endpoint ratios

Taking adjacent ratios in (4), with r=L-j-1, gives

    B_(j+1)/B_j
      = (r+1)(h(r+1)-g)(hr+g)
          /[r(h(j+1)-g)(h(j+1)+g)]
        * (hr)_g/(h(r+1))_g
        * (h(j+1)+g)_g/(hj+g)_g.                    (5)

Set g=L, with arbitrary h>=2L.

### First step: B_1>B_0 for every L>=3

The rational prefactor in (5) becomes

    P_first=L^2(h-1)[h(L-1)+L]/[(L-1)(h^2-L^2)]
            > L^2 h(h-1)/(h^2-L^2)
            >= L^2 h^2/[2(h^2-L^2)] > L^2/2 > 1.

Here h-1>=h/2 and h>L. Pairing the two physical-factor products using s=1,...,L gives factors

    [(h(L-1)-L+s)(h+s)]/[s(hL-L+s)].

Each is strictly greater than one, because numerator minus denominator is

    h[(L-1)h-L] > 0.

Indeed (L-1)h-L >= L(2L-3)>0. Thus B_1/B_0>1, with no numerical bound.

### Last step: B_(L-1)<B_(L-2) for every L>=3

The exact last ratio is

    P_last * (h)_L/(2h)_L
           * (h(L-1)+L)_L/(h(L-2)+L)_L,

where

    P_last=2(2h-L)(h+L)/[(h(L-1)-L)(h(L-1)+L)].

At L=3, the whole ratio simplifies exactly to

    (h-2)(2h+1)/[(2h-1)(h+2)] < 1,

because denominator minus numerator is 6h>0. The earlier h=7 boundary value is 25/39.

For L>=4, P_last<1. Its denominator minus numerator is exactly

    h^2(L-3)(L+1)-2hL+L^2
      = h^2[(L-3)(L+1)-1] + h(h-2L) + L^2 > 0.

Every summand is nonnegative and the first/last are positive: h>=2L and, with z=L-4>=0, the bracket equals z^2+6z+4.

For the remaining physical ratios, each factor (h-s)/(2h-s) is at most 1/2 for s=0,...,L-1, while each factor

    [h(L-1)+s]/[h(L-2)+s] < (L-1)/(L-2),  s=1,...,L.

Therefore their product is strictly less than

    [(L-1)/(2(L-2))]^L <= (3/4)^L < 1.

Together with P_last<1, this proves the last decrease. Equations (3) now apply for all L>=3 and all h>=2L, equivalently all t>=2 with the stated pair spacing. This completes the all-t fixed-geometry obstruction.

## 4. What extra freedom is actually necessary

For a two-lattice support with gaps g,s and k=2t, the exact complex phase-polynomial degree is

    r_e=J_e-(k-delta_e)-2,

provided the gap is at most k and r_e>=0. If r_e<0, a fully occupied group is impossible already by the moment dimension. If r_e=0, the monotonicity criterion above applies to affine q. A nonmonotone base weight cannot be corrected by merely choosing an arbitrary positive slope or arbitrary complex phases.

The node counts make the available freedom explicit:

* M=2L: q degree <=2L-2t-2; gap-g group J=L and gap-s group J=L-1.
* M=2L+1: q degree <=2L-2t-1; both groups J=L.

To escape the obstruction while retaining this basic mechanism, one must change something substantive: allow at least quadratic amplitude freedom (requiring M>=2t+4 for the complete barycentric family), increase the offending phase kernel beyond dimension one by changing the count/gap, or change the geometry enough to remove the nonmonotone physical weights. These are necessary avenues, not sufficient recipes. The separately t=4,M=12,n=60/61 quadratic gate illustrates that adding quadratic freedom alone does not guarantee a solution: its exact product compatibility still fails.

No claim follows that every M=2t+3 support fails, or that every valid t-error code needs M>=2t+4. The known minimal-support positive controls below are intentionally preserved.

## 5. Exact symbolic checks and positive controls

the accompanying calculation verifies the algebraic inequalities by exact symbolic identities and positive-coefficient expansions, not by sampling values of t. The exceptional boundary L=3 is checked as an exact rational-function identity for arbitrary h, not by sampling h. The resulting the accompanying calculation records the proof identities and script hash.

The same checker independently rebuilds the general section-1 base weights for two known valid constant-q codes:

* Known7: the relevant two base weights are exactly (1,1).
* AAB21: its two edge groups have constant weights (285/1352,285/1352) and (2205/169,2205/169).

Hence the monotonicity obstruction does **not** exclude either positive control; their opposite phases cancel as required. Their complete physical two-/four-erasure KL tests, including wrong-phase adversaries, are already frozen in the supplementary derivation.

Run:

    OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python check_monotone_obstruction.py

This symbolic mechanism addresses one structural limitation of positive affine amplitude modulation. It is not a substitute for the remaining rank-one/product and global nonnegative-interpolation constraints when higher-degree amplitudes or higher-dimensional phase kernels are used.
