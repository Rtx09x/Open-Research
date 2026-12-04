# Technical Supplement

## The Computational Complexity of Hysteretic State-Machine Synthesis

Rudra Tiwari

University of Delhi, New Delhi, India

This supplement supplies the detailed mathematical constructions, proofs, and resource calculations for the manuscript. Units retain their own local equation and proposition labels. Switching budgets, allowed interactions, and driving contracts are stated before use; results are transferred between models only when the required hypotheses are preserved. The Scientific Companion contains the executable implementations and exact certificates.

# Unit 1. Compact-input minimum synthesis and workspace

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


# Unit 2. Explicit-table conditional hardness

## 1. The actual problem being classified

An input is an explicit, total, command-major table T on m distinct logical states. Every state must have a distinct physical code. All helpers count. A physical device has N binary hysterons with

ell_i(x) = a_i + sum_{j != i} W_ij x_j,
    upper_i(x) = ell_i(x) + Delta,

where W is symmetric, Delta>0 is common, signed weights and arbitrary dense wiring are permitted. Command s is one quasistatic positive pulse 0 -> H_s -> 0, with H_s freely chosen during synthesis. Events are strict, unique, interior, and aligned: only additions on ascent and only deletions on descent. Baseline, peak, and landing stability are required. No uncounted state, external reset, or external computation is permitted.

Write mu(T) for the minimum N over ALL allowed codes, parameters, helpers, graphs and event orders. Span can be normalized to one. Polynomial time is measured in the binary length of the FULL table, not in log(m), not in a compact rule, and not in the physical event count.

The new results already apply to two-command tables of the form

T_g = (C_m, g),       C_m(i) = i+1 mod m,

with m=2^k and arbitrary g:[m]->[m]. Thus all logical states are reachable from zero under the first command; hardness is not hidden in inaccessible states.

## 2. External assumption, stated precisely

Assume a uniformly polynomial-time evaluable, secret-key pseudorandom function family

F_{lambda,K}: {0,1}^lambda -> {0,1}^lambda

secure against probabilistic polynomial-time oracle distinguishers. In the security experiment, K is uniformly sampled and the alternative oracle is a uniformly random function. For every such distinguisher the difference in acceptance probabilities must be negligible in lambda.

This is an assumption about a standard mathematical cryptographic primitive, not a claim about a particular deployed cipher. It follows from existence of one-way functions by the HILL pseudorandom-generator theorem and the GGM generator-to-function construction. Those external results are cited in `audit/SOURCES.md`; their proofs are not reproduced here.

The result below uses ordinary polynomial-time security. No exponential-security assumption, random oracle, or nonuniform adversary is required.

## 3. A counting lemma that respects arbitrary encodings

Let B_n count the possible pairs of PARTIAL return maps on all 2^n physical masks, with an invalid symbol for a mask/command that violates the strict rules.

There are

P_n = n(n+1)/2 + 3

real parameters: n biases, n(n-1)/2 undirected weights, Delta and two peaks. The n*2^n named lower/upper thresholds, zero and two peaks give

S_n = n*2^n + 3,       D_n = binom(S_n,2)

possible pairwise-comparison hyperplanes. All physical decisions, including event ordering and invalidity, are determined by their signs. The number of all-dimensional sign strata is at most

A_n = sum_{j=0}^{min(P_n,D_n)} 2^j binom(D_n,j)
        <= (P_n+1)(2D_n)^P_n.

The face bound follows by adding a hyperplane and using
F(D,P)<=F(D-1,P)+2F(D-1,P-1). Equalities are included; there is no reliance on dropping nongeneric invalid trajectories. Consequently B_n<=A_n. Only the upper behavior-count bound is required; the matching capacity lower bound is not used.

For a fixed physical behavior and code e(0), the full-cycle command forces

e(i)=P_C^i(e(0)).

If these codes fail to be distinct, fail to close after m steps, or fail to be valid baselines, there is no realization. Otherwise P_g on these codes determines g uniquely. Thus a physical behavior accounts for at most 2^n labeled tables T_g, even though the encoding is free.

It follows that the number of g with mu(T_g)<=N is at most

M(N) = sum_{n=1}^N 2^n A_n.                         (1)

There are m^m=2^{mk} possible maps g. Therefore, for uniform g,

Pr[mu(T_g)<=N] <= min(1, M(N)/2^{mk}).              (2)

For convenience, a loose fully explicit simplification is

M(N) <= 2^{32 N^3},       N>=1.                    (3)

Indeed log_2 S_n<=2n+1, log_2(2D_n)<=6n, P_n<=4n^2, and log_2(P_n+1)<=3n^2. Hence log_2 A_n<=27n^3. Summing n<=N adds at most N+log_2 N, bounded by 2N^3. The constant 32 leaves extra slack.

Combining (2)-(3),

Pr[mu(T_g)<=N] <= min(1,2^{32N^3-mk}).              (4)

This is an all-architecture counting theorem. It does not bound the numerical precision, fix an encoding, prescribe a switching script, or assert that every individual map is difficult.

## 4. Small circuits imply small physical designs

The reference circuit compiler realizes a k-bit q-command threshold circuit with G gates using

N = 8k + 4G + 2qk + 2q + 5.

For q=2 this is 12k+4G+9. Ordinary Boolean circuits are special cases after constant-overhead conversion to AND/OR/NOT threshold gates. Constants and a hardwired secret key are included in the circuit description; there is no free runtime key memory.

The cycle C_m has an O(k)-gate Boolean circuit. Thus, whenever g has a Boolean circuit of size G, T_g has a reciprocal realization with O(k+G) switches. The numerical construction has polynomial bit complexity for these unit-weight gates and restores every helper after each command.

## 5. The full-table reduction: no exponential-input trick

Fix a constant a>0, to be specified below, and put

k = ceil(a log_2 lambda),   m = 2^k.

For all sufficiently large lambda, k<=lambda and lambda^a<=m<2lambda^a. Given oracle O:{0,1}^lambda->{0,1}^lambda, query it at every input

0^{lambda-k} || x,   x in {0,1}^k,

and let g_O(x) be the first k output bits. Write the ENTIRE table T_{g_O}, including its cycle column.

This takes O(m*poly(lambda)) time and O(mk) output space, both polynomial in lambda because a is a FIXED constant. It is not exponential in the security parameter. The optimizer subsequently receives the table, not the key and not a compact generator.

If O is truly random, g_O is exactly a uniform independent map on m states. If O=F_{lambda,K}, g_O has a Boolean circuit of size at most C*lambda^c for fixed constants C,c independent of a (restriction, hardwiring, and output truncation do not enlarge the evaluation circuit). Including the cycle and physical compiler, for large lambda,

mu(T_{g_O}) <= lambda^{c+1}.                       (5)

The existence of this compact device does not require the distinguisher to know K or to find the circuit.

## 6. Main theorem: explicit-table approximation hardness

**Theorem 1.** Under the PRF assumption, for every fixed 0<epsilon<1/3 there is no randomized polynomial-time algorithm that, on EVERY explicit T_g, with probability at least 2/3 returns a number v satisfying

mu(T_g) <= v <= m^{1/3-epsilon} mu(T_g).           (6)

The theorem includes algorithms returning a feasible design with such a size guarantee. A deterministic or randomized universally correct exact optimizer is a special case.

**Proof.** Suppose A exists. Choose a>4(c+1)/epsilon in Section 5. From m>=lambda^a and (5), for all sufficiently large lambda, pseudorandom instances satisfy

mu(T_{g_O}) <= m^{epsilon/4}.

On A's successful runs,

v <= m^{1/3-3epsilon/4}.

Set t=floor(m^{1/3-epsilon/2}) and accept the pseudorandom hypothesis iff A's output is <=t. For all sufficiently large lambda, the pseudorandom acceptance probability is at least 2/3.

For random g, (4) gives

Pr[mu(T_g)<=t]
       <= 2^{32*m^{1-3epsilon/2}-mk},

which is negligible in lambda. On any remaining random instance, a successful output of A is >=mu(T_g)>t. Random acceptance is therefore at most 1/3+negligible. The distinguishing advantage is at least 1/3-negligible, contradicting PRF security.

A runs in polynomial time in mk, and mk=lambda^{O(a)}. The oracle queries and all threshold computations also take polynomial time in lambda. The distinguisher is a valid uniform PPT algorithm. QED.

For irrational epsilon it suffices to choose a smaller rational epsilon' satisfying 0<epsilon'<epsilon; an algorithm with the stronger original guarantee also has the weaker rational guarantee. Thresholds such as t can then be computed by exact integer-root comparisons.

### Corollaries

1. If one-way functions exist, explicit-table exact minimum synthesis is not in probabilistic polynomial time.
2. The decision problem `mu(T)<=N` is not in BPP under the same assumption: use the threshold t directly in the distinguishing experiment.
3. The conclusion already holds for two commands, one a known full cycle, with no unreachable logical states.
4. No universally guaranteed constant-factor approximation exists under the assumption. More strongly, every factor m^{1/3-epsilon} is excluded for a fixed positive epsilon.
5. Providing a polynomial-size working implementation alongside the full table does not remove the obstruction: generate one with the reference explicit-table compiler before invoking the alleged optimizer. This statement concerns minimizing the same required logical task with redesign allowed, not preserving every unspecified physical configuration of an existing device.
6. The proof remains valid after imposing unit span and freely chosen peaks in any fixed interval (1,1+eta), eta>0. The reference compiler's span-lifting and scaling corollary puts the pseudorandom branch there; restricting the comparison class cannot increase the random branch's count. This is not a prescribed-arbitrary-peak result.

## 7. What the theorem does NOT establish

- It does not prove P!=NP, P=NP, or nonexistence of one-way functions.
- It does not prove NP-hardness of unrestricted explicit-table minimization under ordinary polynomial-time reductions. One-way-function existence is an additional assumption, not known to follow merely from P!=NP.
- It gives no unconditional superpolynomial lower bound and no exponential-time lower bound.
- It does not prohibit fast exact solutions for particular families, useful heuristics, average-case success on restricted distributions, or algorithms without a universal approximation guarantee.
- It does not prove a circuit-size-preserving equivalence between physical and ordinary Boolean minimization. The proof uses forward compilation and physical counting directly.
- It concerns the stated strict aligned model, not arbitrary reversing avalanches, quantum algorithms, or finite-speed materials.

## 8. Relationship to earlier work

The compact-rule CNF reduction remains useful, but is NOT used as an invalid exponential expansion into a full-table NP-hardness claim. This proof instead constructs a table whose size is polynomial in the cryptographic security parameter.

Using circuit minimization to distinguish pseudorandom from truly random functions is established meta-complexity methodology, not invented here. The application-specific points are the reciprocal compiler, the cubic physical count, the free-encoding cycle anchor, and the quantitative approximation exponent.


# Unit 3. Finite-menu approximation thresholds

## 1. A circuit-compiler corollary with a 24-value menu

Restrict the logical circuit to gates whose nonzero input weights are +1 or -1. This includes AND, OR, NOT and constants; every ordinary fan-in-two Boolean circuit has a constant-overhead conversion to this basis. Thresholds may differ from gate to gate. The increment operation can be implemented with an O(k)-gate circuit in this basis, without weight-2 XOR gates.

For q=2, inspection of the reference physical compiler gives the following complete list of possible nonzero edge values. Its symbols retain the meanings in the reference construction:

-L_D, +20, -eps, K, +eps,
    -L_H, +A, -A, Lambda, -20,
    F, 1-a_R-F, 50-a_R-F, 49-F, -49-F,
    4-z_R-F, -F, R_C,
    R_P0/2, R_P1/2, R_Q0/2, R_Q1/2,
    -L_C, -L_M.

There are 24 entries. Coincidences or zero entries only reduce the count. Different roles use distinct edge pairs in the compiler, so summation of two roles cannot silently create extra values. Arbitrary logical fan-out reuses +/-eps; it does not create new edge values.

Bias variation is deliberately NOT bounded. All values can depend on k, circuit size and the shared logical normalization. Uniform positive field scaling and span lifting preserve the menu bound.

**Lemma 1.** Every two-command ordinary Boolean circuit has a reciprocal hysteretic implementation with O(k+G) switches and at most 24 distinct nonzero edge values. The circuit description and physical parameters have polynomial bit length for the circuits used here.

`code/boolean_bridge.py` provides the Boolean front end and a symbolic numerical reconstruction of all 24 menu entries, checked against every actual edge. This is a corollary for unit-weight circuits, not a fixed-menu claim for arbitrary real-weight threshold circuits.

## 2. The sharper count

Fix any constant K>=24, and let mu_K(T) be the minimum over devices using at most K values. For n switches there are at most

(K+1)^[n(n-1)/2]

assignments of palette labels or zero to edges. After such an assignment, every threshold is linear in only

P = n+K+3

real parameters: n biases, K menu values, span and two peaks. The same S=n2^n+3 and D=binom(S,2) comparisons suffice. Counting all sign strata and the cycle-anchored encoding gives

M_K(N) <= sum_{n=1}^N 2^n (K+1)^[n(n-1)/2]
                 * sum_{j=0}^{min(P,D)} 2^j binom(D,j)
             <= 2^{C_K N^2}

for a constant C_K. Thus uniform g on m=2^k states satisfies

Pr[mu_K(T_g)<=N] <= min(1,2^{C_K N^2-mk}).

This permits freely selected real menu values and arbitrary real biases. It is not a quantized-grid argument.

## 3. Stronger approximation obstruction

**Theorem 2.** If secure pseudorandom functions exist, then for every fixed K>=24 and fixed 0<epsilon<1/2, no randomized polynomial-time algorithm can always achieve, with success probability at least 2/3,

mu_K(T) <= v <= m^{1/2-epsilon} mu_K(T)

on explicit two-command tables with a full-cycle command.

**Proof.** Repeat Unit 2 with exponent beta=2 instead of beta=3. Lemma 1 ensures the secret-key branch has polynomial-size designs inside the SAME menu-restricted class being minimized. Choose k=ceil(a log_2 lambda), a>4(c+1)/epsilon, so its optimum is <=m^{epsilon/4}. An alleged approximation outputs <=m^{1/2-3epsilon/4}. Use threshold t=floor(m^{1/2-epsilon/2}). A random table has optimum <=t with probability at most

2^{C_K m^{1-epsilon}-mk},

which is negligible. The same polynomial-time distinguisher contradicts the assumption. QED.

Restricting a problem can sometimes make it harder or easier; the proof does not infer this theorem merely from unrestricted hardness. It proves a count and an efficient small-design branch within the restricted class itself.

## 4. An existing algorithm matches the power of m, not the exact ratio

The reference compact table compiler uses at most 18 values for q=2, hence is available for every K>=24. For k=ceil(log_2 m) its explicit bound is

U(m) = 4k+6 + min_{a=2^u<=m} [a+ceil(m/a)+4ak].

Selecting the best u is polynomial-time; constructing its device is polynomial in the full input size. For m>=1+4k,

U(m) <= 4k+7+3 sqrt(m(1+4k)) = O(sqrt(m log m)).

Every injective physical encoding needs at least ceil(log_2 m) switches. Therefore this existing compiler is a guaranteed

O(sqrt(m/log m))

approximation algorithm for mu_K on all nontrivial two-command tables.

Under Theorem 2, its exponent 1/2 cannot be improved by ANY fixed positive amount by a polynomial-time universally guaranteed algorithm. In standard asymptotic shorthand:

achievable ratio:              m^{1/2+o(1)},
    impossible guaranteed ratio:   m^{1/2-epsilon} for each fixed epsilon>0,

assuming one-way functions exist.

This identifies the best polynomial exponent of a worst-case approximation guarantee for every fixed K>=24. It does NOT fix logarithmic factors, leading constants, exact instance minima, or practical behavior on structured inputs. It is not an analogous matching approximation theorem for unrestricted edge values: there the present conditional lower exponent is 1/3, while the available explicit algorithm gives an exponent 1/2.

## 5. General principle

The two proofs instantiate the same statement. Suppose an architecture family:

1. implements ordinary Boolean circuits with polynomial physical overhead;
2. admits at most 2^{O(N^beta)} cycle-anchored two-command tables at hardware budget N.

Then ordinary PRF security excludes polynomial-time universal approximation within m^{1/beta-epsilon}. Choose the domain polynomially large in the security parameter so the short-rule branch has m^{epsilon/4} hardware, while almost all random tables exceed m^{1/beta-epsilon/2}.

This is an adaptation of classical pseudorandomness-versus-minimization reasoning. The physical architecture determines beta and whether the small-circuit implementation remains inside the same resource class.


# Unit 4. Command-independent exact search

## 1. Remove command heights from the expensive enumeration

At a budget N, use only the intrinsic physical parameters

theta = (a_1,...,a_N, W_12,...,W_(N-1)N, Delta),
    d = N(N+1)/2+1,       Delta>0.

For every switch and every binary environment, list its lower and upper thresholds. Add zero. There are at most S=N*2^N+1 named linear forms, and D=binom(S,2) comparison hyperplanes. Enumerate feasible OPEN sign cells with positive Delta.

The number of cells is at most sum_(j=0)^d binom(D,j)=2^{O(N^3)}. They can be enumerated incrementally by splitting existing feasible regions and solving rational linear feasibility problems. Output-sensitive arrangement enumeration or the incremental tree gives a total 2^{O(N^3)} bit-operation bound: D itself is only 2^{O(N)}, the dimension is O(N^2), and coefficients are small integers. Rational cell representatives have polynomial-in-N bit length by basic-feasible-solution/determinant bounds.

Open cells suffice for EXISTENCE of a valid encoded task, even though all sign strata were needed to count every possible partial map in Unit 2. A successful finite task uses finitely many strict guards. It has an open neighborhood preserving those guards. Perturb intrinsic parameters off all nonidentical comparison hyperplanes and perturb peaks off all threshold values. Unvisited degeneracies may disappear; the required encoded transitions remain valid. Identical affine forms are omitted, not forced to have an artificial strict order.

## 2. One physical cell supplies all freely chosen command heights

For a representative theta, list its distinct positive lower/upper threshold values, with zero as the first boundary. Sample one rational height in each open interval between successive values, and one above the final value.

For each sample, simulate the pulse from each of the 2^N masks. Record its final mask or an invalid marker, and record which masks are baseline-stable. This produces a catalogue of at most

L <= N*2^N+1 = 2^{O(N)}

partial return maps. Equal maps can be deduplicated while retaining one usable interval.

All comparisons between intrinsic thresholds have fixed signs throughout the cell. Inserting a height into a particular ordered interval fixes all threshold-versus-height comparisons as well. Consequently each sampled partial map is the same throughout its cell and height interval. Every task realization has a generic representative in one of these catalogues.

The last unbounded interval need not be stored as an infinite rational object: any finite subinterval above its lower endpoint yields the same maps. Every sample pulse contains at most 2N events, so building a catalogue costs 2^{O(N)} polynomial-bit arithmetic operations.

## 3. Given a code, each command can be chosen independently

Fix an injective encoding e:[m]->{baseline-stable masks}. A logical command f_s is realizable in this catalogue exactly when one partial map P satisfies

P(e(i))=e(f_s(i))       for every logical state i.

Check that membership separately for every command. There is no need to enumerate L^q joint height assignments.

Even when several commands select the same catalogue interval, assign them distinct rational heights inside that interval. q distinct points require only O(log q) extra bits beyond its rational endpoints. If distinct heights are not required, a common sample suffices.

This step assumes command labels are not constrained to a predetermined amplitude ordering. It does not solve the arbitrary-prescribed-height variant. Sharing a single encoding and a single intrinsic parameter vector is essential: commands cannot choose incompatible devices.

## 4. General exact time bound

Enumerate all injections of the m logical states into the baseline masks, at most 2^{Nm}. For each candidate, perform the command-membership checks above.

**Theorem 1.** The explicit-table budget decision problem can be decided in

2^{O(N^3+Nm)} * poly(mq)

time under the stated model. The exponential factor does not contain q. If m>2^N, reject immediately.

Since a yes-instance has m<=2^N, this is also a fixed-parameter algorithm in N with a conservative doubly exponential parameter dependence. It does NOT make synthesis polynomial-time as N grows.

If a device with fewer than N switches exists, pad it with isolated permanently off switches whose thresholds lie above the selected peaks. Therefore a budget decision can use exactly N switches. For q with repeated columns, columns may additionally be deduplicated: the same physical return map supports arbitrarily many distinct heights in its open interval.

## 5. A full-cycle command forces the complete encoding

Suppose one designated command f_c is a full cycle on all m logical states. Choose a catalogue map P_c and one baseline mask v to encode logical state zero. Iteration forces every other state code:

e(f_c^j(0))=P_c^j(v),       j=0,...,m-1.

Reject if an iteration is invalid, hits a nonbaseline mask, repeats too soon, or fails to close at m. Otherwise the entire injective encoding is fixed. Test all remaining commands by catalogue membership.

There are at most L*2^N such anchor choices, not 2^{Nm} arbitrary encodings.

**Theorem 2.** With a designated full-cycle command, budget feasibility is decidable in

2^{O(N^3)} * poly(mq)

time, even when q is part of the input. An explicit encoding and rational physical witness can be returned.

This is a refinement of the reference encoding-propagation observation, not a new discovery that reachability can force a code. The improvement is separating intrinsic parameter cells from the command-height choices, so the many-command search does not acquire an exponential q dependence.

If a verified construction supplies a ceiling B=O(log m), testing budgets up to B gives a quasipolynomial exact algorithm

2^{O((log m)^3)} * poly(mq).

That is not polynomial and does not contradict Unit 2. It applies where such a small ceiling and the cycle anchor are available, not to every arbitrary table.

## 6. What the executable part actually establishes

`code/build_atlas.py` constructs complete intrinsic parameter-cell trees for N=1 and N=2 only. It uses numerical linear programming to propose certificates. `cell_search.verify_tree` checks the entire branching coverage, every rational feasible representative, and every infeasible strict-Farkas certificate using exact Fraction arithmetic. The stored atlases are:

- N=1: 3 comparison hyperplanes, 9 tree nodes, 3 feasible open cells.
- N=2: 21 comparison hyperplanes, 4,531 tree nodes, 432 feasible open cells.

`height_atlas.py` constructs every positive-height interval's map catalogue, searches encodings, propagates full-cycle encodings, and produces distinct usable command heights. The tests compare anchored search with exhaustive search on 350 cases and replay 246 selected distinct-height combinations. Altered atlas representatives are rejected.

For free command labels, all explicit two-command tables at the tested sizes were checked by catalogue membership:

| Switches | Logical states | All labeled tables | Realizable tables |
|---:|---:|---:|---:|
| 1 | 2 | 16 | 7 |
| 2 | 2 | 16 | 7 |
| 2 | 3 | 729 | 52 |
| 2 | 4 | 65,536 | 337 |

The one-switch count is 7/16 when command labels may be assigned freely to heights, compared with 5/16 under a prescribed order of the labeled heights. The two counts refer to different driving contracts.

These are complete small-N mathematical certificate checks, not a benchmark claiming scalability. The supplied implementation does not build a large-N atlas or demonstrate an efficient general exact optimizer.


# Unit 5. Complexity classes and rational certificates

## 1. The decision formulation

Define HYSTERETIC-SIZE(T,N) to ask whether the complete table T has a realization using at most N switches. We consider nontrivial inputs m>=2. The input includes the full table and a binary budget N. All logical states remain distinct; this is not ordinary language-equivalent finite-automaton minimization.

The reference general compiler gives a polynomial size ceiling U(m,q), for example mq+3m+2q+2. If N>=U, a yes answer is immediate using that construction. Otherwise N is bounded by a polynomial in the full input length.

## 2. Why unrestricted real parameters do not prevent NP membership

A witness can contain:

- all m distinct binary codes;
- for each of mq source/command pairs, the ordered additions and deletions, at most N per half;
- rational biases, symmetric edge weights and peaks, with span normalized to one.

Once the codes and event orders are fixed, every operational condition is a rational linear equality or strict inequality in the numerical parameters: baseline stability, event positions, unique next winner, stable landing, strict peak and final stability, and the correct final code. The number of variables and conditions is polynomial in m,q,N. Coefficients have polynomial bit size; in the direct threshold form they are small integers.

A feasible strict rational linear system has a polynomial-bit rational witness. One way to see this is to introduce a common slack delta with 0<delta<=1 in every strict inequality and maximize delta. Splitting free variables into positive and negative parts gives an ordinary rational linear program with a finite optimum. Whenever the original system is strictly feasible, the optimum is positive. Choose a basic optimal solution; Cramer's rule and determinant bounds give polynomial bit length in the matrix description. Equalities and nonnegative slacks are included explicitly. The construction is about existence of a short witness, not an assumption that an arbitrary given real design is already short.

The verifier can instead replay the rational device directly. There are at most 2N events per pulse. All threshold sums, strict comparisons, validity tests and endpoint checks take polynomial bit time.

**Proposition.** HYSTERETIC-SIZE belongs to NP. For a fixed finite-menu version, the same conclusion requires either a polynomially bounded (in particular, unary-encoded) hardware budget or a polynomial universal hardware ceiling inside that menu class. Include edge palette labels in the witness and verify the numerical menu constraint. For two commands and at least 24 nonzero strengths, the bounded-weight Boolean circuit compiler provides such a ceiling. An unrestricted compiler ceiling alone does not justify the claim for a smaller menu.

This makes explicit the short-witness argument underlying the reference QF_LRA synthesis formulation.

## 3. Optimization with an NP oracle

The budget question is monotone: a smaller realization can be padded. Using the known polynomial ceiling U, binary search asks O(log U) NP decision queries to obtain the exact minimum count. Standard bounded-witness self-reduction then retrieves a rational design. Thus exact count is in FP^NP, and the search version has the corresponding oracle upper bound.

The witness-prefix queries here are general NP queries. This is not a claimed search-to-decision reduction using only the unaugmented HYSTERETIC-SIZE oracle.

This is a classification, not an efficient ordinary algorithm. Without the oracle, Unit 4 gives explicit finite enumeration procedures.

## 4. Status table

| Input and question | Status in the supplied research |
|---|---|
| Compact rule: attain the bare storage minimum | coNP-complete on the reference CNF family |
| Compact rule: universally fast exact optimization | would imply P=NP, by the reference reduction |
| Full explicit table: budget decision | in NP |
| Full explicit table: fast exact optimization | excluded assuming one-way functions exist, by Unit 2 |
| Full explicit table: approximation m^(1/3-epsilon), arbitrary weights | excluded under the same assumption |
| Full explicit table: approximation m^(1/2-epsilon), fixed K>=24 menu | excluded under the same assumption |
| Full explicit table: NP-hardness under ordinary reductions | NOT established here |
| Full explicit table: impossibility under only P!=NP | NOT established here |
| Full explicit table: unconditional superpolynomial or exponential lower bound | NOT established here |
| Parameterized exact synthesis | finite algorithms in Unit 4 |

The cryptographic assumption is not equivalent to P!=NP. In particular, the new explicit-table theorem must not be paraphrased as "an efficient optimizer proves P=NP." What it proves is that such an optimizer would rule out one-way functions through the indicated pseudorandom-function distinguisher.

## 5. Why an obvious NP-hardness transfer was not used

The forward compiler maps logical circuits to physical machines with a linear size overhead. The reverse compiler maps physical machines to circuits with a larger polynomial overhead. Those translations do not preserve a sharp size threshold in both directions. Therefore a generic claim that circuit minimization is hard does not automatically yield an ordinary many-one hardness reduction for the physical exact-minimum problem.

Unit 2 bypasses that gap: it directly counts small physical behaviors, handles arbitrary encodings with a cycle anchor, and translates efficiently evaluable pseudorandom functions into small physical designs. No size-preserving reverse compiler is needed.

## Mathematical scope and reproducibility and impossibility are separate tasks

Checking a proposed device for a complete table is polynomial. Proving that every smaller device fails need not have an equally short certificate. A solver timeout is no proof of impossibility. The small complete atlases in the scientific companion have exhaustive branching and exact dual certificates; that particular evidence standard must not be generalized to arbitrary solver UNSAT messages.


# Unit 6. Constraint-based exact synthesis

## 1. Variables and model

Input: an explicit command-major table with m states and q commands, and a switch budget N. Common span can be set to one without loss by positive scaling. Variables are real biases a_i, real signed symmetric weights W_ij, free positive peaks H_s, and Boolean code bits c_ti for each required logical state t. All codes must be distinct. There is no predetermined state code, wiring graph, strength palette, or switching script.

For each source/command pair introduce N ascending and N descending event slots. A slot has Boolean one-hot hit indicators, a real field, and updated configuration bits. Unused slots form a suffix on each half and leave the configuration and field unchanged.

A switch permutation lets the first code's occupied bits be placed first; this is a genuine symmetry reduction, not the stronger and generally false assumption that its code is all zero. Command heights are NOT required to be in label order.

## 2. Exact constraints

For an active ascending event:
- exactly one off switch is selected;
- its upper threshold equals the slot field;
- the field strictly exceeds the previous field and is strictly below H_s;
- every other switch is strictly stable immediately before the event;
- all switches are strictly stable immediately after the selected addition.

Descending events use an occupied switch, its lower threshold, decreasing positive fields, and deletion. Baseline, peak, and final configurations are strictly stable; the final configuration equals the target logical code.

A threshold sum contains terms `ite(bit, W_ij, 0)`. These select a real variable using a Boolean condition. They do not multiply two unknown real numbers. The resulting formula belongs to quantifier-free linear real arithmetic with Boolean structure (QF_LRA). Its size is polynomial, bounded coarsely by O(mqN^3).

The peak-workspace lower bound from Unit 1 can reject an inadequate N before any solver search.

## 3. Soundness, completeness, and rational witnesses

A satisfying model gives distinct baseline codes, reciprocal parameters, and unique valid event traces with correct endpoints. Strict pre-event stability of all other switches excludes an earlier crossing; landing constraints exclude avalanches or reversal. The trace is therefore the actual physical trace.

Conversely, a physical realization has at most N events per half. Place them into the initial slots, then pad. All constraints hold. Switch relabeling permits the optional first-code symmetry break. No restriction is imposed on the freely chosen heights' ordering.

After fixing Boolean decisions, the constraints are rational linear equalities/strict inequalities. A feasible such system has a rational witness. Thus exact rational replay can check satisfiable solver outputs without trusting floating-point tolerances.

## 4. Implementation and certificate limits

`code/synthesize.py` writes ordinary SMT-LIB and optionally invokes the installed Z3 shared library through its public C API. Each SAT witness is exported as rational strings, then replayed using both the integer simulator and the reference exact simulator. All physical input states/commands in the requested explicit table are checked.

UNSAT is only a solver report in this prototype: no standalone independently checkable SMT refutation certificate is exported. UNKNOWN, including timeout, is not evidence of impossibility. Known mathematical lower bounds must be separately identified when claiming an exact minimum.

The bundled runs are small demonstrations, including toggle, toggle/reset, a three-cycle, and identity/reset. Their detailed statuses and timings belong in `certificates/synthesis.json`; this note deliberately does not hard-code a success result or minimum inferred from a timeout.

The formulation does not settle the computational hardness of unrestricted explicit-table minimization. It removes several artificial search restrictions and supports exact witness checks, but an exact constraint formulation is not an efficient general optimizer.


# Unit 7. Robust feasibility and a restricted feature-selection reduction

## C1. A polynomial-size fixed-hardware encoding

For fixed n, explicit finite rational waveforms and a logical transition table, the entire strict aligned synthesis problem can be encoded in quantifier-free linear rational arithmetic with Boolean choices.

Introduce: n biases, a positive common span, pairwise coefficients; m*n encoding bits; and for each source, command and monotone leg, up to n event slots. Each slot chooses zero or one winning bit. Used slots form a prefix. A chosen bit has the appropriate pre-event value, is flipped once in the permitted direction, has its event field exactly at its threshold, precedes all competitors, occurs strictly between the previous field and the leg endpoint, and leaves every switch strictly stable. An unused slot requires endpoint stability and copies the previous configuration. Each final configuration equals the encoded target. Encodings are distinct.

This formula is sound because the constraints force the event-driven physical dynamics. It is complete because each aligned trace has at most n events on a leg and can be padded with unused slots. Boolean tests guard coefficients, e.g. `(ite x_j w_ij 0)`, so after fixing the Boolean choices all continuous constraints are linear. Fan-in counts nonzero coefficients; reciprocity is linear equality. Rational coefficient bounds and common-span restrictions are straightforward additions.

For independent additive bias uncertainty, keep the sensitivity of every event field to each bias and replace each strict comparison by its exact worst-case margin from R1. All sensitivities are Boolean-conditioned integers. This is an exact robust formulation, not sampled-noise optimization.

The implementation uses a local Z3 library through a small ctypes adapter and replays every returned rational device using the separately written `reference_checker.py`. Feasible robust designs also undergo an independent exact trace-radius calculation. SAT/UNSAT solver answers and a timeout are kept distinct. General solver UNSAT replies are not given the same proof status as the independently replayed dual certificates in RECIPROCAL_FRONTIER.md.

## C2. Decision complexity upper bound

When n is unary-encoded (or an explicit hardware budget), the fixed-n rational strict aligned feasibility problem is in NP. Guess the encoding, support, traces and required sign/Boolean branches. The remaining rational linear system has polynomially many variables and constraints with polynomial bit-size coefficients. If its strict inequalities are feasible, a rational point of polynomial encoding length exists, by adding a slack variable and using rational linear-programming bit bounds. Such a point and its traces can be checked in polynomial time.

The same upper bound holds with rational box-robustness constraints, reciprocal equalities and rational coefficient bounds. It does not imply a polynomial-time algorithm. If n is given in binary, the explicit n-component certificate may be exponentially larger than the encoded budget; that is a different complexity statement.

No NP-hardness theorem for the original arbitrary-encoding minimum-switch problem is established in the scientific companion.

## C3. A restricted wiring problem is exactly Set Cover

The following closely related synthesis problem IS NP-complete in its decision form. It fixes the state encoding and a feature-to-output architecture; it does not allow arbitrary helper switches or re-encoding.

Input a Set Cover instance with p subsets and a universe in which every element belongs to at least one subset. Remove duplicate element-membership profiles. Use p immutable feature switches, whose bits encode an element's subset memberships, and one output switch z. For every element profile x, include logical codes (x,0) and (x,1), with the single command requiring (x,0)->(x,1) and (x,1)->(x,1). Include the negative code (0,0), which must remain unchanged. Only feature-to-output interactions may be installed. Minimize their number.

**Necessity.** If the selected feature indices do not cover an element, its observed feature vector is all zero, exactly as for the negative code. The output has the same initial value and sees the same pulse and thresholds in both cases. It cannot set in one case and hold in the other. Thus the installed features must cover the universe.

**Sufficiency.** For any covering set of feature indices choose

H=p+1, Delta=2H+1,
    feature lower thresholds=-1/2,
    output upper threshold=H+1/2-sum_selected x_j.

Install weight -1 for each selected feature. The features hold their values throughout 0->H->0. Output z starts stably off for each positive source (its upper threshold is at least 3/2) and turns on strictly before H because at least one selected feature is on. Its lower threshold is negative, so it stays on during descent. The negative source's upper threshold is H+1/2, so it does not switch. Already-on target states remain stable. There is at most one event per pulse.

The minimum number of feature-to-output links is therefore EXACTLY the minimum Set Cover size. This is a polynomial reduction, with explicit small rational coefficients and no numerical feasibility ambiguity. Membership in NP follows either from the cover certificate or C2. Empty membership profiles can be detected before reduction and mapped to a fixed impossible instance.

This reduction does not prove that all efficient optimization objectives in our original model are impossible. In particular, changing the encoding or allowing unrestricted helpers can escape this fixed-skeleton reduction. It is evidence for a specific combinatorial difficulty, not a blanket invocation of P versus NP.

## What was actually implemented

`symbolic_synthesis.py` implements C1 (including independent bias errors). `solver_controls.py` checks all 16 two-command tables on two states against an analytic one-switch classification, at three tolerance levels. Returned witnesses are replayed separately. Additional fixed-n examples include reciprocal robust toggles and directed counter/reset machines. These tests establish implementation controls, not asymptotic performance.

`additional_theorems.py` constructs and checks 722 physical witnesses from 60 finite Set Cover examples, alongside the general proof above.

No claim of a generally faster asymptotic exact optimizer is made. Search can still time out; an UNKNOWN result is never recorded as impossibility.

Reference for the standard Set Cover hardness source: Richard M. Karp, *Reducibility Among Combinatorial Problems* (1972), DOI 10.1007/978-1-4684-2001-2_9. The physical reduction above is the argument specific to the scientific companion.
