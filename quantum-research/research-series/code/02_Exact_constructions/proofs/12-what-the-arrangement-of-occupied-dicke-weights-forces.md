# What the arrangement of occupied Dicke weights forces

A Dicke level of weight \(w\) is the symmetric superposition of strings with exactly \(w\) ones along a chosen qubit axis. A level is occupied when at least one logical codeword uses it. Occupancy is independent of the logical basis and may change when the physical axis rotates. Throughout, the code stores one qubit and corrects \(t\ge1\) arbitrary errors on physical qubits.

* Every code occupies at least \(2t+2\) levels along every collective axis. At exactly \(2t+2\) levels, the positions already determine the logical probabilities and a basis in which the two codewords alternate. This holds for arbitrary complex amplitudes.
* For three errors, the exact minimum among codes occupying eight levels along **some** axis is **43 qubits**. Two independent enumerations agree on the unique support up to reflection at 43. Any code on 35, 36 or 37 qubits must occupy at least ten levels along **every** axis, by the subsequent nine-level exclusion.
* If the \(2t+2\) levels form an arithmetic progression, even with unused levels at either end, every sequence of valid codes satisfies
\[
\liminf_{t\to\infty}\frac n{t^2}\ \ge\ \frac{\sqrt{251}}5\approx3.1686.
\]
In particular these supports cannot realize an asymptotic coefficient of three. The proof explicitly excludes \(n\le3t^2\) at every \(t\ge160\). The value \(3.1686\) is a lower bound. Achievability at that value, global optimality and priority are open questions.

## How the diagonal part forces the code into a particular basis

Let \(k=2t\), let \(c_i\in\mathbb C^2\) collect the two normalized-Dicke coefficients at the \(i\)-th occupied weight \(w_i\), and put \(H_i=c_ic_i^*-\tfrac12\|c_i\|^2 I\). Each \(H_i\ne0\), because the underlying matrix is nonzero of rank one. Powers through degree \(k\) of the number of excited qubits are sums of operators on at most \(k\) sites. Correctability requires
\[
 \sum_i w_i^j H_i=0,\qquad 0\le j\le k.
\]
For at most \(k+1\) weights, the Vandermonde matrix has independent columns. It would force all \(H_i=0\). With exactly \(k+2\) weights its kernel is a line. Set \(V(x)=\prod_i(x-w_i)\) and \(\beta_i=1/V'(w_i)\). Lagrange interpolation gives \(\sum_i\beta_i w_i^j=0\) for \(j\le k\), so \(H_i=\beta_i H\) for a single nonzero traceless Hermitian matrix \(H\). The sign of \(\beta_i\) alternates. Diagonalizing \(H\) gives orthogonal logical axes for the two parities, and normalization fixes the row mass to \(2|\beta_i|/\sum_j|\beta_j|\). On an arithmetic progression these masses reduce to \(\binom{2t+1}{i}/2^{2t}\). Choosing different logical amplitudes on that grid is already accounted for by the theorem. Ouyang's widely spaced codes attain the minimum support count for every \(t\).

## An exact feasibility test for arbitrary locations at the minimum support count

For a separation \(1\le s\le k\), reduced entries can involve only pairs \((w,w+s)\). The physical coefficient separates into a positive factor \(\sqrt{(n-w)_{\underline s}(w+s)_{\underline s}}\) and a polynomial in \(w\). As the retained weights run over \(a,a+s\), the polynomials
\[
 (w)_{\underline a}(n-w-s)_{\underline{k-s-a}},\quad 0\le a\le k-s,
\]
span degrees through \(k-s\). Their evaluation at \(w=0,\ldots,k-s\) is triangular with positive diagonal. Vandermonde independence therefore requires at least \(k-s+2\) distinct pairs whenever separation \(s\) occurs. This last count applies to *every* code, by taking the traceless part of the nonzero rank-one matrix for each pair. With minimum support it applies separately to each oriented crossing from one logical basis word to the other.

The smallest gap occurs only between adjacent rows. One parity then has at most \(t+1\) eligible pairs and the other at most \(t\). A gap of \(t\) or less is impossible. Consequently no two nonadjacent rows of a minimum-support code lie within \(2t\) of one another. The independent proof sharpens the smallest gap to \(t+2\) for \(t\ge2\), and proves \(n\ge2t^2+6t+3\) for \(t\ge3\).

For each gap \(s\le k\) and each parity of the lower endpoint, collect the \(l\) edges with lower endpoints \(x_j\). Their squared magnitudes, up to a common factor, are
\[
 Y_j=(n-x_j)_{\underline s}(x_j+s)_{\underline s}\,
       |V'(x_j)V'(x_j+s)|^{-1}.
\]
Let \(T(x)=\prod_j(x-x_j)\), and \(d=k-s\). A nonempty group requires \(l\ge d+2\). Its moments through \(d\) vanish precisely when its coefficients equal \(Q(x_j)/T'(x_j)\) for a complex polynomial \(Q\) of degree at most \(l-d-2\). The set of those polynomials has the kernel dimension, and every one annihilates the indicated moments by interpolation. Thus the complete test for the group is existence of a real polynomial \(R\), nonnegative on the entire real line, with
\[
 \deg R\le2(l-d-2),\qquad R(x_j)=Y_j T'(x_j)^2 .
\]
Every such \(R\) is \(|Q|^2\) on the real line, by splitting its conjugate root pairs and halving each even real-root multiplicity. Empty groups impose no conditions. Once these tests pass for every group, all chosen edge phases lift to vertex phases by recursion along the support path. Diagonal moments already vanish, and larger separations never enter. Hence this is sufficient as well as necessary. This extends the weighted phase interpolation used in the finite construction from equally spaced rows to every support of minimum size.

## Why the equally spaced family hits a wall

Write the occupied weights as \(w_i=b+gi\), \(i=0,\ldots,2t+1\), and the length as \(n=b+(2t+1)g+a\) with \(a,b\ge0\). On either parity the edge weights are concentrated near their largest term. A valid code must cancel the weighted sum after multiplication by **each** polynomial of degree at most \(2t-g\). A polynomial of that degree can keep the largest term, annihilate its nearest neighbors on each side, and leave only the more distant terms to cancel it.

The strength of this argument comes from bounding how large those distant terms can still be. If \(W_i\) is an edge magnitude, its logarithm satisfies
\[
-(\log W_i)''\ge \frac1{t+1}+\frac1{t+2}+\frac{4g^3}{(n+g)^2}
\]
after positive interpolation in the edge index. This estimate allows asymmetric padding and a maximum at an endpoint. On the parity grid centered at that maximum \(i_0\), write \(i=i_0+2j\), \(r=\lfloor(2t-g)/2\rfloor\), and choose \(P(j)=\prod_{\ell=1}^r(1-j^2/\ell^2)\). For \(|j|>r\) the binomial entropy bound gives \(\log|P(j)|\le (149/100)j^2/r\). If a limiting coefficient \(C=n/t^2\) were below \(\sqrt{251}/5\), the curvature supplies an exponent larger than \(149/100\). Even summing all surviving terms leaves less total magnitude than the retained term. No assignment of their complex phases can cancel it. Full constants and the finite \(t\ge160\) statement appear in the independent proof. An exact checker calculations 7,093 physical coefficient identities and eight excluded examples, together with a feasible ten-error control.
