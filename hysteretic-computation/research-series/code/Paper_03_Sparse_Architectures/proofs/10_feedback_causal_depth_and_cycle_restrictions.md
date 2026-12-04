# Feedback, causal depth, and cycle restrictions

These deductions concern fixed deterministic hysteron devices with no hidden state beyond the counted binary switches. Commands are prescribed finite scalar waveforms returning to the same baseline. Operation on the designated codes and all their command sequences is well defined. The principal application uses strict aligned switching, positive common span, and no self-interaction. The depth argument does not require pairwise thresholds: a row may depend arbitrarily on its declared predecessors, provided it remains a two-threshold relay with positive gap.

A dependency edge j -> i means that switch j can affect i's thresholds. Graph statements below concern this **physical dependency graph**, not the logical transition graph. Errors that change arbitrarily from one repetition to the next are excluded: a repeating command must supply a repeating forcing to a subsystem whose upstream state has settled.

These are applications and extensions of familiar cascade ideas, not a claim to have invented automata decomposition. The one-parent unary construction in Unit 9 and the unrestricted-threshold construction in Unit 1 supply the constructive comparisons below.

## 1. The one-relay lemma

Fix the complete time-dependent forcing and threshold history experienced by one relay, independently of that relay's starting value. Its map on the two possible initial states is identity, constant zero, or constant one; it cannot be NOT.

**Proof.** Couple two trajectories with initial values 0 and 1 to the same forcing. Before they meet they retain these values. The first event of either makes them equal: an upward event sets the zero trajectory to one, or a downward event sets the one trajectory to zero. They cannot switch past each other at the same instant because the gap is positive. Once equal, determinism keeps them equal. Hence the final map preserves 0 <= 1, and the only such maps on two points are the stated three. In particular it is idempotent. On a restricted feasible initial set the same conclusion holds by restriction. ∎

## 2. Depth theorem

Let the physical dependency graph be acyclic, and let d be its maximum directed path length, measured in edges. For any finite command word w, let P_w be the return map for that entire word, on an invariant set of valid baseline configurations. Then

P_w^(d+1) = P_w^(d+2).

Thus repeating **any whole word**, not merely a single command, has no nontrivial eventual cycle.

**Proof.** A root receives the same forcing every block w. The one-relay lemma implies that its baseline value is fixed after one block. Its complete within-block trajectory therefore repeats from the second block onward.

Inductively suppose every predecessor of a depth-r node has a fixed baseline value after r blocks, and hence a repeating within-block trajectory thereafter. From block r+1 onward that node receives the same forcing on every block. Its induced one-relay map is idempotent, so its baseline value is fixed after block r+1. This induction reaches all nodes by d+1. No downstream switch can alter an upstream trajectory, by the definition of the dependency graph. ∎

### Logical consequence

If a machine is encoded injectively in this device, every transformation induced by a command word is eventually idempotent, with exponent at most d+1. Checking only the individual command maps is insufficient: a product of individually settling maps can have a nontrivial cycle.

For example, on four states let f=(0,1,0,1) and g=(3,2,2,3). Both are idempotent, but f after g swaps states 0 and 1. Therefore this two-command machine cannot be implemented without feedback, even though each command individually settles after one application. No claim that every aperiodic multi-command machine has a scalar-driven feedforward hysteron realization is made here.

### Transient-depth lower bound

If repeated application of some word changes a logical state for L consecutive applications before reaching a fixed point, then

d >= L-1, and N >= L.

Indeed P_w^L != P_w^(L-1), so the exponent supplied above must be at least L; a DAG of depth d has at least d+1 vertices.

For a unary chain on m states, 0 -> 1 -> ... -> m-1 -> m-1, this gives N >= m-1 in every feedforward realization, with arbitrary encodings, helpers, and threshold interaction order.

## 3. A constructive unary classification

A finite unary machine has a feedforward realization in the freely designed directed model **if and only if** all its cycles are fixed points.

Necessity follows from the depth theorem. For sufficiency use Unit 9. It decomposes unary machines into countdown paths, directed rings for nonfixed cycles, and isolated component labels. When every cycle is fixed, no ring is installed. The remaining dependency graph is a disjoint union of directed paths and isolated vertices, and its proof gives strict pairwise common-span operation.

This construction uses relay paths and isolated component labels rather than a general feedforward logic circuit.

## 4. A linear-versus-logarithmic resource separation

Unit 1 constructs any m-state q-command table with

N <= q + 2 ceil(log2 m) + 1

when arbitrary threshold tables are permitted. Combining it with the chain lower bound gives:

- feedforward m-state chain: at least m-1 switches;
- feedback permitted, unrestricted threshold tables: at most 2 ceil(log2 m)+2 switches.

For m=100 these numbers are **at least 99 versus at most 16**. The reference 16-switch constructor has been replayed on all 100 transitions by its own checker and an integer checker (`check_extended.py`).

The 16-switch design is **not** claimed pairwise, sparse, or hardware-optimal. Its interaction tables carry substantial complexity. Nevertheless, since the feedforward lower bound already allows arbitrary interaction order, the difference demonstrates an essential role of feedback, not merely of the number of inputs per threshold function.

## 5. Strongly connected blocks and prime periods

Partition the physical graph into strongly connected components (SCCs). Contracting them gives a DAG. Let r_C be the number of switches in component C.

For repetition of any fixed command word, every prime divisor p of an eventual logical period satisfies

p <= 2^(max_C r_C).

More precisely, the full physical period can be built by successive multipliers k_C satisfying 1 <= k_C <= 2^r_C; singleton components with no self-interaction have multiplier one.

**Proof.** Process components in a topological order. Suppose the already processed upstream subsystem has settled into period T blocks of the external word. A new component is then forced by an exactly T-periodic input trajectory. Sample it once every T blocks. Its return map acts on at most 2^r_C internal states, so after transients it has period k_C <= 2^r_C. The enlarged prefix has period T k_C (or a divisor). If r_C=1, the one-relay lemma makes this k_C equal to one. Continue through the condensation DAG. Every prime divisor of the final period divides one of the k_C. A logical cycle returns to its exact encoded physical state, so the same bound applies. ∎

**Example.** A 97-state counter requires an SCC of at least seven switches. No number of isolated switches, or independently small SCCs with at most six switches each, can replace that missing feedback block. This is a necessary bound, not a seven-switch construction or an exact minimum.

## 6. Congruences expose where information must be stored

An equivalence relation ~ on logical states is a transition congruence if x~y implies f_s(x)~f_s(y) for every command s. In any autonomous upstream-closed physical subsystem, equality of its projected baseline codes defines such a congruence: equal subsystem states receive equal commands and must have equal subsystem outputs.

Order physical SCCs topologically. The successive prefix projections therefore give a descending chain of logical congruences, ending in equality because the whole code is injective. If a new component has r bits, it can split each existing congruence class into at most 2^r subclasses.

If a logical machine has **only the universal and equality congruences**, the first prefix that distinguishes any two logical states must distinguish all of them. All preceding components were constant on the logical codes; consequently that single new SCC must contain at least ceil(log2 m) bits.

This is stronger than merely requiring a connected component of that size. It remains valid with arbitrary downstream auxiliaries and alternative encodings. It does not determine the minimum fan-in inside that SCC.

## Checks and limits

`check_structural.py` checks the depth exponent on 1,501 sampled physical DAG devices and 21,014 word transformations with exact fractions. `check_extended.py` checks the period-prime implication on 1,500 abstract cascades and 4,023 orbits. The latter are tests of finite-state mathematics, not claimed physical implementations. The all-size statements rest on the proofs above.

The cascade connection is useful precisely because it supplies architecture-wide restrictions. It does not by itself compile a general abstract cascade into the original scalar-drive, common-span physics. Treating the Krohn–Rhodes decomposition as such a compiler would omit the main physical difficulty.
