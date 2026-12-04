# Exact length at every fixed noninteger phase budget for sufficiently large error counts

Let L(t,B) denote the least number of physical qubits for a two-dimensional fully symmetric code correcting t arbitrary errors, for which at least one collective axis and orthonormal logical basis has combined Dicke phase travel at most Bπ. Count the shorter arcs between consecutive nonzero amplitudes of each word. This condition allows complex amplitudes and arbitrary supports.

**Theorem.** Fix any noninteger B>0 and set b=floor(B). There exists T(B) such that, for every integer t≥T(B),

    L(t,B) = (2t+1)(2t+1−b).

The lower bound holds for every t with b<2t+1. For 0<B<1 equality holds at every t≥1. Also, for each fixed positive integer b, the least phase travel in units of π among all codes at that same length is strictly greater than b at every feasible t≥b and converges to b as t→∞. These statements do not specify an effective threshold in t or allow b to grow proportionally to t.

## The exact discrete construction problem

Set d=2t+1, g=d−b and n=dg. For t sufficiently large, 2g>d−1. Place binomial Dicke populations binom(d,i)/2^(d−1) on the even indices of the grid w_i=gi for the first logical state and on the odd indices for the second. Degree-(d−1) diagonal moments agree by finite differences. All nonzero shifts below d are absent except g. Write H_i for the positive magnitudes on the edges from i to i+1 and fix H_t=1 by rescaling. To satisfy the remaining error equations, on each of the two parity lists independently we need

    sum H_i exp(iφ_i) p((i−t)/sqrt(t)) = 0,     deg p ≤ b−1.

Both choices lift to physical amplitudes. If θ_i is the vertex phase, set θ_0=0 and θ_(i+1)−θ_i=(−1)^i φ_i. Reversing one orientation only conjugates its moments. The total variation of the two logical words is the variation of the entire interleaved list of φ_i, since θ_(i+2)−θ_i is a signed difference of successive edge phases. The degree-d diagonal moment distinguishes the words, so these encodings have exact distance d.

## An exact continuum multiplier with phase travel below Bπ

Assume b≥1. Use the measure ρ(x) dx with ρ=exp(−2x²). Minimize the integral of the absolute value of a monic real polynomial of degree b. A minimizer exists by equivalence of norms in this finite-dimensional polynomial space. Differentiation in the b lower coefficients gives vanishing moments through degree b−1 for the sign of the minimizer. Differentiation under the integral is legitimate since the polynomial has finitely many zeros and ρ has all moments. Such a sign must change b times by the elementary moment sign test. Hence the monic polynomial has b distinct, simple real roots a_1<...<a_b. An overall sign allows the phase to start at zero. These b jumps of π already give the desired vanishing real moments.

Choose a smooth nondecreasing step S from zero to one that is constant outside [−1,1]. Smooth each jump from phase (j−1)π to jπ by π S((x−a_j)/δ), with positive width δ and independently variable centers a_j. Add b independently controlled real phase bumps ∑v_l ψ_l(x) on pairwise disjoint compact intervals away from those centers. Each ψ_l is smooth, nonnegative and nonzero. The intervals may all be in a single plateau. Denote the phase by Φ(x;a,v,δ).

At δ=0 and at the minimizing centers with v=0, the complex b-moment map is zero. Its derivatives in the b centers are real Vandermonde columns scaled by the signed jumps and the positive density. Its derivatives in the b bump parameters are imaginary columns with entries ±∫x^kρ(x)ψ_l(x)dx. The latter matrix is invertible because its determinant integrates a strictly positive Vandermonde on the ordered disjoint intervals, up to column signs. Thus the real 2b-by-2b derivative is nonsingular. The map continues differentiably through δ=0. Each smoothed transition changes the step moment by δ times an integral over [−1,1] of its fixed profile difference times (a_j+δy)^kρ(a_j+δy). This formula extends through zero, and the phase bumps are supported away from every transition. The implicit function theorem gives an exact smoothed zero for every sufficiently small positive δ, with v tending to zero and the parameter derivative still invertible. Its real phase has total variation at most bπ+∑|v_l|Var(ψ_l), which can be chosen strictly below Bπ. Now fix such a δ and parameter vector p*. All parameter changes close to p* change the phase only on one fixed compact interval.

The general smooth complex extension of the Hobby–Rice theorem predates this argument. Here the polynomial moment structure gives the nonsingular multiplier with variation arbitrarily close to bπ that the two interlaced discrete grids require.

## Approximating both physical parity grids

Write j=i−t and x=j/sqrt(t). The exact central normalization of the physical edge magnitudes is

    H_(t+j) = ∏_(k≥1)(1−j²/(t+k)²) · ∏_(v=1,...,g−1)(1−j²/(t+v/g)²)^(1/2).

The first product is binom(2t,t+j)/binom(2t,t) by telescoping. The second follows by pairing the left and right factors in the Dicke ladder magnitudes. Let S_2 and S_4 be the sums of inverse squared and fourth powers of the denominators, with their multiplicities 1 and 1/2. Integral comparison gives S_2=2/t+O_b(t^−2) and S_4=O_b(t^−3) because g=2t+1−b. For |j|≤t/2, expansion of log(1−u) with remainder bounded by a constant times u² gives

    |log H_(t+j)+2x²| ≤ C_b(x²+x⁴)/t.

Both log H and −2x² are ≤−c x² for some c>0 and large t, since log(1−u)≤−u. The mean-value theorem therefore bounds |H−ρ(x)| by C_b(x²+x⁴)exp(−c x²)/t on this interval. On t/2<|j|≤t both H and ρ have exponentially small total polynomial-weighted mass after multiplication by the mesh. The same tail estimate covers the missing Gaussian lattice nodes outside |j|≤t.

Multiply each parity moment sum by its mesh 2/sqrt(t). For every phase near the chosen parameters the preceding estimate replaces H by ρ with O_b(1/t) error, both for the moments and their first parameter derivatives. Constants may also depend on the fixed smoothing and parameter neighborhood. On the full parity lattice, the midpoint rule for x^kρ(x)exp(iΦ(x;p)) has error at most a constant times the squared mesh times the L1 norm of its second derivative. This bound follows by Taylor's formula with integral remainder on each centered cell and summing. The same uniform estimate holds after one parameter derivative. Consequently the two 2b-dimensional real moment maps approach the same continuum map in C¹ with error O(1/t).

For each parity there is an exact discrete zero p_e with |p_e−p*|=O(1/t). Indeed subtract the discrete moment map times the inverse derivative at p* from the identity map. Its derivative has norm less than 1/2 on a fixed sufficiently small ball for all sufficiently large t. Its displacement at the center is O(1/t), so it maps a ball of radius twice that displacement into itself. The contraction theorem gives an exact zero.

Interleave the two tuned phases at their respective nodes. They agree with the unperturbed phase outside a fixed compact interval and differ from it by O(1/t) per node inside. Only O(sqrt(t)) nodes fall inside that interval. Thus the total variation of the interleaved list is at most Var(Φ(.;p*))+O(1/sqrt(t))<Bπ. The neighboring-arc triangle inequality suffices, including at the interval endpoints. This establishes existence of exact finite codes for every sufficiently large t. The matching lower bound n≥d(d−b) for every code with the given budget proves minimality.

At length dg, B=b is impossible by the strict integer-budget theorem. For a fixed t the phase travel has a minimum over the compact space of feasible codes, frames and ordered orthonormal logical bases. It is lower semicontinuous: along a convergent subsequence, keeping only amplitudes that are nonzero in the limit can only decrease travel, by the angular triangle inequality. The lower bound therefore also gives a strict separation for each fixed attainable length. Since every fixed positive excess above b is eventually sufficient, these attained minima tend to b.

## Finite test at 400 errors

For t=400 and budget 2.54, the exact minimum is 639,999 qubits. Here d=801 and g=799. Reflection in the center of the physical grid cancels the first moment independently on each parity. A two-parameter rounded step on each half-grid cancels the remaining complex zeroth moment. Interval contraction proves both exact zeros and bounds the interleaved phase travel below 2.54π (about 2.531π). The general span lower bound gives exactly the same physical length at this specified budget. This example places a concrete finite point on the b=2 branch of the theorem.

For fixed b≥1 and 0<ε<1 there is consequently a finite length advantage to complex amplitudes under a common phase budget. Any real encoding with travel at most (b+ε)π has at most b sign reversals, so its length is at least d(d−b)+b once t≥b. General complex encodings attain d(d−b) for all sufficiently large t. This compares frames at the specified budget and leaves open whether a constructed code might have a different real representation with more sign reversals.

For the unrestricted objective, the comparison gives a quantitative boundary on this method. If a sequence has lengths at most (c+o(1))t² with c<4, the all-frame phase bound implies liminf B/t≥2−c/2. Thus reaching the unrestricted coefficient 3.79311 already requires a linearly growing angular budget. Each fixed-B theorem describes the initial phase thresholds. Extending to linear budgets requires estimates uniform in the number of simultaneous moment equations.
