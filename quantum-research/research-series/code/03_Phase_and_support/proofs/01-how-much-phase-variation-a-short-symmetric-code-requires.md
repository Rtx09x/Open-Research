# How much phase variation a short symmetric code requires

Let a two-dimensional code in the fully symmetric n-qubit space correct t arbitrary physical errors, with t≥1 and d=2t+1 its required distance. Choose any collective spin axis and any orthonormal logical basis f,g. Read each word's nonzero Dicke amplitudes in weight order. Define V(f) as the sum of the shorter angular distances between consecutive amplitudes' phases on the unit circle. Put B=(V(f)+V(g))/π. For real words B counts the two words' sign changes combined. All statements about necessity apply in **every** choice of axis and basis.

**Unrestricted tradeoff.** B≥d−floor(n/d). If B<d, the words have disjoint supports, and every opposite-label gap is at least g=d−floor(B). If n<dg+d, all adjacent occupied gaps are at least g, including those between rows carrying the same label.

**Sharp first two phase budgets.** If some choice of axis and logical basis has total variation strictly less than π, the minimum length is d². If that budget is increased to π inclusive, the minimum becomes d(d−1)+1. These conclusions allow arbitrary complex words satisfying the indicated budget. In particular one real sign reversal saves exactly d−1=2t qubits relative to nonnegative words. The constructions attaining both values were published previously.

## The cross terms force phase variation

For distinct real nodes, a nonzero signed sequence annihilating every polynomial through degree h must have at least h+1 sign changes after zeros are omitted. Otherwise choose one simple root strictly between the nodes of each successive sign change. Multiplying by the resulting polynomial, with the appropriate overall sign, makes every nonzero term positive.

For a nonzero complex sequence annihilating the same moments, project onto a real line of uniformly random angle. Almost every projection has no zero terms and has at least h+1 sign changes. The probability of a sign change between two terms is their principal angular separation divided by π. Averaging proves its total phase variation is at least π(h+1), independent of its positive magnitudes.

Write N for the weight operator and J₊ for collective raising. The tests J₊ˢ P(N) with deg P≤d−1−s are sums of operators on at most d−1 qubits. Knill–Laflamme therefore forces zero cross compression. At any shift 0≤s<d, a nonempty list of products conjugate(f_{w+s})g_w has vanishing moments through degree d−1−s after multiplication by the strictly positive Dicke ladder factors. This applies also with f,g interchanged. Each matching runs through a subsequence of each word, in increasing index order. Conjugation and the triangle inequality on the unit circle bound its variation above by V(f)+V(g). Thus any such cross shift satisfies B≥d−s.

For B<d, overlap at s=0 is impossible. All opposite-support separations are at least g. The nonzero signed populations |f_w|²−|g_w|² have vanishing moments through d−1, forcing at least d label transitions. Each transition consumes g or more physical weights of span. Hence n≥dg. For B≥d the stated lower bound on B already holds.

There is an additional restriction near equality. Partition the occupied list into runs of a single logical label. Their total internal span is at most E=n−dg. If the smallest adjacent gap s is less than g, its pairs occur only within runs. In a run of span b there are at most b−s+1 pairs at distance s if any exist. Across all runs this is at most E−s+1. The diagonal-difference shift test has a nonzero coefficient at each such pair, since the supports are disjoint. Its vanishing moments through d−1−s require at least d−s+1 pairs by Vandermonde. Therefore E≥d. More precisely the total within-run span itself must be at least d in this case.

## Four turns at the three-error frontier

At n=35, 36 or 37, **every** physical axis and orthonormal logical basis requires combined phase variation at least 4π. Suppose B<4. Opposite labels must be separated by at least four. The diagonal moments force at least seven label changes. If there are exactly seven, the two directed counts are four and three. In each direction the smallest separation is adjacent, since a nonadjacent pair in that direction contains a strictly shorter adjacent change in that same direction. At a minimum separation s≤6 the shift moments require at least 8−s terms. Thus every minority-direction change costs at least five, and all seven changes cost at least 31. Eight or more changes cost at least 32. An internal gap below four would cost at least seven additional units of within-run span, as just proved, exceeding 37.

The earlier whole-pencil support theorem requires at least ten occupied levels on every axis. Ten rows with all gaps at least four span at least 36. At 36 or 37 this leaves exactly ten rows and at most one spare unit. One gap of five cannot occur, since it gives a singleton shift-five pair, whose constant cross moment or diagonal difference cannot vanish. It remains to check step-four grids on [0,36], and their reflection when n=37. Among the nine transitions there must be strict alternation. Seven changes leave a minority directed band with just three terms. Eight changes leave a single nonzero diagonal-difference term at shift four.

Index the ten nodes by i=0,...,9. The signed mass annihilates all polynomials of degree at most six, so the unsigned masses have form binom(9,i) q(i) for a real polynomial q of degree at most two. This follows by the ninth finite difference and the three-dimensional Vandermonde kernel. Write q(i)=a+bi+ci². In each of the two parity lists, the shift-four edge coefficients annihilate polynomials through degree two. At odd starts 1,3,5,7 the coefficients are proportional to alternating binom(3,j). At even starts 0,2,4,6,8 they equal alternating binom(4,j) times a complex polynomial of degree at most one. These are again the full Vandermonde nullspaces by dimension. Thus the squared edge magnitudes, after division by the respective squared binomial factors, must be constant on the odd starts and quadratic or lower on the even starts. The physical squared edge magnitude is proportional to

    binom(9,i) binom(9,i+1) (n−4i)_4 (4i+4)_4 q(i) q(i+1),

using falling factorials and zero padding on the left. Taking three first differences on the odd list and two third differences on the even list gives five homogeneous linear equations on (a²,ab,ac,b²,bc,c²). At 37 their kernel is generated by (1/2,0,−1/2,1,0,0), which contains no nonzero vector of this product form. At 36 the equations force all entries zero if c=0. Otherwise they force b/c=−9 and a/c=13229461613/671881200. In the remaining equation the residual divided by c² equals −1362061236102955031/451424346913440000. This excludes both lengths under B<4. Reflection accounts for the other pad placement.

## The two sharp minima

For B<1 the bound gives n≥d². At n=d² the d transitions already exhaust the full span. There are exactly d+1 occupied nodes 0,d,...,d² with alternating logical labels. The one-dimensional Vandermonde nullspace fixes the two sets of normalized probabilities to binom(d,i)/2^(d−1) on alternate indices. Constant phases on each word give B=0. The diagonal checks follow from the d-th finite difference, and all nonzero shifts smaller than d are absent. The moment of degree d fails. At B=0 this determines both words up to their phases and interchange in the witnessing frame.

For B≤1 the only possible length below d(d−1)+1 is n=d(d−1). Again all span is exhausted, forcing equally spaced nodes w_i=(d−1)i, 0≤i≤d, with the same binomial probabilities. Put s=d−1. The magnitude of the edge from i to i+1 in the shift-s cross equation is proportional to

    sqrt[binom(d,i) binom(d,i+1) (n−w_i)_{s} (w_i+s)_{s}],

with falling factorials. It is positive and unchanged by i↦d−1−i. In the orientation containing i=t, reflection preserves the parity of the starting index and fixes a single central term. The resulting list of magnitudes is an odd palindrome with a positive center. Its phase variation is at most π. A sequence of phases with that total variation fits in a closed semicircle, by lifting successive shorter arcs to the real line. A positive weighted sum on a closed semicircle can vanish only with phases at its two antipodal endpoints. Total variation permits only one switch between them. Vanishing would require a prefix of exactly half the total magnitude. Strict positivity and reflection put half strictly inside the central term. This rules out the last candidate length.

For an explicit upper witness, put s=d−1, n=ds+1. Use nodes 0,s,...,ts and their reflections n−ts,...,n. Assign alternating logical labels, with each node's squared amplitude proportional to 1/|D'(w)| for the product D over these d+1 nodes. Reflection exchanges labels and preserves magnitudes. The signed diagonal moments match by polynomial interpolation. Give the first word positive amplitudes throughout, and reverse the sign of the second word on the right half. Each shift-s edge has a reflected mate in the same logical orientation, with the same magnitude and opposite sign. These are the only possible shifts from 1 through d−1. The central gap has size d and yields a nonzero single cross term at that shift. This realizes exact distance d and B=1.

## Consequence for the unrestricted minimum

The verified unrestricted construction has limsup n_min(t)/t²≤3.79311. Thus every sequence of optimal encodings, allowing new choices of logical basis and physical axis at every t, has liminf B/t≥0.103445. More generally, imposing any nonnegative sublinear phase budget makes the optimal leading coefficient exactly four: the lower bound gives four and the positive gnu code attains it asymptotically. A putative minimum with leading coefficient 5/2 would need liminf B/t≥3/4. These are requirements on the wavefunctions. The optimal length with unrestricted phases is still open.

## What happens at larger integer budgets

For every integer 1≤b≤t and d=2t+1, any code with B≤b requires at least d²−(d−1)b physical qubits. The first two exact minima attain this line at b=0,1. The higher-budget lower bounds apply even to complex amplitudes and irregular supports. Exact minima at b≥2 do not follow.

At every fixed **noninteger** budget B>0 the unrestricted choice of support within this budget has exact minimum (2t+1)(2t+1−floor(B)) for all sufficiently large error counts.
