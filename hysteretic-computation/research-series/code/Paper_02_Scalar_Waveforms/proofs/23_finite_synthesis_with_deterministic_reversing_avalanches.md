# Finite synthesis with deterministic reversing avalanches

This is a theoretical decidability extension, not a new efficient optimization implementation. It builds on the supplied waveform-compatibility theorem and its aligned realization. The relaxation rule must be specified: unspecified race outcomes are not a deterministic mathematical device.

## 1. Extended model

Keep binary, state-dependent thresholds with one positive common span. The external field is quasistatic. At an instability it is held fixed until all elements are strictly stable. During this relaxation either flip direction is permitted, including a down flip on a rising leg or an up flip on a falling leg.

Use a fixed deterministic rule to choose among enabled flips. For definiteness the checker uses the smallest enabled element index. An empty element is enabled when h>=U_i(x), and an occupied one when h<=L_i(x). A relaxation that never settles is invalid. Baselines and actual reversal points must be strictly stable; events are interior to the prescribed legs.

The same finite bounds apply if one requires that precisely one bit be unstable at each relaxation step. More general fixed deterministic selection rules are also admissible when their choices can be encoded by finitely many linear threshold comparisons. None of these conventions claims to reproduce the dynamics of every physical material.

## 2. Uniform finite bound at fixed hardware

**Lemma.** In any admissible n-bit device, one monotone leg has fewer than 4^n flips.

**Fixed-field part.** At a held field, the next configuration is a deterministic function of the current n-bit configuration. Repeating one before relaxation completes would create an infinite cycle. A settling avalanche therefore has at most 2^n-1 flips.

**Ramping part.** A stable configuration cannot recur after it has been left on the same monotone leg. On a rise, its departure field is the least upper threshold among its empty elements, a fixed number depending only on the configuration. Returning at that or a higher field would leave that same element enabled, so the configuration would not be strictly stable. The falling case is the reversed lower-threshold argument. There are at most 2^n stable departure configurations on a leg, hence at most that many avalanches. Multiplying yields the conservative bound

\[
B(n)=2^n(2^n-1)<4^n.
\]

This bound does not say a finite avalanche has aligned flips. It counts all reversals and revisits of unstable states at *different* fields.

## 3. Exact finite feasibility with a prescribed hardware count

For fixed n, enumerate the injective baseline encodings and, on every original monotone leg, all flip-index words of length at most B(n), with a partition into fixed-field avalanches. The bit direction in each word is determined by its current occupancy. Each avalanche begins with the appropriate increasing- or decreasing-drive threshold of its source configuration. Its remaining events occur at that same field.

For each candidate trace write the following comparisons:

1. Baselines, reversals and relaxed configurations are strictly stable.
2. The next drive-triggered event occurs strictly after the preceding held field and strictly before the leg endpoint. Its relevant threshold is no later than any competitor's, with ties resolved by the chosen rule.
3. Each selected held-field flip is enabled. With smallest-index priority, every lower-index bit is stable at that held field. Other enabled bits may remain for subsequent steps.
4. The proposed end of each avalanche has no enabled bits. Final codes equal the specified target codes.

On a fixed Boolean configuration every threshold is linear in its unknown coefficients. An event field defined by a selected threshold is linear too. These constraints are finite rational linear equalities and strict/weak inequalities. Exact feasibility is decidable; any nonempty such rational system has a rational point. Affine support, reciprocity, and rational coefficient bounds can also be imposed at this fixed n as linear restrictions or finite support choices.

Necessity follows by enumerating the actual trace and the lemma's bound. Sufficiency follows by induction through the ramp and the prescribed deterministic relaxations. Thus the test is sound and complete for this stated fixed-n relaxation model. A failed sampled route is not a proof of infeasibility: the complete test quantifies over every candidate encoding and bounded event word.

## 4. Removing the hardware cap in the unrestricted directed synthesis problem

The scalar-waveform realizability theorem constructs a finite deterministic prefix quotient from all commanded waveforms, identifying their endpoints with target logical states. A collision of distinct logical baselines is necessary for impossibility solely by deterministic continuation from an equilibrated configuration. This necessity does not use alignment: it applies equally to the extended model, provided every encountered relaxation settles and the rule is fixed.

Conversely, whenever the quotient is compatible, the strict aligned compiler already supplies a valid device. Aligned strict traces are a special case of the extended model and obey every deterministic priority rule because they have unique events and stable post-event states. The supplied pairwise compiler gives at most N+10p switches, where N is the quotient vertex count and p the number of adjacent prescribed-level bands. Its unrestricted-threshold construction gives 2N.

Consequently, **assuming the general waveform construction**, unbounded directed affine realizability has the same compatibility test in the extended model. For a compatible problem, run the exact fixed-n test of Section 3 for n from zero through N+10p. The first feasible value is the true minimum within the specified avalanche model; it need not equal the aligned minimum. With arbitrary threshold tables, 2N is an alternative ceiling.

This settles termination and mathematical optimal synthesis for that deterministic extension. It does not make the search practical: the per-leg route bound is exponential before enumeration begins. The executable artifact here is an exact extended-model simulator, not a completed large-instance minimum optimizer.

The hardware ceiling cannot automatically be used with extra constraints such as reciprocity, a fixed coefficient bound, or a one-neighbor restriction: the known sufficient device may violate them. Fixed-n feasibility still applies to those restrictions, but an unbounded constrained minimum needs its own sufficient bound or obstruction. Likewise the entire joint Pareto frontier does not follow just from this event-count lemma; earlier aligned compression proofs must be rechecked before reuse.

## 5. Explicit reversing example and nontermination control

Take two elements with common span 1 and

\[
\ell_0=1+10x_1,\qquad \ell_1=3.
\]

From 00 under 0 -> 5 -> 0 the exact events are

| Drive leg | Field | Event |
|---|---:|---|
| Rising | 2 | element 0 turns on |
| Rising | 4 | element 1 turns on |
| Held at 4 | 4 | element 0 turns off |
| Falling | 3 | element 1 turns off |
| Held at 3 | 3 | element 0 turns on |
| Falling | 1 | element 0 turns off |

The system returns to 00 and every relaxation settles. There are three events on each monotone leg despite only two switches. This demonstrates why the old aligned bound of at most n events per leg cannot simply be reused.

For a negative control take ell_0=4x_1, ell_1=2-4x_0, span 1. From 00 the first rise to field 1 generates the unique sequence 00 -> 10 -> 11 -> 01 -> 00, which repeats forever. The checker rejects this as a nonterminating avalanche, rather than silently advancing the field or reporting a valid machine.

`code/avalanche_checks.py` replays these examples, replays constructed strict devices under the extended rule, and exercises sampled settling and nonsettling networks with exact arithmetic. The finite tests do not themselves certify the exhaustive optimizer or independently re-prove the quotient construction.
