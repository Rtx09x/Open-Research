# Robust feasibility and a restricted feature-selection reduction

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
