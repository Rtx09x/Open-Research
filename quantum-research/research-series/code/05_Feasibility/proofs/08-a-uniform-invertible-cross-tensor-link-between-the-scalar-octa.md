# A uniform invertible cross-tensor link between the scalar octahedral modules

## 1. The two modules and the tensor map

Use the polynomial definitions F,A,B,E from the accompanying calculation. For any integer k>=0 set

    h_j=E A^(3(k-j)) B^(2j),
    g_j=F A^(3(k-j)+1) B^(2j),       0<=j<=k.

The h module has degree M=24k+12 and the g module degree M+2. Each is the full (k+1)-dimensional scalar sign-relative-invariant space in that degree. These are exactly the two Dirac scalar components for n=24k+13.

Define the unnormalized classical third transvectant

    K(h)=(A,h)_3
       =sum_(i=0)^3 (-1)^i binom(3,i)
          (partial_x^(3-i) partial_y^i A)
          (partial_x^i partial_y^(3-i) h).             (1)

It is SL2-equivariant in its two arguments. Fixing the invariant degree8 form A therefore gives an octahedral-equivariant map from the h module to the g module. The coupling V_8 tensor V_M -> V_(M+2) is multiplicity one; thus this is, up to a nonzero normalization, the invariant rank4 rectangular tensor between the two scalar Dirac spaces. No sum of other tensor ranks is present.

In affine variable z=y/x, a(z)=1+14z^4+z^8 and h denotes its affine polynomial. Formula(1) becomes

    K(h)=336 a h''' -126(M-2)a' h''
          +18(M-1)(M-2)a'' h'
          -M(M-1)(M-2)a''' h.                         (2)

## 2. Exact tridiagonal coefficients

Put alpha=3(k-j). In the displayed bases,

    K(h_j)=ell_j g_(j-1)+d_j g_j+u_j g_(j+1),         (3)

with nonexistent endpoint terms omitted and

    ell_j=336(4j)(4j-1)(4j-2),

    d_j=-32256[144j^3+108j^2-216jk^2-252jk+j
                  +144k^3+198k^2+80k+22],

    u_j=27648*84*alpha(alpha-1)(24k+12j+23).           (4)

In particular ell_j>0 for1<=j<=k and u_j>0 for0<=j<k. The matrix K has rows indexed by g and columns by h; its off-diagonal entries are positive.

### Derivation, not interpolation

At every root of F, three derivatives can reduce the multiplicity4j by at most3. Since g_l has F multiplicity4l+1, the expansion has l>=j-1. At the simple roots of A, the first two terms of(2) have minimal A multiplicity alpha-2, and the other terms at least alpha-1; since g_l has A multiplicity3(k-l)+1, one has l<=j+1. Endpoint cases require only the existing range0<=l<=k. The distinct orders at these roots preclude cancellation of a forbidden extremal term. Covariance/completeness thus proves tridiagonality for every k.

At z=0, h_j starts with z^(4j) and g_(j-1) with z^(4j-3). The leading coefficient of336 a h''' gives ell_j. The next coefficients are

    h_j=z^(4j)[1+(42k-46j-33)z^4+...],
    g_(j-1)=z^(4j-3)[1+(42k-46j+59)z^4+...].

Taking the z^(4j+1) coefficient of(2) and subtracting the known ell_j contribution gives d_j in(4), including j=0 when ell_j=0.

For u_j, at a root of A only the first two terms of(2) contribute to A^(alpha-2). Their factor is

    alpha(alpha-1)[336(alpha-2)-126(M-2)] E (a')^3 F^(4j).

The identity at A=0 is E(a')^3/F^5=-27648. To check it without choosing a root, put v=z^4, a0=1+14v+v^2 and e0=1-33v-33v^2+v^3; then

    64v e0(14+2v)^3+27648(1-v)^5
      =512 a0(v^5-26v^4-270v^3-1124v^2-683v+54).

Finally336(alpha-2)-126(M-2)=-84(24k+12j+23), giving u_j.

## 3. Uniform nonsingularity certificate

Identify both modules with their coefficient vectors in the stated monomial bases, and set

    v_j=432^j binom(k,j)^2 >0.                         (5)

We prove Kv is entrywise strictly negative for every k. Write u=k-j>=0 and define

    F0=144j^3+108j^2-216j(j+u)^2-252j(j+u)+j
           +144(j+u)^3+198(j+u)^2+80(j+u)+22.

The exact row ratio is

    (Kv)_j/(32256 v_j)
       =18u^2(4j+3)(4j+2)/(j+1)
          +j^2(3u+2)(36j+24u+11)/(2(u+1)) - F0.     (6)

The first/second terms automatically vanish at j=k/j=0 respectively. Define P(j,u) as minus the right side times2(j+1)(u+1). Direct expansion gives

    P=36j^4u+72j^4-72j^3u^2+63j^3u+158j^3
       -144j^2u^3+72j^2u^2+477j^2u+248j^2
       +288ju^4+396ju^3+556ju^2+654ju+206j
       +288u^4+468u^3+340u^2+204u+44.

Although some coefficients here are negative, two substitutions cover the whole nonnegative quadrant and give strict positive-coefficient certificates:

For j=2u+w, w>=0,

    P=3024u^4+288u^3w^2+3744u^3w+4752u^3
      +216u^2w^3+2178u^2w^2+4360u^2w+2640u^2
      +36uw^4+639uw^3+1425uw^2+1646uw+616u
      +72w^4+158w^3+248w^2+206w+44.

For u=(j+w)/2, w>=0,

    P=189j^4+36j^3w^2+288j^3w+594j^3
      +54j^2w^3+(549/2)j^2w^2+692j^2w+660j^2
      +18jw^4+(243/2)jw^3+(629/2)jw^2+497jw+308j
      +18w^4+(117/2)w^3+85w^2+102w+44.

Every displayed coefficient is positive and the constant is44, so P>0. This proves(6)<0 for all j,u>=0, not just integer tests.

Conjugate K by the positive diagonal matrix diag(v). Off-diagonal entries remain nonnegative and every row sum is negative. Gershgorin's theorem therefore places its entire spectrum in the open left half-plane. Hence K is invertible for every integer k>=0. In addition, its positive paired off-diagonal entries make it diagonally similar to a real symmetric tridiagonal matrix, so in these identified coefficient coordinates all eigenvalues are real and strictly negative.

Equivalently, -K is a nonsingular irreducible M-matrix (with the one-dimensional case immediate). The elementary Neumann-series proof after row diagonal scaling gives (-K)^(-1) entrywise strictly positive. This is positivity of coefficient matrices in the displayed bases, NOT a claim that K is a positive physical quantum channel or an observable on a single Hilbert space: its domain and codomain are different spin spaces.

The same explicit polynomial certificate also yields a quantitative bound: replace P by P-44(j+1)(u+1)(j+u+1)^2. Under both displayed substitutions all coefficients remain nonnegative (constant zero). Hence

    (Kv)_j/v_j <= -709632(k+1)^2.

For the v-weighted coefficient sup norm, this gives ||K^(-1)|| <= 1/[709632(k+1)^2] by the nonnegative inverse/comparison argument. This is not a dimension-free bound in the physical Hilbert norm; converting norms requires the actual binomial Gram matrices.

## 4. What this enables, and what it does not

There is no hidden kernel or exceptional k in this first invariant rectangular cross-tensor. One may transport the h component into the g coefficient space via w=Kh and express the remaining rectangular moment conditions there. The physical metrics and higher invariant operators must be transported too; discarding them would change KL.

This link does not make the other cross tensors scalar multiples of K, does not solve the remaining diagonal/cross/boundary moment conditions, and does not prove the general code-existence target. Its value is a uniform explicit adjacent-module operator and a certified inverse, replacing unrelated numerical rectangular matrices at each degree. A successful construction still needs a compatibility principle for the transported higher moments.

## 5. Controls and provenance

the supplementary derivation directly differentiates the exact binary polynomials at k0..6, checks every column of(3), all positive-vector inequalities and determinants, and symbolically verifies both global positive-coefficient polynomials. Runtime was0.20s and peak RSS48MiB. The finite differentiation is a normalization/adversarial check; the all-k proof is Sections2–3.
