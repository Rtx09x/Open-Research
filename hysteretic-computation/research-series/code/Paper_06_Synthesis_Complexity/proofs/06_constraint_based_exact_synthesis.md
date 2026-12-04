# Constraint-based exact synthesis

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
