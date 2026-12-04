# Complete square-root-free KL hierarchy in the scalar octahedral branch

Fix k>=0, N=24k+14 and n=N-1. Define F=xy(x^4-y^4), A=x^8+14x^4y^4+y^8, B=F^2, E=x^12-33x^8y^4-33x^4y^8+y^12. Let

    g in span{F A^(3(k-j)+1)B^(2j):0<=j<=k},
    h in span{E A^(3(k-j))B^(2j):0<=j<=k}.

The physical scalar norm in degree d is sum_w |a_w|^2/binom(d,w). The code frame is f=grad_perp(g)+(x,y)h, of degree n. Its natural/sign-twisted-natural2O covariance makes the logical Gram scalar. No restriction to real coefficients or Kramers planes is imposed.

For detection through rank R=2t, assume R+1<=N-2 so that all ranks below are interior to both scalar spaces; this includes every conjectured-size target discussed here. The triangular endpoint variants outside this range are in the complete recoupling theorem, not silently covered by this simplified statement.

## Exact equivalence

The frame defines a nonzero two-dimensional code correcting t arbitrary physical-qubit errors if and only if it satisfies the following equations, after any common nonzero normalization.

First require g!=0 and

    ||h||^2=N(N-1)^2/(N+1) ||g||^2.                  (1)

For every L=1,...,R+1 take the real-Cartesian invariant basis

    I=i^c A^a B^b(FE)^c,
    4a+6b+9c=L, a,b>=0, c in{0,1}.                  (2)

If no triple exists, there is no equation at that L. The i factor at odd L is essential; it must not be dropped along with the resulting imaginary-skew forms.

Use the unnormalized transvectant

    (P,Q)_r=sum_i (-1)^i binom(r,i)
         partial_x^(r-i)partial_y^i P
         partial_x^i partial_y^(r-i) Q.

For each I define real x,y and complex z by

    x=<g,(I,g)_L>_N,
    y=<h,(I,h)_L>_(N-2),
    z=<g,(I,h)_(L-1)>_N.                            (3)

The first two operators are Hermitian in the displayed real-Cartesian convention, so x,y are real for arbitrary complex g,h.

* Interior L<=R-1:

      Im z=0,
      Re z= -x/(N+L+1),
      y=N(N-1)(N-L-1)x/(N+L+1).                    (4)

* First boundary L=R:

      Im z=0,
      x-y/[N(N-1)]+2(L+1) Re z=0.                  (5)

* Upper boundary L=R+1:

      x-y/[N(N-1)]+2(L+1) Re z=0.                  (6)

All coefficients are rational. Equations(1),(4)--(6) are Hermitian quadratic forms in the two coefficient vectors. They are actual pure-vector equations, not a replacement by independently chosen PSD moment matrices.

## Normalization derivation

For the same binary form I, the HS-normalized degree-d diagonal tensor equals c_d(I,·)_L with

    c_d=(-1)^L sqrt[(2L+1)(d-L)!/((2L)!(d+L+1)!)].

The normalized rectangular tensor from degree N-2 to degree N equals c_K(I,·)_(L-1), where

    c_K=(-1)^(L-1) sqrt[
      N(N-1)L(L+1)(2L+1)(N-L-1)!/((2L)!(N+L)!)].

These follow by evaluating the unique equivariant map on I=x^(2L) and the appropriate highest-output monomial; no numerical fit is involved. In the scalar Dirac decomposition the unnormalized moment components are

    m_aa=N^2 c_N x,
    m_bb=N c_(N-2)y/(N-1),
    m_ab=N sqrt(N/(N-1)) c_K z.

Substitute them into the four-by-four recoupling table. Its three Pauli rows have the scalar-row kernel in the interior, which cancels the square roots to give(4). The r=L-1 row alone reduces to(6), because beta*c_(N-2)/(alpha*c_N)=1 and the cross ratio is -(L+1). The r=L row is Im z=0. This proves the two boundary statements and retains every detected row. L0 gives(1), not an undefined negative-order transvectant.

Covariance removes noninvariant total-L directions and supplies scalar Gram. The recoupling theorem then makes these equations equivalent to all physical tensor ranks0..R. The already symmetric-code error-space equivalence identifies this with the full physical KL conditions for arbitrary t-qubit errors. Common normalization converts the nonzero scalar Gram to I2.

## Exact controls

the supplementary derivation proves exact rational equality of this hierarchy's row space with independently rebuilt physical repeated-commutator tensor rows at n37,R6 and n61,R8, of dimensions6 and10. It retains the odd invariant iFE at L9. It also checks the known13 phase beta=-39/88+i91sqrt(7)/88 passes R3 and fails R4, with nonzero boundary residual. Runtime0.56s/52MiB. An initial Poly domain-tag equality assertion was replaced by the mathematically correct zero-difference test; no coefficient identity was changed.

The uniform theorem rests on the stated exact recoupling/normalization, not those finite controls. It is a reusable all-t coefficient generator and a sharply posed pure-moment realization problem. Matching only its interior diagonal relations, omitting the boundary ranks, or using a mixed-state feasible point is not a code construction.
