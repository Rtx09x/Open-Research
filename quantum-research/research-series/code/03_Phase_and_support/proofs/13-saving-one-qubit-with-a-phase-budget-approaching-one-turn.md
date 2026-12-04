# Saving one qubit with a phase budget approaching one turn

For every \(t\ge10\), let \(d=2t+1\). There is an exact symmetric code of distance \(d\) at length

\[
n=d(d-1)=4t^2+2t
\]

with total logical-word phase variation strictly less than \(2\pi\). It saves one qubit relative to the sharp one-turn length \(d(d-1)+1\). Its required budget is \(\pi+O(t^{-1/2})\). Consequently, for every fixed budget strictly between \(\pi\) and \(2\pi\), the exact minimum at that budget is \(d(d-1)\) for all sufficiently large \(t\). This construction uses complex phases. The minimum at the endpoint budget \(2\pi\), and the minimum with two actual real sign reversals, remain open in general.

## Exact reflected construction

Set \(g=d-1=2t\), and occupy the \(d+1\) weights \(w_i=gi\), \(0\le i\le d\). Assign alternating indices to opposite logical words and give weight \(w_i\) squared Dicke amplitude \(\binom di/2^{d-1}\). The diagonal errors through order \(d-1\) cancel by the binomial finite difference. The only detectable positive shift is \(g\), with one zeroth-moment equation for each orientation. Up to a common normalization the magnitudes in those equations are

\[
a_i=\sqrt{\binom di\binom d{i+1}(n-gi)_{\underline g}((i+1)g)_{\underline g}},
\qquad 0\le i\le 2t.
\]

These form a strict increasing sequence up to \(i=t\), then reflect as \(a_{2t-i}=a_i\). For the binomial factors the increase follows by taking adjacent ratios. For the falling factorials pair the terms across the two factors. Every pair has the form \(L_j^2-g^2(i-t)^2\) with \(L_j=(t+1)g-j\) and \(0\le j<g\), so it increases as \(i\) approaches \(t\).

Let \(\theta_i\) be the node phase and assign the adjusted edge angles \(s_i=(-1)^i(\theta_{i+1}-\theta_i)\). Either orientation requires the sum of \(a_i e^{is_i}\) over its parity to vanish, since conjugating an equation does not change its zero. The phase change from node \(i\) to node \(i+2\) is the angular distance between \(s_i\) and \(s_{i+1}\). Thus the sum of the two words' variations is the variation of this single edge-angle sequence.

Set \(s_{2t-i}=-s_i\), \(s_t=0\), and for the left angles take

\[
A=\frac{a_t}{2\sum_{i<t,\,i\equiv t\ (2)}a_i},\qquad
\eta=\frac{A\sum_{i<t-1,\,i\not\equiv t\ (2)}a_i}{a_{t-1}},
\qquad
s_i=\begin{cases}
\arccos(-A), & i\le t-2,\\
\arccos(\eta), & i=t-1.
\end{cases}
\]

Reflection pairs have conjugate phases and equal weights, so both imaginary sums vanish. In the parity containing the center, the real sum is \(a_t-2A\sum_{i<t,i\equiv t}a_i=0\). In the other parity the definition of \(\eta\) makes the real sum zero. For each index of the numerator in \(\eta\), the next index is present in the left center-parity sum and has larger magnitude. Hence \(\eta\le a_t/(2a_{t-1})\). If \(A<1\) and \(a_t<2a_{t-1}\), the angles are available and their monotone path has total variation \(2\arccos(-A)<2\pi\). The node phases follow by integrating \(\theta_{i+1}-\theta_i=(-1)^is_i\) from \(\theta_0=0\). Equivalently these phases can be specified algebraically using \(e^{i\arccos x}=x+i\sqrt{1-x^2}\). The failure of the degree-\(d\) diagonal moment proves exact distance \(d\).

## Exact onset and asymptotic budget

The inequalities \(A<1\) and \(a_t<2a_{t-1}\) hold at \(t=10,11,12,13\) by rational bounds on the square roots. For \(t\ge14\), the exact ratio and Bernoulli's inequality give

\[
\frac{a_{t-2}^2}{a_t^2}
\ge\frac{t^2(t-1)}{(t+2)^2(t+3)}(1-4/t^2)^{2t}
\ge\frac{t^2(t-1)}{(t+2)^2(t+3)}(1-8/t)>\tfrac14.
\]

The last bound is increasing through all \(t\ge14\) and already exceeds one quarter at 14. Thus even the first term \(a_{t-2}\) in the left center-parity sum suffices. Monotonicity gives \(a_{t-1}>a_{t-2}\). At each \(t\le9\), the center magnitude strictly exceeds the sum of all other center-parity magnitudes. The same uniform grid is therefore impossible even with unrestricted phases at those orders. These statements concern the stated minimal uniform support.

For every even offset \(j\) with \(0<j\le\sqrt t/4\), the binomial product ratio of \(a_{t-j}^2\) to \(a_t^2\) is a product of \(2j\) factors at least \(1-2j/t\). It is therefore at least \(1-4j^2/t\ge3/4\). The factorial product ratio is at least \((1-j^2/t^2)^{2t}\ge1-2j^2/t\ge7/8\). Each such \(a_{t-j}\) exceeds \(a_t/2\), and there are order \(\sqrt t\) of them. Hence \(A=O(t^{-1/2})\) and the phase cost is \(2\arccos(-A)=\pi+2\arcsin A\). Conversely any budget below \(2\pi\) permits only opposite-label gaps at least \(d-1\) and needs at least \(d\) transitions. This gives the stated sharp asymptotic budget plateau.

More precisely, for \(j/\sqrt t\to x\) the two binomial ratios together tend to \(e^{-2x^2}\), by summing the logarithms of \((t-ell)/(t+2+ell)\) and \((t+1-ell)/(t+1+ell)\) for \(0\le\ell<j\). The factorial product ratio also tends to \(e^{-2x^2}\) since every \(L_j/(tg)\) tends uniformly to one. In the magnitude ratio their combined square root tends to \(e^{-2x^2}\). The factorial factors alone bound the magnitude ratio by \(\exp[-t j^2/(t+1)^2]\le \exp[-j^2/(4t)]\), so the even-offset sum converges after dividing by \(\sqrt t\) to \(\frac12\int_0^\infty e^{-2x^2}\,dx\). Thus the budget excess has the limit

\[
\lim_{t\to\infty}\sqrt t\bigl[2\arccos(-A)-\pi\bigr]
=4\sqrt{2/\pi}.
\]

In fact the budget threshold is sharp for each \(t\ge10\). On the uniform grid rotate the adjusted edge phases so the center phase is zero, and denote by \(L,R\) the accumulated edge variation to each side, capped at \(\pi\). A left entry has real part at least \(\cos L\), and a right entry has real part at least \(\cos R\). The center-parity equation yields

\[
A\le-\frac{\cos L+\cos R}{2}
=-\cos((L+R)/2)\cos((L-R)/2)
\le-\cos((L+R)/2).
\]

The last inequality uses \(L+R\ge\pi\), which follows from \(A>0\) and the preceding equality. Thus the original phase variation is at least \(2\arccos(-A)\), and the reflected construction attains it. When the total budget is strictly below \(2\pi\), any code at \(n=d(d-1)\) must use exactly this support. Its \(d\) cross-label transitions already exhaust the span and leave no space for further rows or padding. With exact distance \(d\), the sharp length for any budget in \([\pi,2\pi)\) is therefore \(d(d-1)+1\) if \(t\le9\) or if the budget is below \(2\arccos(-A)\). Otherwise it is \(d(d-1)\). The known one-turn construction supplies the longer length.

## What changes if one tries to save more

For \(n<d(d-1)\) and total variation at most \(2\pi\), the shortest allowed cross shift is \(g=d-2\), and some such shift must occur. For \(d\ge5\), every adjacent occupied gap is at least \(g\) by the near-equality packing test. There are at most \(d+2\) occupied rows, and shifts below \(d\) connect only adjacent rows. A shift-\(g\) orientation must cancel its first moment as well as its sum, using the entire phase budget. At this exact equality point complex angles cannot relax the required sign balance.

Indeed a complex moment sequence with total variation exactly \((h+1)\pi\) and vanishing moments through \(h\) must have collinear phases. Averaging projected sign counts implies exactly \(h+1\) changes for every generic real projection. Project so that the first term vanishes. If any term remains, their nonzero projected subsequence has at least \(h+1\) changes. On one side of the projection angle the first term has opposite sign to the first surviving term, adding a change. This contradicts equality. Thus all terms vanish in the same projection and their phases are collinear. For the shift \(d-2\), its real signs must switch exactly twice.

On a reflected minimal support, write the signs of the starts in one shift-\(g\) orientation as positive outside a window and negative inside. Their magnitudes and coordinates are reflection paired. The first centered moment can vanish only if the negative window is symmetric within this orientation. Otherwise the unpaired window entries all have the same sign of the centered coordinate and its first moment differs from zero. The zeroth moment then requires the symmetric window to carry exactly half the total weight. A reflected two-cluster construction with opposite phases on each mirrored pair therefore cannot be used at this shift. Moving to a symmetric phase window replaces it by an exact half-mass identity for the physical square-root edge weights.

An exact finite check finds no code at budget \(2\pi\) strictly below \(d(d-1)\) for \(t=2,3\). With minimal support the diagonal probabilities are fixed by barycentric weights. In each orientation, the first two shift-\(d-2\) equations are examined under all two-switch signs, grouping radicals by rational square class. Every one of 330 placements at \(t=2\) and 5,005 placements at \(t=3\) fails. With one extra row there is at most one unit of slack. A repeated logical label or a lone larger gap would be a unique detected contribution, so only the uniform all-alternating support is possible. Its free affine diagonal polynomial has coefficients \(a,b\). The squared edge interpolation conditions give linear homogeneous equations in \((a^2,ab,b^2)\). For all three extra-row placements at each radius, two rows force a line that misses the square relation \((ab)^2=a^2b^2\).

## The endpoint budget at two and three errors

At length \(d(d-1)\), first consider supports with minimum gap at least \(g=d-2\). A repeated label is possible only with one extra row, and its gap must be at least \(d\), since it otherwise gives the unique term in the diagonal difference at that shift. With the two units of slack in the extra-row case, the checker enumerates all possible padding, gap increments and such single repeats. For a cross-label edge the two endpoint values of the affine probability polynomial have the same sign. Its squared physical edge magnitude hence uses the product \((a+bw)(a+b(w+g))\), even when one same-label repeat is present elsewhere. Whenever an orientation at shift \(g\) is nonempty, its starts must number at least three. Squaring a moment-kernel sequence with three or four starts gives polynomial degree at most zero or two after dividing by squared barycentric coefficients. This yields the homogeneous equations above. The calculation rules out all 461 or 6,434 irregular minimal supports and 42 or 63 extra-row layouts at \(t=2\) or 3, and the onset test rules out the uniform gap-\((d-1)\) grid.

If the minimum gap \(s\) is smaller than \(g\), every such edge is adjacent and joins the same logical label. The shift-\(s\) diagonal difference needs at least \(d-s+1\) edges by the moment test. The internal span of all same-label runs is at most \(d\), which forces \(s(d-s+1)\le d\). For \(1\le s<g\) only \(s=1\) is possible. Its required \(d\) unit edges and the \(d\) cross gaps of at least \(g\) use all available span. The two cross orientations thus have \(t+1\) and \(t\) edges at shift \(g\). For \(t=2\), the smaller group has only two starts and fails the two moments. This proves \(L_2(2)=21\), with \(L_2(t)\) denoting the length at total angular variation at most \(2\pi\).

For \(t=3\), examine the internal span of each run. If any run spans at least two, there are shift-two same-label edges, requiring at least \(d-1\) starts. Each positive-span run with span \(\ell\) gives \(\ell-1\) starts, and across different runs the separation is at least \(2g\). Therefore a single run must contain all \(d\) unit edges. The shift-one kernel on its \(d\) starts is one-dimensional and gives alternating signs up to a common phase. Each neighboring pair of phase increments in that word differs by \(\pi\) modulo \(2\pi\), so its two angular magnitudes sum to at least \(\pi\). Applying this to \(t\) disjoint pairs gives variation at least \(t\pi=3\pi\).

The other possibility is \(d\) doublet runs and one singleton. Each cross orientation at shift \(g\) already uses the full phase budget by its two vanishing moments. Choose labels so the first run belongs to the first word. The orientation from the first word to the second omits the internal first-word increment of the first run and the internal second-word increment of the last run, so both increments must vanish when present. The shift-one diagonal difference again lies in a one-dimensional moment kernel and its terms alternate signs. After accounting for the alternating logical labels, the phases of all unit increments are constant until the singleton and shift by \(\pi\) after it. Therefore the singleton is an endpoint, and every doublet has constant phase. Up to reflection the only support left at \(t=3,n=42\) is

\[
\{0\}\ \cup\ \{6r-1,6r:1\le r\le7\},
\]

with alternating run labels.

The doublet layout is also impossible. Let \(A_r,B_r\) denote the absolute *per-bit-string* amplitudes at weights \(6r-1,6r\), with only \(B_0\) in the singleton. For a shift \(s\) from \(w\) to \(w+s\), the Dicke ladder and binomial normalization supply the weight \((42)_{\underline s}\binom{42-s}{w}\). At shift one the unique signed kernel on seven equally spaced starts fixes the magnitudes of \(A_rB_r\), up to a common positive scale. Rescaling both words by the same factor sets

\[
P_r=A_rB_r=\binom6{r-1}\Big/\left(6r\binom{42}{6r}\right),
\qquad 1\le r\le7.
\]

For each shift-five orientation, use its collinearity to choose signed real physical edge magnitudes \(c_r\) after discarding a common phase and the factor \((42)_{\underline5}\). The actual magnitudes satisfy \(B_r A_{r+1}=|c_r|/\binom{37}{6r}\). Both sequences on the even and odd starts cancel polynomial degrees zero and one, so ordinary equally spaced interpolation gives

\[
c_{2j}=(-1)^j\binom3j E(1+jz),\qquad
c_{2j+1}=(-1)^j\binom2j O.
\]

Every edge is occupied, so \(E,O\ne0\) and \(z\notin\{-1,-1/2,-1/3\}\). Iterating \(B_{r+1}=P_{r+1}/A_{r+1}\), set

\[
X=(EO)^{-2}>0,\qquad Y=E^{-2}>0,\qquad V=B_0^2>0,qquad
D_r(z)=\prod_{j=0}^{\lceil r/2\rceil-1}(1+jz)^2.
\]

Then

\[
 B_r^2=VY^{r\bmod2} X^{\lfloor r/2\rfloor} K_r/D_r(z),
\qquad A_r^2=P_r^2/B_r^2,
\]

where \(K_0=1\) and \(K_{r+1}/K_r=(P_{r+1}\binom{37}{6r}/\binom{3-(r\bmod2)}{\lfloor r/2\rfloor})^2\). In each of the seven diagonal moment equations, group terms into the even and odd runs of the \(B\) and \(A\) amplitudes, including the binomial multiplicity. Pull out the four nonzero scales \(V,-VY,1/V,-1/(VY)\). The resulting \(7\times4\) matrix must have rank at most three. Clear denominators by multiplying its first two columns by \(D_7(z)\) and the last two by \(X^3\). The exact calculation takes four-row minors, cancels powers of the excluded factors \(X,1+z,1+2z,1+3z\), and computes their resultants in \(X\) against the minor on rows \((0,1,2,3)\). The resultants through rows \((0,1,3,4)\) have constant gcd in \(z\) after removing the same excluded factors. Hence no admissible \((X,z)\) can make all minors vanish.

The one-turn construction therefore gives the sharp values \(L_2(2)=21\) and \(L_2(3)=43\).
