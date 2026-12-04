# Circuit sharing, composition, and state encodings

## 1. Fix behavior before guessing an encoding

For fixed physical size N and number q of commands, use continuous parameters

theta=(a_1,...,a_N, W_12,...,W_(N-1)N, Delta,H_1,...,H_q),
    P=N(N+1)/2+q+1.

List all N*2^N named upper/lower thresholds, all peaks, and zero. Their pairwise nonidentical differences define at most

D=binom(N*2^N+q+1,2)

homogeneous hyperplanes. Add the physical domain inequalities Delta>0 and 0<H_1<...<H_q. One rational representative per feasible open sign cell suffices: every required physical comparison is determined by this sign vector, so all strict baseline states and strict aligned return maps are the same throughout the cell.

This does not exclude a valid device having ties in unvisited configurations. The finite collection of strict operating guards remains valid in an open neighborhood. A nearby point avoids every nonidentical equality hyperplane. There is no prescribed-zero topology or prescribed peak in this particular unrestricted search; changing a nominally zero edge slightly is allowed.

A feasible homogeneous strict system A theta>0 can be normalized to A theta>=1. Rational linear programming provides an exact feasible point or an infeasibility certificate. A generic cell's entire physical behavior can be precomputed on its at most 2^N baseline masks. Record a command as undefined when its path violates the strict aligned rules.

**Algorithmic gain:** these physical behavior cells depend on N,q, not on the requested logical task. The same verified atlas can be reused across many minimization requests.

## 2. Logical encodings are forced by reachable roots

For a logical transition table, draw the directed graph containing every command edge. Decompose it into strongly connected components (SCCs), and select one state in each source SCC, meaning an SCC with no incoming edge from another SCC. Let r be their number.

Every logical state is reachable from at least one selected root. Once the physical codes of these r roots are chosen, propagate them along the logical commands using the fixed physical return maps. Reject immediately if:

- a physical command is undefined;
- two paths assign different physical codes to the same logical state;
- two logical states receive the same physical code;
- a required image is not a stable baseline state.

If propagation completes consistently, it supplies an injective encoding and verifies every required transition. Conversely, every valid encoding restricts to one root assignment considered by the algorithm, and propagation reproduces it. Thus the procedure is complete.

**Theorem 2.1.** For a fixed physical behavior, at most 2^(Nr) root assignments suffice; each is checked in polynomial time in m,q,N. A machine reachable from a single state has r=1, so there are only 2^N seeds, not (2^N)^m independently guessed state codes.

This is not a claim that every logical table is singly reachable. For an identity-only machine each state is its own source SCC, and r=m. The benefit is structural, not universal elimination of the encoding problem.

## 3. Exact time bound

An arrangement of D hyperplanes in dimension P has at most sum_{j<=P}binom(D,j) cells. One simple enumeration branches on hyperplane signs and prunes infeasible prefixes by exact LP. At every prefix, the number of feasible cells is bounded by the corresponding arrangement count; including infeasible children and all D levels yields (D+1)^{O(P)} LP work. The coefficients are small integers, and standard rational LP has polynomial bit complexity here. All physical return maps can be computed in 2^N poly(N,q) additional work per cell, since each strict aligned pulse has at most 2N events.

Therefore size-N feasibility admits the upper bound

(D+1)^{O(P)} * 2^(Nr) * poly(m,q,N).

For fixed q this is

2^{O(N^3+Nr)} * poly(m).

For a singly reachable machine this becomes 2^{O(N^3)}poly(m). In particular, tasks with a verified O(log m)-switch ceiling have a 2^{O((log m)^3)}poly(m) exact-search bound in this formulation. This is quasipolynomial, NOT polynomial, and its hidden constants are not practical performance guarantees.

To obtain the exact minimum, repeat feasibility tests from the storage lower bound to a known sufficient size from a compiler. The general circuit bridge or the previous explicit truth-table compiler supplies a stopping ceiling. This restates exact decidability with a different organization of the search; it does not claim that the universal exact-minimum problem has  become decidable.

## 4. Exact-certifiable implementation supplied

`code/cell_search.py` implements the parameter forms, a full sign-cell tree for N=1,q=2, stable-baseline/return-map extraction, and root propagation.

There are ten distinct comparison hyperplanes and ten feasible cells in the supplied atlas. The certificate tree has 59 nodes. Every feasible branch has a rational vector checked against A theta>=1. Every infeasible branch has rational nonnegative multipliers y with sum(y)=1 and y^T A=0, proving that A theta>0 is impossible. The verifier reconstructs the specification, verifies exhaustive binary branching, checks all rational identities, and confirms that the leaf vectors used for simulation are the certified vectors. A deliberately altered leaf is rejected.

SciPy was used only to propose certificates when generating the atlas. Rechecking the saved atlas needs only Python's standard library. This demonstrates a proof-producing implementation, not a scalable high-N optimizer.

All sixteen two-state/two-command tables were tested. Exactly five are realizable by one hysteron at increasing positive command heights: identity/identity, identity/reset-to-zero, identity/reset-to-one, and either reset repeated. Root propagation was also compared against exhaustive injective encoding search on 300 randomly generated finite-map problems, including partial physical maps, with agreement in every case. A 10,000-state chain checks the nonrecursive SCC implementation.

## 5. Composition through logic, not unsafe physical patching

Write the compiler count as

F(k,G,q)=8k+4G+2qk+2q+5.

### 5.1 Shared subcomputations

Several commands can use the same intermediate threshold gate. If a jointly represented circuit replaces h duplicate gates by shared gates while k and q stay fixed, its compiled physical design saves exactly 4h switches under this formula. This is an exact accounting identity for this compiler, not a lower bound showing that every physical implementation needs four switches per Boolean gate.

`composition.share` performs exact syntactic sharing after combining repeated inputs, deleting zero coefficients, and dividing weights by their greatest common divisor while rounding the integer threshold upward. This preserves the Boolean threshold test. It is not a complete Boolean-function equivalence solver or optimal circuit minimizer.

### 5.2 Synchronized product of machines

For machines with k_1,k_2 input bits, G_1,G_2 gates and the same q-command alphabet, form a circuit on disjoint input registers. Command s applies each machine's command s. The logical state count multiplies, but the input-bit and gate counts add. Before any additional sharing, the single compiled product has

F(k_1+k_2,G_1+G_2,q)
      = F(k_1,G_1,q)+F(k_2,G_2,q)-(2q+5).

Thus the combined construction shares 2q+5 control switches. Further logical sharing can save additional gates when the computations are not independent.

This statement does not splice previously fabricated devices together while keeping their old parameters. It composes the logical descriptions and recompiles one device, giving a single common span, one ordered height list, coordinated switching, and proven cleanup. That distinction avoids assuming nominal or robust physical modules automatically compose.

### 5.3 Sequential composition within one command

For two k-bit, single-command maps f and g, feed f's circuit output nodes into g's circuit. The resulting circuit has at most G_f+G_g gates and computes g(f(x)). One application of Unit 8 realizes the composition in one external pulse:

F(k,G_f+G_g,1)=F(k,G_f,1)+F(k,G_g,1)-(10k+7).

This reduces the duplicated memory/control overhead relative to separately compiling both logic blocks. It does not say that the two original logical commands remain separately available, and it does not equate physical runtime with one abstract step. Keeping multiple commands requires explicitly including their outputs in the compiled circuit.

### 5.4 Exact checks

The composition suite checks 3,464 logical equalities, including 150 randomized pairs with signed integer threshold weights. Three composed physical devices pass all source/command transitions: 88 pulses and 9,344 individual switching events. A small product shares nine control switches; a shared six-gate subcircuit saves 24 switches compared with duplicating those gates in the same compiler.

## 6. Limits and open objectives

The resource gains are obtained for a supplied circuit representation or a proved small circuit family. Finding the smallest Boolean circuit is itself not supplied by these routines; replacing global physical optimization with another unsolved optimization problem would not be a solution.

Only the one-switch cell atlas is materialized. No practical speedup for large arbitrary exact-minimum instances is claimed. The proof gives a reusable finite search and an explicit complexity upper bound, not a hardness classification. No NP-hardness result is inferred from a fixed-encoding or restricted-architecture subproblem.

Bounded indegree universality, arbitrary prescribed command heights, and sparse reciprocal universality are not settled by this compiler. Its clock and marker connections can have large degree.
