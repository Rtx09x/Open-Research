# Universal activity for an ordered command alphabet

## 1. The solved resource question

Consider m>=2 encoded states and q>=1 commands with a **prescribed ordering** of positive pulse heights H_1<...<H_q. Each command is a pulse 0 -> H_s -> 0 on one scalar drive. We permit any finite number of binary hysterons, arbitrary fixed threshold functions of the other bits, and deterministic quasistatic relaxation. The logical-state encoding is fixed and injective; encoded states are strictly stable at zero. On prescribed trajectories, flips are aligned: only 0->1 on a rise and only 1->0 on a fall. Every auxiliary flip is counted.

Let B(m,q) be the smallest integer b such that **every** m-state q-command transition table has some realization using at most b upward and b downward flips on each command pulse. There is no bound on the number of state components in this optimization.

**Theorem A1 (sharp universal activity).**

B(m,q)=q+1,       m>=2, q>=1.                           (A1)

The same value is the worst-case optimum when only rising activity is charged and falling activity is left unrestricted, within the aligned model.

This is an exact statement about **switching events per pulse**, not the exact number of physical switches, total chip area, energy, physical time, or minimum circuit size. The upper construction uses arbitrary other-bit threshold functions, which may require high-order interactions. It is not an improvement that can silently be substituted into our pairwise or bounded-fan-in models.

There is a stronger table-dependent guarantee. Put f_0(i)=i and define

r_i(s)=number of changes in (i,f_1(i),...,f_s(i)),
    r_i=r_i(q),       R=max_i r_i.

For any nonidentity table, the optimal worst-case rising activity a_* satisfies

R <= a_* <= R+1.                                      (A2)

The same sandwich holds for the optimal symmetric per-leg budget. Identity-only tables require zero flips. We do not characterize which tables attain the lower rather than upper endpoint of (A2).

## 2. Construction: preserve the source, then use one new marker per output change

Use m data bits x_1,...,x_m. Logical state i is the one-hot configuration {x_i}; every auxiliary is off.

For each row with at least one output change, introduce one source tag L_i. List its changed stages s_1<...<s_(r_i). At changed stage s_l, choose a new pivot p_(i,l):

- If the target f_(s_l)(i) has not appeared before in the row, counting i itself as already seen, use the target data bit x_(f_(s_l)(i)).
- Otherwise introduce a fresh private marker for this row and stage.

Thus every pivot is off before its assigned upward event. Let v_i be the number of distinct nonself targets occurring in row i. The component count is exactly

N=m+#{i:r_i>0}+sum_i(r_i-v_i)
      <=m+sum_i r_i <=m(q+1).                              (A3)

The comparison uses v_i>=1 for a row with r_i>0. The component estimate is sufficient, not a claimed optimum.

### Ascending paths

Before the first changed stage in a row, perform no event. Immediately before that stage, turn on L_i. At each changed stage, turn on exactly its pivot. The configuration at the corresponding peak is

P_(i,l)={x_i,L_i,p_(i,1),...,p_(i,l)}.                 (A4)

The current requested target bit is always present: it was either the initial bit, introduced at its first occurrence, or retained from an earlier stage.

### Descending paths

From P_(i,l), keep the selected target bit, L_i, and the most recent pivot p_(i,l). In a fixed index order remove every other active bit. Then remove L_i. Finally, if p_(i,l) is a private marker rather than the selected data bit, remove it.

The final state is exactly the selected one-hot target, with every auxiliary off. If the selected target equals the original source, its stage pivot must be private; retaining that marker until after the source tag is removed is essential.

## 3. Explicit fixed threshold assignment

It is enough to specify every edge of the Boolean configuration cube. For bit b, a context is a configuration with that bit omitted. Its upper threshold depends only on that context, not on b's own value.

Use the integer constants

D=4q+4,       H_s=4s+1.                               (A5)

D is the common span. Initially assign every edge upper threshold D-2 (and hence lower threshold -2).

For prescribed ascending edges, change the upper threshold to:

4s_1-1   for the source-tag activation,
    4s_l     for the pivot activation at changed stage s_l.

For every prescribed descending edge, set its upper threshold to D+1, hence its lower threshold to 1. Complete relaxation occurs at every drive level before moving the drive again. Off bits trigger at drive >= upper threshold; on bits trigger at drive <= lower threshold.

These are fixed finite lookup functions of the other bits. They have a common strictly positive span D at all configurations, including off-protocol configurations. A Boolean lookup function can equivalently be represented as a multilinear polynomial, but its degree and coefficient count are not bounded here.

### Why the assignments are consistent

Ascending paths within a row are one chain; different rows have different source tags after their initial encodings.

A descending path for prefix l retains its newest pivot. That pivot is absent from every earlier ascending prefix and earlier descending path in the same row. Until the tag disappears, it therefore distinguishes that path from all earlier ones. Paths belonging to other rows retain different tags. After the tag disappears, either the logical target has already been reached, or a unique private marker remains with it. Such a marker identifies its row and stage. Distinct paths can merge only at the same final logical endpoint.

No downward edge reverses a prescribed upward edge:

- Removing an old pivot happens in a context containing a newer pivot, which was absent when the old pivot was introduced.
- Removing a source data bit in its own row cannot reverse its activation: that data bit was initially on, not activated there. Other rows have other tags.
- A tag originally activates from its own one-hot source. If its terminal target differs from that source, tag removal has a different one-hot context. If the target is the source, a private final marker is still present during tag removal, again changing the context.
- A private final marker is removed only after its source tag disappears; its upward context contained that tag.

Thus no cube edge is assigned incompatible upward and downward schedules. No transient descending vertex has competing prescribed downward successors; our fixed removal order gives one.

## 4. Correctness and exact event counts

Every encoding is strictly stable at zero. Its active data bit has lower threshold -2, and every off bit has positive upper threshold. Before a row's first changed command boundary, no scheduled threshold is reached.

A command pulse activates the tag, then precisely those pivots whose changed stage is at most s. The upward threshold levels are separated and lie below the appropriate peak. All unscheduled off thresholds exceed the largest command peak. Every prescribed downward threshold is 1, below the entire nontrivial rising computation. Therefore no active element switches down during the rise.

At a peak, the tag and pivots describe exactly (A4). On descent, no event occurs before drive 1. At drive 1 the unique descending path is completed as an aligned avalanche. Every upward trigger is at least 3, so an off bit cannot reactivate during cleanup. The endpoint is the correct canonical target.

For a command with r_i(s)>0, upward activity is

1+r_i(s).

The initial and final configurations both have exactly one active bit. Hence downward activity is the same. When r_i(s)=0, no tag or pivot activates and both counts are zero. The canonical cleanup makes the construction composable for arbitrary finite command sequences.

This proves the upper halves of (A1) and (A2).

## 5. Lower bound from output variation

Starting from a fixed encoded state, the rising parts of pulses with different heights are prefixes of one deterministic ascending trajectory. Suppose adjacent sampled heights reach the same fully relaxed configuration. That configuration is stable at both heights; its thresholds are unchanged while the drive descends between them. The two descents consequently have the same endpoint.

Therefore every change between successive outputs in

i,f_1(i),...,f_q(i)

requires a rising flip in the corresponding disjoint height interval. Each row needs at least r_i upward events. This proves a_*>=R. It uses aligned switching and fixed response dynamics, not pairwise linearity or a particular encoding.

## 6. A two-cycle forces an extra upward event even with unlimited descent

**Lemma A2.** A single pulse cannot exchange two distinct strictly low-stable encoded states if each direction has at most one upward flip. There is no assumption that the downward budget is one.

A nontrivial pulse must have an upward event: otherwise its configuration never changes on the rise, and its active lower thresholds remain below zero throughout the fall. Let the two source supports be A and B. Because final target bits can only be added during the rise, |B\A|<=1 and |A\B|<=1.

If A and B are incomparable, both differences have size one. Each direction must use its single up flip to add the missing target bit, reaching the same peak A union B. Determinism gives the same descending endpoint, a contradiction.

If A is a strict subset of B, the A-to-B rise uses its sole up event to reach B. Since B is fully relaxed at the peak and strictly stable at zero, a pulse starting at B produces no events: for every fixed threshold, stability at both endpoints prevents an instability in between. This contradicts B-to-A. The other inclusion is symmetric. ∎

## 7. Matching worst-case lower bound

Take any two of the m states. The first command swaps them; successive commands alternate identity and that swap. Let every other state stay fixed.

By Lemma A2, at least one of these two source states uses at least two upward flips under the first pulse. Its requested output changes at every remaining amplitude boundary. The variation argument forces at least q-1 additional upward events by the largest peak. Thus some pulse requires at least q+1 up flips, regardless of component count, threshold complexity, encoding, or allowable number of downward flips.

The upper construction reaches q+1 on both legs, proving (A1).

The prescribed input ordering is material: regrouping identical command maps would change this hard example. There is nevertheless an order-independent subclass. For m=2^k and 1<=q<=m-1, choose q distinct nonzero XOR translations on k-bit state labels. Every command consists of two-cycles; every row has q different nonself successors in every command order. Whichever command comes first, Lemma A2 supplies two events for at least one source, and all remaining q-1 boundaries need another. Thus the same worst-case q+1 lower bound holds even when command ordering is a design choice for these parameters.

## 8. A robustness observation, with its units stated

For each fixed other-bit context, change upper and lower thresholds together by less than 1/4 in the integer drive units of (A5). The scheduled upward levels and command peaks retain their order; all down thresholds remain in (3/4,5/4), well below the smallest up threshold. Defaults retain negative lower thresholds and upper thresholds above the largest peak. A descending path may then occur in several small avalanches instead of one, but still finishes before zero. It follows that the same encoded transitions and counts remain correct.

This is a threshold-*value* bound. It is not a dimension-independent tolerance for independently perturbed multilinear coefficients. D and the allowed drive range grow with q; a normalization to fixed span rescales this absolute tolerance.

`optimal_activity.py` constructs the edge functions and simulates both instability directions. It passed 86,592 tables and 712,797 state-command transitions, including exhaustive enumeration through three-state/three-command and four-state/two-command tables and larger random cases.

`independent_activity_grid.py` uses a different, uniform-drive-grid scheduler. It passed 5,782 transitions across 1,049 small tables and 1,750 successive perturbed commands; a deliberately damaged required edge was rejected. It reads the compiler output as input but does not import its event scheduler. The grid scheduler provides a second implementation of event selection; the preceding argument establishes the all-size result.

The source-tag and pivot routing yields activity R+1. Together with the one-up two-cycle obstruction, it establishes the stated worst-case formula, including the case of an unrestricted downward budget.

Related literature develops transition-graph synthesis and interacting hysterons, including Liu et al., PNAS 121 e2308414121 (2024), and Teunisse & van Hecke, Royal Society Open Science 12 250753 (2025). The physical model does not impose the particular mechanical geometry used in those studies.

**Not solved here:** exact minimum component count for each transition table; the R versus R+1 classification for every table; a q+1 activity construction with only pairwise or bounded-fan-in interactions; optimal total flip count, energy, speed, wiring, or noise tolerance in a manufactured device.
