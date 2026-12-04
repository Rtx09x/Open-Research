# Technical Supplement

## Universal Reciprocal Hysteretic Computation

Rudra Tiwari

University of Delhi, New Delhi, India

This supplement supplies the detailed mathematical constructions, proofs, and resource calculations for the manuscript. Units retain their own local equation and proposition labels. Switching budgets, allowed interactions, and driving contracts are stated before use; results are transferred between models only when the required hypotheses are preserved. The Scientific Companion contains the executable implementations and exact certificates.

# Unit 1. Reciprocal unary realizability

## 1. Exact scope

A logical machine is a nonempty finite set of states and one map `f:[m] -> [m]`. The same command is repeated: a continuous quasistatic field goes `0 -> H -> 0`, where `H>0` is prescribed. Logical states must have distinct, canonical physical encodings, returned to after every command. All helpers reset as part of that command.

Each switch `x_i` is zero or one. Its lower and upper thresholds are

\[
\ell_i(x)=a_i+\sum_{j\ne i}W_{ij}x_j,
\qquad u_i(x)=\ell_i(x)+\Delta,
\]

with a prescribed common `Delta>0`, no self interaction, and **reciprocity** `W_ij=W_ji`. At a stable configuration, occupied bits have `ell_i<h` and empty bits have `h<u_i`. The constructions have strictly ordered single-switch events, only additions on the rising leg and only deletions on the falling leg. They do not use avalanches, reverse flips, an extra pulse, command-dependent encodings, or hidden external memory.

No bound on degree is imposed. Both signs of pairwise interaction are allowed. Correctness is required on the specified operating trajectories, not on every possible initialization.

## 2. Classification theorem

For any prescribed `H,Delta>0`:

* If `H>Delta`, **every** finite unary map is realizable. A construction uses `3m` switches, at most three additions and three deletions per command, and at most five occupied switches at once.
* If `0<H<=Delta`, a finite unary map is realizable **if and only if every cycle is a fixed point**. For such a map with `r` fixed points, a construction uses `2m-r` switches, at most two additions and two deletions per command, and at most three occupied switches at once.

Equivalently, below the amplitude boundary, every logical trajectory must eventually settle. Above the boundary, cycles of arbitrary length and arbitrary trees feeding them are allowed, all simultaneously in the same compiled machine.

The first obstruction uses the potential argument already present in the supplied reciprocal-frontier notes. The constructive sufficiency proofs, full unary classification, and resource combination here are the extensions from this analysis.

## 3. Necessity below the amplitude boundary

For symmetric `W`, define a fixed potential, centered at the midpoint of the drive range:

\[
V(x)=\sum_i(a_i+\Delta/2-H/2)x_i+\sum_{i<j}W_{ij}x_ix_j.
\]

An upward switch at its nominal threshold `h=ell_i+Delta` changes this potential by

\[
V(x+e_i)-V(x)=h-(H+\Delta)/2.
\]

A downward switch at `h=ell_i` changes it by

\[
V(x-e_i)-V(x)=(H-\Delta)/2-h.
\]

All strict events are inside `(0,H)`. When `H<=Delta`, both changes are strictly negative. A nontrivial logical cycle would return to exactly the same physical encoding after a positive number of flips, contradicting strict decrease of `V`. Therefore every logical cycle is a fixed point.

The same potential also excludes recurring physical motion when instantaneous avalanches or reverse flips are admitted, provided each flip obeys the same threshold inequalities and strict switching convention: a destabilized upward flip has `ell_i+Delta<=h`, and a destabilized downward flip has `h<=ell_i`, with the corresponding strictness at the range boundary. This broader obstruction does not extend the aligned-activity lower bound in the separate certificate note.

## 4. General construction for H>Delta

### 4.1 Parameters and physical bits

Let

\[
d=\min\{\Delta/2,(H-\Delta)/8\}>0,
\qquad P=H+20d.
\]

For each logical state `i`, introduce two data switches `A_i,B_i` and one tag `E_i`. The encoding of `i` is the configuration with exactly `A_i=B_i=1`. All other bits, including every tag, are zero.

All data biases are `d`. Set

\[
W(A_i,B_i)=-10d,
\]

and set every coupling between data switches belonging to different logical states to `P`. Thus the four edges between each distinct pair of data pairs all have weight `P`.

Every pair of distinct tags is coupled by

\[
K=9H+128d.
\]

All named couplings are symmetric. Unspecified couplings are zero.

### 4.2 Nonfixed transition tag

For `f(i)=j!=i`, give `E_i` bias

\[
a(E_i)=4H+61d,
\]

and its four data couplings:

| Endpoint | Coupling to E_i |
|---|---:|
| A_i | `-2H-23d` |
| B_i | `-2H-37d` |
| A_j | `-2H-35d` |
| B_j | `-2H-24d` |

### 4.3 Fixed-point tag

For `f(i)=i`, use

\[
a(E_i)=10H+139d,
\qquad W(E_i,A_i)=W(E_i,B_i)=-5H-69d.
\]

A fixed-point tag makes a harmless excursion and returns. It is retained to keep the uniform compiler simple, not because fixed points require extra hardware.

### 4.4 Initial selection is unambiguous

At code `i`, the two occupied data bits have lower threshold `-9d`. Every other data bit has lower threshold

\[
L=2H+41d>H.
\]

Tag `E_i` has lower threshold `d`, whether or not `i` is fixed. A different nonfixed tag whose target is `i` has lower threshold `2d`; all other tags have still larger lower thresholds. Thus the unique first event is

\[
E_i\uparrow \quad \text{at } h=\Delta+d.
\]

The directed logical transition is encoded in asymmetric *roles within a pair*, not in asymmetric physical couplings. Every physical edge remains reciprocal.

### 4.5 Complete nonfixed trace

Write `a=A_i,b=B_i,c=A_j,z=B_j,E=E_i`. The lower thresholds of these five bits at every visited configuration are:

| Occupied bits | ell(a) | ell(b) | ell(c) | ell(z) | ell(E) |
|---|---:|---:|---:|---:|---:|
| a,b | `-9d` | `-9d` | `L` | `L` | `d` |
| a,b,E | `-2H-32d` | `-2H-46d` | `6d` | `17d` | `d` |
| a,b,c,E | `-H-12d` | `-H-26d` | `6d` | `7d` | `-2H-34d` |
| a,b,c,z,E | `8d` | `-6d` | `-4d` | `7d` | `-4H-58d` |
| b,c,z,E | `8d` | `4d` | `-H-24d` | `-H-13d` | `-2H-35d` |
| c,z,E | `18d` | `4d` | `-2H-44d` | `-2H-33d` | `2d` |
| c,z | `L` | `L` | `-9d` | `-9d` | `2d` |

Remember that an empty bit's switching threshold is its entry in this table **plus Delta**. An occupied bit's downward threshold is the entry itself.

The forced path is therefore:

\[
\begin{array}{c|ccc}
\text{rising}&E_i\uparrow&A_j\uparrow&B_j\uparrow\\
\text{field}&\Delta+d&\Delta+6d&\Delta+7d
\end{array}
\]

and

\[
\begin{array}{c|ccc}
\text{falling}&A_i\downarrow&B_i\downarrow&E_i\downarrow\\
\text{field}&8d&4d&2d.
\end{array}
\]

The final configuration is exactly the code of `j`, with every helper zero.

### 4.6 Why no unlisted bit interferes

An unused data pair receives no coupling from the selected tag, while each occupied data switch in other pairs contributes positive `P`. Its lower thresholds are at least `L` throughout, so its bits cannot turn on.

An unselected nonfixed tag can receive at worst all four negative data contributions. Its lower threshold, while `E_i` is on, is therefore at least

\[
(4H+61d)-(4H+60d)-(4H+59d)+K=5H+70d>H.
\]

An unselected fixed-point tag has lower threshold at least `d+K>H`. Thus tag inhibition is sufficient even when a different tag's source and destination are both occupied.

After `E_i` switches off at `2d`, the configuration is canonical. The smallest possible empty-tag upper threshold is `Delta+d`; its distance above the current field is `Delta-d>=d`. No new tag can turn on during the return to zero.

### 4.7 Strictness and a uniform margin

Every strict stability, endpoint, event-order, and winner-separation comparison has margin at least `d`. The potentially tight comparisons are:

* Selected first tag versus an incoming tag: `d`.
* The two target additions: `d`.
* First descending winner `A_i` versus `B_j`: `d`.
* Stability of `A_i` after the final target addition: `Delta-d>=d`.
* Stability of the next source tag after the old tag is erased: `Delta-d>=d`.
* Distance from the last rising event to the peak: `H-Delta-7d>=d`.

The table proves all remaining selected-bit comparisons; the preceding bounds cover all unlisted bits. The rising and falling events are all strictly inside their respective legs. There are no simultaneous switches or unstable landing states.

For a fixed point, the only events are `E_i up` at `Delta+d` and `E_i down` at `d`. Its two data bits remain occupied, other tags are inhibited while it is on, and other data pairs stay off. The same lower bound `d` applies.

This proves the all-size construction.

## 5. Resource and precision consequences

With `r` fixed points, the compiler has:

\[
N=3m,\qquad
E=\frac{5m^2+5m-4r}{2}
\]

undirected installed edges. The edge count includes the data cliques, tag clique, and tag-to-data edges. The number of edges, not analog coefficient resolution, is a growing resource here.

No more than five bits are occupied on any operating trajectory. Every nonfixed transition makes three additions and three deletions; each fixed point makes one of each.

Moreover `d<=H/10`, so every individual bias and edge weight has absolute value less than `24H`, independently of `m`. Only a fixed finite collection of coefficient formulas is used. Effective fields at arbitrary nonoperating configurations need not have an `m`-independent bound; the claim concerns individual parameters and the declared operating trajectories.

For the particular normalization `Delta=8,H=16`, one gets `d=1` and the complete parameter alphabet:

* Data bias: `1`.
* Nonfixed tag bias: `125`.
* Fixed tag bias: `299`.
* Data-pair edge: `-10`.
* Cross-pair data edge: `36`.
* Nonfixed source edges: `-55,-69`.
* Nonfixed target edges: `-67,-56`.
* Fixed tag-to-data edges: `-149`.
* Tag-to-tag edge: `272`.

Every parameter fits a signed ten-bit integer. These values do not change with machine size. The six nonfixed switching levels are `9,14,15` upward and `8,4,2` downward, with drive peak `16`.

This is **not** a minimum-switch theorem: `3m` is an upper bound. It also is not a sparse-wiring theorem, an experimental device, a Turing-universality claim, or a construction for several independently chosen commands.

## 6. Construction for 0<H<=Delta and no nonfixed cycles

Let `r` be the number of fixed points. Define `depth(i)` as the number of iterations needed to reach a fixed point and let `Dmax=max depth(i)`. Use one data switch `D_i` per logical state and one tag `E_i` for every nonfixed state. Code `i` is the singleton `D_i=1`.

Set

\[
u=H/4,\quad v=3H/4,\quad d_0=H/2,\quad e=H/8,
\]

\[
C=u+v-d_0-e-2\Delta=3H/8-2\Delta<0,
\]

\[
a_i=-H+C(D_{\max}-\operatorname{depth}(i)).
\]

Then `a_i<=-H` and every nonfixed edge `i->j` has `a_j-a_i=C`.

Set

\[
P=-\min_i a_i+\Delta+4H
\]

on every edge between distinct data switches. For a nonfixed `i->j`, set

\[
s_i=d_0-a_i-P,\qquad
 t_i=v-\Delta-a_j-P,\qquad
 b_i=u-\Delta-s_i.
\]

Tag `E_i` has bias `b_i`, coupling `s_i` to `D_i` and `t_i` to `D_j`. Both couplings are negative. The choice of `C` makes

\[
b_i+t_i=e.
\]

Every pair of tags receives positive weight

\[
K=2H+\Delta+\max\bigl(0,\max_{i:f(i)\ne i}[-b_i-s_i-t_i]\bigr).
\]

If there are no tags, the maximum is zero and no tag edges are installed.

### 6.1 Selection and trace

At source code `i`, its outgoing tag, if any, has upper threshold `u`. Any incoming tag has upper threshold `Delta+e>H`; an unrelated tag has upper threshold

\[
b_k+\Delta=u-s_k=a_k+P-H/4\ge\Delta+15H/4>H.
\]

Other data bits have lower threshold at least `Delta+4H`. Thus a fixed point makes no event. A nonfixed state selects exactly its own outgoing tag.

After that tag turns on at `u`, target `D_j` has upper threshold `v`, source `D_i` has lower threshold `d_0-P<0`, and the selected tag has lower threshold `u-Delta<0`. The target therefore turns on at `v`.

At the peak, source lower threshold is `d_0`, target lower threshold is `v-Delta<0`, and tag lower threshold is `e+s_i<0`. Source `D_i` is the unique first downward event, at `d_0`.

After it turns off, target lower threshold becomes `v-Delta-P<0`, and tag lower threshold is `e`. The tag turns off at `e`, leaving exactly singleton target `D_j`.

While a selected tag is on, every unselected tag has lower threshold at least `b_k+s_k+t_k+K>=2H+Delta>H`. Unused data bits only receive additional positive data coupling. After the selected tag is erased, any next outgoing tag has upper threshold `u=H/4>e=H/8`, so the return to zero is safe.

The complete strict path is

\[
E_i\uparrow@H/4,\quad D_j\uparrow@3H/4,
\quad D_i\downarrow@H/2,\quad E_i\downarrow@H/8.
\]

Every strict comparison has margin at least `H/8`. The hardware count is `m+(m-r)=2m-r`, and at most three bits are occupied. Unlike the recurrent compiler, these coefficients can grow with transient depth; no constant-parameter-range claim is made for this construction.

Together with the potential obstruction, this completes the unary realizability classification.

## 7. Exact minimum synthesis: what follows and what does not

For rational prescribed `H,Delta`, the classification first decides whether a unary machine is realizable at all. If it is, a finite upper bound on minimum hardware is now available in this reciprocal class:

* `3m` when `H>Delta`;
* `2m-r` when `H<=Delta` and the functional graph has only fixed-point cycles.

Enumerate switch counts from the storage lower bound through the relevant ceiling, all injective encodings, and all strict aligned traces. For each choice, reciprocity and all event constraints are rational linear equalities and strict inequalities. Strict feasibility is decidable exactly; for fixed prescribed nonhomogeneous constants one can maximize a common slack with a cap of one and test whether its optimum is positive. The first feasible count is the exact minimum. Every smaller infeasible count must be exhausted/certified, not guessed from failed numerical search.

Padding with an independent frozen switch preserves realizability. With a polynomial-size cap `O(m)`, the bounded decision problem has polynomial-size certificates: encodings, at most `2n` events per source, and a polynomial-bit rational feasible solution to the induced rational linear system. This is an NP upper bound, not an NP-hardness proof and not a polynomial-time synthesis algorithm.

Thus this construction closes a realizability-and-termination gap for **unconstrained reciprocal unary** minimum synthesis. It does not solve minimum synthesis with arbitrary degree caps, a coefficient bound smaller than the construction needs, arbitrary multiple commands, or practical search efficiency.

## 8. Validation

`code/reciprocal_unary.py` tests every labeled unary map through five states and additional extreme amplitude/span ratios. `code/reciprocal_acyclic.py` tests every no-nonfixed-cycle map through five states at both `H<Delta` and `H=Delta`, plus large-depth/extreme-scale fixtures. All checks use integers after exact rational scaling and verify actual switching order, all landing stabilities, endpoints, and output encodings.

`code/cross_engine_checks.py` also replays exported witness files using a separately implemented rational simulator. The proofs above, rather than any finite test count, establish the all-size statements.

`code/symbolic_guards.py` additionally expands all local event, winner, endpoint, and landing guards exactly. For the general constructor it uses the basis `d>0`, `Delta-2d>=0`, `H-Delta-8d>=0`; all 103 audited guards have coefficient at least one on `d` and nonnegative remaining coefficients. For a nonfixed acyclic edge it uses `H>0`, `-a_source-H>=0`, `Delta-H>=0`, and `P+a_target-Delta-4H>=0`; all 42 audited guards have coefficient at least `1/8` on `H` and nonnegative remaining coefficients. Outside-role bounds from the proof are included. This algebra audit checks the analytical reduction, rather than sampling parameter values; the proof is still responsible for showing that these roles exhaust the possible interference patterns.


# Unit 2. Sharp universal reciprocal switching activity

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


# Unit 3. The reciprocal toggle resource frontier

## Main statement

Consider the strict aligned common-span pairwise model in MODEL.md, with reciprocal interactions and repeated positive pulse 0->H->0. A toggle has two distinct encoded states A,B with A->B and B->A. Count all physical switches, including helpers. Let F denote the total number of individual flips over TWO pulses, A->B->A.

For every Delta>0:

| Drive/architecture | Exact minimum switches | Exact minimum F |
|---|---:|---:|
| H<=Delta | impossible at every size | impossible |
| H>Delta, maximum reciprocal degree <=1 | impossible at every size | impossible |
| H>Delta, maximum reciprocal degree <=2 | 5 | 10 |
| H>Delta, maximum reciprocal degree >=3 allowed | 4 | 8 |

The minima in each feasible row are achieved simultaneously for EVERY H>Delta, not just for a sampled pulse ratio. The event minima remain valid even if arbitrarily many additional switches are permitted. Coefficient magnitudes are not capped in this theorem. Common span, strict aligned events, and the specified pulse are essential scope conditions.

**Related work.** Period-two responses of small reciprocal hysteron systems have been studied by Keim and Paulsen (2021). The results here distinguish the common-span amplitude, maximum-degree, and switching-activity restrictions; a period-two example alone does not establish this joint frontier.

## P1. Potential obstruction, including almost reciprocal systems

Write S=(W+W^T)/2 and A=(W-W^T)/2, and set

alpha = max_i sum_j |A_ij|.

Let the entire drive lie in [h_min,h_max], of width R, with midpoint h_c. Define

V(x) = sum_i (a_i+Delta/2-h_c+sum_j A_ij/2)x_i
           + sum_(i<j) S_ij x_i x_j.

For an enabled flip of bit i in direction xi=+1 or -1 at field h, direct subtraction gives

change V = xi[l_i(x)+Delta/2-h_c
                  - sum_j A_ij(x_j-1/2)]
             <= (R-Delta+sum_j|A_ij|)/2.

For an upward enabled flip l_i+Delta<=h; for a downward enabled flip h<=l_i. These supply -Delta/2 in both directions; the centered antisymmetric term is bounded by sum|A_ij|/2. Therefore if R+alpha<Delta every flip decreases V. The same holds at equality when every actual flip occurs strictly inside the global drive interval (or when the instability provides a strict excess). A finite closed nontrivial trajectory is impossible.

This proof does not assume aligned flips: it also covers individual enabled reversing avalanche events with the stated strictness condition. For reciprocal W, alpha=0, and a strict positive pulse has R=H. Thus H<=Delta rules out the toggle at ANY hardware count.

This is a necessary condition for recurrence, not a sufficient universality theorem for nonreciprocal devices.

**Noise refinement.** In the strict aligned model, robustness to independent bias error epsilon implies every nominal event lies more than epsilon from both endpoints of its monotone leg (see R1-R2 in ROBUST_SYNTHESIS.md). Thus all nominal flip fields lie strictly inside [h_min+epsilon,h_max-epsilon]. Applying the same potential estimate gives the necessary condition

R+alpha > Delta+2epsilon

for robust recurrence. In particular, a robust reciprocal toggle must have H>Delta+2epsilon. This is not asserted to be sufficient for an arbitrary tolerance.

## P2. Four switches, eight events, every H>Delta

Use bits 0,1,2,3 and logical encodings A=0 and B=3 (bit masks). Let the parameter order be

(a0,a1,a2,a3,w01,w02,w03,w12,w13,w23,Delta,H).

Define the following three vectors:

P = (5/7,5/7,0,1/7,-6/7,0,8/7,1,-3/7,5/7,1,2),
    B = (0,0,0,0,0,0,0,0,0,0,1,1),
    C = (0,0,0,0,0,0,0,0,0,1,0,1).

For the requested positive Delta and H>Delta put

lambda=min(Delta,H-Delta),
    theta=lambda P+(Delta-lambda)B+(H-Delta-lambda)C.

Use symmetric coefficients w_ij=w_ji from theta. The final two coordinates are exactly the requested Delta,H.

The trajectories are:

A=0: rise [2,0,1], fall [2], finish B=3;
    B=3: rise [3],     fall [0,1,3], finish A=0.

Their event fields are, respectively:

rise Delta, Delta+5lambda/7, Delta+6lambda/7;
    fall lambda;
    rise Delta+6lambda/7;
    fall lambda, 2lambda/7, lambda/7.

All are strictly interior and ordered. It remains necessary to check OTHER switches as well, rather than only the listed winners. The included certificate reconstructs every winner, endpoint and post-event stability comparison. There are 62 distinct homogeneous strict comparisons g_r. For every one,

g_r(P)>=1/7, g_r(B)>=0, g_r(C)>=0.

Because all three coefficients in the displayed conic expression are nonnegative and lambda>0, every required comparison is at least lambda/7. This is an exact finite symbolic proof for the entire parameter family. It does not extrapolate from a finite sampling of H/Delta.

The support consists of five reciprocal edges and has maximum degree three. There are exactly eight events per closed two-pulse cycle. Independent bias errors of any radius epsilon<lambda/14 preserve the complete strict trace, because each comparison has bias sensitivity at most two. The explicit design's bias-error supremum is lambda/14; this is not a global optimum over designs.

## P3. Five switches, degree two, ten events, every H>Delta

Use encodings A=3,B=0. The reciprocal support is the cycle with edges

(0,1),(0,3),(1,2),(2,4),(3,4).

In the order (a0,...,a4,those five weights,Delta,H), take

P=(1/18,1/18,0,13/36,8/9,-1/9,19/18,17/18,1/6,-17/36,1,2),
    B=(0,0,0,0,0,0,0,0,0,0,1,1),
    C=(0,0,0,0,0,0,1,0,1,0,0,1).

Use the same lambda formula and nonnegative combination as P2. The paths are

A=3: rise [4,3],   fall [0,4,3,1], finish B=0;
    B=0: rise [2,0,1], fall [2],       finish A=3.

The separate exact checker reconstructs 81 distinct comparison rows. Every row is positive on P, nonnegative on B and C; the minimum reference slack is 1/18. Consequently the whole family is strict for every H>Delta, with slack at least lambda/18. There are ten events per two-pulse cycle, and maximum degree two. Independent bias errors epsilon<lambda/36 preserve its trace.

## P4. Why fewer components are impossible

### Three switches

Enumerate every ordered pair of distinct 3-bit encodings and every aligned rise/fall path connecting them in each direction. For a transition x->y the peak must be a superset of x union y. Once a peak is chosen, enumerate every ordering of the required upward and downward flips. This enumerates exactly 2,508 encoding/trace cases.

For each case build its homogeneous strict affine system A theta>0, with the three biases, three reciprocal coefficients, common span and pulse height all free. The file `reciprocal_three_switch_exclusions.json` gives nonnegative nonzero integer multipliers y with A^T y=0 for every case. Their positive weighted sum would say 0>0. Hence every case is impossible, at all positive spans/heights. Systems with fewer than three switches could be padded by isolated stable switches, so they are impossible too.

The independent checker regenerates BOTH all cases and all inequality rows, checks there are no missing/duplicate cases, and verifies the integer annihilation identities. It does not trust a numerical optimizer's infeasible flag. A deliberately modified certificate is rejected.

### Four switches of maximum degree two

A disconnected four-vertex reciprocal graph has components of at most three vertices. If the whole configuration toggles, at least one connected component must toggle under that same pulse, contradicting the preceding result.

A connected simple graph of maximum degree two is a path or cycle. Every four-vertex path is a subgraph of a four-cycle, so it suffices to allow all four-cycle edges, including zero weights. Reduce encoding pairs only by actual cycle automorphisms and swapping the two logical labels. There are 28 orbits. Enumerating all corresponding aligned paths produces 49,472 cases.

The file `reciprocal_degree_two_exclusions.json` supplies exact positive-combination contradictions for every case. Its separate checker independently regenerates the graph automorphisms, all encoding orbits, all traces and every affine row before checking the certificates. Thus four switches are impossible in this architecture, with no restrictions on coefficients or encodings beyond the stated model.

A maximum-degree-one reciprocal graph has connected components of size at most two. It cannot toggle at any size by the same projection argument.

## P5. Why the event counts are also optimal

On any closed two-pulse trajectory each active bit flips an even, positive number of times, hence at least twice. If F is the total number of events, there are at most F/2 active bits. All other bits are constant around the trajectory. Delete those frozen bits and absorb their constant-one contributions into the active biases. This preserves reciprocity, the common span, active degree and every event field. Bias bounds are NOT imposed in this argument.

If F<8, at most three active bits remain, contradicting P4. If maximum degree is two and F<10, at most four active bits remain, contradicting the degree-two exclusion. P2 and P3 attain the respective bounds; both minima are therefore exact independently of the total permitted hardware count.

For strict threshold events, an additional exact identity holds:

sum_events h_event * direction = Delta F/2.

Indeed the reciprocal potential at reference field zero changes by direction*h_event-Delta/2 at each event, and telescopes to zero around the closed orbit. This is an algebraic field-work identity in the ideal model, NOT a calibrated energy-consumption prediction in joules.

## Checked files and limits

`check_reciprocal_theorems.py` checks the 3-bit exclusions and the earlier 10-event four-bit family. `check_degree_two_toggle.py` checks the degree-two exclusions and five-bit family. `check_efficient_toggle.py` independently checks the new eight-event family. The family inequality coefficients, exact witnesses and full case certificates are included.

The eight-event construction disproves a universal ten-event lower bound. The ten-event bound at degree two therefore depends essentially on the connectivity restriction.

No theorem here classifies all reciprocal finite-state machines or all reciprocal driven periods. The complete claim is the toggle resource frontier and the stated general potential obstructions.


# Unit 4. Weighted reciprocity and recurrence obstructions

## Reference-field potentials and weighted extensions

The reference-field potential gives a reference-field potential obstruction for symmetric W, and a sufficient obstruction for W=S+A using the unweighted row sums of its antisymmetric part. It already treats whole sequences of commands and enabled reversing flips. The weighted formulation below generalizes that obstruction.

This note makes the positive row weighting explicit. It identifies a larger potential-bearing class, gives an exact test for it, and improves the certificate when apparent nonreciprocity can be removed or reduced by weighting. This is a mathematical threshold-model result, not a claim that every mechanically reciprocal system has symmetric or symmetrizable effective thresholds.

## 1. Positive diagonal symmetrization

Suppose d_i>0 and

d_i W_ij = d_j W_ji  for every i,j.

Define D=diag(d), so DW is symmetric. At a reference field h_c set

V(x) = sum_i d_i(a_i+Delta/2-h_c)x_i
           + sum_{i<j} d_i W_ij x_i x_j.

For a flip of bit i in direction xi=+1 (up) or -1 (down), direct subtraction gives

change V = d_i xi (l_i(x)+Delta/2-h_c).

The no-self-coupling condition makes l_i the same before and after its own flip.

Let every applied field lie in an interval of width R centered at h_c. For an enabled up flip, l_i+Delta<=h; for an enabled down flip, l_i>=h. In either case

change V <= d_i (R-Delta)/2.

Thus R<Delta forbids every nonempty closed flip trajectory. At R=Delta the same conclusion holds when every event field lies strictly inside the interval, as in the principal strict model. This includes cycles induced by a whole word of different commands, not merely one-command cycles.

A numerical W!=W^T therefore does **not** by itself remove the potential obstruction.

### Exact graph criterion

A real zero-diagonal W is positively diagonally symmetrizable exactly when:

1. its nonzero support is paired: W_ij=0 iff W_ji=0;
2. every paired edge has matching signs;
3. the product of W_ij/W_ji around every support cycle is one.

Choose d=1 at one root of each support component. Propagate d_j=d_i W_ij/W_ji along a spanning tree and check each remaining edge. The three conditions are precisely positivity and consistency. With rational W, the calculation and a verifying witness d are rational.

Example: W_01=2, W_10=1 is not symmetric, but d=(1,2) makes DW symmetric. Conversely a one-way nonzero edge cannot be symmetrized this way. The supplied checker implements this test exactly.

## 2. A weighted residual criterion beyond exact symmetrization

For any chosen positive d, let

B=DW, S=(B+B^T)/2, A=(B-B^T)/2.

Use the centered potential

V_d(x)=sum_i [d_i(a_i+Delta/2-h_c)+(1/2)sum_j A_ij]x_i
            +sum_{i<j} S_ij x_i x_j.

Its exact flip increment is

change V_d = xi [d_i(l_i+Delta/2-h_c)
                     -sum_j A_ij(x_j-1/2)].

Since |x_j-1/2|=1/2,

change V_d <= (d_i(R-Delta)+sum_j |A_ij|)/2.

Define

alpha_d = max_i (sum_j |A_ij|)/d_i.

Therefore **R+alpha_d<Delta** excludes every nonempty closed enabled-flip trajectory. Equality also excludes cycles under strict interior event fields. Choosing d_i=1 recovers the reference unweighted criterion. Exact symmetrization makes alpha_d=0 even if W is visibly nonsymmetric.

This is a sufficient no-cycle certificate. Failure to find it does not prove realizability of any desired computation.

## 3. Finding a certificate is a linear feasibility problem

For fixed rational W, R, Delta introduce positive d_i and nonnegative t_ij with

2t_ij >=  d_i W_ij-d_j W_ji,
    2t_ij >= -d_i W_ij+d_j W_ji,
    sum_j t_ij <= d_i(Delta-R),
    sum_i d_i=1.

Maximize eta subject to d_i>=eta. A feasible point with eta>0 supplies the weighted nonrecurrence certificate at the nonstrict boundary, with strict-interior operation as above. Replacing Delta-R by Delta-R-epsilon gives a strict version. A rational candidate d can be verified simply by exact row-sum arithmetic; the proof does not depend on trusting a solver's verdict.

There is no claim here that this linear test completely characterizes recurrent expressiveness. It systematically strengthens one class of encoding-independent impossibility bounds.

## 4. Static-error consequence

Under a connected independent static-bias box +/-epsilon, strict robustness forces each event away from the leg endpoints by epsilon. Applying the weighted potential to the nominal trace within the reduced interval gives the necessary condition for recurrence

R+alpha_d > Delta+2epsilon

whenever a positive d supplies the stated residual bound and the strict-trace assumptions of that supplied packing argument hold. With R<=2epsilon, no nonempty strict robust pulse fits in the interval in the first place.

This is not an exact tolerance optimum, and does not substitute static error for arbitrary time-varying forcing. The latest supplied dynamic trace-tube theorem remains a separate sufficient guarantee.

## 5. Physical interpretation and limits

Symmetric interactions in an energy description, equal entries in a normalized switching-threshold matrix, and equal influence in an experimental displacement coordinate are different assertions. A physical-to-threshold mapping must be derived before assigning a material to any theorem's model class. Positive diagonal symmetrization is one concrete way this distinction can matter; it is not asserted to cover all mappings.

The exact identities were checked for 6,192 flips in the symmetrizable class and 10,320 flips in the arbitrary weighted-residual class. Enabled-flip inequalities were separately checked. These finite checks support the implementation; the identities above give the all-size argument.


# Unit 5. Arbitrary multi-command reciprocal construction

## 1. Model and theorem

There are binary switches x_i in {0,1}, with affine lower and upper thresholds

\[
\ell_i(x)=a_i+\sum_{j\ne i}W_{ij}x_j,\qquad u_i(x)=\ell_i(x)+\Delta.
\]

The span Delta is positive and common to every switch. W has zero diagonal and is symmetric. A configuration is strictly stable at field h when occupied switches have ell_i(x)<h and empty switches have h<u_i(x).

A command is the quasistatic scalar excursion 0 -> H_s -> 0. At each event there is one strictly earliest eligible switch, its event lies strictly inside its leg, and its landing configuration is strictly stable at that event field. All rise events are additions; all descent events are deletions. Thus the construction does not require avalanches, reversing flips, tie breaking, different fields for different components, or external helper resets.

**Theorem 1 (arbitrary finite command tables).** For every m>=1, q>=1, and arbitrary functions f_1,...,f_q:[m]->[m], there is a reciprocal pairwise common-span device with

\[
N=mq+3m+2q+2
\]

switches and freely chosen distinct positive command peaks H_1<...<H_q. It has canonical baseline codes e(1),...,e(m), and command s maps e(i) to exactly e(f_s(i)). Consequently it implements every finite word in the commands. All coefficients and peaks are explicit rational numbers, obtainable in polynomial time in the explicit transition-table size. The graph need not have bounded degree. Both positive and negative interactions are used.

The following construction proves the theorem. The amount N is a sufficient count, not a lower bound or an optimality claim. Logical state and command indices below are **one-based**; the Python implementation uses zero-based indices.

## 2. Switches and numerical constants

Use data switches D_{j,0},D_{j,1}, source switches F_j, candidate switches G_{j,r}, two controllers C_0,C_1, and marker pairs P_k,Q_k. Here j=1,...,m and r,k=1,...,q.

The code e(j) occupies only D_{j,0},D_{j,1}. In particular, every helper is off at every canonical baseline state.

Define

\[
d=\frac1{4(m+1)},\quad \eta_j=(2j-1)d,\quad
\rho_r=\frac{r}{4(q+1)},\quad g_r=-5+\rho_r.
\]

Thus 0<eta_j<1/2, 0<eta_j+d<1/2, and 0<rho_r<1/4. Put

\[
L_D=20q+50,\quad L_C=40m+20,\quad L_M=100q+10,\quad R_C=40m+10,
\]
\[
B=1000(m+q+1),\quad p_k=B+4k,\quad t_k=p_k+1,
\]
\[
b_k=\frac{2k-1}{4q+4},\qquad \alpha_k=\frac{2k}{4q+4}.
\]

Define the q by q step matrix w by

\[
w_{r,1}=\begin{cases}6&r=1,\\55&r\ne1,\end{cases}
\]

and, for k>=2,

\[
w_{r,k}=\begin{cases}49&r=k-1,\\-49&r=k,\\0&\text{otherwise}.\end{cases}
\]

For every s>=1, the selector identity is

\[
g_r+\sum_{k=1}^{s}w_{r,k}=
\begin{cases}1+\rho_r&r=s,\\50+\rho_r&r\ne s.\end{cases}\tag{1}
\]

Write T_k=sum_r w_{r,k}; thus T_1=55q-49 and T_k=0 for k>=2. Set

\[
R^P_k=p_k-b_k-100q,
\qquad R^Q_k=t_k-\alpha_k-T_k+100q,
\]
\[
A=t_q+100,
\]
\[
S=R_C+\sum_{k=1}^{q}(R^P_k+R^Q_k),
\quad V=S+B+L_D+L_C+L_M+100,
\]
\[
\Delta=10V,\qquad H_s=\Delta+t_s+\tfrac12.\tag{2}
\]

All R^P_k and R^Q_k are positive. For R^P, use B>100q+1; for R^Q, T_1<55q and T_k=0 for k>=2. The deliberately large constants simplify separation proofs; optimizing them is not part of this theorem.

## 3. Biases and all interaction coefficients

The biases are

| Switch | Bias a |
|---|---:|
| D_{j,0} | -10+eta_j |
| D_{j,1} | L_D-10+eta_j+d |
| F_j | -20 |
| G_{j,r} | g_r |
| C_0 | -38 |
| C_1 | L_C+3 |
| P_k | b_k |
| Q_k | L_M+alpha_k |

Every entry in the following table denotes **one undirected edge**: its coefficient is assigned in both directions. All unlisted edges are zero, and there are no self-edges.

| Edge | Coefficient |
|---|---:|
| D_{j,0} -- D_{j,1} | -L_D |
| F_j -- D_{j,0} | -1 |
| F_i -- F_j, i<j | A |
| G_{j,r} -- D_{f_r(j),0} | +20 |
| G_{j,r} -- D_{f_r(j),1} | -20 |
| G_{j,r} -- F_i, i!=j | A |
| C_1 -- F_j | R_C |
| C_0 -- D_{j,v}, v=0,1 | +20 |
| C_0 -- C_1 | -L_C |
| P_k -- Q_k | -L_M |
| P_k -- F_j | R^P_k |
| Q_k -- F_j | R^Q_k |
| P_k -- G_{j,r} | +100 |
| Q_k -- G_{j,r} | w_{r,k}-100 |

No unordered switch pair receives two different entries from this table. Notice especially that there is **no** edge from G_{j,r} to its own F_j.

For fixed m,q, the numerical constants, biases, peaks, and canonical codes do not depend on the transition functions. Only the two target edges from G_{j,r} are routed according to f_r(j).

## 4. The trajectory to be proved

Starting at e(i), the rise of command s has this order:

1. F_i, at Delta-21.
2. Every absent data pair j!=i in increasing j: D_{j,0} at Delta-10+eta_j, then D_{j,1} at Delta-10+eta_j+d.
3. G_{i,r} in increasing r, at Delta+g_r.
4. C_0 at Delta+40m-38, then C_1 at Delta+40m+13.
5. P_k at Delta+p_k, then Q_k at Delta+t_k, for k=1,...,s.

No further event occurs before H_s.

Put j*=f_s(i) and

\[
h_F(s)=-21+R_C+\sum_{k=1}^{s}(R^P_k+R^Q_k).
\]

The descent has this order:

1. F_i at h_F(s).
2. G_{i,r} for r!=s in decreasing r, at 50+rho_r.
3. Every wrong data pair j!=j* in decreasing j: D_{j,1} at 10+eta_j+d, then D_{j,0} at 10+eta_j.
4. C_1 at 3, then C_0 at 2.
5. G_{i,s} at 1+rho_s.
6. Q_k at alpha_k, then P_k at b_k, for k=s,...,1.

The last occupied switches are exactly D_{j*,0},D_{j*,1}. The next sections establish that these are the actual dynamics, including all competing events and landing stability.

## 5. Baseline and rise proof

### 5.1 Baseline and source selection

At e(i), both occupied data lowers are negative. Every empty lower is at least -21, and Delta>21, so all empty uppers are positive. Hence e(i) is strictly stable at zero.

F_i has lower -21; every other F has lower -20. An absent D_{j,0} has lower -10+eta_j. Empty D_{j,1} has the much higher bias L_D-10+eta_j+d. Every G has lower g_r, because its target pair is either fully occupied or empty, and the contributions +20 and -20 cancel for a fully occupied pair. C_0 has lower 2. All remaining empty lowers are larger. Thus F_i is uniquely first at Delta-21.

Once F_i is on, all other F switches and all candidate rows j!=i receive the positive lock A. Their lower thresholds during the remaining rise are at least A-21 and A-5 respectively, even after other data are filled. These exceed t_q+1/2. They cannot turn on at any commanded peak. Additional source and candidate effects on these inactive switches are nonnegative.

### 5.2 Data filling, without disturbing target candidates

The still-empty data pair j activates in the order D_{j,0},D_{j,1}. The second threshold drops to Delta-10+eta_j+d after the first switch turns on, which is strictly later by d. Consecutive pairs are likewise separated by d. This also establishes a stable, non-avalanche landing after each first switch.

At intermediate filling states a candidate's target pair is empty, complete, or has only its 0-switch occupied. The target contributes respectively 0, 0, or +20 to that candidate's lower threshold. It never advances the candidate event. Since all data filling occurs below Delta-9.5 and every g_r>-5, no candidate activates prematurely.

C_0's lower rises from 2 to 40m-38 as data are filled, so its event is still later. P_k's lower is at least b_k+R^P_k=p_k-100q, far above 40m+13. Q_k's candidate couplings are all negative; even with all q selected-row candidates on, its lower before P_k turns on is L_M+t_k. Therefore markers cannot activate during filling or candidate activation.

### 5.3 Candidate activation and reset controllers

Once all data pairs are full, their contributions to each candidate cancel. The active row's candidates turn on at Delta+g_r in order. Candidates have no mutual edges and no edge to F_i. Their target effects do not endanger occupied data: a D_{j,0} with its partner on has lower at most

\[
-10+\eta_j-L_D+20q+20 < -39.5,
\]

where the final +20 allows the later C_0 activation. D_{j,1} has lower at most 10+eta_j+d<10.5, including that same controller effect.

Now C_0 activates at Delta+40m-38. It lowers C_1's next threshold to Delta+R_C+3=Delta+40m+13, a strictly later event. C_1 then activates. Their negative mutual coefficient cannot produce an immediate second event: the required field gap is 51. C_1 raises F_i's lower by R_C, but not enough to turn it off during the rise, as quantified below.

### 5.4 Command markers

With F_i and exactly the q candidates G_{i,r} on, an untouched P_k has lower

\[
b_k+R^P_k+100q=p_k.
\]

Its Q_k initially has lower L_M+t_k. After P_k turns on, Q_k's lower becomes t_k=p_k+1. Hence marker pair k activates in that order, without an avalanche. Different marker pairs do not directly couple.

An occupied P_k lowers its own lower to p_k-L_M when Q_k activates. The partial pair P_k first increases all candidate lowers by 100; Q_k then completes the increment w_{r,k}. By (1), at a completed prefix exactly one candidate has lower 1+rho_s and the rest have lower 50+rho_r. Half-completed prefixes keep candidate lowers below 151. They remain occupied throughout the rise.

Marker order is strict: p_k<t_k<p_{k+1}. H_s=Delta+t_s+1/2 lies after Q_s and before P_{s+1}; for s=q, all markers have fired. The positive locks exclude every inactive F and G row even at H_q.

### 5.5 Opposite-direction stability on the rise

To justify that no occupied switch drops out, use the following bounds along the proposed rise. Every  occupied switch has lower less than V, including immediately after its activation:

- Source F_i: lower at most -21+S.
- Data: bounds above; a temporary singleton D_{j,0} has lower below -9.5.
- Candidates: lower below 151 after their activation.
- C_0: lower at most 40m-38; after C_1 it is -58.
- C_1: lower R_C+3 after activation.
- P_k,Q_k: lower at most t_q.

V exceeds all these quantities, whereas the first event is at Delta-21=10V-21>V. The initially occupied data were stable throughout the approach to the first event. Thus every occupied switch stays strictly stable after every rise event. The winner comparisons in sections 5.1–5.4 show every remaining empty switch is also stable. This completes the entire ascent, including the peak.

## 6. Descent proof

### 6.1 Source removal is first

At the peak the source lower is h_F(s). It is less than S<V, and so strictly below the peak. It exceeds all other occupied lowers. One useful explicit comparison is

\[
h_F(1)=R_C+2B+37-55q-\frac{3}{4(q+1)}.
\]

This exceeds t_q, R_C+3, 51, and 10.5. Every additional marker pair increases h_F. Those four quantities bound the other occupied lowers, so F_i is uniquely first to drop.

Removing F_i releases locks on inactive rows, but cannot trigger a rise event: after the removal, every empty upper is at least Delta-21, while h_F(s)<V<Delta-21. Section 6.5 checks this bound throughout the remainder of descent.

### 6.2 Marker retention and deletion of false candidates

After F_i drops, and while a_k denotes the number of candidates still on, each occupied P_k has lower

\[
b_k-L_M+100a_k\le b_k-10<0.
\]

Each occupied Q_k has lower

\[
\alpha_k+\sum_{r:G_{i,r}\text{ on}}(w_{r,k}-100)<0
\]

as long as at least one candidate remains. The strict negativity uses w_{r,k}-100<=-45. Therefore all selected marker pairs survive until every candidate has been processed.

The false candidates have lower 50+rho_r by (1) and no mutual interactions. They turn off in decreasing r. The selected candidate has lower 1+rho_s and remains on. Data lowers are at most 10.5; C_1 has lower 3; C_0 is -58. Thus no other downward event intervenes.

### 6.3 Clearing all data except the target

With just G_{i,s} remaining, every wrong D_{j,1} has lower 10+eta_j+d, and every wrong D_{j,0} with its partner present has lower 10+eta_j-L_D<0. Hence a wrong pair first loses its 1-switch. The resulting lower of its 0-switch is 10+eta_j, a strictly smaller field by d. This gives a stable landing and then its second deletion. Different pairs are processed in decreasing j with the same d-sized gaps.

The target pair is retained. Its 1-switch has lower -10+eta_{j*}+d<0. Its 0-switch has lower 30+eta_{j*}-L_D<0. The selected candidate sees zero net target contribution while the pair is intact, so its own lower stays 1+rho_s.

Every removed data switch lowers C_0 by 20. With only the target pair left, C_0's lower is 2-L_C, while C_1's remains 3. Thus no controller event precedes the data clearing.

### 6.4 Controllers, selected candidate, and markers reset

C_1 drops at 3. This raises C_0's lower to 2, which remains strictly below 3; it is the next event. C_0 drops at 2 and lowers both target data thresholds by 20. The selected G drops next at 1+rho_s. Its removal leaves the target pair at its baseline thresholds, both negative.

All G are now off. Each occupied Q_k has lower alpha_k, whereas each occupied P_k still has lower b_k-L_M. The largest alpha is processed first. Removing Q_k raises P_k's lower to b_k, strictly below alpha_k; removing P_k then leaves the next smaller marker pair. Since

\[
\alpha_k>b_k>\alpha_{k-1}
\]

with gaps 1/(4q+4), the cleanup order is exactly Q_s,P_s,...,Q_1,P_1. All events are strictly above zero. Every helper is now off and the target code is stable at zero.

### 6.5 No empty switch can reactivate on descent

After the first descent event, the field is below Delta-21. It suffices to bound every empty lower by -21 along the trace:

- F switches: their only negative contribution is -1 from their own D_{j,0}; every other incident coefficient is positive. Hence ell_F>=-21.
- G switches: the marker contribution at completed prefixes gives either g_r, 1+rho_r, or 50+rho_r. During cleanup Q_k is removed before P_k; removing the negative Q coefficient first raises a candidate lower, and deleting P_k then returns it to the preceding completed prefix. A target pair is full, empty, or contains only its 0-switch, so its contribution is nonnegative. Source-lock contributions are nonnegative. Thus ell_G>=g_r>-5.
- Empty D_{j,0}: once removed it has no partner, source, or selected target candidate on, so its lower is at least -10+eta_j. Empty D_{j,1}: just after its removal the partner contribution can still cancel L_D, but the bound is -10+eta_j+d; subsequently it only increases until controllers clear. No selected target edge is present for an emptied wrong pair.
- An unselected empty P_k has lower at least b_k. An unselected Q_k has no occupied partner and has lower at least L_M+alpha_k+T_k-100q=10+alpha_k+T_k>0. Once a selected marker is deleted, all G and F are already off; its empty lower is b_k, alpha_k, or L_M+alpha_k as applicable.
- After C_1 is deleted, its lower is 3 or L_C+3. After C_0 is deleted, its lower is 2 because the target pair remains.

This proves the claimed uniform empty-upper bound and rules out reverse events and avalanches. Together with the explicit decreasing event order, it completes the descent proof.

## 7. Arbitrary words and all-size validity

Every command ends at precisely the same canonical encoding used for the next command's hypothesis. Induction on word length therefore proves correct execution of all finite command sequences. No commutation, invertibility, idempotence, acyclicity, or compatibility condition has been imposed on the f_s. State merges, resets, permutations, fixed points, and combinations of them are included.

The proof uses only m>=1 and q>=1. In cases where a listed block is empty (for example m=1, q=1, or a transition is a self-loop), omit that block. All separating inequalities above remain strict. The finite tests are checks of the implementation; they are not a replacement for this argument.

## 8. Quantitative strict margin

Set

\[
\gamma=\frac1{4(\max(m,q)+1)}.
\]

Each event's strict comparisons have slack at least gamma: chronology, unique winner against every other eligible switch, post-event stability of every switch, baseline stability, peak stability, and separation from leg endpoints. To check the tight cases, the within/between-data gaps are d; candidate gaps and marker-cleanup gaps are 1/(4q+4); within-rise-marker gaps are 1, and peak clearance is 1/2. All inter-block gaps and the global occupied/empty stability bounds proved above exceed 1/2. Thus gamma bounds every guard from below.

This margin is used for the bounded-error corollary. It is a sufficient global bound, not a claim of optimal robustness.


# Unit 6. Amplitude normalization and resource consequences

These are consequences of the explicit construction in Unit 5. Keep the model and quantifiers there: arbitrary finite tables, reciprocal affine pairwise couplings, common positive span, canonical baseline encoding, strictly ordered aligned single-switch dynamics, and freely designed command heights. No statement here supplies an optimal switch count or a bounded-degree reciprocal compiler.

## 1. Joint constructive resource bounds

For m states and q commands, the construction has exactly

\[
N=mq+3m+2q+2
\]

switches and

\[
E=\frac{m(m-1)}2+mq(m-1)+2mq^2+4mq+5m+q+1
\]

nonzero undirected edges. Count these respectively as the F clique, cross-row F--G locks, G--marker edges, target and F--marker edges, data/controller/source edges, marker-pair edges, and one controller-pair edge.

Each F has degree (m+1)(q+1). Other degrees do not exceed this: G has m+2q+1; a marker has 1+m+mq; data degree is at most mq+3; C_0 has 2m+1; and C_1 has m+1. Thus the maximum degree is exactly (m+1)(q+1).

On command s (indexed from 1), the rise contains

\[
1+2(m-1)+q+2+2s=2m+q+2s+1
\]

additions. The descent has the same number of deletions, since both baseline codes have weight two. At the peak, the number of occupied switches is

\[
2m+q+2s+3\le K:=2m+3q+3.
\]

Therefore the worst-case per-leg activity is 2m+3q+1, and the worst-case whole-pulse activity is 4m+6q+2. These are upper bounds on what an arbitrary computation needs, not universal lower bounds.

### Polynomial parameter description

All biases and couplings have magnitude O(m+q). The span and peaks have magnitude O((q+1)(m+q+1)). Every denominator divides 4(m+1)(q+1). Clearing that denominator gives a fully integer construction with polynomially bounded magnitudes and hence logarithmic bit length per parameter, relative to polynomial expressions in m,q. The dense matrix can be generated in polynomial time; no parameter optimization, numerical search, or oracle is used by the constructor.

For fixed m,q, every transition table uses the same biases, numerical coupling menu, peaks, and canonical state encoding. Only the destination of each candidate's two target edges varies. This is compile-time routing, not a claim that an already fabricated device is dynamically reprogrammable without changing connections.

For a concrete example, m=10,q=3 gives N=68, E=669, maximum degree 44, at most 30 switches turning on and 30 turning off per command, and at most 32 occupied switches. This is not a proof that 68 is the minimum.

## 2. Fixed span and an arbitrarily narrow amplitude window

**Lemma 2 (span lifting).** Suppose a constructed device has span Delta and peaks Delta+z_s. Replace the common span by Delta'>=Delta and the peaks by Delta'+z_s, leaving a and W unchanged. Every transition and event order remains valid.

*Proof.* Every up threshold increases by the same Delta'-Delta. All ascent event fields and peaks shift equally; all same-direction comparisons are unchanged. Occupied lower thresholds are unchanged, so upward-leg lower stability improves. The downward event thresholds are unchanged and start below a higher peak. Empty upper thresholds have only increased, and peak upper clearances are unchanged. Baseline occupied stability is unchanged and empty stability improves. This proves the complete trace, not merely its endpoints. QED.

**Corollary 3 (arbitrarily small positive headroom).** For any desired common span delta_0>0 and eta>0, every finite transition table has a reciprocal realization with all command heights satisfying

\[
\delta_0<H_1<\cdots<H_q<(1+\eta)\delta_0.
\]

*Proof.* Start with the compiler's z_s=t_s+1/2 and set

\[
\Delta'=\Delta+\frac{\max_s z_s+1}{\eta},\qquad c=\frac{\delta_0}{\Delta'}.
\]

Apply the lemma, then multiply all biases, couplings, thresholds, and fields by c. The new span is delta_0 and each peak is delta_0+c z_s. Since z_s/Delta'<eta, all peaks are in the stated interval. All inequalities are homogeneous under positive scaling, so the complete trace is preserved. QED.

This does **not** implement a user-specified arbitrary list of peaks. It chooses a suitable list inside a permitted interval. The guaranteed margins are scaled by c: crowding commands toward the boundary costs tolerance and resolution. In particular, this is not a robustness guarantee uniform as eta tends to zero.

## 3. A sharp universal amplitude-cap boundary

the scientific companion already contains the reciprocal potential obstruction below the common span. The following proof restates it self-containedly; the new contribution is the arbitrary-command sufficiency provided by Corollary 3.

Let the common span be delta_0 and all applied fields lie in [0,R]. Define

\[
E(x)=\sum_i(a_i+\delta_0/2)x_i+\sum_{i<j}W_{ij}x_ix_j,
\quad V_R(x)=E(x)-\frac R2\sum_i x_i.
\]

Reciprocity is what permits the single quadratic expression E. At an upward flip at field h=ell_i+delta_0, E changes by h-delta_0/2. At a downward flip at h=ell_i, it changes by -h-delta_0/2. With direction sigma=+1 or -1, respectively,

\[
\Delta V_R=\sigma(h-R/2)-\delta_0/2.\tag{3}
\]

If R<=delta_0 and each event is strictly interior (0<h<R), (3) is strictly negative. Therefore no nonempty event sequence under allowed commands can return to its starting physical configuration. In particular, a nontrivial logical cycle with unique canonical baseline codes is impossible. A two-state toggle already excludes universality.

If R>delta_0, choose eta>0 with (1+eta)delta_0<R. Corollary 3 realizes every finite table with all peaks below R. Consequently:

> For a fixed positive common span, unrestricted reciprocal finite-state universality with freely designed positive command peaks under a maximum-height cap R is possible **if and only if R exceeds the span**.

This is a universality classification under an amplitude cap, not a classification of every particular non-universal table in the weak regime. It also does not quantify experimental energetic cost in joules. E is the model's exact potential.

## 4. Exact minimum synthesis: finite ceiling and NP membership

### 4.1 Terminating search

Fix the strict reciprocal common-span model with freely designed distinct command peaks. The span can be fixed to 1 without loss of generality by positive scaling. For a supplied table with m states and q commands, Theorem 1 proves

\[
N_{\min}^{\rm rec}\le mq+3m+2q+2.
\]

To find the exact minimum, test each n from ceil(log_2 m) through that ceiling (n=0 can be handled separately for the trivial one-state machine). For each n there are finitely many injective baseline encodings, rise traces, peak cuts, and descent traces. An aligned leg has at most n events. One may enumerate a common rise prefix and ordered peak cuts for each source state, or enumerate each command's traces and let feasibility enforce common deterministic behavior.

For a fixed combinatorial candidate, introduce variables a_i, symmetric W_ij, and H_s with H_1<...<H_q. Write strict linear inequalities for baseline stability, event interiority, event order, unique winners, post-event stability, peak stability, and the prescribed final code. All conditions are linear because each trace state is fixed. Strict rational linear feasibility is decidable, for example by introducing a common slack tau>0 with tau<=1 and testing its LP optimum. Every working design is represented in this enumeration. Conversely, each feasible candidate produces a working design.

The ceiling guarantees success and termination. It does **not** make this exhaustive search fast. No new minimum optimizer is included; the new contribution is a proved universal reciprocal size ceiling to which the existing trace-feasibility method can be applied.

### 4.2 NP upper bound for the decision version

With the explicit transition table as input, consider: 'Does a realization exist with at most k switches?' For k at least the compiler ceiling the answer is immediately yes. Otherwise k is polynomially bounded in the explicit input length. A certificate consists of n<=k, the m binary codes, at most 2n events for each of mq transitions, and rational parameters satisfying the linear guards.

The certificate has polynomially many discrete entries. A nonempty rational strict linear system of polynomial size has a rational solution of polynomial bit length: introduce a bounded slack variable, optimize it, and use the determinant bound for rational basic feasible solutions after removing lineality or using standard slack-variable form. Thus rational coefficients need not be guessed to unbounded precision. All listed inequalities can then be checked in polynomial time using exact arithmetic.

The decision problem therefore belongs to NP in this strict aligned model with free peaks (also with a rational cap R>the fixed span). This is an upper-bound classification, **not** an NP-hardness proof, a polynomial-time optimization algorithm, or an assertion about general reversing-avalanche models.

## 5. Explicit bounded-static-error tolerance

The nominal construction has every strict guard separated by at least

\[
\gamma=1/[4(\max(m,q)+1)]
\]

and at most K=2m+3q+3 occupied switches along its traces. Suppose, once fabricated or calibrated, each bias, each off-diagonal reciprocal coupling, the common span, and each command peak differs from its nominal value by at most epsilon. Permit errors on nominally absent edges as well; keep self-couplings zero. Preserve symmetry by applying the same error to both directions of each edge. Errors here are arbitrary within the bounds but fixed during operation.

At any prescribed trace state, a lower threshold moves by at most (K+1)epsilon, and an upper threshold by at most (K+2)epsilon. Every guard compares either two event/threshold quantities, a threshold to a peak, or a threshold to zero. Its deterioration is at most 2(K+2)epsilon. Therefore

\[
\epsilon\le\frac{\gamma}{4(K+2)}\tag{4}
\]

leaves every strict guard at least gamma/2. Induction through the events proves the same winner, stable landing, peak cut, and canonical output. Induction through commands gives arbitrarily long correct operation under these fixed bounded errors.

In a positively scaled construction replace gamma by its scaled value c gamma. Span lifting does not reduce the original margin. Equation (4) is conservative and not an optimal-noise theorem. It decreases with task size; the earlier unary construction had different bounds. Nothing here implies protection against arbitrary thermal activation, finite-rate dynamics, time-varying switching races, drift without a uniform bound, or finite-precision measurement of an infinitely crowded command alphabet.

## 6. What remains unsolved

The theorem closes general reciprocal realizability with free peaks, not all five research objectives. It leaves:

- directed fan-in-one multi-command universality;
- directed fan-in-two universality for arbitrary independently prescribed positive peaks;
- reciprocal constant-degree universality and tight degree/resource bounds;
- exact optimal hardware formulas and efficient unrestricted minimum synthesis;
- optimal joint bounds on hardware, wiring, activity, precision, and robustness;
- broader physical noise models, arbitrary reversing-avalanche classification, and physical fabrication.

In particular, no alleged simplification of a restricted search problem is being used as a proof of unrestricted minimum-synthesis hardness.


# Unit 7. A compact two-bank reciprocal construction

## 1. Scope and theorem

An explicitly supplied finite transition table has m states and q ordered commands, with f_s:[m]->[m]. A physical switch x_i is binary and has lower threshold

ell_i(x) = a_i + sum_{j!=i} W_ij x_j,
    upper_i(x) = ell_i(x) + Delta.

The diagonal is zero, W is symmetric, and Delta>0 is common. A command is 0 -> H_s -> 0, with freely designed 0<H_1<...<H_q. Baseline and peak stability are strict; each event is a unique strictly interior winner and lands strictly stably. Only additions occur on the rise and deletions on the fall. All helpers are counted and reset. Both signs and unrestricted degree are allowed.

Put k=ceil(log2 m), m>=2. For every integer u>=0 with a=2^u<=m, put b=ceil(m/a). There is a construction with

N <= 4k + a + b + 2 a q k + 2q + 2.                 (1)

Two companion constructions give

N = 4k + a + b + mq + 2q + 2,                     (2)
    N = 4k + a + b + 2mk + 2q + 2.                    (3)

All are polynomial-time rational constructors, not searches for numerical parameters. For every fixed q, (1) implies N=O_q(sqrt(m log m)). The theorem applies to every transition table, including noncommuting commands, cycles, resets, and transient states. It does not assert that these counts are exact instance minima.

The one-state case requires no switches when only logical state transitions are specified; it is treated separately in the implementation.

## 2. Binary memory and source addresses

Label logical states by integers 0,...,m-1 and write their k-bit binary expansions. For every bit position j and bit value v, use a pair D_{j,v,0},D_{j,v,1}. A baseline code occupies both members of exactly the k pairs corresponding to its binary expansion. Thus the installed data bank has 4k switches and a code has weight 2k.

Split each source i into the two addresses

A(i)=i mod a,  B(i)=floor(i/a).

There are a source switches F^A_t and b source switches F^B_t. On the rise exactly one in each bank is captured. Bank A reads the lowest u data bits; bank B reads the remaining k-u bits. An incomplete final address row causes no problem: only the original m logical states are required as baselines, and every requested destination is one of them.

## 3. Candidate rules: the three constructions

A candidate G has a rectangular source predicate S_A x S_B, a set of target data pairs, and a subset T of commands on which it is retained during the write phase.

A candidate is blocked by every source switch outside its allowed subset in either bank. Consequently it is active exactly when both source addresses are allowed. Its interactions with its target data pairs are +20 to the 0-member and -20 to the 1-member. A complete target pair therefore contributes zero to the candidate's own threshold.

The following three libraries have two crucial properties: each source activates a constant c candidates, and each command retains a constant l candidates at that source. Moreover, the retained candidates collectively protect precisely the k desired target pairs, and never a wrong pair.

### Column-bit library, proving (1)

For each address alpha in bank A, command s, output bit j, and value v, define

S_A={alpha},
    S_B={ beta : alpha+a*beta<m and bit_j(f_s(alpha+a*beta))=v },
    targets={(j,v)}, T={s}.

Omit empty S_B. There are R<=2aqk candidates. At every valid source, exactly one value v is selected for each (s,j), so c=qk. On command s, exactly k candidates are retained, so l=k.

This is a constructive decomposition of the specified table, not an assumption that the table has special structure.

### Entry library, proving (2)

For every (i,s), use the singleton address predicate of i, target all k pairs representing f_s(i), and set T={s}. There are R=mq candidates, c=q, l=1.

### Row-bit library, proving (3)

For every (i,j,v), use the singleton address predicate of i, target pair (j,v), and set T={s:bit_j(f_s(i))=v}. Retain both v choices even if one has empty T. There are R=2mk candidates, c=2k, and l=k.

## 4. Explicit parameters

Give the R candidates distinct rho_r=(r+1)/(4(R+1)), for r=0,...,R-1. Let

d=1/[4(2k+1)], eta_h=(2h+1)d, h=0,...,2k-1,
    LD=20c+50, LC=40k+60, LM=100c+10,
    B=1000(k+q+c+1), RC=B/4,
    p_s=B+4s, t_s=p_s+1,                  s=1,...,q,
    beta_s=(2s-1)/(4q+4), alpha_s=2s/(4q+4),
    T_1=55c-49l, T_s=0 for s>1,
    RP_s=p_s-beta_s-100c,
    RQ_s=t_s-alpha_s-T_s+100c,
    Lock=t_q+100+k.

Since 1<=l<=c, 6c<=T_1<=55c. RP_s and RQ_s are positive.

The +k in Lock is important: an inactive source can read k occupied data coordinates. Omitting that dependence would leave an all-size gap when k is large. The delivered implementation includes it.

There are also two controllers C_0,C_1 and q marker pairs P_s,Q_s.

### Biases

For h=2j+v:

a(D_{j,v,0}) = -10+eta_h,
    a(D_{j,v,1}) = LD-10+eta_h+d,
    a(F^A_t) = -20,
    a(F^B_t) = -20+1/4,
    a(G_r) = -5+rho_r,
    a(C_0)=2-40k, a(C_1)=LC+3,
    a(P_s)=beta_s, a(Q_s)=LM+alpha_s.

### All undirected edges

Every specified edge is symmetric; unlisted edges are zero.

* Each data pair has internal edge -LD.
* A source switch has edge -1 to the 0-member of every data pair matching its address bits. It reads only its own block of bits.
* Distinct source switches in the same bank have edge Lock; the two banks have no edges between them.
* Each candidate has edge Lock to each excluded source address, +20 to the 0-member of each target pair, and -20 to its 1-member.
* C_0 has edge +20 to every data switch and edge -LC to C_1.
* C_1 has edge RC to every source switch.
* P_s--Q_s has edge -LM.
* Each source switch has edge RP_s/2 to P_s and RQ_s/2 to Q_s.
* Every candidate G_r has edge +100 to P_s and edge w_{r,s}-100 to Q_s, where, writing z_{r,s}=1 if s belongs to that candidate's command set T and 0 otherwise,

w_{r,1}=55-49z_{r,1},
    w_{r,s}=49(z_{r,s-1}-z_{r,s}) for s>1.

Hence, for every candidate,

-5+rho_r + sum_{h<=s}w_{r,h}
       = 1+rho_r if z_{r,s}=1,
         50+rho_r otherwise.                         (4)

At each valid source, summing w across the c active candidates gives T_s, because exactly l are selected at every stage. This is the balancing identity needed for the shared markers. An arbitrary unbalanced rectangle cover cannot simply be substituted into this construction.

## 5. Choosing one common span

After defining a and W, let

L=max_i ( |a_i| + sum_j |W_ij| ),
    Delta=4L+4,   H_s=Delta+t_s+1/2.                  (5)

For every binary configuration, |ell_i|<=L. Every rising event lies at Delta+ell_i>=3L+4>L. Thus occupied lower-threshold stability on the rise is automatic. Every descending event lies at ell_i<=L, while any empty upper threshold is at least 3L+4. Thus empty upper-threshold stability after descending events is automatic.

This separates the two directions. The remaining work is to check rising winners and empty upper stability, descending winners and occupied lower stability, and strict endpoints. Those checks follow below.

## 6. Rising trajectory

### 6.1 Capture the source addresses

At the baseline code of i, the correct A source has lower -20-u and the correct B source has lower -20+1/4-(k-u). Each wrong source in the same bank has lower at least one greater, since at least one read bit disagrees. The 1/4 offset prevents ties between the two correct sources. Both correct sources activate before any absent data pair (whose first offset is greater than -10).

The first captured source inhibits all others in its own bank by Lock. When later data filling makes all address bits present, an inactive source still has lower at least Lock-20-k>t_q+1/2. Candidates incident to an occupied source are exactly the blocked ones; every active candidate has zero interaction with both captured source switches. This prevents candidate activation from feeding back onto the source memory.

No false source can win before the true source of its own bank. This argument does not require equal block sizes or any particular ordering between the two true sources.

### 6.2 Fill all absent data pairs

The k absent pairs fill in increasing pair index h. Their two event offsets are -10+eta_h and -10+eta_h+d. Source readers of an absent pair are all inactive, so they do not change these offsets. After the first member activates, the second's upper becomes exactly the later offset; there is no avalanche.

During a partial fill, a candidate receives an extra +20 from that pair if it targets it, never a negative contribution. Thus filling cannot cause premature candidate activation. Completed pairs cancel their contributions. All filling finishes below offset -9.5.

C_0's offset increases from 2 to 40k+2. C_1, markers, and blocked candidates remain later.

### 6.3 Activate candidates and controllers

Exactly the c candidates allowed by the captured addresses activate, in increasing rho, at offsets -5+rho. Their target data pairs are complete and their source-blocking edges all lead to inactive sources, so these are their actual thresholds. They do not interact with one another.

C_0 then activates at offset 40k+2. C_1, whose two source inputs contribute 2RC, activates next at 3+2RC=B/2+3. This exceeds 40k+2 and is below every marker preactivation threshold, since B is much larger than k and c. After C_1 activates, C_0's lower becomes -58.

### 6.4 Activate marker pairs through command s

With both sources occupied, their contributions to a marker sum to RP_h or RQ_h. Summing candidate contributions gives 100c at P_h and T_h-100c at Q_h. Therefore P_h activates at offset p_h and Q_h, after P_h, at offset t_h=p_h+1. Before P_h, Q_h's offset is LM+t_h.

The c active candidates shift according to (4). Blocked candidates have at least one Lock contribution and remain above the largest commanded offset, including at partially activated marker pairs. Source inputs receive only positive marker contributions. The peak H_s ends strictly halfway between t_s and the next marker event; when s=q there is no subsequent marker. No additional event occurs.

## 7. Descent, write, and complete reset

### 7.1 Both source switches fall first

The source in a bank reading k_g bits, with bias offset sigma_g in {0,1/4}, has lower

h_g(s)=-20+sigma_g-k_g+RC+ (1/2)sum_{r<=s}(RP_r+RQ_r).

The two source levels differ by an integer plus 1/4, so are distinct. They both exceed t_s. For s=1, subtracting t_1 gives

RC-20+sigma_g-k_g - [1+beta_1+alpha_1+T_1]/2 > 0,

because RC=250(k+q+c+1), k_g<=k, beta_1+alpha_1<1, and T_1<=55c. For later s the difference only increases by a positive amount: RP_s+RQ_s>2B and the next t level increases by 4 (using T_s=0 for s>1).

Before source removal Q_h has lower t_h and P_h has lower p_h-LM. C_1's lower is 3+2RC=B/2+3. These are below both source events; candidates are below 51, and data lowers below 20c+11, also below t_s. After removing one source, marker and C_1 lowers decrease, while the other source's lower is unchanged. Consequently the second source is indeed next among these high-level controls.

### 7.2 Remove unselected candidates

After both source switches are off, P_h has lower beta_h-LM+100c=beta_h-10, while Q_h has lower alpha_h+sum_active(w_{r,h}-100)<=alpha_h because every w_{r,h}<=55<100. Removing candidates only increases these marker lowers toward their small final values, never beyond them.

The unselected candidates now fall in decreasing rho at 50+rho. While they are removed, all data pairs remain intact. Their lowers are below 50: for a full pair, the 1-member is 10+eta+d-20z<=10.5 and the 0-member is 10+eta-LD+20z<-39, where z<=c counts still-occupied candidates targeting it. Thus no data event intervenes.

### 7.3 Write the binary destination

Only retained candidates remain. They protect precisely the k target pairs of f_s(i), with at least one candidate per pair and none targeting a wrong pair. For a target pair, both lowers remain strictly negative, since

ell_1=10+eta+d-20z<0,
    ell_0=10+eta-LD+20z<0, 1<=z<=c.

Every wrong pair has z=0. Its 1-member falls at 10+eta+d, then its 0-member falls at 10+eta. These events occur in decreasing pair index, strictly before the controllers.

No retained candidate targets a wrong pair, so a partial deletion does not disturb any retained candidate's lower. Its complete correct target pairs continue to cancel exactly. Thus all retained candidates stay at 1+rho through this phase.

### 7.4 Clear controllers, candidates, and markers

After source clearing, C_1 has lower 3 and falls there. Exactly k data pairs now remain, so removal of C_1 raises C_0's lower to 2, strictly below 3. C_0 falls at 2. All surviving data lowers only decrease at that event.

Retained candidates fall in decreasing rho at 1+rho. Their removal leaves complete data pairs stable. When every candidate is gone, Q_h has lower alpha_h while its P_h is on; P_h remains negative until Q_h falls, after which its lower is beta_h. Thus marker pairs clear in decreasing h, Q_h then P_h. Their event levels lie strictly between zero and 1/2.

The final configuration contains exactly the k target data pairs and no helper. It is the canonical code of f_s(i). Induction on arbitrary command words proves unlimited nominal reuse without external resets.

## 8. Quantitative resources and precision

There are 4k data switches, a+b source switches, R candidates, two controllers and 2q marker switches. This proves (1)-(3). On command s:

additions = deletions = 2k+c+2s+4,
    maximum occupied switches = 4k+c+2s+4.            (6)

For the column-bit construction c=qk. At fixed q the activity and maximum occupancy are O(log m), even though installed hardware is O(sqrt(m log m)).

There are at most **2q+14 distinct nonzero interaction strengths** across the whole device. The nine basic values are -LD, 20, -20, -1, Lock, RC, -LC, 100, -LM. Candidate-to-Q values belong to {-94,-45,-51,-149,-100}. Source-to-marker values add at most 2q more. Some values may coincide, reducing this number. Biases need not come from a fixed-size palette.

All coefficients are rational with polynomially bounded numerators and denominators in m,q. A common denominator divides 32(2k+1)(R+1)(q+1); clearing it also clears Delta and every peak. Magnitudes then remain polynomial in m,q, so every scalar has O(log(m+q)) description bits. Dense wiring and increasing numerical resolution are allowed and explicitly charged as separate resources; this is not a bounded-degree or fixed-resolution theorem.

## 9. Small margins, bounded errors, and amplitude normalization

Every strict guard is a rational number on the common denominator grid above. Thus a conservative all-size margin is

gamma = 1/[32(2k+1)(R+1)(q+1)].

Let M=4k+c+2q+4. Under static errors of magnitude at most epsilon on each bias, edge (including nominal zeros), common span, and peak, any threshold along a nominal trace moves by at most (M+2)epsilon. Consequently epsilon<=gamma/[4(M+2)] preserves every guard by at least gamma/2. The proof is induction on events and then commands. This is a sufficient, not optimal, static-error guarantee; it is not a theorem about thermal activation, finite-rate dynamics, or arbitrary time-dependent races.

The construction has peaks Delta+z_s with z_s=t_s+1/2>0. The reference span-lifting argument applies unchanged: increase Delta to Delta' while keeping a,W and z_s fixed, then positively rescale. Every fixed desired span and every positive headroom above it can accommodate the commands. Margins shrink under that rescaling. Arbitrarily prescribed individual command heights are not obtained.

## 10. What is and is not solved

This is a stronger universal reciprocal size ceiling and an explicit compiler, with much smaller activity and occupancy than the prior one-hot construction for growing state counts at fixed q. Together with the finite-palette counting theorem in the next note it gives a matching worst-case growth law for a broad specified class.

It does not compute the absolute minimum of each arbitrary table, prove efficient unrestricted optimal synthesis, resolve the directed one-parent or prescribed-height two-parent questions, or allow arbitrary avalanche/reversal rules. No optimality claim is made for the numerical constants or the literal counts in (1)-(3).


# Unit 8. The threshold-circuit-to-hysteron compiler

## 1. Model, inputs, and theorem

There are N binary switches. At configuration x, switch i has lower threshold

ell_i(x) = a_i + sum_{j != i} W_ij x_j

and upper threshold ell_i(x)+Delta. The matrix W is symmetric with zero diagonal, both coupling signs are allowed, and Delta>0 is common to all switches. Command s is one quasistatic scalar pulse 0 -> H_s -> 0. We require strict baseline/peak/landing stability, unique strictly interior switching events, additions only on ascent and deletions only on descent. No simultaneous switching, reversing avalanche, external cleanup, hidden processor, or uncounted helper is used. Heights are designed, not prescribed in advance. Connections need not be sparse.

A Boolean threshold circuit has k>=1 input bits and G feedforward gates. Gate r computes

z_r = 1 iff sum_{u<r} w_ru z_u >= t_r,

where inputs precede gates, all weights and thresholds are integers, and absent inputs have weight zero. Each of q>=1 commands names k circuit/input nodes as its output bits. Gates may be shared across commands. Every finite real-weight threshold circuit can be represented with rational and then integer weights: its finite Boolean classification has a strict separating realization after shifting the threshold between the largest negative and smallest positive sums. Thus the integer-input convention does not restrict the finite circuit functions.

**Theorem 1.** Such a circuit has an explicit reciprocal hysteretic implementation with

N = 8k + 4G + 2qk + 2q + 5.

A canonical state contains exactly 2k occupied data switches and no occupied helpers. Every command takes it to the canonical encoding of the circuit's corresponding output and resets every helper. This holds for every input bit string and therefore for every invariant subset of logical states. Arbitrary command sequences follow by induction.

Each half of command h (1-indexed) changes exactly

A_h = 4k + 2G + qk + 5 + 2h

switches. Maximum trajectory occupancy is 2k+A_h. The constructor runs in polynomial time in the circuit description and output size; it need not enumerate the logical state space. The theorem is a sufficient-size statement, not an exact global minimum.

## 2. Components and canonical encoding

- Data D[b,v,z], b=0,...,k-1 and v,z in {0,1}: 4k switches.
- Logical helper H[r,v,z], r=0,...,k+G-1 and v,z in {0,1}: 4(k+G) switches. The first k nodes copy the input; the others evaluate the gates. Exactly one value-pair is occupied per logical node.
- Candidate G[s,b,v], s=0,...,q-1: 2qk switches.
- Two source timers F0,F1; two data controllers C0,C1; one helper-cleanup clock Z: five switches.
- Marker pairs P_s,Q_s: 2q switches.

In the canonical encoding of bit string x, only D[b,x_b,0] and D[b,x_b,1] are on. This is injective. No helper stores additional logical information between commands.

## 3. Exact parameters

All unspecified couplings vanish; every listed edge is undirected. Let c=qk, R=2c, and

d = 1/[4(2k+1)]
    L_D = 20c+50, L_C = 40k+60, L_H = 10
    A = L_H+1/4
    a_R = 4G+120, z_R = a_R+1
    K = 4(k+G)+200, F = 1000, J = 2kK
    C_P = F(c+1)+J
    T = 50c-49k-a_R c+4-z_R+J
    B = 1000[|T|+C_P+z_R+K+40k+q+2000]
    R_C = B/4
    p_s = B+4(s+1), t_s = p_s+1
    beta_s = (2s+1)/(4q+4), alpha_s = (2s+2)/(4q+4)
    L_M = C_P+10
    R_Ps = p_s-beta_s-F(c+1)-J*1_{s=0}
    R_Qs = t_s-alpha_s-T*1_{s=0}+F(c+1)+J*1_{s=0}
    Lambda = 10B+10(N+K+100).

Let

S = k+1 + sum_g [ |t_g-1/2| + sum_u |w_gu| ]
    epsilon = 1/[1000(k+1)S].

This epsilon is a deliberate logical-coupling scale, not a manufacturing-error bound. It makes all return effects along logic edges small while preserving a strict decision gap. Let eta_{b,v}=[2(2b+v)+1]d.

### Data

a(D[b,v,0]) = -10+eta_{b,v}
    a(D[b,v,1]) = L_D-10+eta_{b,v}+d
    W(D0,D1) = -L_D
    W(C0,D[b,v,z]) = 20.

### Logical helper pairs

Use centers c_r=-25-4r for input-copy nodes r<k and c_{k+g}=100+4g for gates.

For raw-input pair (r,v), set its bias shift to epsilon/2 and connect BOTH members to D[r,v,0] with weight -epsilon. Also connect both members to P_0 with +K.

For gate g and value v, set shift

s_gv = epsilon (t_g-1/2) * (1 if v=1 else -1).

For each gate input u of weight w_gu, connect H[u,1,0] to BOTH members H[k+g,v,z] with weight -epsilon*w_gu if v=1 and +epsilon*w_gu if v=0.

For either type of node and its shift s:

a(H[r,v,0]) = c_r+s
    a(H[r,v,1]) = L_H+c_r+1/8+s
    W(H[r,v,0],H[r,v,1]) = -L_H
    W(Z,H[r,v,0]) = +A
    W(Z,H[r,v,1]) = -A.

All four edges between the two alternative value-pairs at a node have weight +Lambda. This locks out the losing value after the first winning switch activates.

### Candidate/output switches

Enumerate the 2qk triples (s,b,v) in the code's lexicographic order, with index i=0,...,R-1. Put rho_i=(i+1)/[4(R+1)]. Let u be command s's circuit output node for bit b.

a(G[s,b,v]) = a_R+rho_i
    W(G[s,b,v],H[u,1-v,0]) = Lambda
    W(G[s,b,v],D[b,v,0]) = +20
    W(G[s,b,v],D[b,v,1]) = -20.

The destination pair's return influence therefore cancels when complete.

Define desired lower offsets v_h=1 if h=s and 50 otherwise. Let w_0=v_0-a_R and w_h=v_h-v_{h-1} for h>0. For each marker h:

W(G,P_h)=F, W(G,Q_h)=w_h-F.

Every w_h-F is negative. After marker pair h has completed, an active candidate's offset is 1+rho or 50+rho, depending on whether it belongs to that command.

### Clock, timers, controllers, and markers

a(Z)=z_R
    W(Z,P_s)=F
    W(Z,Q_s)=(4-z_R)*1_{s=0}-F

a(F_j)=-40k-1000+j   (j=0,1)
    W(F_j,C1)=R_C
    W(F_j,P_s)=R_Ps/2
    W(F_j,Q_s)=R_Qs/2

a(C0)=2-40k, a(C1)=L_C+3, W(C0,C1)=-L_C
    a(P_s)=beta_s, a(Q_s)=L_M+alpha_s
    W(P_s,Q_s)=-L_M.

Finally set

L = max_i (|a_i|+sum_j |W_ij|)
    Delta=4L+4, H_s=Delta+t_s+1/2.

All coefficients are explicit rational numbers. The implementation is the threshold-circuit compiler implementation.

## 4. Uniform guard bounds

For every configuration, |ell_i|<=L. Hence every lower threshold is <=L and every upper threshold is >=3L+4. This ensures opposite-direction stability at every aligned switching event. During ascent only upper-threshold order needs checking; once descent reaches a first lower event, all off switches are automatically upper-stable.

The magnitude of a helper's total weak logical perturbation, including its shifted bias and all possible return effects along logic edges, is <1/100. Indeed the sum of all circuit absolute weights and shifted thresholds is at most S; even counting four possible incident copies gives <5 epsilon S + 2 epsilon <1/100. We use a deliberately loose bound. The logical decision at a gate before later gates activate is sharper: it is exactly epsilon times a half-integer, so its magnitude is at least epsilon/2.

Center separation is four, the pair-completion gap is 1/8, and descent first/second separation is 3/8. Thus the weak perturbation cannot reverse cleanup order. Controller C0's upper offset after data filling is 40k+2: modulo four this is two, separated from gate offsets near zero, candidate offsets in (0,1/4), and Z's offset one.

B is at least 1000 times each of C_P, |T|, z_R, K, 40k, and q, with extra slack. In particular R_Ps,R_Qs>0, the timers suppress early marker/controller activation, and every locked alternative remains above t_{q-1}+1/2. Lambda dominates B+4q+1 even after all negative adjustments specified above. These bounds concern offsets after subtracting Delta on ascent.

## 5. Ascent proof

### 5.1 Source capture

F0 and F1 activate first at offsets -40k-1000 and -40k-999. Both precede every raw-helper center and every data-filling event. Their additions increase, rather than decrease, all marker and C1 thresholds.

At raw-copy node r, the pair matching the input bit has first threshold c_r-epsilon/2; the other first threshold is c_r+epsilon/2. The correct first member therefore activates and locks the other value. Its second member then activates at c_r+1/8-epsilon/2. These pairs complete in descending r order, four units apart. All precede offset -10. Neither a later gate nor a candidate is yet occupied, so no future return influence can corrupt capture.

### 5.2 Fill both data rails

The absent data pair for each bit activates at -10+eta and -10+eta+d. The already-copied helper only reads the originally occupied rail; it does not perturb the absent rail. All gaps are positive and globally ordered by eta. Both data rails are now occupied. The helper's losing alternative remains locked, so filling the input does not erase the captured bit.

C0 is still off: its offset starts at two and rises by twenty at each data addition, reaching 40k+2 after filling. No controller can preempt the negative-offset filling stage.

### 5.3 Evaluate arbitrary gates

Suppose all earlier nodes have been evaluated, and let u=sum w_gu z_u. The first thresholds of gate g's value-one and value-zero pairs are respectively

c_{k+g}+epsilon(t_g-1/2-u)
    c_{k+g}-epsilon(t_g-1/2-u).

Their winner is exactly the gate's Boolean output because u and t_g are integers. The gap is nonzero. The winner inhibits the other value, and its second switch follows 1/8 later. Later gate centers are at least four higher. Before a gate is evaluated, its outgoing logic, output-inhibition, and Z edges all lead to inactive switches; there is no missing forward-simulation assumption. After evaluation, return perturbations from later logic remain bounded and the opposite value remains locked.

C0 may interleave this stage, but it is separated from all helper events and touches only already-occupied data switches. It cannot change a Boolean decision.

### 5.4 Output candidates and cleanup clock

All gates finish by an offset <4G+97. Exactly one candidate for every (s,b) is unlocked by the computed output, giving exactly c=qk active candidates. Their complete destination pairs cancel the +20/-20 feedback, so they activate at a_R+rho_i, with distinct rho_i in (0,1/4).

Before all helper pairs are complete, a partial helper pair can only RAISE Z's offset by A. Completed pairs contribute zero. Thus Z cannot activate prematurely; after all helpers and candidates are complete, it activates at z_R=a_R+1. Its change does not disturb stored Boolean choices.

C0 has by now activated or will activate before C1. C1 activates at B/2+3 after C0: its two timer edges contribute B/2 and its C0 edge cancels L_C.

### 5.5 Select the command height

With both timers present, the exact sums give P_s's upper offset p_s and Q_s's offset t_s immediately after its P_s partner activates. For the first marker the source-copy contribution is J, the candidate contribution to Q is 50c-49k-a_R c-Fc, and Z contributes 4-z_R-F. These are the terms in T and the timer constants. For subsequent markers the total desired-candidate sum is always 50c-49k, so its difference is zero. This verifies the later cancellation too.

Before P_s activates, Q_s has the additional positive L_M. Earlier partial stages cannot preempt these markers: positive P contributions are at most C_P, negative Q contributions are no larger in magnitude than their fully active values, and B exceeds these scales by over two orders of magnitude.

The order is P_0,Q_0,P_1,Q_1,..., with gaps one and three. Command h stops after Q_{h-1} at t_{h-1}+1/2, strictly before P_h. Locked candidates and false helper values cannot activate. All occupied switches are lower-stable by the uniform Delta separation. This proves peak stability.

## 6. Descent and cleanup proof

### 6.1 Timers depart before everything else

For command h, the lower threshold of timer F_j is

a(F_j)+B/4 + (1/2) sum_{s<h}(p_s+t_s-beta_s-alpha_s) - T/2.

For h=1 its excess over t_0 is

a(F_j)+B/4 - (1+beta_0+alpha_0+T)/2 > 0.

The inequality follows directly from B's definition. Adding another marker pair increases this excess. Therefore F1 then F0 depart first, one unit apart. Their removal lowers C1 and marker thresholds; it cannot trigger an avalanche.

After both timers depart, occupied P markers satisfy

ell(P_s) <= beta_s-L_M+F(c+1)+J = beta_s-10 < 0.

Every occupied Q marker has lower threshold <=alpha_s because its remaining edges to candidates and Z are negative. These statements continue to hold until their intended final cleanup. C1 now has lower threshold three.

### 6.2 Release all logical helpers, not the output decisions

P_0 raises each occupied raw-copy helper member by K. Its effective center is c_r+K, exceeding every gate center by more than seventy. Thus raw helpers clear first, followed by gates in reverse topological-center order.

While Z is occupied, a selected pair with effective center C has first-member lower threshold

C + 1/4 + weak perturbation,

and, before that first member departs, second-member lower threshold

C + 1/8 - A + weak perturbation.

After the first member departs, the second has lower threshold

C - 1/8 + weak perturbation.

Therefore the first drops, then the second, strictly 3/8 apart up to <2/100 error. Different centers remain ordered. All helper deletions occur above fifty. Changes in weak source/logic signals during cleanup cannot close these margins. The blocked value-pairs remain off by upper stability.

An active output candidate is connected to the OPPOSITE, inactive output-value pair, not the occupied one. Thus deleting the evaluated logical helpers does not change the active candidates' thresholds. This is why the computation survives helper reset.

When a helper's first member leaves, Z temporarily loses its positive A contribution while retaining -A: its lower threshold falls from four to 4-A. After the second member leaves it returns to four. Consequently Z cannot leave during this stage. Removing source-helper contributions only lowers P_0 further.

### 6.3 Filter candidate commands

All unselected-command candidates now have lower threshold 50+rho and leave in distinct descending rho order. The selected command's k candidates remain at 1+rho.

At this time data-pair second-member thresholds are at most 10+eta+d<11; first-member thresholds while their partner is present are at most

-L_D+10+eta+20q < -39.

So neither data erasure nor a controller can preempt candidate filtering.

### 6.4 Write the destination

Exactly one surviving candidate protects the destination value for each bit. In an unprotected data pair, the second switch drops at 10+eta+d, then the first at 10+eta. These events are distinct across all pairs. In a protected pair, the second-member lower threshold is -10+eta+d<0, and the first remains negative too. Hence precisely the desired data rails survive.

### 6.5 Restore canonical operation

Z drops at four, C1 at three, and C0 at two. The latter's threshold becomes exactly two when C1 departs because exactly 2k data switches remain. These removals leave the desired data stable.

The k selected candidates leave at 1+rho. Removing one raises its data-pair second threshold by twenty, but after C0 has departed the resulting value is still -10+eta+d<0. Its first data switch becomes more stable.

Every remaining Q_s now has threshold alpha_s. It leaves, releasing its P_s partner to beta_s. The sequence is Q_{h-1},P_{h-1},...,Q_0,P_0 since alpha_s>beta_s>alpha_{s-1}>0. No other occupied helper remains. At zero the desired data pair thresholds equal their original negative baseline values. Off-switch upper thresholds are positive by Delta separation.

This proves complete cleanup, strict landing stability throughout, and the reusable canonical transition. There is no hidden command-history state.

## 7. Resource, numerical-description, and perturbation consequences

Counting the components gives Theorem 1. Counting additions in Sections 5.1–5.5 gives A_h; the final canonical occupancy equals the initial occupancy, so deletions also total A_h.

If circuit integer coefficients have at most b bits, the compiler's rational parameters have O(b+log(k+G+q)) bits. This follows because all logical edges use a single normalization S; the other denominators divide products of 8, 4(2k+1), 4(R+1), 4(q+1), and the denominator of epsilon. Magnitudes are bounded by polynomials in k,G,q, but fine resolution can be required. This statement does NOT say that all size-optimal Boolean threshold circuits have small fixed-bit coefficients.

Let D_* be the least common multiple of the denominators of ALL compiled biases, couplings, Delta, and peaks. Every strict event-order, landing, endpoint, and baseline gap is an integer multiple of 1/D_*. Let M=6k+2G+qk+5+2q. Static perturbations of every bias, every symmetric coupling (including originally absent ones), Delta, and peak by at most

epsilon_phys = 1/[4 D_* (M+2)]

preserve every compiled trajectory. Along the nominal path each threshold changes by at most (M+2)epsilon_phys; a comparison of two thresholds changes by at most twice this. Thus every strict guard retains at least half its original positive gap, and induction reproduces the same next switch and canonical output. This is a conservative sufficient bound, not optimal noise tolerance, and says nothing about thermal activation, time delay, or arbitrary time-dependent forcing.

## 8. Implementation and limitations

`compile_circuit` exactly implements the parameters above. `enumerate_states=False` constructs the full binary-state machine without building its exponentially large table. `table_circuit` is a simple DNF front end for testing, NOT a Lupanov-optimal truth-table compiler. The asymptotic unrestricted upper bound in the next note relies separately on the published threshold-circuit size theorem.

The compiler guarantees correct state transitions, not a practical material design, sparse connections, fixed manufacturing precision, prescribed peaks, a fixed strength palette, or global hardware optimality. Those restrictions cannot be silently imported into Theorem 1.

## 9. Optional prescribed span and amplitude cap

The span need not remain at the constructor's large numerical value. Increasing Delta while adding exactly the same amount to every H_s leaves every ascent offset and all descent thresholds unchanged and strengthens opposite-direction stability. Let h_max=max_s(H_s-Delta)>0. Given any target span delta>0 and cap A_cap>delta, choose

Delta' = max(Delta, 2 delta h_max/(A_cap-delta)),
    lambda = delta/Delta'.

First enlarge the span to Delta', then multiply all biases, couplings, span, and peaks by lambda. The final span is delta and the final heights are delta+lambda(H_s-Delta), strictly between delta and A_cap, with maximum at most delta+(A_cap-delta)/2. The strict transition paths and switch counts are unchanged. Thus the compiler and its size upper bounds also hold under any fixed amplitude cap strictly above a prescribed common span, with the heights freely located inside the window. Very narrow windows demand finer numerical resolution. This does not realize an arbitrary independently prescribed list of peak heights.

`code/amplitude_window.py` implements this transformation. Six exact full-table checks include a cap only 10^-6 above unit span.

After this normalization the stronger row-wise bound |a_i|+sum_j|W_ij| < delta/4 holds for every switch, because Delta' >= 4L+4. Thus the bridge does not require unbounded total interaction magnitude relative to the span. Its small numerical gaps, rather than large absolute magnitudes, remain the potentially severe precision cost.


# Unit 9. The reverse physical-to-circuit compiler

## 1. Physical model and exact scope

An N-switch configuration is x in {0,1}^N. Its thresholds are

ell_i(x) = a_i + sum_{j != i} W_ij x_j,
    u_i(x) = ell_i(x) + Delta,       Delta > 0.

Command s is 0 -> H_s -> 0, H_s > 0. We require baseline, peak, endpoint, and post-event landing stability; unique strictly interior events; additions only on ascent and deletions only on descent. In particular, each half has at most N events. A tie, event at an endpoint, reverse-direction event, or an unstable landing invalidates the strict pulse. This note does not cover general avalanche dynamics or finite-rate switching.

The reverse construction accepts rational parameters and does NOT require W to be reciprocal. The forward bridge used in Section 5 does require reciprocal interactions. Numerical bit cost, gate count, and wire count are distinguished.

## 2. Statement

**Theorem 1.** An N-switch q-command rational device can be translated to a feedforward Boolean threshold circuit with N input bits, q N-bit output vectors, and q validity bits, using at most

G_rev <= q (7 N^3 + 8 N^2 + 22 N + 4)

threshold gates. For any input mask and command, the validity bit is true exactly when the physical pulse is valid in the strict model above; on valid inputs its output vector is exactly the physical endpoint. There is no oracle for switching events and no real-valued circuit node. Dense wire count is O(q N^4). Construction and coefficient-description costs are polynomial in the rational device description and q.

This is a cubic-overhead translation, not a constant-overhead equivalence.

## 3. Construction and proof

Multiply all physical parameters by one common positive denominator. All subsequent threshold quantities and endpoint heights are integer-valued affine functions of Boolean nodes. For an integer affine expression f, strict positivity is the threshold test f >= 1.

Unroll N rounds on ascent and N on descent, separately for each command. A round maintains Boolean state nodes x_i. Let p_i be u_i(x) on ascent and ell_i(x) on descent. Eligible switches are off on ascent, on on descent.

For ascent, define w_i to be the conjunction of:

1. i is off;
2. p_i < H_s;
3. for every j != i, either j is on or p_i < p_j.

For descent, use i on, p_i > 0, and, for every other j, either j off or p_i > p_j. Each pair comparison is a single threshold gate. The w_i are automatically one-hot or all zero. An eligible minimum/maximum tie yields no winner.

If w_i is true, the next state is x_i OR w_i on ascent or x_i AND NOT w_i on descent. Both updates are threshold gates. Let active be OR_i w_i.

The selected field is represented as the following affine EXPRESSION in Boolean circuit nodes:

F = sum_i (a_i + Delta 1_up) w_i
        + sum_{i,j} W_ij (w_i AND x_j).

Each product is an ordinary Boolean AND gate. F is not an analog-valued output gate; every later comparison expands this expression inside a threshold gate. When a winner exists, it equals that winner's physical threshold exactly. When none exists, it equals zero.

The circuit additionally checks, whenever active is true:

- F is strictly beyond the previous event field in the current direction;
- the updated configuration is strictly stable at F.

At the start, peak, and final endpoint it checks strict stability. A configuration y is stable at field h exactly when every occupied i satisfies ell_i(y) < h and every unoccupied i satisfies h < ell_i(y)+Delta. These checks are threshold comparisons with Boolean implications.

Each half starts its chronological comparison at 0 or H_s, respectively. If a round has no winner, the state does not change. The next round on that same half has exactly the same winner tests, so it cannot become active later. The fictitious zero expression for a padded round is therefore harmless. If the absence of a winner was caused by an interior tie rather than a genuinely completed half, endpoint stability fails: on ascent an off threshold is at or below the endpoint; on descent an on threshold is at or above zero. Endpoint ties fail for the same reason.

Induction on actual events now proves both directions. A valid physical pulse selects its unique next event, satisfies all guards, and has the same updated state. Conversely, a true validity bit gives valid initial/landing/endpoint states, unique next events, strict progress, and no missing event before an endpoint. Thus it describes exactly a valid physical pulse.

A direct gate count gives at most 3N^2+5N+5 per ascending round and 4N^2+3N+5 per descending round. Three endpoint checks and the final conjunction give the stated bound. The implementation asserts this bound on every compiled instance.

## 4. Numerical description

For rational input coefficients of finite total description length, a common denominator has polynomial bit length (its logarithm is at most the sum of input denominator logarithms). The affine event expression uses at most N^2 products and original coefficients. Expanding comparisons only adds/subtracts polynomially many integers. Consequently the reverse circuit's coefficient lengths are polynomially bounded. No unbounded-precision oracle is used by the algorithm.

For an existence-only theorem starting with real parameters, a strict finite implementation has a rational representative preserving its finitely many required strict linear inequalities. Alternatively, each real threshold gate on a finite Boolean domain can be replaced by an integer representation of the same Boolean classification. Neither observation guarantees small numerical precision for every physical design.

## 5. An encoding-aware two-way relation

Let H(M) be minimum physical switches for the strict reciprocal free-height model. Define R(M) as the minimum k+G over threshold-circuit recurrent realizations of M in a k-bit register, with arbitrary injective invariant encodings of the required logical states. Gates may be shared among commands. Encoders are NOT supplied for free in one direction while charged in the other: both minima allow an arbitrary embedded invariant subset, without claiming an efficient interface to externally imposed labels.

The reference forward theorem gives

H(M) <= (13+4q) R(M).

The reverse theorem gives

R(M) <= (41q+1) H(M)^3.

Indeed, apply the reverse circuit to the physical state bits, and keep the physical encoding as the circuit register encoding. No decoder is necessary. A real strict witness can be rationalized for existence as above.

These inequalities show a polynomial relationship. They do NOT show linear equivalence, exact correspondence of optimum sizes, or hardness transfer from arbitrary fixed-encoding circuit minimization. For example, importing a circuit lower bound that assumes a compact register would silently discard the extra encodings allowed by H(M).

## 6. What this does not resolve

The reference fixed-q unrestricted bound remains

Omega((m log m)^(1/3)) <= worst-case H(M) <= O(sqrt(m)).

This reverse theorem does not close it. Nor does it prove that its own cubic gate overhead is necessary. The behavior-capacity theorem in Paper 5, Technical Supplement, Unit 3 limits one counting strategy, not all possible reverse compilers.

Implementation: `code/reverse_bridge.py`. Exact comparisons: `code/run_tests.py`, `code/new_simulator.py`, and the reference exact simulator when invoked. Actual execution outcomes are recorded under `certificates/`, not assumed from this proof.


# Unit 10. Circuit sharing, composition, and state encodings

## 1. Fix behavior before guessing an encoding

For fixed physical size N and number q of commands, use continuous parameters

theta=(a_1,...,a_N, W_12,...,W_(N-1)N, Delta,H_1,...,H_q),
    P=N(N+1)/2+q+1.

List all N*2^N named upper/lower thresholds, all peaks, and zero. Their pairwise nonidentical differences define at most

D=binom(N*2^N+q+1,2)

homogeneous hyperplanes. Add the physical domain inequalities Delta>0 and 0<H_1<...<H_q. One rational representative per feasible open sign cell suffices: every required physical comparison is determined by this sign vector, so all strict baseline states and strict aligned return maps are the same throughout the cell.

This does not exclude a valid device having ties in unvisited configurations. The finite collection of strict operating guards remains valid in an open neighborhood. A nearby point avoids every nonidentical equality hyperplane. There is no prescribed-zero topology or prescribed peak in this particular unrestricted search; changing a nominally zero edge slightly is allowed.

A feasible homogeneous strict system A theta>0 can be normalized to A theta>=1. Rational linear programming provides an exact feasible point or an infeasibility certificate. A generic cell's entire physical behavior can be precomputed on its at most 2^N baseline masks. Record a command as undefined when its path violates the strict aligned rules.

**Algorithmic gain:** these physical behavior cells depend on N,q, not on the requested logical task. The same verified atlas can be reused across many minimization requests.

## 2. Logical encodings are forced by reachable roots

For a logical transition table, draw the directed graph containing every command edge. Decompose it into strongly connected components (SCCs), and select one state in each source SCC, meaning an SCC with no incoming edge from another SCC. Let r be their number.

Every logical state is reachable from at least one selected root. Once the physical codes of these r roots are chosen, propagate them along the logical commands using the fixed physical return maps. Reject immediately if:

- a physical command is undefined;
- two paths assign different physical codes to the same logical state;
- two logical states receive the same physical code;
- a required image is not a stable baseline state.

If propagation completes consistently, it supplies an injective encoding and verifies every required transition. Conversely, every valid encoding restricts to one root assignment considered by the algorithm, and propagation reproduces it. Thus the procedure is complete.

**Theorem 2.1.** For a fixed physical behavior, at most 2^(Nr) root assignments suffice; each is checked in polynomial time in m,q,N. A machine reachable from a single state has r=1, so there are only 2^N seeds, not (2^N)^m independently guessed state codes.

This is not a claim that every logical table is singly reachable. For an identity-only machine each state is its own source SCC, and r=m. The benefit is structural, not universal elimination of the encoding problem.

## 3. Exact time bound

An arrangement of D hyperplanes in dimension P has at most sum_{j<=P}binom(D,j) cells. One simple enumeration branches on hyperplane signs and prunes infeasible prefixes by exact LP. At every prefix, the number of feasible cells is bounded by the corresponding arrangement count; including infeasible children and all D levels yields (D+1)^{O(P)} LP work. The coefficients are small integers, and standard rational LP has polynomial bit complexity here. All physical return maps can be computed in 2^N poly(N,q) additional work per cell, since each strict aligned pulse has at most 2N events.

Therefore size-N feasibility admits the upper bound

(D+1)^{O(P)} * 2^(Nr) * poly(m,q,N).

For fixed q this is

2^{O(N^3+Nr)} * poly(m).

For a singly reachable machine this becomes 2^{O(N^3)}poly(m). In particular, tasks with a verified O(log m)-switch ceiling have a 2^{O((log m)^3)}poly(m) exact-search bound in this formulation. This is quasipolynomial, NOT polynomial, and its hidden constants are not practical performance guarantees.

To obtain the exact minimum, repeat feasibility tests from the storage lower bound to a known sufficient size from a compiler. The general circuit bridge or the previous explicit truth-table compiler supplies a stopping ceiling. This restates exact decidability with a different organization of the search; it does not claim that the universal exact-minimum problem has  become decidable.

## 4. Exact-certifiable implementation supplied

`code/cell_search.py` implements the parameter forms, a full sign-cell tree for N=1,q=2, stable-baseline/return-map extraction, and root propagation.

There are ten distinct comparison hyperplanes and ten feasible cells in the supplied atlas. The certificate tree has 59 nodes. Every feasible branch has a rational vector checked against A theta>=1. Every infeasible branch has rational nonnegative multipliers y with sum(y)=1 and y^T A=0, proving that A theta>0 is impossible. The verifier reconstructs the specification, verifies exhaustive binary branching, checks all rational identities, and confirms that the leaf vectors used for simulation are the certified vectors. A deliberately altered leaf is rejected.

SciPy was used only to propose certificates when generating the atlas. Rechecking the saved atlas needs only Python's standard library. This demonstrates a proof-producing implementation, not a scalable high-N optimizer.

All sixteen two-state/two-command tables were tested. Exactly five are realizable by one hysteron at increasing positive command heights: identity/identity, identity/reset-to-zero, identity/reset-to-one, and either reset repeated. Root propagation was also compared against exhaustive injective encoding search on 300 randomly generated finite-map problems, including partial physical maps, with agreement in every case. A 10,000-state chain checks the nonrecursive SCC implementation.

## 5. Composition through logic, not unsafe physical patching

Write the compiler count as

F(k,G,q)=8k+4G+2qk+2q+5.

### 5.1 Shared subcomputations

Several commands can use the same intermediate threshold gate. If a jointly represented circuit replaces h duplicate gates by shared gates while k and q stay fixed, its compiled physical design saves exactly 4h switches under this formula. This is an exact accounting identity for this compiler, not a lower bound showing that every physical implementation needs four switches per Boolean gate.

`composition.share` performs exact syntactic sharing after combining repeated inputs, deleting zero coefficients, and dividing weights by their greatest common divisor while rounding the integer threshold upward. This preserves the Boolean threshold test. It is not a complete Boolean-function equivalence solver or optimal circuit minimizer.

### 5.2 Synchronized product of machines

For machines with k_1,k_2 input bits, G_1,G_2 gates and the same q-command alphabet, form a circuit on disjoint input registers. Command s applies each machine's command s. The logical state count multiplies, but the input-bit and gate counts add. Before any additional sharing, the single compiled product has

F(k_1+k_2,G_1+G_2,q)
      = F(k_1,G_1,q)+F(k_2,G_2,q)-(2q+5).

Thus the combined construction shares 2q+5 control switches. Further logical sharing can save additional gates when the computations are not independent.

This statement does not splice previously fabricated devices together while keeping their old parameters. It composes the logical descriptions and recompiles one device, giving a single common span, one ordered height list, coordinated switching, and proven cleanup. That distinction avoids assuming nominal or robust physical modules automatically compose.

### 5.3 Sequential composition within one command

For two k-bit, single-command maps f and g, feed f's circuit output nodes into g's circuit. The resulting circuit has at most G_f+G_g gates and computes g(f(x)). One application of Unit 8 realizes the composition in one external pulse:

F(k,G_f+G_g,1)=F(k,G_f,1)+F(k,G_g,1)-(10k+7).

This reduces the duplicated memory/control overhead relative to separately compiling both logic blocks. It does not say that the two original logical commands remain separately available, and it does not equate physical runtime with one abstract step. Keeping multiple commands requires explicitly including their outputs in the compiled circuit.

### 5.4 Exact checks

The composition suite checks 3,464 logical equalities, including 150 randomized pairs with signed integer threshold weights. Three composed physical devices pass all source/command transitions: 88 pulses and 9,344 individual switching events. A small product shares nine control switches; a shared six-gate subcircuit saves 24 switches compared with duplicating those gates in the same compiler.

## 6. Limits and open objectives

The resource gains are obtained for a supplied circuit representation or a proved small circuit family. Finding the smallest Boolean circuit is itself not supplied by these routines; replacing global physical optimization with another unsolved optimization problem would not be a solution.

Only the one-switch cell atlas is materialized. No practical speedup for large arbitrary exact-minimum instances is claimed. The proof gives a reusable finite search and an explicit complexity upper bound, not a hardness classification. No NP-hardness result is inferred from a fixed-encoding or restricted-architecture subproblem.

Bounded indegree universality, arbitrary prescribed command heights, and sparse reciprocal universality are not settled by this compiler. Its clock and marker connections can have large degree.
