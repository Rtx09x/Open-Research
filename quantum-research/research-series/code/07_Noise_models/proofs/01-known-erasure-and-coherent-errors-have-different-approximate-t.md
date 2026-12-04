# Known erasure and coherent errors have different approximate thresholds

There are standard symmetric codes on \(n\sim t(\log t)^2\) qubits that recover from \(2t\) known erasures with superpolynomially small diamond error. For the same codes, a channel with Kraus operators in the span of weight-\(t\) Pauli operators forces an inverse-polynomial recovery error. The distinction comes from the rapid attenuation of high-spin moments in a reduced state.

## Exact transfer of symmetric spin tensors

Let \(C_{n,k}\) trace out \(n-k\) sites and restrict its input and output to the symmetric subspaces of \(n\) and \(k\) qubits. The spin-\(\ell\) components in these operator spaces occur with multiplicity one. Equip both spaces with the unnormalized Hilbert–Schmidt norm. In matching orthonormal spin-tensor bases the transfer scalar for \(0\le\ell\le k\) is
\[
\gamma_\ell=\frac{k!}{n!}
\sqrt{\frac{(n-\ell)!(n+\ell+1)!}{(k-\ell)!(k+\ell+1)!}}.
\]
The higher-spin components vanish. To see the scalar, the adjoint is compression of \(A\otimes I\) to the larger symmetric space. The expansion of the \(\ell\)-th collective raising power as a sum over \(\ell\)-element subsets shows that the adjoint sends the subsystem raising power to \((k)_\ell/(n)_\ell\) times the full raising power. Here \((a)_\ell\) is a falling factorial. The squared norm of the raising power on \(N\) sites is
\[
\|J_{+,N}^{\ell}\|_2^2=(\ell!)^2\sum_{w=0}^{N-\ell}\binom{N-w}{\ell}\binom{w+\ell}{\ell}
=(\ell!)^2\binom{N+\ell+1}{2\ell+1}.
\]
The last identity is binomial convolution. The formula for the highest tensor transfers to every magnetic number by covariance.

The exact ratios satisfy
\[
\log\frac{\gamma_\ell}{\gamma_{\ell-1}}
=\operatorname{atanh}\frac{\ell}{n+1}-\operatorname{atanh}\frac{\ell}{k+1}
\le-\ell\left(\frac1{k+1}-\frac1{n+1}\right).
\]
The inequality uses the derivative lower bound \((\operatorname{atanh}x)'\ge1\). Thus \(\gamma_\ell\) is decreasing, with
\[
\gamma_\ell\le \sqrt{\frac{n+1}{k+1}}
\exp\!\left[-\frac{\ell(\ell+1)}2\left(\frac1{k+1}-\frac1{n+1}\right)\right].
\]

## An explicit separating family

Choose an odd integer \(g\sim\sqrt t\log t\), and put \(n=g^2\). Use the grid of weights \(gi\), \(i=0,\ldots,g\), with alternating logical supports, positive amplitudes and binomial populations \(\binom gi/2^{g-1}\). The support gaps take care of nonzero shifts through \(g-1\), and alternating finite differences match the diagonal moments. The rank-\(\ell\) part of every encoded logical Pauli is therefore zero for \(\ell<g\).

For a fixed known erasure of \(k=2t\) sites, the environment sees \(C_{n,k}\). Each traceless logical Pauli after this channel has trace norm at most \(\sqrt{2(k+1)}\gamma_g\), by the transfer formula and the symmetric output dimension \(k+1\). Expanding a logical qubit and its reference in the Pauli basis bounds the complementary diamond error to a replacer by \(\tfrac32\sqrt{2(k+1)}\gamma_g\). The exponential factor is \(\exp[-\Omega((\log t)^2)]\). Uhlmann's theorem applied to the Bell input gives a recovery of Bell fidelity at least one minus this complement bound. The logical input dimension two then turns the fidelity into a square-root diamond bound, which is still superpolynomial. Symmetry gives the same result for each flagged erasure set.

In contrast, write \(A_g=(2J_+/(n+1))^g\) on the full block and let \(X\) be the encoded logical Pauli that exchanges the words. Its matrix element \(\operatorname{Tr}(X A_g)\) is a sum of positive adjacent-edge terms. The central adjacent weights are both at a mode of the binomial distribution, so their amplitude product is at least \(2/(g+1)\). Their ladder weight is at least \(\sqrt{1-1/g}\) by Bernoulli's inequality, since at the central start each of its \(g\) squared factors is at least \(1-1/g^2\). In particular \(\operatorname{Tr}(X A_g)\ge1/(g+1)\).

The coherent channel test realizes this witness as an environment off-diagonal test with coefficient at least \(1/8\). Split \(g=a+b\) with \(a,b\le t\) and mix equal-probability channels having distinguished Kraus elements proportional to the normalized lowering power of degree \(a\) and raising power of degree \(b\). Each proportionality is at least \(1/2\). One obtains these channels by iterating normalized raises or lowers with scalar and two-site singlet failures, using the weaker success \(J_\pm/n\) only at the last step. All failure Kraus products then stay within their allotted Pauli weight. The environment test between the distinguished branches is their Kraus product.

If any decoder for this channel has recovered diamond error \(\delta\), the recovered Bell state has overlap at least \(1-\delta/2\) with the target Bell state. Projecting its purification onto the Bell vector gives a product approximation to the complementary Choi state within \(\sqrt{2\delta}\) in trace norm. Testing by the environment off-diagonal matrix and the transposed logical Pauli gives \(|\operatorname{Tr}(XA_g)|\le16\sqrt{2\delta}\). Consequently \(\delta\ge1/[512(g+1)^2]\) for this coherent channel. The example distinguishes known erasure from the coherent Pauli-span adversary. It makes no assertion about the weaker adversary whose channel acts on a single unknown subset.
