# Full local solution spaces at eight regular Kramers witnesses

Every unrestricted solution sufficiently near each of eight certified planes for error counts five through twelve is Kramers. The 85-qubit distance-eleven code and the 259-qubit distance-nineteen code are each locally isolated up to collective rotation, including arbitrary complex perturbations of both logical words. The local rotation quotient dimensions are \(0,3,2,1,0,3,2,1\). The unrestricted minimum lengths and other components remain open.

| Length | Exact distance | Odd rank | Normal rank | Full Grassmannian rank | Local dimension | Dimension modulo rotations |
|---:|---:|---:|---:|---:|---:|---:|
| 85 | 11 | 165 | 168 | 333 | 3 | 0 |
| 121 | 13 | 234 | 240 | 474 | 6 | 3 |
| 161 | 15 | 315 | 320 | 635 | 5 | 2 |
| 207 | 17 | 408 | 412 | 820 | 4 | 1 |
| 259 | 19 | 513 | 516 | 1029 | 3 | 0 |
| 319 | 21 | 630 | 636 | 1266 | 6 | 3 |
| 383 | 23 | 759 | 764 | 1523 | 5 | 2 |
| 453 | 25 | 900 | 904 | 1804 | 4 | 1 |

## Normal derivative

For a unit Kramers word \(u\), let \(v=\Theta u\). Use a graph chart over the two-dimensional code plane and orthonormalize the frame, which leaves the first derivative of graph coordinates unchanged. The involution induced by time reversal has positive tangent directions with columns \((z,\Theta z)\) and negative directions with columns \((z,-\Theta z)\), with \(z\perp u,v\). There are \(2(n-1)\) real normal coordinates.

A Hermitian even-rank tensor \(T\) commutes with \(\Theta\), so its compression is scalar on any Kramers pair. At the exact root, normal variations yield the three real constraint rows

\[
\operatorname{Re}\langle z,Tu\rangle,\qquad
\operatorname{Re}\langle z,Tv\rangle,\qquad
\operatorname{Im}\langle z,Tv\rangle
\]

up to fixed nonzero row scalings. For the diagonal difference the two derivatives add by antiunitarity. For the off-diagonal difference use \(\langle u,T\Theta z\rangle=-\langle z,T\Theta u\rangle\), which follows from \(T=T^\dagger\), commutation and \(\Theta^2=-I\). Four more real rows express \(z\perp u,v\). This gives a real augmented matrix \(A(u)\) on the full \(2(n+1)\) coordinates of \(z\). Injectivity of \(A(u)\) implies injectivity of the even-rank derivative on the normal tangent.

## Exact singular-value bound at the same root

The spin-tensor root verifier gives a certified normalizing zero \(u_*\) in the right-inverse chart of the exact dyadic center \(u_0\). If \(\epsilon\) bounds the initial residual, \(q<1\) bounds the contraction, and \(\beta\) bounds the right inverse from \(\ell_\infty\) to \(\ell_2\), then \(\|u_*-u_0\|_2\le\beta\epsilon/(1-q)\). The checker uses this improved bound from the fixed-point equation. It constructs the even tensors by the same validated angular-momentum recurrence as the odd tensors.

Floating QR proposes a left inverse \(B\) for \(A(u_0)\), which is then interpreted exactly as a dyadic array. Arb gives a Frobenius bound \(e\) for \(\|BA(u_0)-I\|_F\) and a bound \(m\) for \(\|B\|_F\). Consequently \(\sigma_{\min}(A(u_0))\ge(1-e)/m\). The input perturbation has the dimension-independent bound

\[
\|A(u_*)-A(u_0)\|_2\le 2\|u_*-u_0\|_2.
\]

For any test vector \(z\), Bessel's inequality on the Hilbert–Schmidt orthonormal even tensor basis bounds the summed squares of \(\langle z,T\delta u\rangle\) by \(\|z\|^2\|\delta u\|^2\). Apply the same estimate to \(\Theta\delta u\). The two complex gauge overlaps contribute at most another \(2\|z\|^2\|\delta u\|^2\). Thus the augmented matrix perturbation obeys the displayed bound. At each exact root the augmented smallest singular value exceeds \(0.0001600\), and at length 85 it exceeds \(0.0056288\). Each calculation additionally finds a nonzero odd rank-\((2t+1)\) diagonal expectation at the same interval-enclosed root, giving the stated exact distance.

An independent check directly differentiates the physical \(2t\)-site reduced density matrices at the first three centers and obtains positive augmented smallest singular values at each. This is a numerical basis and convention check. The outward-rounded spin-tensor calculation above certifies the rank at the exact roots.

## Unrestricted local classification

Select as many even equations as there are normal coordinates so that their normal derivative is invertible. The implicit function theorem determines the normal coordinate uniquely as a function of the fixed coordinate. Zero normal coordinate already solves the selected equations identically, since all fixed planes are Kramers. Hence any nearby unrestricted solution stays in the fixed chart. The independently verified odd derivative is surjective there, so its zero locus is smooth, with dimension \(2(n-1)-3t(2t+1)\). The total rank is the sum of the two certified ranks, since the even derivative vanishes on fixed tangents.

The orbit of each plane is three-dimensional. A nonzero generator of a continuous stabilizer would act on the code by a scalar, by one-site detection, and would have simple physical spectrum. At lengths 85 and 259 the orbit fills the local three-dimensional solution manifold. Its translates therefore make it open in the full solution locus at that length, and compactness of the orbit makes it closed. Each of these two orbits is an isolated connected component. At the other six lengths the local quotient dimensions follow by removing the rotation directions.

At each witness the length is the least odd integer allowed by full odd-row rank and the six continuous frame and rotation directions. Thus \(2(n+1)\) is the first multiple of four at least \(3t(2t+1)+7\). Subtracting this threshold gives quotient dimensions \(0,3,2,1\) for \(t\equiv1,2,3,0\pmod4\), respectively. The normal certificates show that both displayed cycles describe the unrestricted local solution spaces.

Run the verifier with NumPy, SciPy, python-flint and threadpoolctl. A sequential one-thread calculation of all eight cases took approximately eleven seconds with peak resident memory about 1.21 GB.
