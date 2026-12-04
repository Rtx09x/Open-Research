# Exact coordinate reductions for unrestricted symmetric-code equations

The Wronskian gives a single \(4n-3\)-real-variable coercive quartic test. One further homogeneous normalization gives a finite family of \(4n-4\)-variable quartic tests with the same sextic critical-point perturbation. Both tests cover arbitrary complex rank-two codes, including singular solutions and codes with common polynomial factors.

## A single quartic gauge from a ramification point

Represent an orthonormal logical pair by independent binary degree-\(n\) forms \(f,g\), where \(n\ge2\). Their homogeneous Wronskian \(f_xg_y-f_yg_x\) is a nonzero binary form of degree \(2n-2\). On an affine chart it is \(n\) times the usual Wronskian of the dehomogenized polynomials. It is nonzero since the ratio of independent forms is nonconstant. A homogeneous form of positive degree has a projective root.

Collective \(SU(2)\) rotations preserve all symmetric-code error conditions and can move that root to the north pole. In the rotated Dicke frame, the \(w=0,1\) rows of the two codeword columns are their evaluation and first derivative divided by the respective positive Dicke factors. At the root the two rows have complex rank at most one. Logical \(U(2)\) can place their common row line into the first column, giving \(v_0=v_1=0\) for the second codeword \(v\). This includes the case of two zero rows.

An axial rotation by \(\theta\) multiplies the \(w\)-th row by \(\exp(i(w-n/2)\theta)\), in one usual spin convention. The relative phase of \(u_1\) and \(u_0\) changes by \(\theta\). If both are nonzero, use that rotation and a logical phase of \(u\) to make both real. If either is zero the one surviving phase is enough. Independently make \(v_2\) real by a phase of \(v\), with no condition when it vanishes. Four real zeros and three reality conditions leave \(4(n+1)-7=4n-3\) real entries. No sign restrictions or assumptions on the branch multiplicity are used.

The scalar-compression Knill–Laflamme conditions on normalized orthogonal columns are quadratic in their real entries. Adding the sum of squares of the orthonormality equations yields a coercive quartic. Indeed, the Gram penalty dominates \(\frac12(\|[u\ v]\|_{\mathrm F}^2-2)^2\) in normalized Dicke coordinates. Per-string coordinates merely replace the ambient norm by a positive diagonal weighted norm and allow rational coefficients.

## One further fixed amplitude without normalization variables

Alternatively include the identity among the detectable Hermitian operators \(A\) and impose only the homogeneous quadratic equations
\[
\bigl(U^\dagger A U\bigr)_0=0,\qquad U=[u\ v],
\]
where the subscript denotes the traceless part of a Hermitian two-by-two matrix. For \(A=I\), this makes \(U^\dagger U\) a scalar matrix. At any nonzero solution this scalar is strictly positive and the two columns normalize together to a code. Every code gives such a nonzero solution in the Wronskian gauge.

Branch over the remaining \(4n-3\) real coordinates. For each branch set its coordinate to \(1\). Every nonzero solution has a largest absolute coordinate, and rescaling the whole pair by its reciprocal puts that solution into one branch with all free coordinates in \([-1,1]\). The chart has \(m=4n-4\) variables and a nonnegative quartic \(\Phi\) equal to the sum of squared quadratic residuals.

The chart polynomial itself need not be coercive. For \(s>0\), use the coercive perturbation
\[
\Psi_s(x)=\Phi(x)+s^2\sum_{i=1}^m x_i^6.
\]
A bounded chart witness gives \(\min\Psi_s\le m s^2\). Conversely, if a chart has \(\min\Psi_s<(m+1)s^2\) for arbitrarily small positive \(s\), take minimizing points along such a sequence. Their sixth powers have sum less than \(m+1\), so a convergent subsequence gives a finite chart root of \(\Phi\). The fixed coordinate is still \(1\), so it represents a genuine code. The strict threshold avoids ambiguity at an equality witness. The result applies to the union of the charts, even though a branch can also contain exact roots outside its guaranteed cube.

For fixed nonzero \(s\), the gradient equations have leading monomials \(x_i^5\) in any graded order. They are pairwise coprime, so the equations form a Gröbner basis after dividing by their leading coefficients. The quotient still has the simple \(5^m\) monomial basis. The reduction saves one exponent compared with the coercive Wronskian gauge but entails multiple chart tests. Neither dimension is practical for a straightforward dense exact signature computation near length 35.

For comparison, a maximum complex Plücker minor gives a bounded graph chart with \(4n-4\) real variables and entries of modulus at most one by Cramer's rule. The condition \(U^\dagger A U\propto U^\dagger U\) then uses quartic residuals from proportionality minors, so its squared objective can have degree eight. The homogeneous Wronskian gauge above retains quadratic residuals.

## The residual map degree and limits of higher-ramification gauges

If two logical forms have a common homogeneous factor \(H\), write \(f=HF\), \(g=HG\), with the residual pair basepoint-free and of degree \(r\). Their logical Bloch symbol has the factorization \(h=|H|_{\mathrm{unit}}^2 h_{\mathrm{res}}\), where the components of \(h_{\mathrm{res}}\) are spin-coherent symbols of degree \(r\) and have harmonics only through degree \(r\). If Knill–Laflamme kills the harmonics of \(h\) through degree \(k\) and \(r\le k\), then \(\int h\cdot h_{\mathrm{res}}=0\). On the other hand this integral is \(\int |H|_{\mathrm{unit}}^2|h_{\mathrm{res}}|^2>0\). Consequently the residual projective map degree satisfies \(r\ge k+1\).

Higher ramification cannot be required even of genuine error-correcting codes. The seven-qubit one-error code with affine forms \(f=1+7z^5\), \(g=7z^2-z^7\) has Wronskian \(14z(1-11z^5-z^{10})\). Its eleven finite zeros and its zero at infinity are all simple. The algebraic 37-qubit code of distance seven also has only simple projective Wronskian zeros. Its exact coefficient table has good reduction modulo 41 with \(\sqrt5\mapsto13\) and the imaginary generator \(J\mapsto15\). The reduced Wronskian has affine degree 72, leading coefficient 36, and gcd with its derivative equal to a nonzero constant. Thus its discriminant is nonzero in characteristic zero and infinity is not a root. The finite gcd of the two reduced forms is also constant, and one form has full degree, so there are no basepoints. These controls rule out uniformly setting a third successive Dicke amplitude of \(v\) to zero by placing a higher ramification point at the pole.

Run the two exact controls with check_wronskian_controls.py. The 37-qubit Gram calculation verifies the code independently of that modular calculation.
