# Certified design brackets

design_bounds.py takes a fixed rational waveform table. It builds a physical device, independently replays it, and returns the verified device with a lower and upper bound on the minimum switch count. The constructive mode does no exact hardware search. An optional exact refinement can tighten the bracket without losing the working device.

Use the usual pointwise oracle input format. For example, from this directory:

~~~sh
python3 design_bounds.py design_bounds_counter_reset.json --out counter_reset_design.json
python3 check_waveform_witness.py design_bounds_counter_reset.json counter_reset_design.json
~~~

For optional exact refinement, add --max-systems 16. The bound counts candidate coefficient systems. It does not set a wall-time timeout, and enumeration can still take time before reaching a candidate. Omitting the flag requests constructive mode.

## What the result proves

The deterministic quotient first rejects incompatible waveform commands. A compatible quotient gives a pairwise common-span device using the singleton-interval instance of the guarded compiler. An identity table uses only the minimum storage bits. The independent verifier recomputes switch count, maximum flips per measured leg, threshold degree, term count and strict operating margin from the saved coefficients and measured drive levels. The witnessed count is a proved upper bound. Storage and encoding-free lower bounds supply the initial floor.

The refinement searches only dimensions strictly below the incumbent. A feasible exact result is a better and globally minimum device. An exhausted search proves the incumbent minimum. If the search halts at its candidate cap while considering dimension $n$, every smaller dimension has already been cleared. The lower bound increases to at least $n$, and the independently verified incumbent still supplies the upper bound. The output records both numbers, their difference, and whether they prove an exact minimum.

The query minimizes installed switches at the prescribed rational drives, with no other resource caps. The other resource counts belong to the returned device. To impose a flip, degree or term cap on the optimization itself, use the exact waveform oracle.

## Replayed examples

The three-state control performs a cycle at the smaller positive peak and resets at the larger one. The 32-state example has a positive permutation, a negative permutation and their shared-prefix composition.

| Query | Certified switch interval | Verified witness $(n,\beta,d,h)$ | Refinement |
|---|---:|---:|---|
| Three states, construct only | $[2,32]$ | $(32,29,1,158)$ | None |
| Three states, zero support systems | $[3,32]$ | $(32,29,1,158)$ | Inconclusive after clearing hardware through two |
| Three states, at most 16 support systems | $[3,3]$ | $(3,2,2,7)$ | Exact after 10 candidate systems |
| 32 states, construct only | $[5,116]$ | $(116,42,1,1044)$ | None |

The 32-state device passed independent replay of all 96 source-command pairs and 10,752 events, with minimum strict drive margin $1/141135000$. The bracket is wide for that example. It supplies a working design without making a minimum claim. Checks · Replay receipt
