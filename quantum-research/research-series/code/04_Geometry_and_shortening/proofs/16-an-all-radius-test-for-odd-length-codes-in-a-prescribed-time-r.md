# An all-radius test for odd-length codes in a prescribed time-reversal hull

Let $n$ be odd and let $\Theta$ be physical spin time reversal, so $\Theta^2=-I$. On the logical qubit use $J=i\sigma_y K$, where $K$ denotes complex conjugation. The detectable Hermitian operators through rank $2t$ split into even and odd ranks under $\Theta$. A code is a complex two-plane on which each detectable Hermitian operator compresses to a scalar. Its quaternionic hull is $Q=C+\Theta C$. A time-reversal-invariant code (a Kramers line) has complex hull dimension two. Every other code has hull dimension four.

**General test.** Fix a time-reversal-invariant complex four-plane $Q$. Project the detectable even Hermitians to $Q$, subtract their scalar parts there, and let $W$ be their real span. If $\dim W>2$, then $Q$ cannot be the hull of any code. If $\dim W=2$, the entire non-Kramers existence decision on that hull reduces to a linear system in two real unknowns and a strict unit-disk test. If $\dim W<2$, the same test applies to each real two-plane containing $W$ inside the five-dimensional space of traceless, time-even Hermitians on $Q$. All statements hold at every detection order. The hull itself is a remaining physical unknown.

## Canonical pair of quaternionic frames

Let $V:\mathbb C^2\to C$ be a complex-linear isometry. Its partner $\widetilde V=\Theta V J^{-1}$ is also linear. The form $\langle u,\Theta v\rangle$ is skew on the physical space, so $V^\dagger\Theta V$ on two dimensions is a scalar multiple of $J$. Thus $V^\dagger\widetilde V=cI$ after a common phase of $V$, with $0\le c\le1$. If $c=1$ then $\widetilde V=V$ and $C$ is a Kramers line. Otherwise set
\[
 E=(V+\widetilde V)/\sqrt{2(1+c)},\qquad
 F=(V-\widetilde V)/(i\sqrt{2(1-c)}).
\]
They are isometries with orthogonal ranges and obey $\Theta E=EJ$, $\Theta F=FJ$. Under the identification $Q=\mathbb C^2\otimes\mathbb C^2$ provided by these two frames, time reversal conjugates the first factor and acts by $J$ on the second. The original encoding is $V=r\otimes I$ with
\[
 r=(\sqrt{(1+c)/2},\ i\sqrt{(1-c)/2}).
\]
In particular $r^\dagger\sigma_y r\ne0$. Conversely a complex line in the first factor with nonzero $\sigma_y$ expectation, tensored with the second factor, has full four-dimensional hull.

## What even and odd errors can see

Expand each projected Hermitian as $D=\sum_{j=0}^3 B_j\otimes\sigma_j$, with $B_j$ Hermitian and $\sigma_0=I$. For an even $D$, $B_0$ is real symmetric and $\bar B_j=-B_j$ for $j>0$. The latter matrices are real multiples of $\sigma_y$. Scalar compression on the nonreal slice forces them all to vanish. Thus **every even error acts as a real symmetric matrix on the first factor times identity on the logical qubit**, throughout the entire hull. Its traceless projections lie in $\operatorname{span}_{\mathbb R}\{\sigma_x,\sigma_z\}\otimes I$.

For an odd $D$ the matrices $B_j$ for $j>0$ are real symmetric. The scalar-compression conditions reduce to
\[
  \operatorname{Tr}(\rho B_j)=0\quad(j=1,2,3),\qquad
  \rho=\tfrac12(I+x\sigma_x+z\sigma_z),\qquad x^2+z^2<1 .
\]
Indeed the expectations of a real Hermitian matrix depend only on $x,z$ on the first Bloch sphere. Every point of the open disk lifts to two pure states with $y=\pm\sqrt{1-x^2-z^2}$. These slices are interchanged by time reversal and each gives an exact code. Points on the boundary yield Kramers slices in this family. In particular, for fixed frames, a one-dimensional affine solution set meeting the interior also meets the boundary. If the linear equations select a single interior point there are precisely two conjugate code slices in that family. The existence of other physical hulls is a separate question.

## Finding the frames from the even errors

On a quaternionic two-plane, time-even Hermitians are the two-by-two quaternionic Hermitian matrices. Their traceless part has dimension five. Use real inner product $\langle A,B\rangle=\operatorname{Tr}_{\mathbb C}(AB)/4$. Each traceless $A$ squares to $\langle A,A\rangle I$, directly from its quaternionic matrix $\left(\begin{smallmatrix}a&q\\\bar q&-a\end{smallmatrix}\right)$. Hence two orthonormal such matrices $Z,X$ anticommute and each squares to $I$.

Choose an orthonormal basis $Z,X$ of any real two-plane containing $W$. Choose a Kramers frame $E$ in the eigenvalue $+1$ space of $Z$, and set $F=XE$. Since $X$ anticommutes with $Z$ and commutes with time reversal, $E,F$ are an orthogonal pair of quaternionic frames. In this basis $Z=\sigma_z\otimes I$ and $X=\sigma_x\otimes I$. This constructs the even-error scalar action on the entire hull. The freedom to change $E$ rotates the logical Pauli axes and preserves all three equations together. Rotating or reflecting the chosen orthonormal basis in the same real plane is implemented by a real orthogonal change of the first basis. For example real rotations give twice their angle on the traceless real symmetric matrices, and a real reflection supplies the other component of $O(2)$. The disk test therefore depends only on that plane.

This proves necessity and sufficiency. In the rank-two case the plane is precisely $W$ and there are no frame variables left in the choice. In the lower-rank cases the possible two-planes capture all frames of every non-Kramers encoding by the canonical construction. A Kramers encoding can also exist in a four-plane of even rank larger than two, since its own hull then has dimension two.

## A condition on the individual physical codewords

In the canonical frames, every detectable even operator additionally satisfies $E^\dagger D F\in\mathbb R I$. For every detectable odd operator,
\[
 (1+c)E^\dagger D E+(1-c)F^\dagger D F=0 .
\]
The diagonal blocks here are traceless Hermitians. Thus unless one frame is already an exact Kramers code, the complete lists of its odd-rank traceless expectations and those of the other frame have to be opposite in one fixed ratio, in one common logical orientation across all ranks. Independent fits of each rank do not enforce this. The condition, together with the real-scalar even cross blocks, is sufficient as well, by forming $V$ above. It uses no hypothesis of spatial covariance or of a flat erasure marginal.

For a constructive check in every error radius, let $g=2t+1$ and take the usual alternating binomial grid at weights $0,g,\ldots,g^2$ with probability $\binom gi/2^{g-1}$ in the appropriate logical parity word. Use the larger odd physical length $n=g(2g-1)$ for $t\ge1$. The signed diagonal probabilities still cancel every polynomial of degree at most $2t$, and spacing $g$ kills every off-diagonal detectable shift. The time-reversed grid intersects the original only at its two highest rows, matching indices $g-1$ and $g$. Thus $0<c=\sqrt g/2^{g-1}<1$. This exhibits genuine non-Kramers hulls at all radii. Their lengths are upper controls. At the two shortest unresolved lengths the condition applies to 35 physical qubits; 36 has time reversal squaring to $+I$ and requires a different analysis.

If a non-Kramers code exists in $Q$, the orthogonal complement of the compressed odd-error span in the ten-dimensional space of time-odd Hermitians contains the three operators $\rho\otimes\sigma_j$ for the positive definite $\rho$ above. Every nonzero real combination has rank four. A Kramers code in the same $Q$ would supply three time-odd logical Pauli operators supported on that Kramers line, each real nonzero combination having rank two. These subspaces have trivial intersection. Consequently, if the compressed odd-error dimension is five or more, a hull containing a non-Kramers code cannot contain *any* Kramers code. This conclusion applies even to Kramers lines outside the original family of slices. More generally, a direct Kramers-line test in a fixed $Q$ is to seek a nonzero time-odd Hermitian $H$ of rank two with $HDH=0$ for every detectable odd $D$. Its range is invariant under time reversal, its restriction there is invertible, and even compression there is automatically scalar. Conversely one logical Pauli operator on a Kramers code supplies such an $H$.

The even-length rule uses a real four-plane and skew-symmetric matrices in place of the quaternionic calculation.

There are physical examples at every error count for which a non-Kramers code has no Kramers replacement in its own four-dimensional hull. This blocks a reduction of the unrestricted minimum to the Kramers family by that route.
