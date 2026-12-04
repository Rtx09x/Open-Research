# Task-dependent activity and one-hot path compatibility

Consider a finite logical state set $I$, a table $f_1,\ldots,f_q$ of pulse commands, and $f_0(i)=i$. The positive pulse heights are selectable and have the prescribed order. The same device serves every row. Every rising event adds one bit, every falling event removes one bit, and every commanded event has a strict winner and strictly stable post-event configuration. A one-hot baseline has exactly the logical data bit $i$ occupied. Arbitrarily many additional bits may be available, initially off at every baseline. Allow unrestricted other-bit threshold functions, subject to one common positive hysteresis span.

For row $i$, list its changed commands as $(s_{i,1},u_{i,1}),\ldots,(s_{i,r_i},u_{i,r_i})$, where $f_{s_{i,l}}(i)=u_{i,l}\ne f_{s_{i,l}-1}(i)$. Put $u_{i,0}=i$ and $R=\max_i r_i$. The activity of a realization is its largest number of flips on either leg of any commanded pulse. When $R=0$ the exact activity is zero. The criterion below decides between $R$ and $R+1$ for every other ordered table in the strict one-hot model.

## The finite criterion

A row is **critical** if $r_i=R$. For each critical row, stop at its first repeated changed target, counting its source as already seen. Include every prefix **before** that first repeat, and include the full row if there is no repeat. For such a prefix ending at change number $l$, form

$$
S_{i,l}=\{i,u_{i,1},\ldots,u_{i,l}\}.
$$

Include the empty change prefix $l=0$, whose support is $\{i\}$. Attach to this support the record consisting of its current target $u_{i,l}$ and its entire remaining list of changed pairs $(s_{i,h},u_{i,h})_{h>l}$. The remaining list includes any repeat and all subsequent changes.

**Criterion.** The exact activity is $R$ if both conditions hold. Otherwise it is $R+1$.

1. All records attached to the same forced support $S$ agree. Denote their common current target by $c(S)$.
2. Let $\mathcal V$ consist of all nonempty subsets of forced supports, together with every logical singleton. The prescribed colors $c(S)$ and $c(\{i\})=i$ extend to a partial coloring of $\mathcal V$ with the following property. Each colored $S$ has its color in $S$. Every colored nonsingleton $S$ has a one-bit deletion $S\setminus\{v\}$ of the same color. The partial coloring must color every forced support and every singleton, and may leave other sets uncolored.

This is a combinatorial decision formula in the transition table. The second test is a finite Boolean constraint problem on the downward closure of at most $|I|(R+1)$ supports of size at most $R+1$. For example, use one Boolean variable per pair $(S,u)$ with $u\in S$, at most one true color per $S$, forced color variables as unit clauses, and

$$
(S,u)\ \Longrightarrow\ \bigvee_{v\in S\setminus\{u\}} (S\setminus\{v\},u)
\qquad (|S|>1).
$$

One can solve this without guessing an element count or threshold coefficients.

## Necessity at activity $R$

From any row the pulses share one rising trajectory. If successive sampled peaks coincide, their descending outcomes coincide. A configuration that persists without a rise between two sample heights has the same descending path from both because the thresholds and stable configuration agree throughout the intervening field interval. A changed command therefore consumes at least one addition in its own height interval. A critical row under activity $R$ makes exactly one addition in every changed interval and none in any other interval. Until its first repeated target, its next desired data bit is absent and must turn on at that change. There is no free addition with which to preload a future data bit or auxiliary. The forced supports are consequently exact.

If two such supports are the same configuration, their next rising candidate, including its threshold, depends only on that configuration. Both occurrences are strictly stable at arrival and cannot arrive after that threshold. At the later arrival the earlier trajectory therefore still occupies that configuration, unless both occurrences share the same earlier arrival field, in which case they also coincide. From the later arrival onwards the ascending suffix is the same. Each occurrence persists at least to the first sampled height at which its prefix is used, by the one-addition-per-changed-interval property. Its descending output from that configuration is independent of the sample height that observes it. Thus current targets agree, and all remaining changed stages and targets agree. This proves the record test, including rows reaching the shared support at different stages.

On descent from a forced support, no auxiliary can appear and every intermediate configuration is a nonempty subset of that support. Give each such configuration the color of its terminal logical target. Every strict occurrence of the same descending configuration has the same continuation. Its largest lower threshold is a function of the configuration and its current drive lies strictly above that threshold. Once the first succeeding event occurs, field and configuration both agree between occurrences. Therefore different terminal targets cannot share a descending configuration. The induced partial coloring has the required deletion parent, with singleton colors prescribed. This proves the second test.

## Sufficiency and strict common-span realization

Assume both conditions. On data-only forced supports, use the recorded next change to add its target at the prescribed stage if that target is new. If the recorded next change repeats a bit already in that support, instead add a fresh tag private to that support. The record test gives at most one rising successor and next event stage per forced support. It also gives one common remaining suffix for all occurrences of that support, so the tag can safely be shared by the corresponding rows. Process the remainder of this tagged suffix once. At each later change add its target if absent, otherwise a fresh reserve bit private to that tagged stage. A critical row uses one addition per change, including the stage that inserts its tag. Each noncritical row with changes uses its own tag just before its first changed target, then adds one target or reserve bit per change. It uses $r_i+1\le R$ additions. Inactive rows stay put.

Choose one same-color deletion parent for each colored data-only nonsingleton. This gives all forced peaks a deterministic descending path to their targets. In the tagged part, from the first tagged critical peak retain its tag and target until all other bits are removed, then drop the tag. From every other tagged peak retain the tag, target, and newest pivot while removing every other bit in a fixed order. Drop the tag and then the pivot if it is a private reserve. For a noncritical row its first data pivot is its nonself first target, so this same rule applies from its first tagged peak. The newest pivot for a later tagged peak was absent from every earlier peak of that tag group. Thus two tagged descending paths in the same group cannot meet while retaining that later pivot, except at a shared final target. Distinct tag groups retain different tags, or a private reserve until the last removal. A tagged descent enters the data-only part only at its correct singleton. All encoded supports have weight one, so additions equal deletions on each pulse.

The chosen rising and descending cube edges are disjoint as unoriented edges. A chosen data-only rising edge joins two forced supports of different colors, since its stage changes the output. A color-consistent deletion cannot reverse it. A tag inserted at the first repeat of a critical row is added to a support of size at least two. When removed on a descent it leaves only the target and possibly a private reserve, so its insertion edge cannot be reversed. For a noncritical row a tag is inserted at the source singleton. A tagged descent returning to that singleton retains a fresh reserve while dropping the tag, so it does not reverse the insertion either. Finally, a tagged descent holds its newest pivot until the tag disappears. Removing an older pivot has a context that contains this newer bit, which was absent when the older pivot was introduced. A reserve removed after the tag vanishes has a context different from its tag-bearing rising context. Thus no pivot edge is selected in both directions.

Now use heights $H_s=4s+1$ and a common span $D=4q+4$. Give selected additions upper threshold $4s$, except that a noncritical row's initial tag uses $4s-1$ before its first changed stage $s$. Every chosen deletion from a support of size $w$ has lower threshold $1+w/(n+1)$, where $n$ is the finite number of available bits. All other edges have upper threshold $D-2$, and the common span gives the opposite threshold on each edge. These assignments are consistent by disjointness. Each rising decision has one chosen candidate below its appropriate height and every other candidate above the maximum pulse height. Along each rise the chosen thresholds increase in the prescribed stages. Each descending decision has one positive threshold, which strictly decreases as cardinality decreases. The occupied lower thresholds are below the first rising event, and available upper thresholds are above every descending event. Every baseline has negative occupied lower threshold and positive inactive upper thresholds. All prescribed events are strict and give the chosen trajectories.

For completeness, applying the same private-tag construction to every active row without any forced data-only prefix gives the upper bound $R+1$ for every table. This and necessity prove the claimed dichotomy.

## A three-state example requiring a genuinely different encoding

Use states $A,B,C$. The short map sends all three states to $C$. The long map swaps $A,B$ and fixes $C$. The two moving rows have $R=2$. One-hot encoding at activity 2 forces their short peaks to be $\{A,C\}$ and $\{B,C\}$. Their long peaks both contain all three data bits with no addition left for another bit. A shared peak cannot output both $A$ and $B$. The one-hot optimum is therefore 3.

A four-element device attains activity 2 with a different encoding. Write the physical bits as $a,b,x,y$. Use $A=\{a\}$, $B=\{b\}$, and $C=\varnothing$. The table below gives occupied configurations in event order. In each long command the rise includes its row's short prefix.

| Source | Short rise | Short descent | Long additional rise | Long descent |
| --- | --- | --- | --- | --- |
| $A$ | $a\to ax$ | $ax\to x\to\varnothing$ | $ax\to abx$ | $abx\to bx\to b$ |
| $B$ | $b\to by$ | $by\to y\to\varnothing$ | $by\to aby$ | $aby\to ay\to a$ |
| $C$ | Hold | Hold | Hold | Hold |

Use heights 5 and 9 and common span 20. The first and second selected rising edges in each moving row have upper thresholds 4 and 7. Give each first and second selected descending edge in a displayed descent lower thresholds 2 and 1 respectively. The selected rising and descending edge sets are disjoint. Set every unused upper threshold to 15 and use the common span for the other threshold. At each commanded rising state there is only the intended candidate below the relevant peak. At each descending state only its chosen deletion has a positive lower threshold. The falling thresholds strictly decrease, and the minimum rising threshold 4 exceeds every positive lower threshold. This verifies all trajectories by direct integer comparison. Both moving rows have short activity $(1,2)$ and long activity $(2,2)$, so the unrestricted optimum is exactly 2 by output variation.

The example isolates the information lost by reducing all encodings to one-hot codes. A target contained in both source supports can free a critical row's first addition for a private marker, even without spare activity across the full command sequence.
