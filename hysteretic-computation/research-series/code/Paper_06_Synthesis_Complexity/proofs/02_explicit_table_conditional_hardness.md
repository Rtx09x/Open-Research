# Explicit-table conditional hardness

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
