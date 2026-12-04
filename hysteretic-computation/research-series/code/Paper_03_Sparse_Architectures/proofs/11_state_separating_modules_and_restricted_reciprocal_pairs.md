# State-separating modules and restricted reciprocal pairs

## Scope

Pairwise thresholds are l_i=a_i+sum_j W_ij x_j, upper=l_i+Delta, with one common positive Delta. No self-coupling. Strict aligned positive pulses have peaks 0<H_1<...<H_q, and every command returns to zero. Baseline encodings are injective for the entire machine; a subsystem projection need not be injective. All auxiliaries count.

Reciprocal degree at most one means **an undirected matching plus isolated vertices**. It is not directed fan-in at most one: the latter permits arbitrarily large directed rings and is a different unresolved problem for multiple commands.

## 1. Two-switch absorption theorem

For any reciprocal two-switch device, its pulse return maps on a valid invariant set obey

P_s P_t = P_max(s,t),

where composition means apply P_t first, then P_s. This includes P_s^2=P_s. Consequently every command sequence is equivalent to its strongest command, relative to the same initial state.

### Direct physical explanation

Write the biases a<b and the shared coupling w. The equal common span gives the same bias ordering for upward thresholds. A strict finite implemented table with a=b can be perturbed slightly to split the tie without changing any of its finitely many strict operating guards, so this ordering loses no possible strict logical table.

Write 10 for the first switch occupied, and 01 for the second occupied.

- A stable 11 cannot change under a positive pulse: there is no available addition and both downward thresholds were already below zero.
- From stable 10 the only possible addition is the second switch, at b+w+Delta. If 11 is baseline-stable, a sufficiently high pulse ends at 11. Otherwise the second switch is the first to fall, since b+w>a+w, and the pulse returns to 10. Thus 10 never maps to 00 or 01.
- From stable 01 the first switch may turn on at a+w+Delta. If 11 is baseline-stable the result is 11. Otherwise the second switch falls first and the result is 10. Paths with an unstable landing are excluded by the stated strict model.
- From 00, if a switch activates, the first is switch one. If a<0, an intermediate pulse can end at 10; increasing the peak can only leave the output at 10 or move it to stable 11. It cannot restore 00 because, after switch two is removed, switch one's lower threshold is a<0. If a>=0, intermediate pulses return to 00, and a larger pulse can only leave that output unchanged or end at stable 11.

A pulse ending at 11 remains there under every later command. A pulse sending 01 to 10 did so in the regime where 11 is not baseline-stable, so no larger pulse can subsequently move that 10. The only possible nontrivial successive outputs from 00 are 00 -> 10 -> 11, and the second transition occurs at the same threshold whether reached directly or after the smaller pulse. These cases give both absorption orders. ∎

### Exhaustive exact certificate

To remove reliance on an informal case omission, `two_bit_absorption.py` independently enumerates:

1. every failure of idempotence at either peak;
2. every failure of a small pulse after a large pulse to equal the large pulse;
3. every failure of a large pulse after a small pulse to equal the large pulse alone.

Every baseline mask, every peak superset, and every ordering of additions and deletions on two bits is included. The resulting **3,120 raw trace cases** give **1,517 distinct homogeneous strict linear systems** in

(a_0,a_1,w,Delta,H_small,H_large).

For every system A theta>0, the supplied certificate has positive integer coefficients y with y^T A=0. Each contradiction uses at most three rows. Verification reconstructs the entire case set and checks every integer identity. No floating-point infeasibility assertion is trusted. The certificate finder may use SciPy; checking the delivered certificates needs only the standard library.

The proof concerns arbitrarily many logical states embedded in a larger **disjoint union of these blocks**, via the following product argument. The finite certificate alone is a complete two-bit statement, not an all-architectures exclusion.

## 2. Complete classification for reciprocal degree one

Let a finite table F=(f_s) have ordered positive commands. With freely designed common span, it is realizable by reciprocal degree-at-most-one hardware **if and only if**

f_s f_t = f_max(s,t) for every s,t.

Necessity follows by applying the pair theorem and the independent-bit lemma componentwise and restricting to the injective logical code. Sufficiency follows from the independent-switch synthesis theorem: every table obeying these identities has an independent realization, which is automatically reciprocal degree zero. This remains true at arbitrarily prescribed distinct positive peaks when the common span can be chosen greater than the largest peak.

At a **fixed prescribed span**, the displayed identities remain necessary but are not asserted sufficient at arbitrary prescribed peaks. Fixed-span physical feasibility is included in the factor test below.

This classification answers a general multi-command question for this architectural class. It does not prove or disprove unrestricted reciprocal multi-command universality, and does not settle directed one-parent universality.

## 3. Same computational class, different minimum hardware

Consider four states 0,1,2,3 and two commands:

| State | Small command | Large command |
|---|---|---|
| 0 | 1 | 3 |
| 1 | 1 | 3 |
| 2 | 2 | 3 |
| 3 | 3 | 3 |

This table obeys the absorption identities. Its exact independent-switch minimum is three, by the autonomous formula. The first stage has largest fiber two and leaves three image states; the second merges those three into one. Thus the minimum is ceil(log2 2)+ceil(log2 3)=3.

Two reciprocal switches implement the same table with

a=(-3,-2), W_01=W_10=1, Delta=5,
    H_small=5/2, H_large=9/2,

and the four binary masks as codes. Every trace is checked exactly in `check_structural.py` and `check_extended.py`. Four different states need at least two switches, so this construction is hardware-optimal.

**Conclusion:** mutual pair coupling cannot enlarge the behavioral class above independent switches, yet it can reduce the exact hardware minimum. Abstract command algebra is therefore an obstruction and a decomposition tool, not by itself a complete physical cost measure.

## 4. Exact factor-cover minimum for bounded independent components

Fix rational shared waveforms and common span. Fix a maximum component size b and allowed architecture within each component, such as reciprocal pairs for b=2. Parameters within separate components are independently designable; no rigid cross-component parameter equalities or prescribed positive error tolerance are imposed. Biases are free locally, or lie inside open admissible ranges. Local traces are strict.

A **physical factor** is a profile phi:X -> {0,1}^r, 1<=r<=b, together with a valid r-switch implementation of

P_s(phi(x)) = phi(f_s(x)) for every x,s.

The profile need not distinguish every logical state. It separates the unordered pairs {x,y} for which phi(x)!=phi(y), and costs r switches.

Let F_b be the finite library of all physically feasible profiles, retaining the smallest feasible r/allowed architecture for duplicate profiles. Then the exact minimum number of switches in a device whose disconnected components have size at most b is

minimum sum_{phi in S} cost(phi),
    subject to every distinct pair of logical states being separated by some phi in S.

The empty cover is valid for one logical state. If some pair cannot be separated by any physical factor, the architecture is impossible at every hardware size.

### Why this is exact

**Necessity.** Project any implementing code to each disconnected component. Its autonomous response implements a physical factor. The combined code is injective precisely when the component profiles collectively separate every pair. The sum of component sizes is the hardware cost.

**Sufficiency.** Place chosen factor devices side by side and concatenate their profiles. Outputs are correct componentwise and the cover makes the code injective. A possible issue is coincident events in distinct components. Because there are finitely many local traces and every local guard is strict, each block has an open neighborhood of valid bias values. Adding the same sufficiently small offset to every bias in one component shifts all its event fields by that offset without altering its local switching order. Choose separate small generic offsets avoiding the finite set of cross-component event coincidences. All local endpoints remain strict. Thus the combined device meets global strict-event rules at the fixed shared waveforms/span. ∎

### Finite exact synthesis

There are finitely many profiles for r<=b. For each, enumerate local strict traces; every bit flips at most once per monotone leg. An affine or fixed-degree threshold parameterization gives rational linear strict feasibility conditions, including reciprocity where required. Their feasibility is decidable exactly. This constructs the library; the remaining weighted separating-pair cover is finite.

If feasible, at most m-1 nonconstant factor profiles suffice: begin with the indiscrete partition of X and repeatedly add a profile that splits a currently unseparated pair. Every step increases the number of equivalence classes, at most to m. Consequently there is a universal hardware ceiling

N <= b(m-1)

for this bounded-component architecture at the prescribed shared numerical controls whenever it is feasible. This bound is not claimed sharp.

This is a genuine exact subclass minimum characterization. It is **not** a polynomial-time general optimizer. The implementation supplied here checks the cover principle on an explicit complete independent-bit library and the verified paired example; a complete general local-trace LP library generator is not implemented in the scientific companion.

### Why robustness needs additional constraints

Local robustness does not automatically compose into global strict robustness. Error intervals for events in different blocks may overlap, producing a tie for some allowed error realization. Arbitrarily small generic offsets solve nominal ties, not a prescribed nonzero uncertainty gap. For a concrete obstruction, let two independent bits both have to SET from the all-zero state under a pulse of height H=3 epsilon, with independent static bias errors of radius epsilon and a sufficiently large span. Each bit alone can place its event strictly inside the interval (epsilon,H-epsilon). But that interval has width only epsilon, whereas two globally strict uncertain events need nominal separation greater than 2 epsilon. The two individually robust factor implementations therefore cannot be combined into this globally strict robust device at that height. A robust version must jointly schedule event intervals or relax the strict-event model. The cover theorem above is deliberately nominal.

## 5. Algebraic obstruction for bounded components

For every physical factor, equality of phi-values is a congruence of the logical table. If the only logical congruences are equality and the universal relation, every nonconstant factor must be injective. Therefore no component-size-b architecture can realize such an m-state machine when m>2^b, regardless of the total number of components.

The five-state unary cycle has only those two congruences; hence reciprocal degree-one components cannot realize it, however many pairs are supplied. The stronger pair theorem already excludes even a toggle in this common-span positive-pulse model. The congruence argument remains useful for other bounded-component architecture classes.

This connects physical minimum synthesis to separating quotient families. It extends the scientific companion's independent-profile pair-cover method to  coupled blocks; it must not be presented as a  discovered replacement for the scientific companion's already general minimum theory.
