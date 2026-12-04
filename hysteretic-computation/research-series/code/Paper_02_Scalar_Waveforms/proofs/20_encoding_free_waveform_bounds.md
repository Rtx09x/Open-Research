# Encoding-free waveform bounds

The prepass derives necessary switch, activity, and interaction-term bounds before enumerating physical encodings. It uses sampled configurations and monotonicity, with a small exact Boolean cover when tractable. It applies to prescribed signed waveforms with arbitrary reversals, fixed thresholds, strict aligned events, and one common span. Passing the relaxation leaves the original exact threshold search to do.

## Distinguishing sampled configurations

Take the deterministic prefix quotient of the requested commands. In any physical realization, each quotient vertex has a physical configuration and a sampled drive. Distinct logical baseline vertices have distinct configurations. Further required distinctions follow by testing a hypothetical equality of two sampled configurations and applying two closure rules.

- Equal configurations at the same drive have equal outcomes under a common outgoing crossing.
- If a class of samples has one common configuration, it is stable at the minimum and maximum drives of that class. At fixed configuration all occupied lower thresholds and all inactive upper thresholds are fixed. Strict stability is therefore an interval, and the configuration is stable throughout that entire closed interval of observed drives. Every outgoing adjacent crossing starting at a member of the class and ending within that interval must hold its configuration. Merge its endpoint into the class.

The second rule works at artificial subdivision levels too. The sampled configuration there is the stable post-event configuration if a crossing occurred at that drive. If applying either rule under a hypothetical equality would merge two distinct baseline labels, the two original samples must differ. The prepass checks each pair in a small quotient, allowing equality to propagate both across and within layers.

## Switch and flip bounds

Orient each observed physical transition as an inclusion from its lower-field configuration to its higher-field configuration. This is valid whether the observed move was a rise or a fall. By transitivity every reachable pair in this acyclic inclusion graph has ordered supports. Required distinction between two such supports means that their ranks differ by at least one. The longest chains of these rank increments give switch and activity lower bounds. A measured monotone leg flips exactly the rank difference between its endpoint configurations, including all its artificial subdivisions.

For a small quotient the prepass also enumerates the Boolean profiles of one hypothetical physical switch over the quotient. Such a profile is an upper set for the inclusion graph. Each profile covers the required pairs on which its two values differ. Every real device chooses profiles whose union covers all required distinctions. Each chosen profile also uses one unit on every measured leg where its endpoint values differ. Therefore an exact finite set cover with upper activity budgets is a necessary condition. The cover optimum is a switch lower bound. If the cover is impossible within an activity cap, no physical device can obey that cap at any switch count.

Constant or redundant columns that separate no remaining pair may be dropped in this relaxation. This only decreases activity. An optimum needs at most one column per required pair, so larger activity numbers can be clipped to that many. The branch recursion chooses an uncovered requirement and tries every column that can cover it with the remaining activity allowances. Its state is the uncovered subset and remaining allowance vector. Threshold dynamics are deliberately left for the full oracle.

## Common-span interaction bound

On a term-capped query, the same column enumeration can restrict what autonomous switches could accomplish. For a proposed Boolean profile, an occupied sample at field $a$ gives $L<a$ and an unoccupied sample gives $a<U$. A sampled downward change ending at $b$ gives $L\ge b$, and a sampled upward change ending there gives $U\le b$. The latter comparisons allow equality because the sample could be an artificial subdivision. The original model may require strictness there, which would only narrow the interval.

Collecting these comparisons gives intervals of the form $L\in[L_{\min},L_{\max})$ and $U\in(U_{\min},U_{\max}]$, with one-sided bounds allowed. If both are nonempty, a positive common span must satisfy
$$
\Delta>\max(0,U_{\min}-L_{\max}),\qquad
\Delta\le U_{\max}-L_{\min}
$$
when the upper expression is finite. No condition from a nonempty interval is needed when evaluating a useless constant profile, since it separates no pair. The checker samples all span endpoints and all open intervals between them. For each sampled span it unions the pairs separated by any autonomous column allowed in that span. All remaining pairs must be covered by interacting columns. If $q$ pairs remain and any one monotone profile covers at most $g$ of them, there must be at least $\lceil q/g\rceil$ interacting switches at that span. The minimum over spans is a global lower bound. Every interacting switch needs at least one nonconstant threshold term, so this is also a lower bound on the total term count. It can reject a term cap before considering a single coefficient support.

This test uses an autonomous relaxation of sampled profiles inside an otherwise interacting machine. It does not solve the standalone autonomous synthesis problem, which has a separate exact rule.

## Interface and limits

Call fast_lower_bounds(layers, roots, transitions, raw, levels, flips, terms=terms) with the quotient data and optional uniform leg and total term caps. Fields minimum_switches, minimum_flips and minimum_terms are lower bounds. The Boolean infeasibility flag impossible_under_flip_cap gives a global activity-cap rejection. A term lower bound greater than the supplied cap is likewise a rejection. If no term cap is supplied the term calculation is omitted. Each reported bound is safe to use even when a more expensive stage is skipped.

By default the pair closure is restricted to at most 40 quotient vertices. Exact cover only runs up through 18 quotient vertices, at most 4,096 one-bit profiles, and 6,000 memoized cover states. Reaching one of these preprocessing limits silently falls back to bounds already proved. These limits affect how much unnecessary search can be removed. They do not remove any candidate device.

## Checks

A two-state positive-pulse swap requires at least three switches, at least two nonconstant terms, and cannot be realized within one flip per measured leg at any switch count. A swap followed by an identity at the larger command height requires at least four switches and cannot be realized within two flips per leg. The small bare inclusion ranks reach only one and two, respectively, so the cover adds distinct information. A three-state positive-pulse cycle also requires at least two interaction terms.

The replay compares the swap cover against direct enumeration of sampled masks, checks an exact solver control for the two-height case, exercises preprocessing cutoff fallback, and tests 90 signed multi-reversal fixtures against rational physical devices. Half use independent switches and half have one nonconstant term. Verifier · Replay receipt

In seven-run local medians with the rest of the optimized solver held fixed, the prepass changed the following rejection times.

| Query | Storage bound only | Full prepass |
|---|---:|---:|
| Swap, one flip per leg | 1.200 ms | 0.105 ms |
| Two-height alternating table, three switches | 7.313 ms | 0.861 ms |
| Two-height alternating table, two flips per leg and four switches | 8.089 ms | 1.634 ms |
| Swap, one term and three switches | 12.795 ms | 0.077 ms |

All four verdicts agree. The first three remove encoding or route search that the other pruning rules already rejected before any linear elimination. The fourth also removes 144 candidate threshold supports. These are small rejection benchmarks. The prepass can add overhead on inputs for which it proves no tighter bound.
