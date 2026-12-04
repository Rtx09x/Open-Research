# A large separation between almost-perfect and exact recovery on the same encodings

Consider one logical qubit in the symmetric subspace of \(n\) physical qubits. Write \(t_{\rm exact}(V)\) for the largest error count corrected exactly by a particular encoding \(V\). Let \(C_{\rm ap}=16/g_*^2\) be the operational accuracy threshold. For every fixed \(C>C_{\rm ap}\) and every sequence with \(t\to\infty,\ n/t^2\to C\), there are encodings \(V_n\) with both of the following properties.

* A single recovery for each \(n\) corrects the entire coherent weight-\(t\) error family with diamond error \(O_M(n^{-M})\) for every fixed \(M\).
* For **every** \(\alpha>0\), \(t_{\rm exact}(V_n)=o(n^\alpha)\). Indeed these encodings occupy only \(n^{o(1)}\) Dicke levels, and no logical qubit in that entire support can attain exact distance beyond the number of levels minus one.

Thus the two error guarantees can differ by a factor \(n^{1/2-o(1)}\) on the *same physical encodings*. These are existence estimates at large \(n\). A Dicke level consists of a symmetric superposition of all strings with a specified number of excitations. A small number of levels can still represent a state of all \(n\) physical qubits.

## A whole family ruled out for exact correction

Suppose a two-dimensional logical subspace has support on \(h\) distinct Dicke weights along some collective axis. For any one occupied weight choose the degree-\((h-1)\) Lagrange polynomial that is one there and zero at the other occupied weights. Applied to the number operator \(N\), its compression to the code is a nonzero rank-one positive operator. The test is a linear combination of physical operators on at most \(h-1\) sites, since \(N\) is a sum of commuting one-site projections. Exact detection through \(h-1\) sites would make its logical compression scalar, impossible in dimension two. Consequently
\[
 d_{\rm exact}(V)\le h-1,\qquad
 t_{\rm exact}(V)\le\left\lfloor(h-2)/2\right\rfloor .
\]
The degree bound is independent of the amplitudes and the distance between the occupied weights. Equivalently, the detectable error exposing the obstruction can be taken diagonal. This elementary support test also follows from the project's moment interpolation description.

## Building a sparse approximant at each large length

By the finite spin construction, choose a fixed pair of orthonormal one-mode Schwartz wavefunctions with gap strictly wider than required at \(C\). Their Hermite coefficients are rapidly decreasing. Its finite Dicke embedding obtained by retaining weights \(0,\ldots,n\) and polar orthonormalization has superpolynomially small low-spin residual. For a fixed \(a>0\), retaining only weights \(w<\lfloor n^a\rfloor\) changes the two-column raw frame in Hilbert–Schmidt norm by \(O_M(n^{-M})\) for every \(M\). Both Gram matrices converge to identity faster than any inverse power, so orthonormalizing the shorter frame preserves this bound on the difference of isometries. In particular the embedded Paulis change superpolynomially little in Hilbert–Schmidt norm. Alternatively, the corresponding physical encoding channels change by at most twice the operator norm of the difference of isometries in diamond norm. Either estimate preserves the approximate guarantee.

A single sequence attains support \(n^{o(1)}\). At each fixed integer \(j\ge2\) use exponent \(a=1/j\). Choose increasing \(N_j\to\infty\) so large that for all \(n\ge N_j\) the omitted norm for that cutoff is at most \(n^{-j}\), and \(n^{1/j}\ge j+1\). On \(N_j\le n<N_{j+1}\) use that cutoff. The exponent tends to zero while the omitted norm stays smaller than every inverse power. The exact support inequality now proves the stated separation. Faster rates or a particular finite onset do not follow from this diagonal argument.

## Why an unrestricted local optimizer is poorly conditioned near this family

Let \(k=2t\le n\). The Hermitian tensors of ranks at most \(k\) are banded by \(k\) in any Dicke basis. Define the vector of \(3k(k+2)\) real error equations by pairing the three embedded logical Paulis with a Hilbert–Schmidt orthonormal basis of the positive spin ranks through \(k\). For \(P=VV^\dagger\), the adjoint of its Grassmannian derivative, using the real Hilbert–Schmidt tangent metric, sends a tuple of such Hermitian operators to
\[
  2(I-P)\sum_{a=x,y,z}H_a V\sigma_a .
\]
This follows by differentiating \(\operatorname{Tr}(H_a V\sigma_a V^\dagger)\) in horizontal tangents. If \(V\) has support in the first \(h\) weights, the expression has rows only in the first \(b=\min(n+1,h+k)\) levels. The two-dimensional code already lies in that block. Therefore the real derivative rank is at most \(4(b-2)\), including at nonzero residuals.

More generally put \(e_h=\|\Pi_{w\ge h}V\|_{\rm op}\). Replacing \(V\) on the right in \(H_aV\sigma_a\) by its first \(h\) rows, while retaining the same \(P\), gives a real linear map of rank at most \(4b\). The difference has operator norm at most \(2\sqrt3\,e_h\): use \(\|H_a\Pi_{w\ge h}V\|_{\rm HS}\le\|H_a\|_{\rm HS}e_h\) and Cauchy–Schwarz in the three coordinates. All but at most \(4b\) singular values (including zero row directions) are therefore at most \(2\sqrt3\,e_h\). For \(k=\Theta(\sqrt n)\) and the truncated encodings above, order \(n\) constraints have at most order \(\sqrt n\) independent first variations. Under superpolynomially small tails the remaining directions are superpolynomially insensitive. This is a statement about the identified family even at ratios \(C>3\), where raw counts of variables and equations permit full rank.

The support obstruction supplies actual nonzero error witnesses even with superpolynomial recovery accuracy. A proof lifting these particular approximants to exact codes at the same target radius has to introduce occupied levels outside their support. Near these frames the unrestricted Jacobian lacks the conditioning required by a simple full-row-rank Newton certificate. The exact minimum across all encodings remains open.
