# Technical Supplement

## Information Capacity, Precision and Robustness in Hysteretic Computing Networks

Rudra Tiwari

University of Delhi, New Delhi, India

This supplement supplies the detailed mathematical constructions, proofs, and resource calculations for the manuscript. Units retain their own local equation and proposition labels. Switching budgets, allowed interactions, and driving contracts are stated before use; results are transferred between models only when the required hypotheses are preserved. The Scientific Companion contains the executable implementations and exact certificates.

# Unit 1. Worst-case hardware and finite-menu resource laws

All statements below concern the strict, aligned, common-span, pairwise model. They are worst-case resource results, not exact minima for every individual transition table.

## 1. Definitions that prevent an accidental change of claim

Let W_rec(m,q) be the maximum, over all ordered q-command tables on m labeled states, of the minimum number of switches in a reciprocal realization. All codes, helper switches, graph topologies, threshold biases, coupling magnitudes, span, and ordered command heights are designable.

Let W_rec,K(m,q) add only this restriction: **at most K distinct nonzero numerical coupling strengths occur anywhere in the device**. The K values themselves are freely chosen for each device. Their magnitudes and precision are unrestricted. Every individual bias is still an unrestricted real number, degree is unrestricted, and zero edges are allowed. This is a bound on the diversity of interaction strengths, not a bound on the number of edges or on precision.

The compiler uses no more than K_q=2q+14 values, independently of m. Consequently it supplies universal upper bounds for every K>=K_q.

## 2. Why free encodings must be accounted for

Fix command 1 to be the labeled m-cycle

0 -> 1 -> ... -> m-1 -> 0.

Choose the other q-1 transition functions arbitrarily. This gives exactly

m^[m(q-1)]                                             (7)

different labeled tables, for q>=2.

For any particular physical device and a chosen baseline configuration representing logical state 0, all other logical encodings are forced by iterating command 1. Thus a device together with one initial binary configuration realizes at most one table in this family. There are at most 2^N choices of that configuration. This handles arbitrary encodings and auxiliaries; charging zero for encoding choices, or simply counting table parameters without this anchoring, would not be a valid argument.

This anchoring technique was already used in the supplied bounded-incoming-wiring proof. The new step here is the parameter-space count for dense interactions and shared interaction values.

## 3. Counting behavior through parameter-space cells

For N switches, list every lower and upper threshold at every possible environment of its N-1 other bits, the q command heights, and zero. There are at most

S = N*2^N + q + 1

named numerical quantities. Every comparison made by strict quasistatic pulse evolution is a comparison of two such quantities. In particular, this covers baseline stability, next-event selection, stable landings, peak cuts, and chronological event ordering.

If the numerical model has P continuous parameters and every named threshold is affine in them, the nonidentically-zero comparisons give at most

D = S(S-1)/2

hyperplanes in parameter space. On every open cell of their arrangement, all relevant comparisons, hence all valid return maps, are unchanged.

A strict realization uses finitely many strict guards over its finitely many source/command paths. It has an open neighborhood in its allowed parameter space. It can therefore be perturbed away from every nonidentical comparison hyperplane while keeping all implemented transitions valid. Comparisons that are identically equal are fixed structural identities; they cannot be strict operating winners and need not be included as hyperplanes. This justifies counting full-dimensional cells even when unvisited configurations have threshold ties.

The standard elementary arrangement bound is

number of cells <= sum_{j=0}^P binom(D,j) <= (P+1)D^P.   (8)

For completeness, adding one hyperplane can split only those old regions it intersects. The induced arrangement on that hyperplane has dimension at most P-1. Induction on D and P gives the binomial sum via Pascal's recurrence. The second bound follows by bounding every binomial coefficient by D^j<=D^P, with zero terms when j>D.

Any smaller valid device can be padded to N by isolated permanently off switches, without increasing its coupling palette. This lets the count bound all devices using at most N switches.

## 4. A general lower bound with arbitrary real pairwise interactions

For reciprocal interactions the number of free continuous parameters is

P_full = N + N(N-1)/2 + q + 1
           = N(N+1)/2 + q + 1.

The parameters are N biases, all undirected edge weights, q peaks and one span. Multiplying (8) by the encoding factor gives the necessary condition for universality at size N:

m^[m(q-1)] <= 2^N (P_full+1) D^P_full.                  (9)

Independently, universal ordered q-command computation requires N>=q. To see this, use a row whose outputs alternate between two distinct logical states at all q stages, starting from f_0=id. Each output change requires a new physical addition on the common rising path between those peaks; an aligned rising path has at most N additions. Storage also requires N>=ceil(log2 m).

For N>=q>=2, log2 S=O(N) and P_full=O(N^2), so (9) implies

W_rec(m,q) = Omega( [m(q-1) log2 m]^(1/3) ).            (10)

Together with storage and command-stage constraints,

W_rec(m,q) = Omega(max{ q, log m, (mq log m)^(1/3) }), q>=2.

The same cube-root order holds for arbitrary directed pairwise systems, with N(N-1) edge parameters instead. This is an all-architectures counting obstruction; it does not assume the compact compiler, a particular state code, bounded degree, fixed precision, or one-hot memory.

In particular, for two commands, worst-case pairwise hardware cannot be merely logarithmic in the number of states. The richer unrestricted threshold-function model in the scientific companion is a different resource model and is not contradicted.

## 5. Interaction diversity produces a sharper law

For a fixed assignment of K palette labels or zero to undirected edges, the continuous parameters are only

P = N + K + q + 1.

There are at most (K+1)^[N(N-1)/2] such assignments. Palette values may be freely chosen; that freedom is already included in the K parameters. Applying the same arrangement argument yields

m^[m(q-1)]
       <= 2^N (K+1)^[N(N-1)/2] (P+1) D^P.                (11)

Equivalently, with T=m(q-1)log2 m,

T <= N + [N(N-1)/2] log2(K+1)
           + log2(P+1) + P log2 D.                        (12)

This is a joint worst-case resource restriction connecting hardware count, alphabet size, and the number of distinct interaction strengths. It includes arbitrary graph topology and arbitrary real bias precision.

For fixed K and q, the right side is O_K,q(N^2). Hence

W_rec,K(m,q) = Omega_K,q(sqrt(m log m)), q>=2.         (13)

### Matching construction

From the previous proof, with k=ceil(log2 m),

W_rec,K(m,q) <= 4k+2q+2 + min_{a=2^u<=m}
                      [ a + ceil(m/a) + 2aqk ],          (14)

provided K>=2q+14. Let c0=1+2qk. When m>=c0, choose a power of two with

(1/2)sqrt(m/c0) < a <= sqrt(m/c0).

Then a*c0 + ceil(m/a) <= 3sqrt(m*c0)+1, and therefore

W_rec,K(m,q) <= 4k+2q+3+3sqrt(m(1+2qk)).              (15)

For every fixed q>=2 and every fixed K>=2q+14, (13)-(15) prove

W_rec,K(m,q) = Theta_K,q(sqrt(m log m)).              (16)

This is a matching **worst-case growth theorem**. Every table has a realization at that order; some tables require at least that order. It is not an exact numerical minimum formula for each table and does not determine the leading constant.

For two commands, a palette of at most 18 nonzero strengths suffices for the upper bound. The lower bound permits those 18 values, all biases, the span, and both command heights to be real numbers of arbitrary precision. Thus (16) is not achieved by silently quantizing the model or restricting encodings.

### What happens without the palette condition?

The result is the honest gap

Omega((m log m)^(1/3)) <= W_rec(m,q)
                            <= O_q(sqrt(m log m))

for every fixed q>=2. Allowing every edge its own arbitrary strength enlarges the design class, so the finite-palette lower bound must not be applied to that class. Closing this exponent gap is unresolved here.

## 6. Larger command alphabets and finite descriptions

The alternative row-bit compiler gives

W_rec(m,q) <= 2mk+4k+2q+2
                  + min_{a=2^u<=m}[a+ceil(m/a)].          (17)

In particular, if q dominates m log m, this is O(q), matching the elementary Omega(q) stage lower bound in that regime. The interaction palette allowed by this construction then grows with q; this is not an extension of the fixed-K theorem to growing q.

If each scalar parameter is instead chosen from an at-most-2^b-element set, a separate direct counting bound is available:

m(q-1)log2 m <= N + [N(N-1)/2]log2(K+1)
                         + b(N+K+q+1).                  (18)

For unrestricted separately quantized edge weights, omit the palette assignments and replace the last parameter count by N(N+1)/2+q+1. This connects physical hardware with finite numerical descriptions. It is a resource-capacity bound, not a proof that minimum synthesis is computationally hard.

## 7. Exact minimum search: what actually improves

The compact size ceiling replaces the larger ceiling in the existing terminating search for the true minimum. Bias/edge/height fitting for a fixed candidate trace remains strict linear feasibility. The compiler supplies a polynomial-time working design and hence a better upper endpoint for exact minimization.

Neither the construction nor the counting lower bounds make the unrestricted exact optimizer polynomial-time. No NP-hardness claim is deduced from a restricted subproblem. The hardness or efficient-solvability classification of the unrestricted minimum problem remains open.

The distinction is deliberate: (16) resolves a broad worst-case minimal-resource law, while exact instance optimization remains a different question.


# Unit 2. Unrestricted size, numerical precision, and robust capacity

## 1. Classical threshold-circuit input

Horne and Hush, *Bounds on the Complexity of Recurrent Neural Network Implementations of Finite State Machines*, NeurIPS proceedings paper, printed pp.359–366, state on printed p.362 their Lemma 1 attributed to Lupanov (1973): an arbitrary Boolean map with x inputs and y outputs has a feedforward threshold network of size

O( sqrt[y 2^x / (x-log_2 y)] )

in the regime where the denominator is positive. Their Theorem 1 already derives a square-root-in-state-count upper bound for a different recurrent-network architecture. The threshold-circuit synthesis theorem is used as a cited mathematical input.

Source: https://papers.neurips.cc/paper_files/paper/1993/file/afda332245e2af431fb7b672a68b659d-Paper.pdf

Lupanov reference as given there: O. B. Lupanov, *The synthesis of circuits from threshold elements*, Problemy Kibernetiki 26, 109–140 (1973).

This source's matching square-root LOWER bound assumes an optimally encoded feedback register. It is not a lower bound for our unrestricted physical encodings. We explicitly do not transfer it.

## 2. New physical corollary of the circuit bridge

For an m-state q-command table choose k=ceil(log_2 m), extend it arbitrarily to a closed map on all 2^k bit strings, and regard the q next-state maps as one k-input, qk-output Boolean function. For every FIXED q and sufficiently large k, k-log_2(qk)>=k/2. The classical theorem gives

G = O_q(sqrt(m)).

Integer representations may be used for its gates, since each finite Boolean threshold classification has a rational strict separator. Apply Paper 4, Technical Supplement, Unit 8 to obtain

N <= 8k + 4G + 2qk + 2q + 5 = O_q(sqrt(m)).

The finite number of small k values is absorbed into the constant.

**Corollary 2.1.** Every m-state table with a fixed number q of commands has a strict, pairwise-reciprocal, common-span hysteretic realization with O_q(sqrt(m)) switches and O_q(sqrt(m)) flips per command, at freely designed command heights, using unrestricted signed rational interaction strengths.

This improves the companion construction's O_q(sqrt(m log m)) sufficient-size bound by a square-root logarithmic factor in the guaranteed growth rate. It does not establish a finite numeric constant smaller than the table compiler on every table. The code implements the constant-overhead physical bridge and simple/structured circuit front ends; it does NOT implement Lupanov's size-optimal arbitrary-truth-table synthesis algorithm. The corollary is a theorem-level consequence of the cited circuit result, not a measured universal compression ratio.

The existing lower count for fixed q>=2 still gives

Omega_q((m log m)^(1/3)) <= worst-case N_min <= O_q(sqrt(m)).

The unrestricted exponents do not match. Nothing here proves that square-root size is the true unrestricted minimum.

## 3. A self-contained finite-choice coupling bound

Let q>=2 and N be fixed. Suppose each undirected edge weight is chosen from a prescribed set of L possible numerical values, including zero if absence is permitted. Biases, Delta, and command peaks remain arbitrary real numbers, separately chosen for each design. Encodings and counted helpers are unrestricted.

Set

E=N(N-1)/2
    P0=N+q+1
    S=N 2^N + q+1
    D=S(S-1)/2.

There are at most L^E coupling assignments. For each assignment the named upper/lower thresholds at all environments, the peaks, and zero are affine functions of P0 remaining variables. Pairwise equality defines at most D affine hyperplanes. The number of full-dimensional cells is at most

sum_{i=0}^{P0} binom(D,i) <= (P0+1) D^P0.

Within a cell all threshold/endpoint comparisons are fixed, so every strict aligned return map is fixed. Unvisited degeneracies need not be counted separately: any valid finite implementation has an open neighborhood in these P0 variables preserving all of its finitely many strict operational inequalities, hence admits a generic representative with the SAME fixed edge assignment. Identically equal affine forms can simply be omitted.

Consider the family where command zero is the prescribed labeled m-cycle 0->1->...->m-1->0, while the other q-1 command maps are arbitrary. There are exactly m^[m(q-1)] such tables. Once a physical return map and the physical code of logical state zero are specified, that fixed cycle determines the entire encoding. Thus one physical behavior can represent at most 2^N members of this labeled family. Arbitrary encoding does not cost 2^(Nm) in this argument.

**Theorem 3.1.** A necessary condition for size-N universality over this family is

m^[m(q-1)] <= 2^N L^E (P0+1) D^P0.

Equivalently, with b=log_2 L,

m(q-1)log_2 m <= N + E b + log_2(P0+1) + P0 log_2 D.  (1)

A family permitting fewer than N switches can be padded by stable, permanently off zero-coupled switches when zero belongs to the choice set. Alternatively sum the counts over n<=N; this changes no asymptotic statement.

For fixed q, log D=O(N) and P0=O(N). Consequently

N^2(b+1) = Omega_q(m log m),
    N = Omega_q(sqrt[m log m/(b+1)]).

This is a worst-case necessary condition, not a lower bound on every easy table. It assumes a common prescribed finite choice set; the adaptive finite-menu theorem separately handles adaptively chosen menu values. Equation (1) is stronger in a different direction: it allows arbitrary precision in every bias and still exposes the cost of limiting independently selectable edge values.

## 4. From bounded fabrication uncertainty to a precision lower bound

Suppose |W_ij|<=R, and the device is guaranteed to keep the same strict encoded transitions under ALL independent symmetric edge perturbations of magnitude <=epsilon, including edges intended to be zero. Biases, span, and peaks can remain exact and unrestricted. Assume R and epsilon are shared resource limits for the class.

Round each W_ij to a fixed grid of spacing epsilon covering [-R,R], allowing its last grid point to exceed R by less than epsilon. The nearest grid point is at distance at most epsilon/2. Robustness ensures that this rounded device implements exactly the same table with the same encoding. Its grid has

L = ceil(2R/epsilon)+1

values. The rounded matrix remains symmetric. Even if an endpoint lies just outside [-R,R], it is within the permitted perturbation box, which is all the argument needs.

Apply Theorem 3.1 to these rounded devices.

**Theorem 4.1.** Under the robustness assumption above, universality requires (1) with L=ceil(2R/epsilon)+1. In particular, for fixed q,

N^2 [1+log_2(1+R/epsilon)] = Omega_q(m log m).

Thus a universal family with N<=C sqrt(m) must, for sufficiently large m, allow log_2(1+R/epsilon)=Omega_{q,C}(log m), or equivalently polynomially growing range-to-error ratio. Fixed relative coupling precision does not support universal square-root hardware growth.

This does not contradict small logarithmic-size counters: such counters are a structured subset, not a family covering every table. It also does not prove that the bound is sufficient, optimal at every precision, or applicable to stochastic errors without a worst-case tolerance guarantee.

## 5. Compact rules can have exponentially many states

For k-bit increment modulo 2^k, let c_j be the AND of the j least significant bits. c_1 is the input bit x_0; c_j for j=2,...,k uses k-1 threshold gates. Use y_0=1-x_0, one gate, and for j=1,...,k-1 use

y_j = 1 iff x_j+c_j-2c_{j+1} >= 1.

Since c_{j+1}=x_j c_j, this is the required XOR/carry behavior and uses k-1 more gates. One constant-zero gate supplies every output of the reset command. Total G=2k gates, q=2. Paper 4, Technical Supplement, Unit 8 gives

N = 20k+9.

For k=32 this is a 649-switch device with 2^32=4,294,967,296 logical states and two commands: increment and reset. It is NOT a 649-switch implementation of every arbitrary table of that size. The constructor never expands the full logical table. The provided 32-bit witness is checked on sampled transitions, while the algebra and compiler proof establish all states.

Every injective encoding of 2^k states needs at least k binary switches. In this positive-pulse model one can sharpen this to k+1 for a nontrivial full cycle: if all 2^N configurations were used, the all-ones code would be included. Whenever it is baseline-stable, it cannot change under any positive up-and-back pulse: there is no off switch to add and its fixed lower thresholds are negative. It is therefore a fixed point, contradicting membership in a nontrivial full cycle.

Consequently this counter/reset family has

k+1 <= N_min <= 20k+9 < 20(k+1).

This is an explicit constant-factor guarantee and an exact Theta(log m) growth law for this family, not an exact switch count and not a claim to have invented compact counters. More generally, any fixed-q family with G=O(k) circuits receives an O(log m) reciprocal realization through the bridge.

## 6. What has not been proved

- No matching unrestricted lower bound or cube-root upper construction.
- No exact worst-case constants and no exact minimum for every table.
- No claim that an arbitrary real coupling supplies freely readable unlimited information.
- No fixed-precision, fixed-palette, sparse, or prescribed-height version of the square-root compiler.
- No implementation of the classical size-optimal truth-table front end.
- No transfer of a restricted neural-network lower bound to arbitrary hysteretic encodings.

The new connection is a physical compiler that permits established Boolean-circuit results to be used without replacing the reciprocal scalar-pulse dynamics by an external clocked directed network.


# Unit 3. Behavioral capacity and an explicit precision separation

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


# Unit 4. Temporary configurations and a storage obstruction

## 1. A multi-command peak-workspace lower bound

Let f_s:X->X be the commands, |X|=m. Define

U = union_s (image(f_s) \ Fix(f_s)).

**Theorem 1.** Every such N-switch implementation satisfies

2^N >= m + |U|,
    N >= ceil(log_2(m+|U|)).

**Proof.** Fix y in image(f_s) that is not fixed by f_s, and choose x with f_s(x)=y. Consider the pulse from the code of x.

If the pulse has no descending deletion, its peak is the code of y. That configuration is stable at both 0 and H_s. Thresholds do not change while its configuration is unchanged, and stability inequalities are affine in the scalar field; it therefore stays unchanged throughout a repeated pulse. This would give f_s(y)=y, a contradiction. Thus at least one deletion occurs.

Let P be the peak. Its first deletion occurs at a strictly positive lower threshold, so P is not baseline-stable. It cannot equal any required logical code, all of which must be baseline-stable.

Finally a peak P cannot serve two distinct target codes, even if obtained under different commands. If P is peak-stable at heights H and H', then while descending from the larger height to the smaller there is no event: all occupied lower thresholds are below both heights, and aligned descent does not add switches. From the smaller height onward the configuration and deterministic dynamics coincide. The final code is therefore the same.

Choosing one peak for each y in U gives |U| distinct noncode configurations in addition to m logical codes. Count the binary configurations. QED.

This extends the project's existing peak-counting arguments; it is not a claim to have invented transient-state counting. It does not apply unchanged to reversing avalanches, negative-first commands, or time-dependent parameters.

## 2. Saturated memory cannot perform a nonidentity permutation

For a permutation f on m=2^k states, image(f)=X. If f is nonidentity, U contains all its nonfixed states and is nonempty. Theorem 1 gives N>=k+1, irrespective of how freely the logical states are encoded.

An equivalent full-cube explanation is useful. If exactly k switches hold all 2^k distinct states, every binary configuration must be baseline-stable. For every environment of every switch this forces ell_i<0<ell_i+Delta. No positive-pulse descent can then delete a switch. Every return map is inflationary in physical bit inclusion. An inflationary permutation of a finite Boolean cube is necessarily identity.

This is stronger than invoking the absorbing all-ones state alone: a nonidentity permutation may have fixed points that an arbitrary encoding could place at all ones. The peak/full-cube argument handles that freedom.

## 3. Compact specification: an exact complexity barrier

Let phi be a CNF formula on n>=1 Boolean variables. Define a task on ALL 2^(n+1) states (x,b) by

F_phi(x,b) = (x, b XOR phi(x)).

The input is the formula/circuit, not an expanded exponential-size transition table. Every state is required distinctly, not merely the states reachable from one designated starting state. This is not language-equivalent DFA minimization and does not permit merging indistinguishable states.

F_phi is always an involutive permutation. If phi is unsatisfiable it is identity. Its exact physical minimum is then n+1: the storage bound is attained by independent switches with lower threshold -1, common span 2, and a command height strictly between 0 and 1.

If phi is satisfiable, F_phi exchanges at least one pair of states. Theorem 1 gives minimum at least n+2 for ANY encoding, wiring, helper scheme, or choice of parameters in the specified model. More precisely, |U|=2 times the number of satisfying assignments.

**Theorem 2.** On this compact-input family, deciding whether the task fits its storage minimum n+1 is equivalent to CNF-UNSAT. The restricted decision language is coNP-complete. General compact-description exact minimization is therefore coNP-hard; a polynomial-time exact optimizer would imply P=NP.

The standard SAT/UNSAT complexity fact is external classical mathematics, ultimately dependent on Cook's theorem; the physical reduction and its free-encoding lower bound are given above. This is not a proof that P differs from NP.

The reduction also produces polynomial-size existing physical implementations: implement each CNF clause with a threshold gate, conjoin the clauses, and implement XOR using an AND intermediate and a final threshold. Apply the reference polynomial-time forward compiler. Hence supplying a working device together with its compact logical-state specification does not remove this hardness.

### Approximation consequence

A fully polynomial-time approximation scheme for this compact minimization problem would also imply P=NP. Request relative error epsilon=1/(2(n+1)). If phi is unsatisfiable the guaranteed returned feasible cost is below n+2; if satisfiable any feasible cost is at least n+2. The required inverse accuracy is only linear in n. This excludes an FPTAS under P!=NP, not all constant-factor approximations or all useful heuristics.

### The crucial non-consequence

Expanding F_phi into an explicit transition table takes exponential size in the formula input. Therefore this reduction DOES NOT prove hardness of minimization when the input is already an explicit table. That frontier remains open in this work. It also does not prove hardness for every individual structured computation.

## 4. Verifying compact specifications

Given a rational device, a polynomially evaluable canonical code map, and a compact requested transition circuit, a counterexample consists of a logical state and a command. The code, desired output, and actual strict pulse can be evaluated in polynomial time: there are at most 2N events and exact rational arithmetic has polynomial bit cost.

Thus the universal correctness problem lies in coNP. For hardness, supply the forward-compiled device for F_phi but ask whether it implements identity on every required state. All those physical trajectories are promised valid by the forward theorem. The answer is yes exactly when phi is unsatisfiable. Universal verification of this compactly specified family is consequently coNP-complete, even with that validity promise.

This result does not say that a constructive all-size proof is computationally inaccessible. It says there is no general polynomial-time decision procedure for all such compact inputs unless P=NP.

## 5. Computational checks and scope

`code/families.py` implements the formula-to-threshold-circuit reduction and the peak lower bound. `code/run_tests.py` enumerates small formula assignments, verifies the involution and workspace counts, and exercises actual forward-compiled devices. `code/check_workspace.py` checks peaks on closed valid-state subsets of small devices and designated compiled tasks.

Finite checks are implementation tests. The reduction, minimum gap, and all-size lower bound rely on the proofs above.

## External dependency and additional scope guard

The classical complexity dependency is Stephen A. Cook, “The complexity of theorem-proving procedures,” STOC 1971, pp. 151–158, DOI 10.1145/800157.805047. Primary bibliographic record: https://dl.acm.org/doi/10.1145/800157.805047 . the scientific companion does not reproduce Cook's theorem.

The identity witness at the exact storage minimum uses a pulse below the common span. Therefore the physical reduction assumes free command heights (or an amplitude cap permitting both that identity witness and the compiled nontrivial devices). It is not a hardness proof for a separately imposed fixed pulse height above the span. When minimizing an existing device, redesigning heights is allowed, as in the model stated at the beginning.


# Unit 5. Static uncertainty and exact robust synthesis

## R1. Exact robustness of a strict trace

Fix an encoding, installed topology and strict aligned event trace for every logical source/command pair. Let theta denote the independent physical parameters. Endpoint stability, event ordering, winner separation and post-event stability are finitely many strict affine inequalities

g_r(theta) = c_r . theta + d_r > 0.

If the independent static errors obey |delta_j|<=rho_j, the entire trace is valid throughout the closed error box if and only if

g_r(theta) > sum_j |c_rj| rho_j                 (R1)

for every comparison r. Shared physical parameters must be represented by the same coordinate; taking two copies independent would change the uncertainty model.

**Proof.** Each affine comparison has exact minimum g_r(theta)-sum |c_rj|rho_j on the box, attained at a corner. The strict trace comparisons are necessary and sufficient for the specified trajectory. This proves sufficiency and necessity for that trace.

Moreover, if a device has strict aligned trajectories throughout a connected error box, each source/command trace is constant on the box: finitely many strict comparisons remain true in a neighborhood of each parameter point, so the finite-valued trace is locally constant, hence constant on the connected domain. Consequently (R1) is also an exact characterization of robust realization, after enumerating possible traces. This connected-domain argument is an extension of the prior package's input-uncertainty argument, not a claim of a new general principle of topology.

For a uniform radius on a chosen independent set of parameters, the exact supremum is

rho_* = min_(r: ||c_r||_1>0) g_r(theta)/||c_r||_1.

At the supremum a strict inequality becomes equality, so the closed-box guarantee generally holds for rho<rho_* and fails at rho=rho_*. A reported supremum must not be called an attained manufacturing tolerance.

## R2. Sharp noise-to-event capacity

Assume independent bias errors of radius epsilon>0 and strict robust aligned operation. A monotone leg traversing field interval length L can contain e>=1 events only if

L > 2 e epsilon.

Thus the exact universal event-capacity bound is

b(L,epsilon) = max(0, ceil(L/(2epsilon))-1).    (R2)

**Proof.** The trace is constant by R1. On a rising leg let its nominal event fields be h_1<...<h_e. The first event depends with coefficient one on its switching bit's bias, so robustness to its negative endpoint error requires h_1-start>epsilon. Similarly end-h_e>epsilon. Consecutive events involve distinct bits, because the dynamics are aligned. Their independently variable biases can bring the first event up by epsilon and the second down by epsilon. Hence h_(j+1)-h_j>2epsilon. Summing gives L>2e epsilon. The falling-leg proof reverses the inequalities. The ceiling minus one is required by strictness at integer ratios.

**Sharpness.** For any e with L>2e epsilon put alpha=(L-2e epsilon)/(e+1)>0. Take e independent relays, with upper thresholds

U_j = epsilon+alpha+(j-1)(2epsilon+alpha), j=1,...,e,

and common span Delta=L+2epsilon+1. Start them all off, use pulse 0->L->0, and keep the resulting all-on state. Every independent bias perturbation in the closed epsilon-box preserves their order, baseline and endpoint stability. All e events occur on the rising leg; no event occurs on descent. This attains b whenever b>=1. For b=0 an inert device attains zero.

This is a maximum possible event count for the stated tolerance and field interval, not a claim that every target computation requiring at most b events is realizable.

## R3. Distinguishable commands require physical separation

Suppose two positive command peaks H<H' induce different logical outputs from at least one common source. Under the same static bias uncertainty,

H'-H > 2epsilon.                              (R3)

**Proof.** Rising trajectories from the same encoded source have a common prefix. If there were no additional rising event between H and H', the peak configurations would coincide. The larger-pulse descent would reach H in that same state and then follow exactly the smaller-pulse descent, giving the same output. Thus a first additional event exists. Its threshold must be strictly above H and strictly below H' throughout the independent bias box. Vary its own bias by +/-epsilon while keeping the other parameters fixed. The interval containing its nominal threshold has length H'-H and needs epsilon of clearance at both ends. This proves R3.

For commands with prescribed peak intervals [L_s,U_s], adjacent commands that require different maps must satisfy L_(s+1)-U_s>2epsilon. Additional input errors are not silently included: the separation refers to the actual allowed intervals.

No amount of extra hardware removes this particular obstruction while the model, independent bias tolerance, and single-pulse input semantics are unchanged.

## R4. A clock corollary

If a specified engineering clock has ramp speed at most v and reserves a non-overlapping settling delay tau per event, then

T_leg >= L/v + e tau > e(2epsilon/v+tau).

Hence its reliable event rate is strictly below 1/(2epsilon/v+tau). This is a consequence of the additional clock model, not a speed prediction for an ideal hysteron.

## R5. Compression without increasing physical coefficients

Let a table have m logical states, c weak components in its logical transition graph, and arbitrary prescribed waveforms. Suppose a strict realization has fan-in <=k and satisfies a known bound A on the TOTAL event occurrences over all source/command/leg replays. Then it has another realization with

n <= A + (k+1)(2^c-1).                        (R5)

The new realization preserves the common span, each retained bias, and the individual value/sign of every retained coefficient. It has no greater fan-in or total installed-link count, and exactly preserves the active event traces. No coefficients are summed. The same guarantee holds throughout independent row-parameter error boxes, with the same encoding labels and traces projected onto retained bits.

**Proof.** Retain every bit that flips on at least one required trace. There are at most A such active bits. Every remaining bit is frozen on all required transitions, so its value is constant on every weak logical component. Its profile is therefore one of 2^c binary functions on components.

Drop the all-zero profile; its contribution to every retained row is zero. For each other occurring frozen profile retain min(k+1,number of available bits) representatives. For each retained row, replace its frozen parents of a given profile by distinct representatives of that profile, avoiding the row itself. This is always possible: the row has at most k parents, and k+1 representatives leave k alternatives if the row is one of them. If fewer representatives existed, all original candidates were retained and the original row already had enough distinct non-self parents. Keep each corresponding coefficient unchanged.

At every intended configuration the replacement parent has exactly the original parent's value. Thus every retained row has exactly the same threshold at every event and endpoint; all active bits retain their trajectories. Frozen representatives remain stable. Encoding is injective: if two logical codes differed originally, an active bit or an occurring nonzero frozen profile still separates them.

For uncertain coefficients, take any parameter realization of the compressed device. Assign its independent row parameters to the corresponding distinct parameters in retained original rows and choose arbitrary allowed errors in all other original rows. Parent values on the common robust trace coincide. No two independent parameters in one row are merged, and parameters belonging to different rows remain independent. The robust original device then proves all retained comparisons for this compressed realization. This proves the error-box claim.

**Limits.** This operation can change outgoing degree, geometry, and which physical pairs are linked. It need not preserve reciprocity. It does not preserve externally fixed labeled topologies, lower bounds on total installed components, or unwanted parasitic couplings. Parameter/sign bounds must be architectural, not tied to forbidden physical positions. Adding arbitrary errors to missing edges is outside scope.

## R6. No user-supplied hardware cap is needed for robust bounded synthesis

Fix a rational finite machine and rational prescribed waveforms; independent bias tolerance epsilon>0; fan-in cap k; rational bounds on biases, installed coefficients and, if desired, the common span. Require one strict aligned design to work for every parameter realization in the specified box. Topology and encoding may be synthesized. Extra independent installed-coefficient tolerances can be included.

Let the waveforms contain nonzero monotone leg lengths L_1,...,L_ell, across all commands. Define

A = m sum_(j=1)^ell b(L_j,epsilon),
    N = A + (k+1)(2^c-1).                         (R6)

**Theorem.** Existence at ANY hardware count is equivalent to existence at some n<=N. Therefore exact robust feasibility and exact minimum hardware are decidable without a supplied hardware cap.

**Proof.** Apply R2 to every source/command leg, then R5. All coefficient and tolerance constraints survive. For n=0,...,N enumerate injective encodings, allowed supports, and aligned traces. For each discrete choice impose R1 and the rational nominal/actual coefficient bounds. These are finite systems of strict and nonstrict rational linear inequalities. Their feasibility is decidable; if feasible they admit rational points. Enumerating n in order and returning the first feasible witness proves minimality. Exhausting the finite range proves impossibility under the given physical restrictions.

This is an exact general THEORY, not a promise of a quick optimizer. N may be large; c appears exponentially. The provided solver implements fixed-n symbolic synthesis and independent bias-error constraints, not every branch of the all-n general enumeration.

## R7. Reciprocal variant on weakly connected logical tables

If c=1, every frozen bit has the same value in every logical state. Remove all frozen bits and absorb each frozen-one contribution into the affected bias. The remaining interactions stay reciprocal, preserve fan-in and active coefficient bounds, and reproduce all active trajectories. Thus, for reciprocal devices with UNRESTRICTED biases, the same event argument gives n<=A and a terminating exact robust minimum procedure. Independent bias tolerance on retained bits is preserved; additional active-coupling errors can be mapped to the old device while fixing deleted-edge errors at zero.

This corollary does NOT preserve a fixed bias bound. With both reciprocity and bounded biases, an arbitrary auxiliary frozen field cannot be absorbed for free. No such no-cap theorem is claimed here.

## Implementation evidence

`robust_resources.py` computes exact trace margins and radii; the compression control reduces 31 switches to 4 without summing weights, retaining the exact 1/4 uniform-radius supremum. A second control removes reciprocal frozen helpers from 10 to 5 switches while retaining a 1/36 independent-bias radius. The packing tests check every bias-box corner of seven sharp constructions (222 exact replays). R5 and R6 are all-size analytical proofs; these controls do not establish their universality by sampling.

## R8. Optimizing tolerance without an externally supplied hardware cap

Suppose a valid design with a certified positive bias tolerance epsilon_0 is already available under the same prescribed waveforms, fan-in cap and component bounds. For every design with tolerance at least epsilon_0, R6 gives the COMMON hardware ceiling N(epsilon_0). Therefore the best possible bias tolerance, over arbitrary hardware counts, can be optimized by a finite search over n<=N(epsilon_0).

For each encoding/support/trace branch, regard epsilon as an additional real variable and use the affine inequalities of R1. Bounds on actual biases become |a_i|+epsilon<=B. Other fixed error radii contribute constants. First reject branches having no strictly feasible point with epsilon>=epsilon_0. For each remaining branch, maximize epsilon over its closed linear relaxation. The optimum of that relaxation is exactly the supremum for the strict branch: convexly combine an optimizing boundary point with any strict feasible point to approach it while preserving strictness. Unbounded relaxations similarly identify unbounded suprema. With finite actual-bias bound B the objective is automatically bounded by B.

There are finitely many branches. Their maximum supremum is the global tolerance supremum. A separate strict-feasibility test at that value decides whether it is attained; otherwise the algorithm can construct devices approaching it from below, but must not report a non-existent maximizer.

Thus a supplied positive-tolerance baseline is enough to make the all-hardware robustness optimization finite. This is a theoretical exact frontier procedure, not an implemented fast global optimizer. It does not resolve the problem of finding a positive-tolerance baseline under every possible set of physical constraints.

## R9. A finite joint robust resource frontier

For the fixed constraints in R6, every design has a coefficient-preserving representative with n<=N, at most kN installed directed links, and per-leg flip counts bounded by R2. Compression does not increase any of these resources. Therefore every nondominated combination of switch count, installed-link count and switching activity has such a representative. Exhaustively testing the finite discrete choices and their robust linear inequalities determines the complete Pareto frontier within this class.

This is a joint exact characterization by a finite algorithm, not a simple formula for every transition table and not an efficient-enumeration claim. It does not simultaneously impose reciprocity and fixed bias bounds.

For q pairwise distinct single-pulse command maps whose peaks lie in a fixed range of width S, R3 also gives S>2epsilon(q-1) whenever q>=2. Growing the reliable command alphabet therefore requires wider drive range or tighter threshold tolerance, unless the input protocol itself is changed (for example to multi-pulse words). A robust universal multi-pulse decoder does not follow from this counting observation alone.


# Unit 6. Bounded time-varying parameter displacements

## 1. Scope

Static fabrication errors are controlled by robust guard inequalities. Here the guarantee is extended to **time-varying**, adversarially coordinated parameter displacements and applied to the reciprocal unary construction.

The field is still a quasistatic monotone rise and fall. Switching occurs at threshold crossing without an unmodeled finite response delay. Errors may be piecewise continuous in time, with jumps; their evolution must admit a well-defined event process. They need not be random, independent, slowly varying, or fixed during a command. This is not a theorem about arbitrary unbounded thermal noise, fatigue, inertia, switching latency, noisy nonmonotone drive waveforms, or every possible physical material.

A construction can remain correct in this error model without being optimal in tolerance. The bounds below are sufficient; they do not solve the general robustness-optimization problem.

## 2. General trace-tube lemma

Take a finite nominal strict aligned operating trace. Suppose a number `gamma>0` lower-bounds all of its:

* baseline and endpoint stability gaps;
* consecutive event-field gaps;
* separation of each chosen event from all same-direction competitors;
* post-event stability gaps for every bit;
* distances between events and the relevant leg endpoints.

At every configuration visited by the nominal trace, suppose the actual lower and upper threshold of every bit stays within `eta` of its nominal value, at every time. The error may change immediately after a switch and may be correlated across all bits.

If

\[
\boxed{2\eta<\gamma,}
\]

then the actual event process follows the **same bit sequence and the same directions**, with each event occurring in the field interval of radius `eta` around its nominal event field. Every landing state remains stable, no reverse flip or extra avalanche occurs, and the final encoded state is unchanged.

### Proof

Start at the nominal initial configuration. Its stability gaps remain positive, because an adverse threshold displacement costs at most `eta`.

Assume the actual path has followed the nominal path through the previous event. Consider the next nominal rising event at field `h_k` and bit `i`. No error can make bit `i` cross earlier than `h_k-eta`, and by crossing `h_k+eta` it must be enabled. Every other empty bit has nominal upper threshold at least `h_k+gamma`, hence actual upper threshold at least `h_k+gamma-eta>h_k+eta`. Thus none can preempt it. The old occupied bits remain stable: increasing field strengthens their occupied-state inequality, and any state-dependent errors are already covered by the uniform bound.

Immediately after `i` flips, the actual field differs from the nominal event field by at most `eta`. The threshold error at the new configuration costs at most a further `eta`. Every nominal landing-state gap therefore remains at least `gamma-2eta>0`. This argument covers even a jump in the perturbations at the flip. In particular, the selected bit cannot immediately reverse and no other bit can avalanche.

Consecutive event windows are disjoint because their nominal spacing is at least `gamma>2eta`. The same argument, with upper/lower and min/max interchanged, handles a falling event. Events cannot cross an endpoint, and no extra event can be created after the last scheduled event, because endpoint and last-event gaps remain positive. Induction proves the whole trace.

Threshold equality at a trigger uses the usual quasistatic crossing convention. Strict positivity is required for all nontrigger guards and all landing states; the positive tube separation makes the result independent of an infinitesimal crossing convention.

The proof is an all-error guarantee. It does not infer temporal robustness from Monte Carlo testing.

## 3. Application to the universal reciprocal unary compiler

The construction for `H>Delta` has nominal margin

\[
\gamma=d=\min\{\Delta/2,(H-\Delta)/8\}
\]

and no more than five occupied bits anywhere on its operating paths.

Allow the actual parameters to be

\[
\widetilde a_i(t)=a_i+e_i(t),\qquad
\widetilde W_{ij}(t)=W_{ij}+e_{ij}(t),\qquad
\widetilde\Delta_i(t)=\Delta+e_{\Delta,i}(t),
\]

where every individual error has absolute value at most `rho`. The errors on nominally **absent** edges are included. There is still no self-interaction term. Reciprocity may be preserved by requiring `e_ij=e_ji`; the correctness bound itself also permits small asymmetric perturbations. Individual span perturbations are allowed even though the nominal device has one common span.

At a visited state with at most five occupied bits,

\[
|\widetilde\ell_i-\ell_i|\le \rho+5\rho=6\rho,
\]

and

\[
|\widetilde u_i-u_i|\le7\rho.
\]

Thus `eta=7rho` is valid. In particular, the easy conservative condition

\[
\boxed{\rho<d/16}
\]

implies `2eta=14rho<d`, so every transition remains correct for all time-varying errors in this box.

This uniform guarantee does **not deteriorate with the number of logical states**. Although the wiring is dense, only five occupied switches can contribute row-wise coupling error at a time. The many off switches still need protection, but the nominal margin is uniform over all of them. The guarantee simultaneously covers all rows and all transitions; no union-bound probability argument is used.

With `Delta=8,H=16`, all coefficients are signed ten-bit integers, the nominal margin is one, and any per-parameter error magnitude strictly below `1/16` satisfies this conservative guarantee. With `Delta=1,H=2`, the equivalent error bound is `rho<1/128`.

The error model is expressed in the stated `0/1` threshold coordinates. In a physical `-1/+1` spin representation, changing coordinates can turn coupling errors into additional bias errors. Those induced bias errors must also obey the stated bound. Constant occupancy does not automatically control unmodeled forces exerted by nominally off physical components.

A bounded error in the achieved **peak value**, while each leg remains monotone and the baseline is fixed, is also tolerated by reserving its magnitude from the endpoint margin. For example, peak error at most `rho` fits inside the same conservative `rho<d/16` choice: threshold and peak errors cost at most `8rho<d`. This does not license an arbitrarily noisy drive path.

## 4. Bias-only errors and the natural robustness scale

If only biases vary, with `|e_i(t)|<=epsilon`, both thresholds move by at most `epsilon`. The same proof gives the sufficient condition

\[
\epsilon<d/2
=\min\{\Delta/4,(H-\Delta)/16\}.
\]

There are two distinct necessary scales for universal operation with adversarial bias jumps and strict post-event stability.

### 4.1 An individual hysteresis gap must absorb a bias jump

Take an upward flip made with bias error `-epsilon`. Immediately afterward, an adversary may change that bit's bias error to `+epsilon`. No other bit needs to change. At the trigger, the new occupied-state gap is `Delta-2epsilon`. If this is nonpositive, strict stable landing cannot be guaranteed; when negative, the bit is immediately driven back down. Thus any nontrivial strict trace robust to this jump adversary requires

\[
\Delta>2\epsilon.
\]

This is specifically a **dynamic-error** obstruction and is not asserted for a permanently fixed bias offset.

### 4.2 A recurrent machine needs room inside the pulse range

The supplied static-bias analysis already gives the necessary recurrence condition

\[
H>\Delta+2\epsilon.
\]

For completeness, in a strict robust connected bias box, the selected trace cannot change without a tie, endpoint event, or loss of strict stability. Varying the selected bit's own bias by `+/-epsilon` therefore requires every nominal event field to lie strictly inside `(epsilon,H-epsilon)`. The potential proof in the classification note then shows that every flip strictly decreases the midpoint potential when `H<=Delta+2epsilon`, excluding a nontrivial logical cycle. A dynamic guarantee includes this static subcase.

Consequently, universal unary operation against the stated bias-jump adversary requires

\[
\epsilon<\tfrac12\min\{\Delta,H-\Delta\},
\]

while the explicit compiler works for

\[
\epsilon<\min\{\Delta/4,(H-\Delta)/16\}.
\]

These bounds identify the same scaling in the smaller of the intrinsic span and the excess pulse amplitude, within a constant factor of at most eight. The exact optimal constant is not established. The necessity at equality depends on the strict stable-landing convention, which is part of the model here.

## 5. Settling-only machines below the boundary

For the acyclic compiler at `H<=Delta`, the nominal margin is at least `H/8` and at most three bits are occupied. With simultaneous bias, edge, and individual-span errors bounded by `rho`, upper-threshold displacement is at most `5rho`. Thus

\[
\rho<H/80
\]

is a sufficient all-size dynamic-error guarantee for this compiler. Its parameter **magnitudes** grow with transient depth, so this absolute-error statement should not be mistaken for a constant relative-precision or constant-dynamic-range result.

## 6. What this adds, and what remains open

The extension covers bounded time-varying offsets, bounded coupling drift, parasitic couplings on nominally missing edges, and arbitrary correlations within the error box, under quasistatic instantaneous switching. The 60 perturbed-device tests provide additional checks of the implementation; they are static corner-sign stress tests, not proof of the time-varying theorem.

Still unresolved are optimal tolerance for every machine, noise with unbounded support, failure probabilities over a lifetime, temperature-dependent rates, finite switching speeds and races, realistic driving bandwidth, inertial effects, fatigue, fabrication constraints on realizable couplings, and a general physically validated material implementation.


# Unit 7. Guard geometry and robust dual certificates

## Synthesis as coupled discrete and continuous problems

A physical realization combines a state encoding, admissible transition paths, and numerical interaction parameters. Exact synthesis must account for all three choices; solving the parameter inequalities alone does not optimize the state encoding or architecture.

## 2. Three coupled layers

### Logical layer

The task is a finite set X with transformations f_s. Its command compositions, invariant equivalence relations, transient depths and periodic components constrain every realization. An external minimum state count is not the same as the physical switch count: the task's states are stipulated distinct unless the specification explicitly permits quotienting them.

### Representation and causal layer

Choose a fixed injective code c:X->{0,1}^N, the transient paths between codes, and the allowed dependency graph. A physical bit is a Boolean profile on the visited states. These profiles must separate required states and permit one-bit edges in the prescribed directions. The upstream-subsystem congruences and causal-depth theorems restrict which profile families are possible before any numerical thresholds are chosen.

The new modular cover theorem solves this layer exactly for disconnected bounded-size physical factors, by reducing the global code choice to separating profiles. General coupled architectures are not a product of independent factors and require more than that cover.

### Parameter layer

For a fixed code, support, architecture, and finite trace family, write every strict guard in physical field units:

g_r(theta)=a_r^T theta-b_r >0.

These include initial/end stability, event ordering, uniqueness, positive span and stable landings. Allowed pairwise or higher-order interactions select feature columns of A; reciprocal conditions tie columns; numerical input heights and span prescriptions enter fixed terms or equalities. Resource bounds constrain theta and its support.

The resulting feasibility problem is convex/linear for the stated additive affine parameter models. Choosing the right code, transient states, dependency graph and features is the remaining combinatorial part. Conflating these two parts is what makes a good parameter solver sound like a complete efficient minimum-hardware solver.

## 3. Robustness is a distance-to-failure problem on a fixed branch

Suppose additive uncertainty delta lies in a specified compact convex set U and guard r changes by c_r^T delta. Then strict validity for every delta is exactly

a_r^T theta-b_r > h_U(-c_r),

where h_U(z)=max_{delta in U} z^T delta is the support function.

For a box |delta_j|<=rho_j this is the box-error condition sum_j |c_rj|rho_j. For a centered ellipsoid delta=Lz, ||z||_2<=1, it is ||L^T c_r||_2. Correlations matter through U; they should not be silently replaced by independence or cancellation.

This fixed-trace result is standard robust convex optimization specialized to the physical guards, not a new robustness principle. For a connected uncertainty set with strict deterministic operation at every realization, a fixed finite input family cannot change its trace without crossing a forbidden tie/endpoint/landing boundary. That is the reason this branch formulation is useful. Disconnected uncertainty sets or permitted simultaneous events require separate treatment.

## 4. An exact design-versus-obstruction dual

Let Theta be a compact convex allowed parameter set for one fixed branch, and set d_r=b_r+h_U(-c_r). The best common guard margin is

Gamma = max_{theta in Theta} min_r (a_r^T theta-d_r).

Using a probability vector lambda over the guard rows and the finite-dimensional minimax theorem,

Gamma = min_{lambda>=0, sum lambda=1}
              [h_Theta(A^T lambda)-lambda^T d].

This follows by writing the minimum of finitely many numbers as their minimum convex combination, then interchanging max/min for the continuous bilinear objective over compact convex sets.

For Theta={theta:||theta||<=B},

Gamma = min_lambda [B ||A^T lambda||_* - lambda^T d].

Gamma>0 is equivalent to a strictly feasible robust design in that fixed branch. If Gamma<=0, the minimizing weights expose a combination of physical requirements that cannot all be satisfied within the parameter budget. The norm and guard-row scaling must be explicitly fixed; a numerical margin is not invariant under arbitrary rescaling of individual inequalities.

Without bounds or uncertainty, the homogeneous strict alternative reduces to the strict theorem of alternatives: A theta>0 is infeasible iff some nonzero lambda>=0 has A^T lambda=0. The reciprocal-pair certificate in the scientific companion is a concrete application, not a rediscovery of this alternative.

## 5. Feature support as an obstruction-hitting problem

For a homogeneous fixed branch let some columns be always available (e.g. permitted biases) and let the others be optional interaction features. For every nonzero lambda>=0 annihilating the mandatory columns, define

W_lambda={optional columns j : a_j^T lambda != 0}.

A selected support J is feasible **if and only if** it intersects every W_lambda. Otherwise lambda is an exact positive contradiction on the chosen columns. Conversely infeasibility of the chosen columns supplies just such a lambda by the strict alternative.

This is an exact obstruction-hitting characterization for a **fixed representation and trace family**. The witness family may be enormous and is described implicitly. It does not prove the unrestricted physical minimization problem NP-hard, and does not make the outer encoding search disappear.

It does explain resource substitution precisely at this level:

- adding an interaction feature can destroy a previous contradiction;
- tying reciprocal coefficients can create new contradictions;
- limiting incoming links constrains which obstruction-hitting column sets can be selected;
- widening uncertainty or reducing coefficient bounds can make the robust dual nonpositive;
- adding hardware changes the code/trace/feature space, not merely the value of one continuous parameter.

## 6. Useful connections, and forbidden shortcuts

**Automata cascades.** Reset/permutation decompositions explain why upstream blocks and feedback blocks should be separated. They yield the depth and periodicity arguments in the scientific companion. But an abstract cascade may use input-dependent control and state duplications that have not been realized by the required scalar pulses. No automatic physical compiler is assumed.

**Region-based net synthesis.** A bit profile is analogous to a region separating states; the state-profile formulation uses this separation condition. Petri-net state/event separation and its hardness results motivate methods. They do not establish equivalence to this physical synthesis problem, whose input paths, hidden transients, threshold features and strict dynamics differ. An explicit cost-preserving reduction is required to import hardness.

**Potential systems.** An energy-like decreasing quantity supplies architecture-wide impossibility. The weighted certificate enlarges the cases detectable this way. The failure of a particular potential ansatz is not proof of universality.

**Robust optimization.** Support functions unify several uncertainty models on a fixed trace. They do not model temperature, finite switching delay or arbitrary noise without additional physical dynamics.

## Scope

The dual characterization is exact for a fixed representation, trace family, parameter budget, and uncertainty set. Optimizing over representations and traces remains a discrete synthesis problem. Failure of a selected construction is not an impossibility theorem for all architectures.
