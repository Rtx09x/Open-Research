# Command-independent exact search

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
