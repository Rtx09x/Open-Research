# Held outputs and load bounds

## Transient excursions at an internal output

The reference data encoding uses two switch pairs per logical bit. Canonically exactly the selected value-pair is occupied. During a computational pulse the absent pair is also filled; later the unwanted pair clears. Consequently reading a single value-one rail can produce 0->1->0 even when the logical output should stay zero. This is directly reproduced by the supplied negative demonstration.

A correct pulse-boundary state is not by itself a safe continuous output signal.

## 2. Model extension, stated before the theorem

The computational core retains its reciprocal, common-span, strictly aligned switching model. For each selected output bit we ADD one binary hysteron with:

* local control field permanently zero;
* a smaller individual hysteresis span delta_out;
* two reciprocal connections to the core's first value rails;
* local settling after the core event that changes its input.

The full augmented device is therefore **heterogeneous-span** and permits output settling events that are not aligned with the direction of the core's driving pulse. In particular an output may switch on while the core field is descending. This note does not claim to have achieved continuous held output within the old globally aligned/common-span restriction.

No external digital processor or conditional host reset is used. Physical implementation of the smaller-span element and output loading still needs engineering.

## 3. Construction and theorem

For selected logical bit b let

z0 = D[b,0,0],  z1 = D[b,1,0],  r = z1-z0.

Initially r is -1 or +1. During the data-filling phase it becomes zero. During data clearing it becomes the new sign. Thus r follows the pattern

old sign -> 0 -> new sign,

with no opposite extra sign and with some stages possibly retaining a state.

Attach output hysteron y with span delta_out=J, lower threshold

ell_y = -J/2 + J*z0 - J*z1 = -J/2 - J*r,

and upper ell_y+J. Both edges are reciprocal: core row z0 receives +J*y and core row z1 receives -J*y.

At zero local field:

* r=+1: ell_y+J=-J/2<0, so the stable output is ON.
* r=-1: ell_y=+J/2>0, so the stable output is OFF.
* r=0: lower=-J/2<0<upper=J/2, so either state is stable and the old output is retained.

These three conditions remain valid under any additive output-threshold load e with |e|<J/4. The load may be state dependent provided this pointwise bound holds; the implementation tests fixed load samples. The load bound is not a force or power specification in physical units.

### Bound the reciprocal disturbance of the core

For held binary channels, let D be a common denominator of every core bias, coupling, port coefficient, common span and pulse height. Nominal event fields and strict guards are integer multiples of 1/D. By the open-core theorem all operational guards are strictly positive, so

gamma=1/D

is a uniform conservative lower bound over all canonical states, programs and binary input vectors.

Choose J=gamma/16. Distinct selected output bits use disjoint core rail pairs. Every touched core row therefore has an added offset of magnitude at most J. The offset can change as the output latch changes, but this does not invalidate a uniform bound.

Compare a perturbed event with its nominal counterpart. The chosen event field shifts by at most J, another switch threshold shifts by at most J, and a post-event output change still leaves each row's offset in [-J,J]. Event-order, winner, landing and endpoint guards therefore decrease by at most 2J. They remain strictly positive because 2J<gamma. Induction shows that the computational core follows the SAME sequence of switch identities, with slightly shifted event fields. In particular the assumed differential rail pattern remains true; there is no circular use of a corrupted core path.

Output settling cannot force an extra core event because the post-settling guard is also at least gamma-2J. There is no output-to-output interaction. Each output changes exactly when its new sign differs from its old sign, and never otherwise.

**Theorem 4.1.** Under the stated model extension, o distinct output bits receive a continuously held bitwise readout using o additional hysterons and 2o reciprocal edges. Each output bit changes at most once during a core pulse, to its intended final value. It remains unchanged when the logical output is unchanged. The core's computation and helper cleanup are preserved.

## 4. Two important limits

**Not atomic as a whole word.** Different output bits may commit at different times. A transition 00->11 may pass through 01 or 10. Applications requiring an atomic multibit action must use a valid/commit interval, an interlock, or another suitable interface. The theorem is bitwise glitch freedom, not simultaneous word updates.

**Not a power actuator.** A binary command output is not proof of enough force, displacement, current, torque or energy to operate a real load. A strong actuator may need amplification, power supply, isolation and feedback. Its reflected threshold loading must obey the bound or be separately modeled. With J extremely small, the certified direct-load allowance can be impractically conservative. No energy or speed advantage is asserted.

For analog input regions the rational-denominator gamma is not automatically a uniform bound over a continuum. One can instead use a valid whole-box guard from Unit 1, or derive another uniform guard. The supplied held-output implementation restricts its automatic certificate to binary channel values.

## 5. Evidence

`readout.py` builds and simulates the augmented reciprocal interaction matrix with separate local fields and spans. It finds each next core event from actual thresholds, settles unstable output hysterons, and checks both core and output stability including the reflected load. Its code does not prescribe the desired output flip.

The test suite checks every initial/final pair for a two-bit copy controller under zero and positive/negative bounded loads, and directly demonstrates the false-high failure of unbuffered rails. The example compiler also verifies its dedicated controller and held output bank on every encoded state/input combination. These are finite checks supporting the proof, not fabricated-device measurements.
