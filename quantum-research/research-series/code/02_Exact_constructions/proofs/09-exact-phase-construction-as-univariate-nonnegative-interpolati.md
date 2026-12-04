# Exact phase construction as univariate nonnegative interpolation

The t20,g39 rational feasible witness has passed independent arithmetic and root analytic calculation. No novelty or priority claim. The broad all-t minimum formula remains open.

Fix t<g<=2t, m=2t+1, n=gm. Use even/odd binomial amplitudes sqrt(C(m,i)/2^(m-1)) at Dicke weightsgi, with arbitrary unit phases zeta_i. The diagonal KL equations are automatic. Since2g>2t, only adjacent support transitions remain. Their positive amplitudes a_i are exactly the ladder amplitudes in the phase-gnu theorems, and arbitrary edge phases eta_i are realized by the path recurrence zeta_(i+1)=zeta_i conjugate(eta_i).

For each parity e in{0,1}, put i=e+2j, j=0,...,M-1, with M=t+1-e, and D=2t-g. The full remaining condition is

    sum_(j=0)^(M-1) j^h z_j=0, h=0,...,D,
    |z_j|=a_(e+2j).                                 (1)

If M<=D+1, this is impossible. Otherwise set k=M-D-2. The exact Vandermonde nullspace parametrization is

    z_j=(-1)^j C(M-1,j) q(j),  deg q<=k.              (2)

The binomial finite-difference identity proves inclusion; dimensions M-D-1 prove equality.

Consequently(1) holds iff there exists a REAL polynomial Q of degree<=2k that is nonnegative on ALL of R and interpolates

    Q(j)=a_(e+2j)^2/C(M-1,j)^2.                      (3)

Necessity is Q=q conjugate(q), where conjugation acts on coefficients. Conversely a nonzero real polynomial nonnegative on R has positive leading coefficient, every real root of even multiplicity, and conjugate nonreal root pairs. Taking half of each real multiplicity, one root from each conjugate pair, and the positive square root of the leading coefficient constructs q with Q=q conjugate(q), degq<=k. Thus this is an EXACT equivalence, not merely a relaxation that might hide a higher-rank phase solution. The two parity polynomials are independent because the transition graph is a path.

Equivalently, a real PSD matrix X can have prescribed diagonal a_j^2 and range contained in the Vandermonde moment kernel. Factor X into real columns z^(l), apply(2) to each column, and form Q=sum_l q_l^2. The same univariate factorization compresses those many real columns into one complex q without changing the prescribed moduli. This last step is special to univariate nonnegative polynomials; an arbitrary elliptope would not allow it.

## Exact rational feasible certificates

All a_j^2 are rational up to a common harmless positive scale. Choose arbitrary positive rational d_j, and a rational full-column-rank basis V for

    ker [j^h d_j]_(h=0..D,j=0..M-1).

A rational H>=0 satisfying

    (V H V^T)_jj=a_j^2/d_j^2

is sufficient. The matrix X=diag(d)VHV^Tdiag(d) has exactly the required diagonal and moment kernel. Positive-definiteness can be verified by exact rational LDL, with no floating-point tolerance. Its polynomial Q is explicitly specified by interpolating each column d_j V_jl/((-1)^j C(M-1,j)) and using H as its Gram matrix; factor Q as above to specify exact algebraic code phases.

The numerical search may use an orthonormal basis of the amplitude-weighted moment kernel for conditioning. That numerical basis is NEVER trusted in the exact certificate. the accompanying calculation records rational d,V,H, exact squared amplitudes, and exact positive LDL pivots for both parities; the independent checker must rebuild all moment and modulus equations and physical normalization from scratch.

## Smaller symmetric formulation and failure distinctions

Because the interpolation data are invariant under j<->M-1-j, one may average Q with its reflection. Thus Q can be chosen even in x=2j-(M-1), so Q=R(x^2), degR<=k, with R nonnegative only on[0,infinity). This is an exact reduction; nonnegativity only at the interpolation nodes is NOT enough. If the exact minimal interpolant's degree exceeds2k, no solution exists. If it fits but is negative between/outside nodes, higher allowed coefficients may still repair it. The bounded exact minimal-interpolant gate found no constructions at t2..12; this does not exclude the family, as the already proved t10 gap2t positive control demonstrates.
