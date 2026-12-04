# Reciprocal unary realizability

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
