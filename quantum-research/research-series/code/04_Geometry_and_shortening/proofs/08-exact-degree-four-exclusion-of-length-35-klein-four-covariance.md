# Exact degree-four exclusion of length-35 Klein-four covariance

There is no two-dimensional subspace of \(\operatorname{Sym}^{35}(\mathbb C^2)\) that detects every error on six sites and is invariant under collective half-turns about two perpendicular axes. The exclusion covers arbitrary complex amplitudes and arbitrary zeros.

## From covariance to a single complex word

Rotate the axes to \(z,x\). Their half-turn lifts are proportional to \(Z^{\otimes n},X^{\otimes n}\). At odd \(n\) these anticommute, so any invariant two-plane has one line in each parity eigenspace. Choose its first word with per-string weight amplitudes \(u_{2i}=z_i/s_i\) and \(u_{2i+1}=0\), where \(s_i=2^{\lfloor(\operatorname{bitlength}(\binom n{2i})-1)/2\rfloor}\). The second word can be chosen to have amplitudes \(v_w=u_{n-w}\) by applying \(X^{\otimes n}\). Hence 18 arbitrary complex coordinates describe the candidate at \(n=35\). Both words have common squared norm

\[
N(z)=\sum_i \frac{\binom n{2i}}{s_i^2}|z_i|^2 \ge \|z\|_2^2.
\]

For retained weights \(a,b=0,\ldots,6\), write \(c_w=(u_w,v_w)\). Detection through six sites holds exactly when the two diagonal entries of each block

\[
G_{ab}=\sum_{j=0}^{n-6}\binom{n-6}{j} c_{a+j}^\dagger c_{b+j}
\]

agree and both off-diagonal entries vanish. Normalization of the retained Dicke rows would multiply each block by a positive scalar, so it is irrelevant. The blocks with \(a\le b\) suffice by Hermitian symmetry. Clearing powers of two and common integer factors yields homogeneous quadratics \(q\) in the form \(\sum q_{ij}\overline z_i z_j\). Multiplying each by \(\overline z_a z_b\) and taking its real part yields real quartic identities at any code.

## Exact certificate

The certificate is a degree-four polynomial relation

\[
R(z)=-N(z)^2+\sum_{q,a,b}\lambda_{q,a,b}\operatorname{Re}\bigl(q(z)\overline z_a z_b\bigr)
      -\sum_j |F_j(z)|^2.
\]

All coefficients are dyadic in the primitive integer localizer basis used by the verifier. Each \(F_j\) is quadratic, built from holomorphic products \(z_i z_j\) or products \(z_i\overline z_j\) and their symmetric or antisymmetric combinations. There are six factored Gram matrices of sizes \(90,81,90,72,81,81\). Their factors certify positivity directly. The search used the parity of \(i+j\) and conjugation to split these matrices. Exact calculation only needs the resulting valid squares and localizers.

The verifier expands every term into real monomials \(\operatorname{Re}(z_i z_j\overline{z_k z_l})\). The sum of the absolute values of the coefficients in \(R\) is exactly

\[
\frac{184228844924232896}{4722366482869645213696}<\frac{1}{1000}.
\]

Every such monomial has modulus at most \(\|z\|_2^4\), which is at most \(N(z)^2\). At a nonzero code the localizers vanish and the squares are nonnegative, so \(R(z)\le-N(z)^2\). This contradicts the exact coefficient bound. The argument applies directly on the full complex coordinate space.

Run the calculation with the standard library alone. It also verifies that all 36 distinct folded Gram equations vanish for the independent exact length-37, distance-seven control.

The numerical discovery code and dyadic extraction code are provided for reproducibility. The SDP at length 35 has 7,416 quartic moments and 2,935 equality rows, including norm normalization. The floating dual is only an input to the extraction. The integer calculation establishes the exclusion.
