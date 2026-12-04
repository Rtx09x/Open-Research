# Exact waveform feasibility and reconstruction

The waveform oracle returns an exact minimum switch count subject to any supplied upper bounds on switches, events per leg, threshold degree and total interaction terms. It also returns an exact physical witness. The switch search has a finite ceiling even when no switch cap is given. The search is intended for small examples.

## Run a query

From this directory, use Python 3.10 or later with assertions enabled. The implementation uses only the standard library.

~~~sh
python3 waveform_oracle.py oracle_example_swap.json --degree 1 --terms 3
~~~

The input file contains one list of waveforms and one table of zero-based output labels. Table rows are logical sources and columns are commands in the same order as the waveform list. For example, this file asks for a swap of the two encoded states.

~~~json
{"waveforms": [[0, 1, 0]], "table": [[1], [0]]}
~~~

Every waveform starts and ends at zero. Supply rational drives as integers or strings such as "1/3", "-3/7", or "0.25". Decimal JSON numbers with a fractional part are rejected to avoid silently using their binary floating-point representation. Each consecutive unequal pair of supplied values is a measured leg. Equal adjacent values contribute no events. A supplied interior knot is a required stable sample even if the direction does not change there. The implementation permits a crossing at the drive of an artificial subdivision introduced solely by the quotient.

The four independent query options are:

| Flag | Upper bound |
|---|---|
| --switches | Installed switches |
| --flips | Events on any one measured leg, over all sources and commands |
| --degree | Maximum degree of a nonconstant monomial in any lower threshold |
| --terms | Total nonzero nonconstant monomials across the lower thresholds |

The model uses one positive common span, strictly stable encoded baselines and measured endpoints, aligned one-bit events, strict winners, and strictly stable post-event configurations. Every event lies strictly inside its measured leg. Biases do not count toward --terms. Degree zero or zero terms permits autonomous constant thresholds. The oracle does not impose coefficient magnitude, reciprocity, physical wiring locality, or per-command total flip caps.

The default output is the full result. With --out FILE it saves the exact witness there and prints a summary. The witness gives the encoding as bitmasks and gives span and coefficients as rational strings in the original drive units. A term is [target_bit, input_bitmask, coefficient]. Its contribution is present exactly when all bits in the input mask are occupied. Biases are indexed by target switch, and adding span yields every upper threshold. The event list is flattened by source and then command. In each trace, the entries are measured legs containing pairs [bit, exact_drive]. The resource vector is [switches, max_leg_events, degree, nonconstant_terms].

An incompatible quotient rejects before search. A completed negative query is reported as infeasible within the supplied caps. The optional `--max-systems` stops before examining more than the specified number of candidate support systems. A stopped run reports inconclusive unless an earlier certified bound has already resolved the query. `linear_systems` counts examined support systems, and `exact_eliminations` counts those that reached Fourier–Motzkin elimination after cheap rejection. The limit is not a wall-time limit. Use `--baseline` to disable the new pruning for comparison.

## Independently verify a saved witness

The standalone checker takes the original input JSON and a saved feasible solver result or its raw `witness` object. Pass any original caps with the same four flags so the receipt checks those restrictions. The checker needs only Python 3.9 or later and the standard library. It does not import the solver or its search and elimination code.

~~~sh
python3 check_waveform_witness.py oracle_example_swap.json oracle_example_swap_witness.json \
  --switches 3 --flips 2 --degree 1 --terms 3
~~~

The supplied swap witness gives the verification receipt, with two pulses, six events, and minimum strict field margin $1/13$. The checker recalculates both threshold branches after every event, checks the unique winner and strict stability, compares each final code with the requested output, and reports the actual resource counts. It also checks any recorded traces or resource vector in the file. Exit status zero certifies a realizing device under the supplied caps. The exact minimum still uses the oracle's separate search. Exit status one gives a rejection reason. Acceptance and corruption controls exercise signed drives, empty devices, wrong outputs, tampered traces, ties, unstable landings, strict boundary events, and exceeded caps.

## Why the search covers every device

Rational inputs are normalized only to obtain the deterministic waveform quotient. A compatible quotient with $V$ vertices and $L$ distinct adjacent drive bands has a degree-one device on $n_0=V+10L$ switches by the pairwise compiler. A measured monotone leg has at most $n_0$ events and a dense pairwise device has at most $h_0=\max(1,n_0(n_0-1))$ nonconstant monomials. Thus the resource compression theorems bound the switches of every nondominated feasible vector by
$$
\max\{n_0,(m+2)h_0+m-1,\;m\ell n_0+2(2^c-2)\},
$$
where $m$ is the number of encoded states, $\ell$ counts measured nonconstant legs before replication over sources, and $c$ is the number of weak logical components. If any feasible vector satisfies the requested upper bounds, a nondominated vector below it does as well. The oracle also uses applicable direct term, factor or event compression bounds. The unrestricted $2V$ compiler applies when no interaction or activity cap is requested. The report exposes the bounds that were applied. The smaller applicable bound can replace a larger requested switch cap without losing a minimum.

Search starts at $\lceil\log_2 m\rceil$. It enumerates injective encodings modulo permutations of the physical switches. This reduction is exact because all four resource counts and the dynamics are unchanged by renaming switches. To construct each next baseline, partition positions by their occupancy profiles in previously assigned baselines. Those positions can still be permuted within each class. Only the number of occupied positions in each class therefore matters. Recursively refining the classes enumerates one representative per orbit.

For every encoding and source-command pair, enumerate monotone paths on the original measured legs. A rise selects distinct currently absent bits and a fall selects distinct currently occupied bits, in arbitrary order up to the cap. The final configuration must be the requested encoded output. The optimized search uses four exact reductions.

1. The waveform quotient supplies encoding-free lower bounds before any baseline injection is enumerated. These can skip whole switch counts or reject impossible event and term caps. The optional exact Boolean-cover relaxation has a bounded search budget, with a smaller budget for tight hardware limits.
2. After choosing an encoding, its equal-column bit classes are still permutable. Require their first physical uses in the table of traces to occur in bit-index order. A simultaneous physical relabeling preserves the encoding, thresholds and budgets, so this removes only equivalent search branches.
3. Two same-direction legs beginning from the same configuration at the same numerical drive obey the same deterministic path. The shorter leg is a prefix of the longer one. The path generator enforces these requirements as the legs are chosen, and honors winning bits already bound at the same configuration and direction. Required final additions and deletions must still fit the remaining corresponding event budget. Cached trace comparisons are bounded in memory.
4. Each partial collection of traces must have an acyclic strict comparison order, including the order of prescribed levels and the positive-span comparison $L_e<U_e$ for each relevant context. Integer bitsets maintain forward and reverse reachability, so a  forced cycle immediately rejects the branch. For each interaction support, two configurations of the same target with the same enabled monomials have equal threshold values on each branch. The solver identifies those symbols and checks for new strict cycles before linear elimination. This is a necessary filter. Full numerical common-span feasibility still uses the exact linear system.

For each surviving set of paths, enumerate all allowed polynomial supports at the requested degree and term count. It suffices to enumerate supports of the greatest allowed cardinality. A smaller support is represented by extending it with allowed zero coefficients. For each fixed support use the following strict linear comparisons:

- Every start, supplied knot, and final configuration is stable at its prescribed drive.
- Each event wins against all other candidate switches in its direction.
- Event levels lie inside the leg and follow its strict chronology.
- After each event, both threshold branches certify stability at that event's drive.

A switch's lower threshold is linear in its allowed coefficients at a fixed Boolean configuration. An upper threshold adds the one span variable. The prescribed numerical drives enter as affine constants. Homogenize them with one additional positive variable $\tau$, replacing each drive $h$ by $\tau h$. After solving the strict rational system with exact Fourier–Motzkin elimination, divide the coefficients and span by $\tau$. This preserves the original drives exactly. Conversely every physical witness gives a homogeneous solution by setting $\tau=1$.

The comparisons are sufficient because thresholds are fixed whenever the configuration is fixed. On a monotone interval the previously stable state remains safe on the opposite branch, and the winner constraints force the next event on the commanded branch. Post-event and endpoint inequalities close the induction. A separate event replay from the recovered coefficients recomputes both branches and checks each entire trace independently of the comparison construction. The first feasible switch count is the minimum.

All enumeration domains are finite. The state, route and coefficient-support counts can grow exponentially, and Fourier–Motzkin can generate many inequality combinations. This is an exact decision procedure for the prescribed model. Finite theoretical ceilings can be far beyond practical search sizes. Use tight budgets and --max-systems when exploring larger inputs.

## Measured speedup

The benchmark alternates baseline and optimized searches in one process, using the same caps. The receipt records five measurements per mode on Apple Silicon with Python 3.13, plus 60 conclusive comparisons against either the baseline or the independent autonomous formula.

| Query | Baseline median | Optimized median | Fourier–Motzkin eliminations |
| --- | ---: | ---: | ---: |
| Three-switch swap, at most two terms | 0.283 s | 0.0156 s | 6,356 → 0 |
| Exact three-term interacting swap minimum | 0.0235 s | 0.00195 s | 559 → 1 |
| Shared-prefix identity/reset, two commands | 0.757 s, stopped | 0.00705 s, exact minimum 3 | 12,000 → 3 |
| Three-state counter/reset, two heights | 0.247 s | 0.0264 s | 2,049 → 2 |

The three completed comparisons show speedups of 18.1×, 12.1× and 9.35×. For the shared-prefix case the baseline stopped inconclusively at the common 12,000-system cap. The optimized run returned a replayed three-switch, four-term witness and certified minimality. The oracle still faces exponential configuration and support counts, and some compatible comparison orders require expensive exact elimination.

~~~sh
PYTHONHASHSEED=0 python3 benchmark_waveform_oracle.py --write
~~~

## Exact examples

| Query | Result |
|---|---|
| Three identity states on a signed waveform | Minimum two autonomous storage bits |
| Two signed multi-reversal commands implementing autonomous SET and RESET | Minimum one switch, one event per measured leg, zero interaction terms |
| Commands (0,1,2,0) and (0,2,0) given different maps | Incompatible before any switch search |
| A reset command and a longer command with that reset prefix but distinct required outputs | Incompatible before any switch search |
| Positive-pulse swap with independent switches | Infeasible for every switch count |
| Positive-pulse swap with at most one event per leg | Infeasible for every switch count |
| Positive-pulse swap with degree one and at most three terms | Minimum three switches, with an exact three-term witness |
| Positive-pulse swap on at most three switches and at most two terms | Infeasible, with all coefficient systems rejected before Fourier–Motzkin elimination |

The switch lower bound for the swap can be seen directly. Each of the two peaks strictly contains both baseline supports. Equality with either baseline would make that baseline stable at both zero and the peak so it could never move under the pulse. On two bits both peaks must therefore be the full configuration, which cannot descend to two different outcomes. If both rises used only one event, the two baselines would have equal sizes and each peak would be their union. This again makes the two outcomes identical. At degree zero, an occupied zero-stable switch cannot turn off under a nonnegative pulse, so an autonomous swap is impossible.

The example witness has common span $10/13$ and uses the original peak at one. The tests verify the queries, compare encoding orbits and three-leg routes to direct small enumeration, and replay a valid event exactly at an artificial subdivision. Exact replay receipt
