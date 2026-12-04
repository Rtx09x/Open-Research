# Behavioral capacity and an explicit precision separation

## 1. An explicit, recoverable family of instruction sets

Let k=2r. Write the k-bit register as (u,z), where u,z each have r bits and the integer value of z is sum_j 2^j z_j. Choose a k-by-r integer array A, with each entry in {0,...,2^r-1}. Define two commands:

increment: x -> x+1 mod 2^k;
    query_A:   (g_A(u,z))_b = 1 iff sum_i A_bi u_i >= z, b=0,...,k-1.

Each output bit of query_A is one threshold gate. The increment circuit uses 2k-1 gates, so the combined shared circuit has exactly G=3k-1 gates and q=2. The reference reciprocal compiler gives

N = 24k+5,
    at most 12k+7 additions and 12k+7 deletions per pulse,
    maximum nominal occupancy M = 14k+7.

There are exactly

(2^r)^(kr) = 2^(kr^2) = 2^(k^3/4)

DISTINCT labeled tasks. To recover A_bi, set u=e_i and vary z: A_bi is the largest z for which output b equals one. Thus this count does not confuse distinct parameter arrays with identical behaviors.

All physical realizations use the SAME canonical state codes, independent of A. Each task also needs at least k+1 switches because its increment command is a full nontrivial cycle. Consequently the family has Theta(k) physical hardware cost when arbitrary strengths are allowed.

The two logical commands are labeled. Even modulo state renaming, only the 2^k rotations commute with the fixed increment cycle, so there remain at least 2^(kr^2-k) isomorphism classes. No free-encoding loophole is hidden here.

## 2. Exact asymptotic order of total behavior capacity

Let B_N be the number of distinct pairs of partial strict-pulse return maps on N LABELED binary switches, assigning an invalid symbol to an invalid starting mask/command. Numerical parameters and free positive heights range over the model.

**Theorem 1.** For sufficiently large N,

log_2 B_N = Theta(N^3).

### Upper bound

There are

P = N(N+1)/2 + 3

real parameters (biases, undirected weights, common span, two heights). The named lower and upper thresholds at every environment, zero, and two peaks give at most

S = N 2^N + 3

linear forms. Their pairwise comparisons are determined by at most D=binom(S,2) hyperplanes in parameter space. Every strict pulse and its validity are determined by these comparisons, including comparisons between pre-event and post-event threshold forms.

We count ALL sign strata, not merely open full-dimensional cells: boundary equalities can change which inputs are invalid. The total number of faces of an arrangement of D hyperplanes in dimension P is at most

sum_{j=0}^P 2^j binom(D,j) <= (P+1)(2D)^P.

The recurrence F(D,P) <= F(D-1,P)+2F(D-1,P-1), obtained by adding one hyperplane and counting its induced faces, gives this bound. Degeneracies cannot increase the maximum. Restricting to positive spans/heights cannot increase it either. Since log D=O(N) and P=O(N^2), log B_N=O(N^3).

### Lower bound

Section 1 supplies 2^(k^3/4) distinct return behaviors on N=24k+5 switches. For intermediate N, choose the largest admissible even k and pad with permanently off zero-coupled switches, giving 2^Omega(N^3) behaviors. The canonical subset already distinguishes all these maps; behavior on other masks is immaterial to their distinctness.

This is a count of DESIGN-TIME instruction sets, not N^3 bits of simultaneously stored state. At runtime N binary switches still hold at most N bits.

### What it rules out—and what it does not

A proposed universal replacement of the total behavior count by 2^O(N^2 log N) is false in this model. Improving the arbitrary-table hardware lower bound therefore requires a more selective structural count or another method, not merely that globally smaller count.

The theorem does NOT prove cubic overhead necessary in the reverse circuit compiler. Nor does it close the worst-case hardware gap as a function of m. Our explicit family covers a special collection on m=2^k states, not all m-state tables.

## 3. Finite coupling choices: precision cannot be removed for free

Suppose EVERY task in the A family is to have an N-switch implementation with each undirected weight selected from one common prescribed alphabet of L numbers. Biases, span, and peaks remain arbitrary real numbers. Codes, topology, and helpers may be freely chosen separately for each task.

For fixed edge assignments there are P0=N+3 remaining real parameters and at most D comparisons as above. Any finite valid strict implementation has a generic representative preserving its required inequalities, so at most (P0+1)D^P0 open cells need be counted for implemented tasks. There are L^E assignments, E=N(N-1)/2.

The fixed increment command anchors encoding: once a physical behavior and the physical code of logical zero are chosen, the entire cycle fixes every other logical code. Hence there are at most 2^N ways for one physical behavior to represent members of the labeled family.

**Theorem 2.** Fixed-size universality over the A family requires

kr^2 <= N + E log_2 L + log_2(P0+1) + P0 log_2 D.

In particular,

N^2 (1+log_2 L) = Omega(k^3).

For a maximum budget rather than an exact N, sum the finite counts over n<=N; this changes only lower-order logarithmic terms and not the displayed asymptotic law. One may also pad when the choice alphabet contains zero.

This argument is about one prescribed finite alphabet. The reference adaptively chosen finite-menu bound separately shows that a fixed number K of reusable strengths gives only 2^O_K(N^2) anchored tasks. Thus some members of the present family need Omega_K(k^(3/2)) switches under that restriction, compared with O(k) under arbitrary strengths. No matching fixed-menu upper bound for this special family is claimed here.

## 4. Robustness converts to an unavoidable precision cost

Suppose |W_ij|<=R, and correctness with the same code is guaranteed under every independent symmetric edge perturbation of absolute magnitude at most epsilon, including nominally absent edges. Round to a common grid of spacing epsilon covering [-R,R]. Every rounded edge differs by at most epsilon, so robustness preserves the task. The grid has at most ceil(2R/epsilon)+1 values (with a harmless boundary extension).

Theorem 2 therefore implies

N^2 [1+log_2(1+R/epsilon)] = Omega(k^3).

**Corollary.** For any fixed C, a class covering this entire explicit family with N<=Ck requires

log_2(1+R/epsilon) = Omega_C(k).

At a linear hardware budget, worst-case relative precision must grow exponentially in k. This is unavoidable across all permitted architectures and encodings, not merely poor conditioning of our compiler. It is a worst-case family statement: individual simple arrays can be easier.

The robustness hypothesis is adversarial, independent, bounded STATIC edge error. This is not a theorem about arbitrary stochastic or time-dependent noise, finite-speed dynamics, or feedback calibration.

## 5. Matching precision exponent for this family at a linear hardware budget

The preceding lower bound has a matching order in its LOGARITHMIC precision cost for the supplied O(k)-switch compiler family.

Let S_log be the forward compiler's sum of absolute gate weights and shifted thresholds, including k+1, and put t=2S_log. For the explicit increment/query circuits t is a positive integer with

t <= 16 k^2 2^r.

All unnormalized parameter denominators divide the conservative common integer

D0 = 384000 (2k+1)(4k+1)(k+1)t.

To check this, the weak logic scale has denominator 500(k+1)t, half-integer gate shifts divide 1000(k+1)t, and the remaining fractions use denominators 8, 4(2k+1), 4(4k+1), 12, 24, and divisors thereof. Integer center offsets introduce no new factors. This is a COMMON denominator assertion, stronger than bounding denominators individually.

With q=2 and G=3k-1, the compiler's large parameter is exactly

B=1000(40k^2+2659k+3202).

Every bias and coupling has magnitude at most 100B (a loose bound from the displayed compiler parameters). Its span is Delta=4L+4, where L=max_i(|a_i|+sum_j|W_ij|), hence

Delta <= 400(N+1)B+4 = poly(k).

Rescale all fields and coefficients by Delta. The span becomes one, and all normalized row sums are below 1/4. The integer D_norm=D0*Delta is a common denominator for ALL normalized parameters, including heights; it satisfies

D_norm <= poly(k) 2^r.

Every strictly positive nominal switching guard is therefore at least 1/D_norm. At most M=14k+7 switches are occupied on a nominal trajectory. Independent errors in each bias, edge (including zeros), common span, and command height of magnitude at most

epsilon = 1/[4 D_norm (M+2)]

preserve all guards by induction: one threshold changes by at most (M+2)epsilon including its field/span terms, and a two-threshold comparison changes by at most twice that amount. The residual guard remains positive. The circuit's specified switching order and endpoint are preserved.

Thus this family admits a uniform absolute tolerance of 2^-O(k) after span normalization, with |W|<=1/4. Together with Section 4, the worst-case logarithmic range-to-error requirement at a sufficiently large fixed linear hardware budget is Theta(k).

This is not a complete hardware/precision Pareto frontier, nor a uniform robust linear-size theorem for arbitrary transition tables. It is an explicit all-size family for which the precision cost of remaining at linear hardware is pinned down in exponent order.

Implementation and checks: `code/families.py` and `code/run_tests.py`. The tests enumerate all 65,536 A arrays for r=2 at the logical level, check recoverability, compile representative physical members, and verify the common-denominator and static-error formulas. Actual outcomes are retained under `certificates/`.
