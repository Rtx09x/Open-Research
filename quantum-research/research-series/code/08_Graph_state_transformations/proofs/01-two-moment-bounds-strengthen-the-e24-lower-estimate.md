# Two moment bounds strengthen the E24 lower estimate

For \(r\ge3\), the fixed-label separation size obeys
\[
\boxed{c(r)\ \ge\ 6\,2^r-2r-1.}
\]
In particular \(c(3)\ge41\), and the existing 128-vertex witness gives \(41\le c(3)\le128\). This improves the earlier lower bound \(2^{r+2}+8\). It changes the leading constant in the known exponential lower estimate, while leaving the growth order of \(\log_2 c(r)\) and the exact minimum \(c(3)\) open. The new ingredient is that a non-affine lift must have many odd entries in two different sets of coordinates, so their costs multiply.

The proof uses the graph-state reduction of Claudet–Perdrix, Theorem 4.25 and reconstructs the phase-polynomial argument of the preceding E24 proof with a stronger counting step. The two elementary moment estimates below also appear as special cases of the usual binary moment inversion argument.

## Setup and the affine comparison phase

The theorem on graph-state equivalence reduces an \(LC_r\) relation to one \(r\)-local complementation, together with ordinary local complementations. Let \(S\) be its independent support. Its vertices are called blocks, since each has a neighbourhood in the core \(V\setminus S\). Consolidate repeated identical block neighbourhoods onto one representative. Vertices removed from the support this way had no neighbours in \(S\), so this does not affect incidences or toggles. Vertices of degree zero or one do not affect any constraint and can also be removed from the support. If every remaining multiplicity is even, halving gives the same move at level \(r-1\).

Otherwise choose a smallest core subset \(K\) of size at least two with odd common-neighbour multiplicity, which exists by taking a maximal odd neighbourhood as a candidate. Write \(m=|K|\ge r+2\) by \(r\)-incidence. Every exact projection \(B\subseteq K\) of size at least two has odd total multiplicity. Indeed, the moment on \(K\) is odd and every proper moment on at least two coordinates is even. Downward inversion on \(K\) gives odd count at each of these projections. Hence the graph has at least \(2^m-1\) vertices. We consider a graph with fewer than \(6\,2^r-2r-1<2^{r+3}-1\), so \(m=r+2\). Let
\[
g=|S|-(2^m-m-1),\qquad h=|V\setminus(S\cup K)|,\qquad T=2^{r+1}-2r .
\]
We have \(g+h<T\). The quantity \(g\) counts all extra blocks beyond one for each projection of size at least two. If \(h=0\), there is a block supported on each pair of core coordinates and it can toggle that pair by an ordinary local complementation.

From now on write \(x\in\mathbb F_2^m\) for coordinates of \(K\) and \(z\in\mathbb F_2^h\) for the other core coordinates. A block with projection \(B\) and attachment \(a\in\mathbb F_2^h\) contributes the \(0,1\) parity function \(\chi_{B\cdot x+a\cdot z}\) with its multiplicity as coefficient. On applying Hadamards to the block side, these become its computational-basis labels in the graph state. Their weighted sum \(F\) is, modulo \(2^{r+1}\), equal to \(2^r Q(x,z)\) plus one-coordinate linear terms, where \(Q\) is the binary quadratic of the edge change. This is the phase identity for \(r\)-local complementation. The integer coefficient of a nonempty monomial on \(d\) variables in a parity is \((-2)^{d-1}\) if its variables occur in the parity and zero otherwise. On the Boolean cube, integer multilinear coefficients are valid even over \(\mathbb Z/2^{r+1}\), by the invertible triangular evaluation matrix.

For every \(B\) of size at least two let \(v(B)\) be the binary sum of the attachment vectors of its odd-multiplicity blocks. Its coordinate functions \(v_j\) satisfy \(\sum_{B\supseteq I}v_j(B)=0\) modulo two for \(2\le |I|\le r\), by incidence on \(I\cup\{z_j\}\). Extend each function on singletons and the empty set to force the same equations in degrees one and zero, using the singleton equations first. On the full \(m\)-cube the function is now orthogonal modulo two to all monomials of degree at most \(m-2=r\). All affine functions have this property, and they exhaust the orthogonal complement by dimension. Thus \(v(B)=A^{\mathsf T}B+b\) for a binary matrix \(A\) and vector \(b\).

For the comparison phase, transfer the total multiplier over each \(B\) of size at least two to the single parity with attachment \(v(B)\), whether that lift is actually present or not. Leave out blocks with projection zero or one. Denote the comparison phase by \(F_{\rm aff}\). Put \(y=x+Az\) and \(\eta=b\cdot z\), using binary sums. If \(F_0(y)\) is the transferred sum at \(z=0\) and \(M\) its total coefficient, then \(F_{\rm aff}=(-1)^\eta F_0(y)+M\eta\). At \(z=0\), the omitted blocks are only local phases, and the transfer changes nothing, so \(F_0(y)=2^r q(y)+\sum_i\gamma_i y_i\) modulo \(2^{r+1}\). This yields
\[
F_{\rm aff}\equiv 2^r q(x+Az)
+\sum_i\gamma_i \chi_{x_i+\ell_i(z)}+\gamma_0\eta,\qquad
\ell_i(z)=A_{i:}z+\eta,\qquad \gamma_0=M-\sum_i\gamma_i .
\]
In particular no coefficient of \(F_{\rm aff}\) involves at least two distinct \(x\)'s and at least one \(z\).

## The minimum cost of a non-affine lift

Use two forms of moment inversion. A nonzero binary function on subsets with all containment moments of degrees 0 through \(s\) zero has support at least \(2^{s+1}\). Choose a smallest subset \(J\) of odd moment. Its size is at least \(s+1\), and downward inversion on \(J\) makes the count on each exact projection onto \(J\) odd. The variant for a function supported on subsets of size at least two, whose moments in degrees 2 through \(s\) vanish, gives support at least \(2^{s+1}-(s+1)-1\). In this case apply the same inversion, ignoring projections of size below two. If the indicated vanishing goes all the way through the available coordinates, a nonzero function is impossible.

For each \(B\) of size at least two, let \(d_B(a)\) be the indicator of odd actual block multiplicity at attachment \(a\), plus the indicator of \(a=v(B)\), in \(\mathbb F_2\). The zeroth and first attachment moments of \(d_B\) vanish. If some \(d_B\ne0\), let \(j\ge2\) be the smallest nonzero attachment-moment degree across all \(B\). Every nonzero \(d_B\) has support at least \(2^j\) by the first moment bound, so it uses at least \(2^j-1\) actual odd blocks. Its projection contributes at least \(2^j-2\) to \(g\). In particular \(h\ge j\).

**Case \(2\le j\le r-1\).** Choose \(J\subseteq[h]\) of size \(j\) for which the vector
\[
w_B=\sum_a d_B(a)\prod_{e\in J}a_e\quad(\bmod 2)
\]
is nonzero. Compare coefficients of \(x_I z_J\) for every \(I\subseteq K\) of size \(2\le |I|\le r+1-j\). The phase \(2^rQ\), the affine comparison phase, and the separately omitted blocks supply no such coefficient. Dividing the difference by \((-2)^{|I|+j-1}\) and reducing modulo two proves \(\sum_{B\supseteq I}w_B=0\). The second moment bound forces at least \(2^{r+2-j}-(r+2-j)-1\) nonzero \(w_B\). Therefore
\[
g+h\ \ge\ (2^j-2)\bigl(2^{r+2-j}-(r+2-j)-1\bigr)+j\ \ge\ T.
\]
For the last inequality, \(j=2\) gives equality. If \(r+2-j=3\), the expression is \(2^{r+1}+r-9\ge T\). In the remaining case \(j\ge3,\ r+2-j\ge4\), the factors are at least \(3/4\) and \(11/16\) times their respective powers of two. Their product alone exceeds \(2^{r+1}\). This contradicts \(g+h<T\).

**Case \(j=r\).** Each nonzero \(d_B\) costs \(2^r-2\) extra blocks. Since \(g<T-r=2^{r+1}-3r<2(2^r-2)\), there is exactly one such projection. The total number of blocks with projection zero or one is at most \(g-(2^r-2)\). Aggregate the affine and actual phases with one \(x_i\) into parities \(\chi_{x_i+u\cdot z}\). For each \(i\), the number of nonzero \(u\)'s with an odd aggregate coefficient is at most \(1+g-(2^r-2)<2^r-1\). Compare coefficients of \(x_i z_J\) for \(1\le |J|\le r-1\), dividing by \((-2)^{|J|}\) and reducing modulo two. The differences between actual and affine blocks of projection size at least two vanish in this comparison because all \(d_B\) moments of those degrees vanish. The target coefficient also vanishes after division and reduction. Therefore the odd aggregate vector on nonzero \(u\)'s has no nonempty moment of degree up to \(r-1\). Add an entry at \(u=0\) if needed to make its constant moment vanish. Its support is less than \(2^r\), so it is zero. Now take \(J\) of size \(r\) with nonzero moment on the one defective projection and \(i\) belonging to that projection. The same coefficient comparison has a nonzero parity contribution from this projection alone, and no contribution from the aggregates, since their relevant coefficients are even. The graph phase has zero coefficient at degree \(r+1\). This is a contradiction.

**Case \(j\ge r+1\).** One defect costs at least \(2^{r+1}-2\) extra blocks and \(h\ge r+1\), already exceeding the budget \(g+h<T\).

Thus \(d_B=0\) for every projection of size at least two. In particular the affine attachment \(v(B)\) is actually present as the unique odd block for each such \(B\).

## Exact lowering of the phase precision

Every actual block with a projection of size at least two other than its affine representative has even multiplicity. The corrections for transferring these coefficients to the affine representative can be carried directly to level \(r-1\) by halving. Consider again the aggregate coefficients of \(\chi_{x_i+u\cdot z}\) by \(F_{\rm aff}\) and by the actual blocks with projection \(\{i\}\). The coefficient of \(x_i z_J\), divided by \((-2)^{|J|}\) and reduced modulo two, makes every nonempty moment through degree \(r\) vanish. For \(|J|=1\), the graph phase coefficient is a multiple of \(2^r\), and for \(|J|\ge2\) it vanishes. The even corrections contribute zero to these parities. After adjoining a possible entry at \(u=0\), the odd aggregate vector has support at most \(g+2<2^{r+1}\), hence vanishes.

For the pure \(z\) terms from the empty projection and \(\gamma_0\eta\), the coefficients of degrees 2 through \(r+1\) show vanishing moments through that range after accounting for the even mixed coefficients. If an odd nonlocal pure \(z\) form survived, the second moment bound would require at least \(2^{r+2}-r-3\) odd forms of support size at least two. But there are at most \(g+1\), which is strictly smaller. All nonlocal pure and mixed aggregate parity coefficients are therefore even.

For completeness the affine family of actual blocks lets us set the new linear residues arbitrarily at level \(r-1\), while preserving the desired \(2^{r-1}q(y)\) part. Start by combining pair parities \(\chi_{y_i+y_j}\) with coefficients \(-2^{r-2}\) whenever that pair occurs in \(q\). For \(C=K\) and \(C=K\setminus\{i\}\), add arbitrary multiples of
\[
\sum_{B\subseteq C,\ |B|\ge2}(-1)^{|B|+1}\chi_{B\cdot y}
=-\sum_{i\in C}y_i\pmod {2^r}.
\]
Adding back the singleton terms gives \(2^{|C|-1}\prod_{i\in C}y_i\), which vanishes at this modulus. The corresponding change in \(M\) is \(1-|C|\), so the change in \(\gamma_0\) is 1. The modification vectors are \((-\mathbf1_C,1)\). Taking differences gives each independent \(\gamma_i\) adjustment, and then the full-set modification changes \(\gamma_0\) independently. This works modulo \(2^r\) for arbitrary residues.

Set these residues to half the aggregate upper coefficients on their nonlocal forms whenever available in the affine family. If an aggregate form occurs only among extra blocks, assign its halved coefficient to one actual block having that form. Include the even transfer corrections already discussed. One-coordinate phases can be set independently by local rotations of the core bits. This reproduces \(Q\) at level \(r-1\). Since every graph below \(2^{r+2}-1+T=6\,2^r-2r-1\) admits this lowering, the stated bound follows.

## Verification and remaining scope

The arithmetic checker tests the integer product bound, illustrates the first nonzero moment estimates with finite Boolean calculations, and calculations the previous 128-vertex certificate. The new lower proof is analytic; these finite checks verify constants and representative identities and do not stand in for the general argument. The complementary random dual search did not produce a smaller witness and makes no nonexistence claim for its sampled cases.
