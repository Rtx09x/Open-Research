# At three errors the exact two-turn minimum is 43

A fully symmetric logical qubit correcting three arbitrary errors, with combined phase travel at most \(2\pi\) in some choice of collective axis and logical frame, requires at least 43 physical qubits. The one-turn construction at \(7\cdot6+1=43\) attains this bound. This statement permits arbitrary complex coefficients.

For a proof assume \(n\le42\). Write \(d=7\), \(g=5\). The two words have disjoint occupied weights, at least seven alternating-label transitions, and every opposite-label separation is at least five. In particular \(n\ge35\). Every nonempty directed shift-five cross list annihilates constant and linear moments and exhausts the full \(2\pi\) phase budget. Its coefficients are real up to common phase, with exactly two sign changes. A shift-six list annihilates the constant moment.

## Supports with all adjacent gaps at least five

There are eight or nine occupied rows. On eight levels the labels alternate, and the squared populations are fixed by the unique signed degree-six barycentric relation. The integer checker exhausts all 11,440 possible supports through length 42. For each support it finds a shift and orientation violating its necessary count of terms, the triangle inequality, or the requirement that the internal block between the two shift-five sign switches have exactly half the mass and half the first moment.

On nine rows the eight gaps have at most two units of excess over five each. At most one adjacent pair can have the same label. Such a pair at distance five or six would furnish a lone diagonal-difference term of its shift. Thus a repeated label is possible only at a unique gap seven at length 42. With strictly alternating labels a single gap six is impossible for the same one-term reason in the corresponding cross list. Two gaps six must have the same orientation and then leave only two shift-five edges in that orientation, which cannot annihilate linear moments.

For nine uniformly spaced levels, the diagonal moment kernel consists of \((-1)^i\binom8i\ell(i)\) for affine \(\ell\), by the binomial finite difference and nullity two. Consequently the positive populations for strictly alternating labels are a binomial times a strictly positive affine function on the nodes. The edge magnitudes \(A_0,\ldots,A_7\) are strictly log-concave, as products of neighboring populations and the positive affine ladder factors followed by a square root. Write the phases of the five even and four odd nodes as \(x_j,y_j\). The two collinear phase lists \(y_j-x_j,x_{j+1}-y_j\) both use all the phase budget. One skips the first increment of the even word and the other skips its last; these increments must be zero. Sums of neighboring phases from the two lists show all word increments have the same value modulo \(\pi\), hence the words are real up to their individual phases, with exactly two flips combined.

If the even word has at most one flip, the monotone ratio proof in grid rigidity applies verbatim to \(e_j=A_{2j}\), \(o_j=A_{2j+1}\), now with both lists indexed by \(0\le j\le3\). The terminal even-word increment already vanishes, so every possible even-word flip occurs inside these indices. If the even word has both flips, the odd word has constant sign. Align both oriented rows on the five even nodes, putting \(E_j=A_{2j}\) and \(O_j=A_{2j-1}\) with \(E_4=O_0=0\). The normalized ratio \(R_j=O_j/(E_j+O_j)\) strictly increases from zero to one by strict log concavity. The same signed weights \(\pm(E_j+O_j)\) on the five nodes annihilate affine polynomials and their products with \(R_j\). A linear factor switching sign at one of the two flip gaps times \(R_j-\lambda\) switching at the other contradicts these equations. This excludes the uniform case.

For one gap seven at length 42, let \(h\in\{0,\ldots,7\}\) be its index and \(w_i=5i+2\mathbf1_{i>h}\). Either the labels alternate or the squared populations change their alternation at the gap. In both cases one orientation of shift five has three terms with starts \(a<b<c\). Their magnitudes must be proportional to \(c-b,c-a,b-a\). Put \(D(z)=\prod_i(z-w_i)\). The squared population at \(w_i\) is \(|\ell(w_i)/D'(w_i)|\) for an affine \(\ell\). On each of the seven tested gaps, adjacent populations have opposite labels and the signs of their barycentric denominators alternate. Thus \(\ell\) has the same sign at the two ends. The three squared edge magnitudes, divided by the squares of the required ratio, are homogeneous quadratics in the two coefficients of \(\ell\). Their equality gives two homogeneous quadratics. The same checker constructs their \(4\times4\) Sylvester determinant and finds it nonzero for all eight hole positions and both label choices.

## Supports with a shorter same-label gap

Let \(s<5\) be the smallest adjacent gap and \(I\) the total span within same-label runs. Vanishing diagonal-difference moments through degree \(6-s\) require at least \(8-s\) distance-\(s\) pairs. These fit into at most \(I-s+1\) positions across the runs, so \(I\ge7\). Consequently \(n=42\), all seven opposite-label transitions have length five and exactly seven units of span are internal to the eight runs.

If \(s\ge2\), achieving \(8-s=I-s+1\) eligible pairs forces all the internal span into one run, and every possible consecutive integer start in that run must be occupied. There are at least four such starts, contrary to minimum gap \(s\ge2\). Hence \(s=1\), and attaining seven distance-one pairs forces all internal gaps to have size one. If \(q\) runs have any internal gap, there are precisely \(7-q\) distance-two pairs. This number is zero or at least six by the degree-four shift-two moments. Thus either one run contains all seven unit edges or seven runs have one unit edge apiece.

The shift-one list has seven terms and must annihilate degree five. Its coefficients alternate along a single real line by its one-dimensional barycentric nullspace. With all seven edges in one run the seven internal word increments alternate between antipodal phases. The sum of their individual distances from zero is at least \(3\pi\), beyond budget. In the other case the shift-one coefficient phase equals the within-doublet increment (up to one common conjugation) plus \(\pi\) for the runs of one logical label. A doubled run at either physical endpoint must have zero internal increment: its outer vertex occurs in neither nearest cross list, and these lists use the full budget. If the singleton run is interior, the alternating sign of the shift-one coefficients and the alternating labels of the runs force these increments to differ by \(\pi\) between the two endpoint runs, since one intermediate label is skipped. This contradicts their two zero increments.

## Elimination at the remaining fifteen-level support

After a possible reflection, the only support left is the singleton at zero followed by the seven pairs \((6i-1,6i)\) for \(1\le i\le7\). Write \(x_i>0\) for the population at \(6i\) and \(y_i>0\) for that at \(6i-1\), with \(y_0\) absent. The shift-one moments on the equally spaced starts \(6i-1\) fix their seven product magnitudes in the binomial ratio \(\binom6{i-1}\). One common rescaling of all populations therefore sets
\[
x_i y_i=c_i=\frac{\binom6{i-1}^2}{6i(43-6i)},\quad 1\le i\le7.
\]
The shift-five magnitudes \(A_i\) on \(6i\longrightarrow6i+5\), \(0\le i\le6\), obey
\[
x_{i+1}/x_i= h_i/A_i^2,\qquad
h_i=(42-6i)_{\underline5}(6i+5)_{\underline5}c_{i+1}.
\]
On the three odd edges the moment ratio is \(1:2:1\). On the four even edges the two moment equations give the signed vector proportional to \((1,u-2,1-2u,u)\). Its first and last terms have the same sign by the exact two-reversal property. Thus \(u>0\), and \(u\ne 1/2,2\) since all edges are occupied. Write \(P=(1,u-2,1-2u,u)\), \(Q=(1,2,1)\), \(A_{2j}=\alpha|P_j|\), \(A_{2j+1}=\beta Q_j\), with \(\alpha,\beta>0\). Put \(v=(\alpha\beta)^{-2}>0\). Set \(a_0=1\), \(a_{i+1}=a_i h_i\) at even \(i\), and \(a_{i+1}=a_i h_i/Q_{(i-1)/2}^2\) at odd \(i\). Then for \(p\in\{0,1\}\)
\[
 x_{2j+p}=x_0\alpha^{-2p}a_{2j+p}\,v^j\left(\prod_{l<j+p}P_l^2\right)^{-1},
 \qquad y_{2j+p}=c_{2j+p}/x_{2j+p}
\]
where the second expression omits index zero.

Group the degree-zero through degree-six population moments into four columns according to left or right position in a doublet and parity of its index, with the singleton included among even right positions. Opposite runs have opposite logical labels, so the four columns must be linearly dependent. Omit the nonzero common scale of each column. For a right column of parity \(p\) the population factor becomes \(a_{2j+p}v^j\prod_{j+p\le l<3+p}P_l^2\) at weight \(6(2j+p)\). For a left column it becomes \((c_{2j+p}/a_{2j+p}) v^{3-j}\prod_{l<j+p}P_l^2\) at weight \(6(2j+p)-1\). This clears denominators using only factors known to be nonzero.

The exact integer elimination multiplies each of these factors by the powers of its weight, giving a seven-row matrix in \(\mathbb Q[u,v]\), and clears rational denominators within columns. Choose its four-row subsets in lexicographic order starting at index zero. Form minors numbered 0, 1, 4, and 13, removing integer content and all powers of \(u,v,u-2,2u-1\). Each must still vanish at any admissible solution. Eliminate \(v\) between minor 0 and each of the other three. All three integer resultants have degree 240 in \(u\), and their primitive greatest common divisor is, up to sign,
\[
u^{12}(u-2)^{52}(2u-1)^{52}.
\]
None of its roots is admissible. This exhausts lengths through 42 and proves the minimum. The support checker uses the Python standard library. The three integer resultants use python-flint 0.9.0.
