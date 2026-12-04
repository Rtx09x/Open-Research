# Uniform Clebsch--Gordan split of the first octahedral KL equation

## Spinor coupling and its two eigenspaces

Let f=(f0,f1) be a pair of homogeneous degree-n binary forms with physical inner product

    ||f_alpha||_n^2=sum_w |[x^(n-w)y^w]f_alpha|^2/C(n,w).

On degree-n forms use Jz=(x*d_x-y*d_y)/2, J+=x*d_y and J-=y*d_x. On the two-component column define

    D = [[Jz,J+],[J-,-Jz]].                            (1)

In the column-stacked convention, D=sum_i sigma_i^T tensor J_i; the transpose on the logical Pauli matrices is essential for the y sign. Since J+^dagger=J- in the stated physical metric, D is self-adjoint. Every degree-n spinor decomposes uniquely as

    f=grad_perp(g)+(x,y)h,
    grad_perp(g)=(d_y g,-d_x g),
    g=(y f0-x f1)/(n+1),
    h=(d_x f0+d_y f1)/(n+1),                          (2)

where g,h have degrees n+1,n-1. Euler's identity checks both the reconstruction and

    D grad_perp(g)=-(n/2)grad_perp(g),
    D((x,y)h)=((n+2)/2)(x,y)h.                        (3)

Thus the two summands are orthogonal. This is the usual spin-j with spin-half Clebsch--Gordan split in the convention appropriate to a code's two columns.

## The octahedral rank-one form has fixed spectrum

Suppose f is a covariant for either spinorial2O irrep obtained from the natural two-dimensional representation by a scalar character twist. The adjoint action on logical traceless Hermitian matrices is the ordinary irreducible three-dimensional rotation representation. Schur's lemma for the three rank-one spin components gives

    C^dagger J_i C = alpha sigma_i,

in the fixed compatible logical basis, with no scalar component. Therefore

    <f,Df> = sum_i Tr(sigma_i C^dagger J_i C)=6 alpha.

If G is the physical single-column multiplicity Gram and H is the single-column Jz form, the corresponding reduced operator obeys

    G^(-1)H = D_restricted/3,
    (G^(-1)H+n I/6)(G^(-1)H-(n+2)I/6)=0.             (4)

This fixes the spectrum, independent of the large integer intertwiner basis. Direct exact rational checks at37 and61 give eigenvalues respectively

    -37/6 (multiplicity2), 39/6 (multiplicity2);
    -61/6 (multiplicity3), 63/6 (multiplicity3).

The signs in (4) matter: the gradient component is the negative eigenspace, not the positive one.

## Solving the first KL condition uniformly

For the twisted-natural branch n=24k+13, the scalar sign-relative invariant spaces in (2) are

    g=F A^(3k+1) P(s),      h=E A^(3k) Q(s),
    s=B^2/A^3,             deg P,deg Q<=k,

with F,A,B,E as in the accompanying calculation. Each scalar space has dimension k+1. The gradient/multiplication decomposition is another exact coordinate system on the same2k+2-dimensional multiplicity space, not a restriction of it.

The physical norm identities are

    ||grad_perp(g)||_n^2=(n+1)^2 ||g||_(n+1)^2,
    ||(x,y)h||_n^2=((n+1)/n)||h||_(n-1)^2.             (5)

Consequently rank-one KL is equivalent to the precise positive norm balance

    ||h||_(n-1)^2 = n^2(n+1)/(n+2) * ||g||_(n+1)^2.   (6)

For any unit vectors u and v in those respective scalar spaces, the spinor

    f= sqrt(n+2)/(n+1)^(3/2) * grad_perp(u)
         + n/(n+1) * (x,y)v                           (7)

has total two-column squared norm2 and satisfies (6). Octahedral covariance makes the logical Gram scalar, so its two columns are automatically orthonormal. Rank-two physical tensors have no octahedral scalar or logical-adjoint constituent, hence their compression vanishes automatically. Thus (7) solves the complete one-error KL problem in this branch. This is a normalized starting manifold, not a higher-t code construction.

Its free parameters form a pair of unit spheres in C^(k+1), modulo common phase: real dimension4k+1. At a balanced higher-error target, the remaining Q-1 nonlinear forms have exactly that count. They are NOT known to vanish somewhere automatically; the generic balanced-form counterexamples remain relevant.

## What this enables and what remains

The first physical constraint can now be removed exactly for every degree, without solving a quadric, estimating a norm, or imposing a numerical normalization penalty. Both its positive/negative subspaces and their fixed relative amplitudes are explicit scalar invariant spaces. A prospective all-t construction must control the remaining higher-rank coupled moments on this product of spheres; simply taking arbitrary orthogonal P,Q or multiplying by A^3 does not do that.

At k0 this specializes to the known one-parameter octahedral13 family. Its additional rank-three phase condition and rank-four obstruction are appropriate exact positive/adversarial controls, not new length claims. At37/61 the previously certified roots supply controls for the higher equations. No intrinsic nondegeneracy, anticoherence, minimum length, or universal existence is inferred.
