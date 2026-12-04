# Resource-budget compilation

## 1. A useful compiler is not a universal optimum oracle

The input is either a finite transducer table or an explicitly supplied threshold circuit. Resources include a hysteron budget, optional internal-edge and degree budgets, input channels, output contract and local clock domains. A table entry is (next state, output word). The JSON front end uses command-major, input-major, state-major tables.

The implementation constructs direct and structurally shared/pruned circuit candidates, translates them using Unit 1, adds a certified output bank when requested, and reports their actual counts. Dead gates are removed by reverse reachability from output nodes. Identical threshold expressions after reference remapping are shared. These transformations preserve each Boolean output by induction on gate order; they do not promise globally minimal circuits.

Three statuses are deliberately distinct:

* **FEASIBLE_CONSTRUCTION:** a supplied construction meets the modeled resource limits and has the compiler's mathematical guarantees.
* **NO_CERTIFIED_DESIGN_FOUND:** these candidate architectures do not fit. This is NOT an impossibility result.
* **PROVEN_INFEASIBLE:** a supplied distinct-state requirement exceeds the binary configuration count. If m states need distinct encodings, N >= ceil(log2 m). The implementation uses this simple lower bound only; it does not conjure a proof from a failed heuristic.

The executable planner checks switches, internal edges and maximum internal degree. Its resource report also lists port couplings, control-pulse types, numerical denominator, flip count and output limitations. It does NOT yet optimize against real energy, delay, geometric placement, material choice or measured manufacturing noise. Calling this budget-aware is not calling it a complete engineering optimizer.

## 2. Example budget result

The included JSON specification has two logical states, two binary inputs and two output bits. It is a fixed-policy example, not the much larger resident-program platform. It latches the occurrence of either input and separately indicates coincidence. It is not safety-qualified control logic.

With a 250-switch limit, the current shared/pruned candidate uses 97 core hysterons plus two held-output latches: 99 total. It has 396 internal edges including the output bank and maximum internal degree 62. These numbers are algorithm outputs, not proven minima. The device requires the open-input and heterogeneous-span readout extensions described in Units 1 and 4.

For a smaller copy-controller example a 100-switch budget admits a 53-switch held-output design. A 20-switch budget receives NO_CERTIFIED_DESIGN_FOUND, not a claim that twenty can never suffice. A one-switch budget for four distinctly encoded states is genuinely infeasible by counting.

## 3. Sensing, action and feedback

A useful open-system specification includes:

1. What normalized external signals mean and how long they are held.
2. Which logical values or threshold bands are decoded.
3. What output values mean and when they may be used.
4. How much reflected load can be tolerated.
5. Clock/scheduling, buffering and recovery contracts.

The supplied results cover binary channels, finite threshold-based sensing, registered and bitwise held outputs, sampled ready/valid queues, and scheduled reciprocal module feedback. A finite-state plant/controller loop is covered by composition. A continuous mechanical or electrical plant needs a separate dynamical model and stability analysis. Arbitrary real-world action is not obtained from a state-transition proof alone.

Readout is bitwise, not atomic-word safe; multiple control outputs that must never pass through an intermediate combination need an interlock or explicit validity protocol. Physical reset from an arbitrary metastable state is not proved. Initial canonical preparation, framing and proper drive remain assumptions.

## 4. Advantages actually established

* Stored programs change behavior without changing any core coefficient.
* Independent held channels avoid replacing r simultaneous input bits by 2^r different pulse heights.
* Compact stored programs can capture input once and use it through a multistep computation.
* Module links have a quantified reciprocal back-loading budget; global recompilation is not always necessary.
* Nonadjacent modules can execute concurrently without assuming unlimited asynchronous arbiters.
* A dedicated controller can cost much less than a universally reprogrammable table engine.

No wall-clock, energy, bandwidth, manufacturing or economic advantage over conventional computing is established. Dense wiring and precision may be severe. The extra requirements—input transduction, local clock distribution, smaller-span readout latches—must be physically implemented, not rhetorically erased.

## 5. Remaining principal challenges

Sparse/geometrically fabricable versions, measured delay/settling models, noise outside bounded static/held-input contracts, robust event capture without long setup holds, practical load amplification, atomic action interfaces, power-on recovery, and genuinely useful performance comparisons remain open engineering/theoretical targets. The present compiler specifies finite-state behavior and interface contracts; continuous-plant dynamics require additional models.
