# A bound at every integer phase budget up to the error radius

A two-dimensional fully symmetric qubit code corrects t arbitrary errors. Set d=2t+1. The budget B is the sum, in units of π, of the angular changes of both logical words along their nonzero Dicke amplitudes in a fixed frame. Choose any orthonormal basis and collective axis.

**Theorem.** For each integer 1≤b≤t, if B≤b then n≥d²−(d−1)b. On any translated arithmetic grid of exactly d+1 alternating rows spaced by g=d−b, even arbitrary unused weights at both ends cannot give a code at B≤b. The first claim allows completely irregular supports and complex words.

## Equality in the complex moment test

Suppose nonzero coefficients at ordered real nodes annihilate real polynomials through degree b−1. Almost every real projection of the coefficients has at least b sign changes. If total phase travel equals bπ, almost every projection has exactly b changes. All coefficients then lie on a common real line. In fact, project perpendicular to the first coefficient. If anything survives, the surviving subsequence must still have at least b changes by its moments. A sufficiently small rotation preserves all its signs and can give the first coefficient the opposite sign to the first survivor. This gives at least b+1 changes on an interval of projections of positive measure, a contradiction.

## A simultaneous sign obstruction for two adjacent lists

Let H_0,...,H_(2t) be a strictly positive, strictly log-concave sequence. There is no common sequence of signs σ_i such that the whole list has b≥1 sign changes, its even and odd subsequences each retain all b changes, and both signed lists H_(2j) σ_(2j) and H_(2j+1) σ_(2j+1) annihilate all polynomials in j of degree below b.

Pair each even index with its successor. Set E_j=H_(2j) and O_j=H_(2j+1), j=0,...,t, adjoining O_t=0 with the same sign as the last even index. R_j=O_j/E_j is strictly decreasing down to zero. Let M consist of indices whose two signs differ. Each such index uses one of the b changes. Reversal preserves the hypotheses and interchanges the two types of gaps. Choose the orientation with h=|M|<b. Write D(x)=∏_(m in M)(x−m).

On surviving indices the two signs coincide. Multiplication by the sign of D cancels each sign transition within a mismatched pair: between two surviving indices the parity of these transitions equals the number of intervening roots of D modulo two. Thus the common modified sign pattern has at most b−h changes. There is at least one surviving index because t is always retained. If the number l of remaining changes is less than b−h, place a polynomial root strictly between surviving nodes at each change. The polynomial has degree l; after multiplication by D its even signed moment must vanish, although all surviving terms have the same strict sign. If l=b−h≥1, use a polynomial P of degree l−1 for all but one sign change. At the remaining change choose λ strictly between the adjacent surviving values of R. Then P(j)(R_j−λ) has the desired sign pattern. The difference of the odd and λ times the even moments tested with DP is zero, since deg(DP)=b−1; it is also a sum of strictly same-sign terms E_j σ_(2j) D(j)P(j)(R_j−λ). This proves the obstruction. The convention O_t=0 keeps both moment identities valid even at the boundary.

## Application to an arithmetic grid and then to arbitrary supports

On a d+1-row alternating arithmetic grid the diagonal moments force the squared amplitudes to be proportional to binom(d,i). At physical positions w_i=w_0+gi, the shift-g edge magnitudes are proportional to

    H_i = sqrt[binom(d,i)binom(d,i+1)(n−w_i)_g(w_i+g)_g],   i=0,...,2t.

Here the subscripts denote falling factorials. The sequence is strictly log-concave by the binomial factors and the products of positive affine factors. Write θ_i for the phase at row i. Define an edge phase φ_i=(−1)^i(θ_(i+1)−θ_i) modulo 2π. The total angular variation of φ along the whole list equals πB, because consecutive edge-phase distances are exactly the within-logical distances between θ_i and θ_(i+2). Conjugation on one parity does not change its zero moments.

Both parity lists H_i exp(iφ_i) annihilate all polynomials of degree b−1 or less, from the shift-g detection equations. Each requires variation at least bπ, so if B≤b both attain equality. The collinearity lemma gives a real line for each. The odd list omits the first and last edge while retaining the entire variation, so the first two phases coincide. Both parity lists lie on one line, and their common sign list and each parity subsequence have exactly b changes. The sign obstruction rules this out. If a parity list is too short for its moments, Vandermonde independence already excludes it.

For the unrestricted statement suppose n<dg+b and B≤b. The basic phase bound gives opposite-label gaps at least g. There must be exactly d opposite-label transitions, since (d+1)g>dg+b. Same-label runs have total internal span at most b−1. If one of them contains a pair at shift s<b, every pair at that shift lies in a run and there are at most b−1 starting rows. Their nonzero diagonal-difference list must annihilate moments through degree d−1−s, requiring at least d−s+1>b−1 terms. This contradiction eliminates same-label gaps. Thus there are exactly d+1 occupied rows, strictly alternating. If a gap exceeds g by j, its cost is at least b for j≥b. For 1≤j<b, shift g+j is below distance d and below 2g, so it sees only consecutive rows. Each active orientation must contain at least b−j+1 pairs by the moment equations. These gaps together cost at least j(b−j+1)≥b. Therefore every gap must equal g. The translated-grid exclusion completes the proof.

At b=1 this lower bound is attained by the reflected construction of Aydin, Alekseyev and Barg. For real codes the theorem bounds how many physical qubits can be by allowing b sign changes in some frame. It also applies to smoothly varying complex phases with the same total angular budget.
