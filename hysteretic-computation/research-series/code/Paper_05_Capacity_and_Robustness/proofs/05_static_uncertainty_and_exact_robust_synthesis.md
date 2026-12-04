# Static uncertainty and exact robust synthesis

## R1. Exact robustness of a strict trace

Fix an encoding, installed topology and strict aligned event trace for every logical source/command pair. Let theta denote the independent physical parameters. Endpoint stability, event ordering, winner separation and post-event stability are finitely many strict affine inequalities

g_r(theta) = c_r . theta + d_r > 0.

If the independent static errors obey |delta_j|<=rho_j, the entire trace is valid throughout the closed error box if and only if

g_r(theta) > sum_j |c_rj| rho_j                 (R1)

for every comparison r. Shared physical parameters must be represented by the same coordinate; taking two copies independent would change the uncertainty model.

**Proof.** Each affine comparison has exact minimum g_r(theta)-sum |c_rj|rho_j on the box, attained at a corner. The strict trace comparisons are necessary and sufficient for the specified trajectory. This proves sufficiency and necessity for that trace.

Moreover, if a device has strict aligned trajectories throughout a connected error box, each source/command trace is constant on the box: finitely many strict comparisons remain true in a neighborhood of each parameter point, so the finite-valued trace is locally constant, hence constant on the connected domain. Consequently (R1) is also an exact characterization of robust realization, after enumerating possible traces. This connected-domain argument is an extension of the prior package's input-uncertainty argument, not a claim of a new general principle of topology.

For a uniform radius on a chosen independent set of parameters, the exact supremum is

rho_* = min_(r: ||c_r||_1>0) g_r(theta)/||c_r||_1.

At the supremum a strict inequality becomes equality, so the closed-box guarantee generally holds for rho<rho_* and fails at rho=rho_*. A reported supremum must not be called an attained manufacturing tolerance.

## R2. Sharp noise-to-event capacity

Assume independent bias errors of radius epsilon>0 and strict robust aligned operation. A monotone leg traversing field interval length L can contain e>=1 events only if

L > 2 e epsilon.

Thus the exact universal event-capacity bound is

b(L,epsilon) = max(0, ceil(L/(2epsilon))-1).    (R2)

**Proof.** The trace is constant by R1. On a rising leg let its nominal event fields be h_1<...<h_e. The first event depends with coefficient one on its switching bit's bias, so robustness to its negative endpoint error requires h_1-start>epsilon. Similarly end-h_e>epsilon. Consecutive events involve distinct bits, because the dynamics are aligned. Their independently variable biases can bring the first event up by epsilon and the second down by epsilon. Hence h_(j+1)-h_j>2epsilon. Summing gives L>2e epsilon. The falling-leg proof reverses the inequalities. The ceiling minus one is required by strictness at integer ratios.

**Sharpness.** For any e with L>2e epsilon put alpha=(L-2e epsilon)/(e+1)>0. Take e independent relays, with upper thresholds

U_j = epsilon+alpha+(j-1)(2epsilon+alpha), j=1,...,e,

and common span Delta=L+2epsilon+1. Start them all off, use pulse 0->L->0, and keep the resulting all-on state. Every independent bias perturbation in the closed epsilon-box preserves their order, baseline and endpoint stability. All e events occur on the rising leg; no event occurs on descent. This attains b whenever b>=1. For b=0 an inert device attains zero.

This is a maximum possible event count for the stated tolerance and field interval, not a claim that every target computation requiring at most b events is realizable.

## R3. Distinguishable commands require physical separation

Suppose two positive command peaks H<H' induce different logical outputs from at least one common source. Under the same static bias uncertainty,

H'-H > 2epsilon.                              (R3)

**Proof.** Rising trajectories from the same encoded source have a common prefix. If there were no additional rising event between H and H', the peak configurations would coincide. The larger-pulse descent would reach H in that same state and then follow exactly the smaller-pulse descent, giving the same output. Thus a first additional event exists. Its threshold must be strictly above H and strictly below H' throughout the independent bias box. Vary its own bias by +/-epsilon while keeping the other parameters fixed. The interval containing its nominal threshold has length H'-H and needs epsilon of clearance at both ends. This proves R3.

For commands with prescribed peak intervals [L_s,U_s], adjacent commands that require different maps must satisfy L_(s+1)-U_s>2epsilon. Additional input errors are not silently included: the separation refers to the actual allowed intervals.

No amount of extra hardware removes this particular obstruction while the model, independent bias tolerance, and single-pulse input semantics are unchanged.

## R4. A clock corollary

If a specified engineering clock has ramp speed at most v and reserves a non-overlapping settling delay tau per event, then

T_leg >= L/v + e tau > e(2epsilon/v+tau).

Hence its reliable event rate is strictly below 1/(2epsilon/v+tau). This is a consequence of the additional clock model, not a speed prediction for an ideal hysteron.

## R5. Compression without increasing physical coefficients

Let a table have m logical states, c weak components in its logical transition graph, and arbitrary prescribed waveforms. Suppose a strict realization has fan-in <=k and satisfies a known bound A on the TOTAL event occurrences over all source/command/leg replays. Then it has another realization with

n <= A + (k+1)(2^c-1).                        (R5)

The new realization preserves the common span, each retained bias, and the individual value/sign of every retained coefficient. It has no greater fan-in or total installed-link count, and exactly preserves the active event traces. No coefficients are summed. The same guarantee holds throughout independent row-parameter error boxes, with the same encoding labels and traces projected onto retained bits.

**Proof.** Retain every bit that flips on at least one required trace. There are at most A such active bits. Every remaining bit is frozen on all required transitions, so its value is constant on every weak logical component. Its profile is therefore one of 2^c binary functions on components.

Drop the all-zero profile; its contribution to every retained row is zero. For each other occurring frozen profile retain min(k+1,number of available bits) representatives. For each retained row, replace its frozen parents of a given profile by distinct representatives of that profile, avoiding the row itself. This is always possible: the row has at most k parents, and k+1 representatives leave k alternatives if the row is one of them. If fewer representatives existed, all original candidates were retained and the original row already had enough distinct non-self parents. Keep each corresponding coefficient unchanged.

At every intended configuration the replacement parent has exactly the original parent's value. Thus every retained row has exactly the same threshold at every event and endpoint; all active bits retain their trajectories. Frozen representatives remain stable. Encoding is injective: if two logical codes differed originally, an active bit or an occurring nonzero frozen profile still separates them.

For uncertain coefficients, take any parameter realization of the compressed device. Assign its independent row parameters to the corresponding distinct parameters in retained original rows and choose arbitrary allowed errors in all other original rows. Parent values on the common robust trace coincide. No two independent parameters in one row are merged, and parameters belonging to different rows remain independent. The robust original device then proves all retained comparisons for this compressed realization. This proves the error-box claim.

**Limits.** This operation can change outgoing degree, geometry, and which physical pairs are linked. It need not preserve reciprocity. It does not preserve externally fixed labeled topologies, lower bounds on total installed components, or unwanted parasitic couplings. Parameter/sign bounds must be architectural, not tied to forbidden physical positions. Adding arbitrary errors to missing edges is outside scope.

## R6. No user-supplied hardware cap is needed for robust bounded synthesis

Fix a rational finite machine and rational prescribed waveforms; independent bias tolerance epsilon>0; fan-in cap k; rational bounds on biases, installed coefficients and, if desired, the common span. Require one strict aligned design to work for every parameter realization in the specified box. Topology and encoding may be synthesized. Extra independent installed-coefficient tolerances can be included.

Let the waveforms contain nonzero monotone leg lengths L_1,...,L_ell, across all commands. Define

A = m sum_(j=1)^ell b(L_j,epsilon),
    N = A + (k+1)(2^c-1).                         (R6)

**Theorem.** Existence at ANY hardware count is equivalent to existence at some n<=N. Therefore exact robust feasibility and exact minimum hardware are decidable without a supplied hardware cap.

**Proof.** Apply R2 to every source/command leg, then R5. All coefficient and tolerance constraints survive. For n=0,...,N enumerate injective encodings, allowed supports, and aligned traces. For each discrete choice impose R1 and the rational nominal/actual coefficient bounds. These are finite systems of strict and nonstrict rational linear inequalities. Their feasibility is decidable; if feasible they admit rational points. Enumerating n in order and returning the first feasible witness proves minimality. Exhausting the finite range proves impossibility under the given physical restrictions.

This is an exact general THEORY, not a promise of a quick optimizer. N may be large; c appears exponentially. The provided solver implements fixed-n symbolic synthesis and independent bias-error constraints, not every branch of the all-n general enumeration.

## R7. Reciprocal variant on weakly connected logical tables

If c=1, every frozen bit has the same value in every logical state. Remove all frozen bits and absorb each frozen-one contribution into the affected bias. The remaining interactions stay reciprocal, preserve fan-in and active coefficient bounds, and reproduce all active trajectories. Thus, for reciprocal devices with UNRESTRICTED biases, the same event argument gives n<=A and a terminating exact robust minimum procedure. Independent bias tolerance on retained bits is preserved; additional active-coupling errors can be mapped to the old device while fixing deleted-edge errors at zero.

This corollary does NOT preserve a fixed bias bound. With both reciprocity and bounded biases, an arbitrary auxiliary frozen field cannot be absorbed for free. No such no-cap theorem is claimed here.

## Implementation evidence

`robust_resources.py` computes exact trace margins and radii; the compression control reduces 31 switches to 4 without summing weights, retaining the exact 1/4 uniform-radius supremum. A second control removes reciprocal frozen helpers from 10 to 5 switches while retaining a 1/36 independent-bias radius. The packing tests check every bias-box corner of seven sharp constructions (222 exact replays). R5 and R6 are all-size analytical proofs; these controls do not establish their universality by sampling.

## R8. Optimizing tolerance without an externally supplied hardware cap

Suppose a valid design with a certified positive bias tolerance epsilon_0 is already available under the same prescribed waveforms, fan-in cap and component bounds. For every design with tolerance at least epsilon_0, R6 gives the COMMON hardware ceiling N(epsilon_0). Therefore the best possible bias tolerance, over arbitrary hardware counts, can be optimized by a finite search over n<=N(epsilon_0).

For each encoding/support/trace branch, regard epsilon as an additional real variable and use the affine inequalities of R1. Bounds on actual biases become |a_i|+epsilon<=B. Other fixed error radii contribute constants. First reject branches having no strictly feasible point with epsilon>=epsilon_0. For each remaining branch, maximize epsilon over its closed linear relaxation. The optimum of that relaxation is exactly the supremum for the strict branch: convexly combine an optimizing boundary point with any strict feasible point to approach it while preserving strictness. Unbounded relaxations similarly identify unbounded suprema. With finite actual-bias bound B the objective is automatically bounded by B.

There are finitely many branches. Their maximum supremum is the global tolerance supremum. A separate strict-feasibility test at that value decides whether it is attained; otherwise the algorithm can construct devices approaching it from below, but must not report a non-existent maximizer.

Thus a supplied positive-tolerance baseline is enough to make the all-hardware robustness optimization finite. This is a theoretical exact frontier procedure, not an implemented fast global optimizer. It does not resolve the problem of finding a positive-tolerance baseline under every possible set of physical constraints.

## R9. A finite joint robust resource frontier

For the fixed constraints in R6, every design has a coefficient-preserving representative with n<=N, at most kN installed directed links, and per-leg flip counts bounded by R2. Compression does not increase any of these resources. Therefore every nondominated combination of switch count, installed-link count and switching activity has such a representative. Exhaustively testing the finite discrete choices and their robust linear inequalities determines the complete Pareto frontier within this class.

This is a joint exact characterization by a finite algorithm, not a simple formula for every transition table and not an efficient-enumeration claim. It does not simultaneously impose reciprocity and fixed bias bounds.

For q pairwise distinct single-pulse command maps whose peaks lie in a fixed range of width S, R3 also gives S>2epsilon(q-1) whenever q>=2. Growing the reliable command alphabet therefore requires wider drive range or tighter threshold tolerance, unless the input protocol itself is changed (for example to multi-pulse words). A robust universal multi-pulse decoder does not follow from this counting observation alone.
