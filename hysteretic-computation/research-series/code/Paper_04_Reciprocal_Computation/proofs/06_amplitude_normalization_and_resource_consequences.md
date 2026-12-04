# Amplitude normalization and resource consequences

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
