# Sharp universal reciprocal switching activity

## Statement

In the reciprocal, pairwise, common-span, strict aligned model, let a symmetric activity budget `b` mean **at most b additions on the rising half and at most b deletions on the falling half of every command**. The smallest budget sufficient to realize every finite unary logical machine, with freely growing hardware and any prescribed `H>Delta>0`, is exactly

\[
\boxed{b=3.}
\]

This is a worst-case universal budget, not the individual minimum for each machine. It is not a theorem that six total flips are necessary for every transition. In particular, the earlier supplied reciprocal toggle has an eight-flip two-pulse cycle, averaging four flips per pulse, while still requiring a leg with three flips.

## Upper bound

The explicit `3m` construction in Unit 1 uses exactly three additions and three deletions for every nonfixed logical transition, and one of each for its fixed-point excursions. It therefore proves sufficiency of `b=3` for every finite unary map and every `H>Delta`.

## All-size reduction for the lower bound

Consider a hypothetical reciprocal realization of the two-state toggle `A -> B -> A`, with no more than two additions and two deletions per pulse. Its complete two-pulse physical cycle has at most eight flips.

Every physical bit which changes during that cycle must return to its initial value, hence must flip a positive even number of times. There are therefore at most four active bits.

Any other bit is frozen on this entire operating cycle. Delete it and add its fixed contribution `W_ij x_j` to each surviving bit's bias. This preserves all thresholds and events of active bits, the common span, and symmetry of the surviving interaction matrix. There are no prescribed bias bounds in this lower-bound problem. The two logical encodings remain distinct: a bit distinguishing them cannot be frozen on a toggle cycle.

If fewer than four active bits remain, pad to four with independent, permanently empty bits whose upper thresholds lie above the pulse peak. Thus **any hardware-size counterexample would induce a four-bit counterexample**.

This step, not a finite search on its own, is what makes the obstruction valid for arbitrarily large devices and arbitrary encodings.

## Exhaustive four-bit trace enumeration

For source mask `A` and destination mask `B`, an aligned peak must be

\[
P=A\cup B\cup X,
\]

where `X` contains only bits outside `A union B`. The rising path is an arbitrary permutation of `P\A`; the falling path is an arbitrary permutation of `P\B`. We include every such choice with both path lengths at most two, for each direction of the toggle.

All distinct four-bit logical encoding pairs are included, modulo coordinate permutations and exchanging the two logical states. There are 17 encoding orbits. Exhaustive trace generation yields 227 cases. Independent enumeration without symmetry reduction yields 3,280 ordered encoding/trace cases, and the audit maps every one of them into the covered set.

No complement symmetry, logical-encoding ansatz, interaction-sign assumption, degree restriction, fixed span/height ratio, or numerical tolerance is used to discard a case.

## Strict linear systems

For each case, introduce variables

\[
\theta=(a_0,a_1,a_2,a_3,
W_{01},W_{02},W_{03},W_{12},W_{13},W_{23},\Delta,H).
\]

The symmetric weights are shared variables, not directed variables with an after-the-fact symmetrization. Write all strict conditions as an integer matrix system

\[
A\theta>0.
\]

The rows enforce initial stability, each event's strict field order, its position inside the leg, uniqueness against every eligible competitor, stability of every bit immediately after the event, and stability at both endpoints. The rows `Delta>0` and `H>0` are included. The endpoint after each full pulse is required by the trace enumeration to be the other encoding.

Every feasible physical counterexample would satisfy one of these systems. Some systems include redundant inequalities, which are harmless; none exclude a valid strict aligned trace.

## Exact certificates, not numerical UNSAT claims

For each of the 227 systems the scientific companion supplies a vector of nonnegative integers `y`, not identically zero, with

\[
y^T A=0.
\]

If `A theta>0`, then `y^T A theta>0`, contradicting the exact zero identity. This is a short infeasibility proof for each case.

225 cases have a two-row contradiction. Only two cases require four rows, each with coefficient one. For the representative

* `A={0}`, `B={1}`;
* first rise `[2,1]`, first fall `[0,2]`;
* second rise `[3,0]`, second fall `[1,3]`,

the four required positive expressions are

\[
\begin{aligned}
-a_0+a_1-W_{03}+W_{13}&>0,\\
-a_2+a_3-W_{02}+W_{03}&>0,\\
a_2-a_3+W_{12}-W_{13}&>0,\\
a_0-a_1+W_{02}-W_{12}&>0.
\end{aligned}
\]

Their sum is identically zero. The other four-row case exchanges the two helper bits. The certificate file retains the full exhaustive enumeration rather than assuming that these two trace shapes are the only interesting ones.

`code/budget_certificate.py verify` reconstructs the enumeration and checks each integer identity using only Python's standard library. `code/cross_engine_checks.py` rebuilds the inequalities using a separately written expansion and also checks coverage of all 3,280 raw cases. Linear programming is used only by the optional certificate **generator** to discover duals; it is not trusted by either checker.

The checked certificate is `certificates/two_per_leg_toggle_certificate.json`.

## Conclusion and limits

A toggle is impossible with `b<=2` at any hardware size, positive span, or positive pulse peak. Every unary machine is possible with `b=3` when `H>Delta`. This proves the claimed sharp universal budget.

The result concerns aligned switching with a common span. It does not exclude a two-per-leg design in a different model that permits reverse-direction events, extra pulses, variable spans, command-dependent helper initialization, or hidden state not counted among the switches. It also does not decide the asymmetric budget frontier `(b_up,b_down)`.
