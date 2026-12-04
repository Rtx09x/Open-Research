# Finite resource frontiers for ordered pulses

Take any finite transition table \(F=(f_s(i))\), with \(m\ge1\) states and \(q\ge1\) ordered scalar pulse commands. Fix the model in the minimum-switch theorem. The drive starts and ends at zero, the positive command heights and the common positive hysteresis span are design variables, baselines and peaks are strictly stable, each operating event has a unique winning switch, and all events align with their pulse leg. Both strictly separated events and aligned avalanches are covered, with the timing convention chosen in advance. A state is any injective encoding of the logical labels. Every pulse must work from every state and support arbitrary subsequent commands.

Represent each lower threshold by its unique real multilinear polynomial in the occupancy of the *other* switches. Coefficients may have either sign and may be directed. The corresponding upper threshold adds the common span. Count four resources:

| Symbol | Physical quantity |
| --- | --- |
| \(n\) | Number of installed switches |
| \(B\) | Maximum of the number of additions or deletions over every commanded leg |
| \(r\) | Maximum number of factors in one nonconstant interaction term |
| \(h\) | Total number of nonzero nonconstant terms, counted across target switches |

Constant bias terms are free. A device with no interactions has \(r=h=0\). A resource vector dominates another when it is at most as large in every coordinate and strictly smaller in at least one. The frontier is the set of achievable undominated vectors.

**Theorem.** The complete frontier of every such machine is exactly computable. Every upper-budget request on any subset of \((n,B,r,h)\) is decidable. A positive answer gives rational coefficients, pulse heights and a common span that can all be scaled to integers. Finite exhaustive negative answers are possible even if the requested budget does not bound the switch count. The algorithm can be very expensive. It determines feasibility in this physical model, including hard tradeoffs where adding switches saves interactions or flips.

## Why there is a finite stopping point

Let \(c\) count the weakly connected components of the logical transition graph. Put \(n_0=m(q+2)\), \(B_0=2q+1\), \(h_0=n_0(n_0-1)\). The strict pairwise compiler realizes every table with resources bounded by \((n_0,B_0,1,h_0)\). It also works in aligned-avalanche mode. The one-state optimum is \((0,0,0,0)\) when an empty device is permitted. For \(m\ge2\) every frontier point has
\[
 n\ \le\ N_*=\max\!\left\{n_0,\ (m+1)h_0+m-1,\
                       m(q+1)B_0+2(2^c-2)\right\}. \tag{1}
\]
This deliberately loose bound suffices to make the decision exact. There are only finitely many injections, monotone paths and multilinear supports for each such dimension. Each leg has at most \(n\) events, \(r\le n-1\), and \(h\le n(2^{n-1}-1)\).

Two reductions prove (1).

**Few terms.** If a device has \(h\) terms, keep every bit with a nonconstant lower threshold. These target bits number at most \(h\). Every remaining bit has two fixed thresholds and is autonomous. For each monomial it suffices to keep at most \(m\) of its autonomous factors to preserve their conjunction throughout all commanded traces. For a term whose maximum autonomous lower threshold is positive, a maximizer starts off, rises last and falls first among those factors whenever they all become occupied. For maximum zero it stays off on any trace returning to a strictly stable baseline. For negative maximum none can fall. On the longest rise from each source choose a maximum-threshold initially absent factor, if one exists. Common span gives the same order of the rising and falling thresholds. Finite strict winner margins handle ties among factors that actually cross. Retain at most \(m-1\) further original coordinates separating the \(m\) baselines, greedily refining their equality classes. Delete the remaining autonomous factors from each product. This leaves every retained threshold unchanged at each projected microstate. Combining equal monomials and absorbing constants preserves or decreases \(r,h\). Retained flip lists are obtained by deleting omitted events, preserving all upper activity budgets. This gives \(n'\le(m+1)h+m-1\). Keeping every original factor explicitly instead gives \(n'\le(r+1)h+m-1\). Factor proof and exact controls

For aligned avalanches the projection step has a small timing subtlety. Along a block of deleted rising events the projected state and all retained thresholds are constant. Each omitted winner has a threshold strictly below that of the next retained rising winner. The latter's drive, the maximum of previous drive and its threshold, is unchanged after deleting the block. If the block ends at a peak, the peak remains inside the retained stability interval. The falling argument uses minima and the reversed comparison. Opposite-direction stability follows from the original trace at each surviving switch and throughout retained-state intervals. Alternatively, preserving the order comparisons for the subtrace supplies a new globally separated-span realization with the same counts. Independent audit of timing and substitution

**Few flips.** Retain every coordinate which flips on at least one commanded trace. Their union has size at most \(m(q+1)B\), since all shorter rises are prefixes of a source's longest rise and there are \(mq\) falling legs. The remaining coordinates are frozen throughout each weak component. Each is a Boolean profile on \(c\) components. Discard globally constant profiles by substituting 0 or 1 in the thresholds of retained targets. For each nonconstant profile keep at most two representatives that occur in the original device. Whenever a deleted input occurs in a retained target's monomial, substitute a representative with that profile different from the target. A second copy always exists if that target belongs to the profile and another original copy was removed. Boolean repetitions collapse by \(x^2=x\). Substitution and merging cannot increase degree or term count. The representatives preserve all original comparisons on the visited states, the logical codes stay distinct, and no removed bit ever flips on a trace. This preserves both leg counts exactly and gives \(n'\le m(q+1)B+2(2^c-2)\). The same argument works with separate finite caps using \(\sum_i A_{iq}+\sum_{i,s}D_{is}\) in place of \(m(q+1)B\).

Now consider any nondominated vector with \(n>n_0\). Unless \(B<B_0\) or \(h<h_0\), the pairwise compiler dominates it whenever \(r\ge1\). The remaining possibility \(r=0\) has \(h=0<h_0\). Either the few-terms or the few-flips reduction therefore proves (1), since compression cannot improve a coordinate strictly at a nondominated vector. Every achievable vector dominates some minimal one or is itself minimal, by descent on its nonnegative coordinate sum. This proves that the same ceiling suffices to test any four upper caps, including omitted caps.

## The same frontier at fixed bounded incoming wiring

If each switch may depend on at most a fixed \(k\ge3\) other switches, the complete four-resource frontier within that restriction is still decidable. The sparse reduction only deletes inputs. For a given retained target, the frozen reduction can map every original input to one fixed representative or a constant. It cannot increase the number of distinct inputs to that target. Use the fan-in-three compiler as the dominating witness with ceilings \(n_0=6m+2mq+3q,\ B_0=n_0,\ r_0=1,\ h_0=3n_0\) in (1). Enumerate only supports whose union of input variables per target has size at most \(k\). The same argument then proves completeness. The bounded-wiring order theorem also gives matching worst-case switch growth at every fixed \(k\ge3\), for two or more ordered commands.

The reference oracle accepts the incoming cap with its parents option. For caps of one or two incoming wires, explicit bounds on switches, on worst-case flips, or on the total number of terms still give a complete finite feasibility test. Deciding every such budget when all three resources are unbounded would need an additional universal compiler or a classification. With zero incoming wires the closed formula already applies.

## Testing a candidate using exact arithmetic

For each \(n\) up to the ceiling or requested switch cap, enumerate injective encodings and monotone paths. Paths from each source to the different command peaks must share one rising prefix. Their falls must end at the requested outputs. Filter by the activity allowance. Choose up to \(h\) allowed nonconstant monomials of degree at most \(r\). Each edge lower level is the evaluation of its switch's bias plus its supported terms on that edge's Boolean environment.

Use the comparisons in the order theorem, with a variable \(P_s=H_s-\Delta\) for each command and fixed zero. Replace every named edge level by this polynomial evaluation. The resulting system has the form \(A\theta>0\), with integer entries, linear in the coefficients and translated peaks. Acyclic order is an initial filter. Shared coefficients can forbid an otherwise admissible order. For example a single autonomous threshold cannot take opposite signs in two different environments.

Any realizing device supplies a solution. Conversely, given a solution choose a single positive span larger than \(3M+1\), where \(M\) bounds every absolute evaluated lower level and every \(|P_s|\). Then all upper levels and peaks exceed all lower levels and zero. The unique winner and peak-stop comparisons realize the traces, with consecutive level comparisons added in strictly separated mode. These operations use only the prescribed polynomial support. Strict homogeneous rational feasibility supplies a rational solution, and a common positive scaling yields integral device parameters. Exact elimination, or the positive-circuit alternative from the pairwise proof, decides both signs of the verdict.

For the full frontier enumerate the finite resource box and discard all dominated feasible vectors. For fixed \(n,B,r\) feasibility increases with the allowed support size, so one may find its least value by binary search. The constructive reference oracle uses exact Fourier–Motzkin elimination with rational back-substitution and direct integer simulation of each returned device. The optional switch cap on a frontier request explicitly labels partial frontier searches. The unrestricted-switch solver avoids general linear elimination when the full threshold tables are free. When \(r=h=0\), the autonomous formula gives the exact full switch–activity frontier directly from the logical table.

~~~sh
python sparse_oracle.py '[[1],[1]]' --switches 2 --flips 1 --degree 0 --terms 0
python sparse_oracle.py '[[1],[0]]' --switches 2 --flips 2
python sparse_oracle.py '[[1],[1]]' --frontier --switches 2
python sparse_oracle.py '[[1],[0]]' --switches 3 --parents 1 --flips 2
python check_sparse_oracle.py
~~~

This characterization fixes four countable resources. It allows arbitrary signed coefficients and freely designed command heights. Bounds on coefficient magnitudes, fixed manufactured thresholds, reciprocal couplings, thermal noise, energy and transition time describe different resource questions. The per-leg bound \(B\) uses the same maximum across all commands. The finite-flips reduction also covers feasibility with individual finite caps on every leg.
