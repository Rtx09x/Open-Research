# Scalar-waveform realizability and the prefix quotient

Consider $m\ge1$ encoded states and a finite family of commands. Each command is a finite piecewise-monotone quasistatic waveform starting and ending at the common baseline zero. The same scalar drive acts on every hysteron. The reversal levels may be negative, repeated, or prescribed numerically. A rise may only add occupied bits, and a fall may only delete them. Each commanded event is separated in drive from the next event, has a unique winner, and leaves a strictly stable configuration. Baselines and reversal states must be strictly stable. Allow arbitrary fixed other-bit threshold functions and a single positive span $U_e-L_e=\Delta$ for every cube edge $e$. No resource cap is assumed unless specified.

**Theorem.** Normalize the commanded waveforms to words of directed crossings between consecutive designated drive levels. Construct their finite prefix automaton from every encoded source, identify each command endpoint with its prescribed target baseline, and close those identifications under equal-label successors. The requested transition table is physically realizable exactly when the closure keeps the $m$ distinct baselines distinct. If the closure has $N$ classes, then every realizable table has a strict common-span realization on at most **$2N$ hysterons**, even when all waveform levels are prescribed. This gives a terminating decision for unrealizable tables and a finite exact minimum-switch synthesis problem. The pairwise clock construction realizes the same quotient on at most $N+10p$ switches, where $p$ is the number of adjacent level bands. The independent pairwise audit verifies the band schedule.

The theorem generalizes ordered one-rise/one-fall synthesis to arbitrary finite words. The obstruction is the deterministic compatibility of the command words and endpoints. A different numeric assignment to the same ordered levels does not otherwise change unbounded feasibility.

## Normalize the waveforms and compute the quotient

Let $h_0<\dots<h_p$ be the distinct reversal levels of all commands together with the baseline. The index of zero can lie anywhere in this list. Delete constant segments, and subdivide each increasing or decreasing segment at every intermediate level in the list. Give a crossing from $h_r$ to $h_s$ with $|r-s|=1$ the letter $(r,s)$. This replaces each waveform by its complete directed-crossing word. Adding intermediate points to a monotone ramp does not change the quasistatic evolution.

For each logical source $i$, make a root $b_i$ and one vertex for every distinct nonempty prefix of a command word. Root and prefix vertices have a numerical layer given by the drive at the end of that prefix. Put a labeled edge from each prefix to its one-letter extensions. For each prescribed output $f_w(i)$, identify the full-word vertex for $(i,w)$ with $b_{f_w(i)}$. The empty word uses its root as its full-word vertex. Close the resulting equivalence relation by identifying two successors whenever their sources are equivalent and their labels coincide. No identification changes the layer, because the original identifications are at zero and every equal-letter crossing has the same destination level. There are at most

$$
N_0=m\left(1+\sum_w |w|\right)
$$

initial vertices. Identifications only reduce their number, so closure terminates. If two distinct roots are identified, reject. Otherwise keep the quotient with its partial deterministic labeled transitions.

Necessity follows by assigning the actual physical configuration to each prefix in any realization. At a given level after equilibration the next crossing is a deterministic function of the configuration and the directed letter. The prescribed endpoints and all resulting quotient identifications must therefore identify equal physical states. The $b_i$ must remain distinct by injectivity of the encoding. At an artificial subdivision point that coincides with an event drive, use the post-event stable state after full relaxation. This does not change the execution of the original monotone ramp. If one prescribes events strictly inside the original physical legs, no event at a true reversal is needed.

The test catches more than contradictory duplicate commands. For example, let $P=(0,1,0)$ and $Q=(0,-1,0)$. A two-state table where $P$ resets both sources to 0 and the longer command $PQ$ fixes both sources is impossible, even if $Q$ is never supplied as a standalone command. Both executions of $PQ$ must have the same physical state after $P$ and follow the same suffix. Also, $(0,1,2,0)$ and $(0,2,0)$ are the same normalized waveform and cannot prescribe different maps. General compatibility can require several rounds of quotient identification.

## Embed any compatible quotient into a Boolean cube

Take a compatible quotient and give every vertex $v$ two dedicated marker coordinates $v^+,v^-$. Orient every transition between neighboring levels from its lower endpoint to its higher endpoint, ignoring the transition's actual time direction. This orientation is acyclic because the numerical level strictly increases. Write $u\preceq v$ for its reflexive reachability relation. Define a vertex's occupied support by

$$
E_v=\{u^+,u^-:u\preceq v\}.
$$

For adjacent vertices $x$ at the lower level and $y$ at the higher level with an actual transition in either direction, $E_x\subseteq E_y$. Both markers of $y$ are absent from $E_x$. The only markers in $E_y$ at $y$'s own level are its own pair, and it contains no markers from higher levels. These facts distinguish all endpoint supports, including distinct vertices at the same level.

For an actual rising transition $x\to y$, start at $E_x$, add $y^+$, add all remaining missing coordinates of $E_y$ except $y^-$ in a fixed global coordinate order, and then add $y^-$. For an actual falling transition $y\to x$, start at $E_y$, remove $y^+$, remove all remaining extra coordinates outside $E_x$ except $y^-$ in the same fixed order, and finally remove $y^-$. The routes remain monotone and have these exact endpoints.

Several features ensure these paths give consistent local choices.

- A route's interior has a unique occupied marker at its highest occupied layer. That marker identifies the high endpoint and the band. In a rising interior it is $y^+$, while in a falling interior it is $y^-$. No interior can equal an endpoint support, which has both markers of its highest layer.
- Rising routes in a band that lead to different high endpoints cannot meet. Two rising routes to the same high endpoint may meet, but from their common configuration the remaining missing bits and fixed addition order coincide.
- Falling routes from different high endpoints cannot meet until they reach a low endpoint. Each high vertex has at most one prescribed falling successor in the band, by quotient determinism. Every endpoint choice in each direction is likewise unique.
- No physical cube edge is selected both for a rise and for a fall. An interior edge has disjoint phase markers on the two routes. At a low endpoint rising first adds $y^+$ and falling last removes $y^-$. At a high endpoint rising last adds $y^-$ and falling first removes $y^+$. The two boundary edges are distinct in both cases.

Thus all the chosen edges together are deterministic schedules in their respective directions on all prescribed reachable configurations. They require $n=2N$ bits, where $N$ is the number of quotient vertices.

## Compile the paths with one span at the prescribed levels

For the band $(h_r,h_{r+1})$, let $c_r=(h_r+h_{r+1})/2$. If a selected rising edge starts at $S$, assign it upper threshold

$$
U_e=c_r+(h_{r+1}-c_r)\frac{|S|+1}{n+2}.
$$

If a selected falling edge starts at $T$, assign it lower threshold

$$
L_e=h_r+(c_r-h_r)\frac{|T|+1}{n+2}.
$$

Rising thresholds are inside the upper half-band and strictly increase along adding paths. Falling thresholds are inside the lower half-band and strictly decrease along deleting paths. All chosen values are strictly interior. For every edge use common span $\Delta>h_p-h_0$. A chosen rising edge has its lower threshold below the entire drive range. A chosen falling edge has its upper threshold above the entire range. On an unused edge choose its lower threshold in $(h_p-\Delta,h_0)$, so both thresholds are outside the range. The separation of selected edge sets makes these assignments consistent.

A designated endpoint at level $h_r$ has no available chosen upward trigger below $h_r$ and no chosen downward trigger above $h_r$. Its next possible rising action is in the upper half of the band above $h_r$, and its next possible falling action is in the lower half of the band below $h_r$. An interior state has only its designated directional outgoing action in the drive range. Arrival at the high endpoint during a rise is strictly above that endpoint's trigger for falling back through the same band. Arrival at the low endpoint during a fall is strictly below its trigger for rising back through that band. In either direction, ranks give strict post-event stability along the interior. Unchosen competitors cannot fire. This establishes exact strict dynamics through every prescribed crossing and its stable endpoints. Concatenating the crossings realizes each command and returns to the correct zero-stable baseline, from which another command can be issued.

For rational designated levels, the construction is rational and uses those exact levels. For other exact real levels the same inequalities construct a real device. If the levels are selectable subject to ordering constraints, evaluate each allowed weak order of the finite collection and choose numerical representatives; feasibility depends only on the resulting normalized words. This does not claim that the **minimum** switch count for prescribed numerical levels depends only on their order.

## Exact finite optimization with prescribed levels

Assume all prescribed levels are rational. Compute the quotient first. If it rejects, the minimum is infinite. Otherwise enumerate $n=0,1,\ldots,\min(2N,N+10p)$ and, for each $n$, enumerate injective baseline configurations and all possible aligned single-bit paths for each commanded trace. One may use the original monotone segments to avoid requiring event times to avoid artificial intermediate levels. Each monotone segment has at most $n$ flips, so the set of candidate traces is finite.

For a chosen candidate, give each relevant cube edge a real lower variable $L_e$ and give the device a common span variable $\Delta>0$. A rising event uses $L_e+\Delta$, and a falling event uses $L_e$. Impose the following finite linear system.

1. All initial, reversal and final configurations are strictly stable at their prescribed field values.
2. At each selected event, its threshold precedes every competitor in that direction. At a rise its upper is strictly smaller, and at a fall its lower is strictly larger.
3. The chosen event levels lie strictly inside their monotone leg and are strictly ordered in its direction. If the convention permits one event exactly at the terminal drive of a leg followed by strict equilibration, use the corresponding weak terminal inequality instead.
4. The configuration after each event is strictly stable at that event level. The endpoint is the prescribed canonical code.

These comparisons are necessary and sufficient. Between events the configuration and all its thresholds are constant. Monotonicity and the winner inequality exclude any earlier event in the commanded direction. Stability of the previous configuration excludes an event in the opposite direction before the next event. Exact feasibility of rational linear inequalities, including strict inequalities, is decidable. For example, insert a positive common slack variable in every strict inequality and ask whether a positive value is feasible. A feasible rational system of this kind has a rational realization. The first feasible $n$ is the exact minimum. For fixed $n$, the same test can impose affine threshold interactions or a chosen polynomial coefficient support by substitution in the linear system.

When every commanded trace has a finite event cap, there is also a ceiling that preserves those caps. Retain every bit that flips in any commanded trajectory, at most the sum of the per-trace caps. Any discarded bit is fixed throughout those trajectories. Its value is constant on each weakly connected component of the logical transition graph, whose arcs are the commanded maps. Distinguish the $c$ components by even-parity label words of length $1+\lceil\log_2c\rceil$, using no labels for $c=1$. Give every label switch threshold values outside the entire drive interval that hold its specified value. This is possible with the original span because even-parity words differ in at least two coordinates, so the environment of a label switch determines its required value. The kept bits' threshold functions can recover all discarded values from the component label and reproduce the original traces. Baselines within one component remain distinct because discarded bits were constant there, and the new labels distinguish components. Thus the number of retained bits plus label bits is a finite ceiling under complete finite activity caps, even if it exceeds $2N$.

The entire Pareto frontier of switch count and **maximum total flips per command** is finite and decidable. A quotient construction uses $2N$ bits and at most $2N$ flips per monotone segment, so some feasible point has activity at most $B_0=2N$ times the largest number of original legs in one command. Any nondominated point with more than $2N$ bits must have activity below $B_0$. The capped compression bound applies there. For at most $2N$ bits, activity is already bounded by $B_0$. These bounds permit finite optimization. They do not supply a bound for every combination of only partially capped legs when other event counts are left unbounded.

## Mathematical scope and reproducibility

The ordered single-pulse synthesis theorem uses separated rise and fall fields and a uniform construction for all amplitude tables. Here the normalization and deterministic quotient supply the additional obstruction for shared waveform prefixes and a new construction across multiple prescribed bands. The supplied reset-kernel theorem instead optimizes reset capacity for one rising and one falling leg at a fixed switch budget. It does not use or require waveform congruence.

The compiler and exact replay verifies the unrestricted and pairwise constructions on the same quotients, with prescribed rational levels, signed stability at each event, branch ordering, overlapping prefixes and the two infeasibility controls above. The joint frontier theorem combines the pairwise witness with waveform-preserving compression. At zero interactions the autonomous rule gives an independent partition-lattice formula for every switch–activity minimum. The computable-input scope note shows why Cauchy names alone cannot replace exact rational data for general decisions or exact minimum-switch calculations.

Across all amplitudes of the same ordered words, the exact four-resource frontier is piecewise constant on a finite rational hyperplane arrangement. Four logical states give different sharp resource counts on two cells. Amplitude-region theorem · Independent lower bound and simultaneous optimum
