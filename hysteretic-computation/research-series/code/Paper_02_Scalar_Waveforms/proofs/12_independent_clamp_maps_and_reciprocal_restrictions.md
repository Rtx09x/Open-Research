# Independent clamp maps and reciprocal restrictions

## 1. Strongly connected independent-switch machines need exactly m-1 elements

### Statement

Consider a feasible m-state logical machine implemented by independent hysterons with one common span and prescribed finite signed scalar waveforms returning to zero. Assume the logical transition graph is strongly connected: every logical state can reach every other by a sequence of available commands. Baselines and events have the strict conventions of the supplied waveform model.

Then the exact minimum number of switches is

\[
\boxed{m-1.}
\]

There is an ordering of the logical states by k=0,...,m-1 in which every command acts as an interval clamp

\[
f_s(k)=\min\{\max\{k,a_s\},b_s\},\qquad 0\le a_s\le b_s\le m-1.
\]

The assertion is conditional on feasibility for the *prescribed* waveforms; the clamp property alone does not establish feasibility at arbitrary numerical inputs. With freely designed signed waveforms, every collection of such clamp maps has an explicit independent-switch realization on m-1 elements.

### Ordered-relay invariant

Remove any bit constant over the logical baselines: independence means its removal does not change any remaining trajectory. Each remaining bit takes both values at zero, hence has fixed thresholds L_i<0<U_i with U_i-L_i=Delta.

Order them by increasing lower threshold, so their upper thresholds have the same order. For i<j the relation x_i>=x_j is forward invariant under any scalar waveform. On a rise, j cannot turn on before an empty i with no higher upper threshold. On a fall, i cannot turn off before an occupied j with no lower lower threshold. Strictness excludes a simultaneous unresolved crossing. This is the usual ordered-relay dominance argument, applied here to the full reachable logical state set.

On a strongly connected set, a forward-invariant property either holds at every state or at no state. If x_i>=x_j failed at every state, then x_i=0 and x_j=1 at every state, contradicting the removal of constant coordinates. Consequently

\[
x_1\ge x_2\ge\cdots\ge x_n
\]

at every logical baseline. Such thermometer words have at most n+1 distinct values. Injectivity therefore requires n>=m-1, irrespective of the original encoding.

Conversely, list the m realized thermometer words in order. For each adjacent pair retain one coordinate separating them. These m-1 coordinates still distinguish all m states. Projection preserves the independent dynamics on the same waveforms and span, while never increasing any upper flip budget. This proves the matching upper bound. In particular additional independent hardware cannot be necessary merely to attain a better upper-bounded activity specification for this strongly connected feasible machine.

### Why the maps are clamps

After projection the m words are exactly the thermometer words of length m-1. Every independent coordinate's complete-command action is HOLD, SET or RESET. The command's image of the all-zero code makes its SET coordinates an initial prefix of length a_s. Its image of the all-one code makes its RESET coordinates a final suffix after b_s. The remaining coordinates HOLD. Hence a_s<=b_s and the action on the thermometer rank is the stated clamp.

### Free-waveform converse

For j=1,...,m-1 set U_j=j, L_j=j-m, with common span m, and encode rank k by the first k bits occupied. The waveform

\[
0\to a+\tfrac12\to b+\tfrac12-m\to0
\]

first sets coordinates j<=a and then clears coordinates j>=b+1. Its return to zero does not trigger another upper threshold. All crossings are strict and distinct. The final rank is clamp_a,b. This construction handles any collection of clamps, and is minimal whenever its logical graph is strongly connected.

### Interpretation and limits

This is a resource distinction between representing memory states and being able to move among them with independent common-span elements. A 64-state reset-only machine is not strongly connected and is not subject to this linear lower bound; its six-bit storage solution is not contradicted. In contrast, a fully reachable family of scalar-controlled independent memory states is necessarily thermometer-like.

`code/autonomous_reciprocal_checks.py` checks sampled closed strongly connected components and supplies a separately checked four-state, three-switch clamp witness. The all-size conclusion rests on dominance and projection, not those samples.

### Polynomial-time feasibility and optimal synthesis in the strongly connected class

The independent-switch feasibility algorithm and the exact m-1 bound combine to give a polynomial-time minimum-synthesis procedure on the strongly connected feasible subclass.

Let S be the finite set of all specified waveform endpoints, including zero. Every variable coordinate has 0<U<Delta and lower threshold U-Delta. For fixed Delta, cut this open interval at every h and h+Delta for h in S. Inside each remaining open cell, every command has a fixed coordinate action HOLD, SET or RESET. The order of these cuts changes only when Delta crosses a positive difference of two levels in S. It therefore suffices to sample one rational Delta from each open interval between those differences, including the first and last intervals.

This open-cell reduction does not discard a strictly feasible device at a critical span. Its finite executed traces have positive margins at actual events and sampled endpoints. A sufficiently small perturbation of the biases and common span preserves those traces and removes the finitely many unused threshold equalities and span equalities. Thresholds are then in open cells at a noncritical span. Moving to another sample in that span interval preserves the coordinate action types. After constructing new coordinates, choose distinct upper thresholds inside their assigned cells to obtain strict physical event ordering.

For one coordinate type, a HOLD command imposes z_i=z_f_s(i) on the logical bit profile. Form the equivalence classes generated by these equalities. A SET command forces the profile on its entire image to one; RESET forces it to zero. Reject a type if it forces one equivalence class to both values. These are precisely the one-coordinate conditions; unforced classes may be assigned either bit value.

Two logical states can be separated by this type exactly when they belong to different classes and are not both forced to the same value. Check that, at one common sampled span, every logical-state pair can be separated by some valid type. This is necessary for an injective independent encoding. It is sufficient because coordinates can be combined independently at that same span.

Construct the encoding greedily. While a pair still has identical accumulated codes, add one compatible coordinate separating it. Each added coordinate strictly increases the number of different code classes, so at most m-1 are added. If a type is reused, choose different upper thresholds within its cell. The resulting rational device implements the whole table at the original prescribed waveform levels.

The number of span samples is O(|S|^2), the number of cells at each sample is O(|S|), and all type actions, equality closures, pair checks, and coordinate choices require polynomially many operations on rational input of polynomial bit length. There is no enumeration of all 2^m coordinate profiles in this algorithm. On an arbitrary feasible table the output is a sufficient construction, not necessarily minimum. **On a strongly connected feasible table the m-1 lower bound forces its output to be exactly minimum.** Thus this class admits polynomial-time feasibility and exact minimum-hardware synthesis at prescribed rational signed waveforms.

`code/autonomous_synth.py` implements this procedure without third-party packages. `code/test_autonomous_synth.py` compares 120 small instances with exhaustive coordinate-profile enumeration, independently replays feasible outputs, and constructs certified-minimum constant-write machines of 2, 4, 8, and 16 states. It also rejects an independent positive-pulse two-cycle. These tests validate implementation examples, not the all-size proof by themselves.

## 2. Reciprocal interactions cannot sustain recurrence in a narrow drive range

### Statement

Let the affine coefficients be reciprocal: w_ij=w_ji, with no self-coupling and common span Delta. Suppose every applied field lies in [a,b], of width R=b-a.

If R<Delta, every enabled flip strictly decreases a single reference-field energy. The same conclusion holds at R=Delta when actual flips occur strictly inside [a,b]. Therefore no nontrivial closed physical trajectory exists. In particular, no encoded counter or other nonidentity recurrent logical cycle can be realized by any number of such switches under those commands.

This is an all-encoding, all-hardware-count obstruction. It permits either flip direction during a monotone leg and is therefore not an artifact of banning reversing avalanches. It does **not** assert that reciprocal computation is impossible when the drive range exceeds the span, or that every nonreciprocal result has a reciprocal implementation.

### Energy identity

For a fixed reference field h define

\[
E_h(x)=\sum_i(a_i+\Delta/2-h)x_i
       +\sum_{i<j}w_{ij}x_ix_j.
\]

The letter a_i here denotes the lower-threshold bias, not the minimum drive a. Reciprocity makes this an exact potential. Turning a zero bit i on changes it by

\[
\ell_i(x)+\Delta/2-h;
\]

turning an occupied bit off changes it by the negative of that expression, with the other bits held fixed.

At an actual field v, an enabled rise has v>=ell_i+Delta, and an enabled fall has v<=ell_i. Therefore each enabled flip decreases E_v by at least Delta/2. In particular a fixed-field avalanche cannot repeat a configuration; any such avalanche has at most 2^n-1 flips.

Now choose h_*=(a+b)/2. An enabled rising flip has

\[
E_{h_*}(x')-E_{h_*}(x)
\le v-h_*-\Delta/2
\le (R-\Delta)/2.
\]

An enabled falling flip similarly has

\[
E_{h_*}(x')-E_{h_*}(x)
\le h_*-v-\Delta/2
\le (R-\Delta)/2.
\]

For R<Delta these bounds are strictly negative. For R=Delta, strict interior event fields also make them negative. A finite configuration space cannot contain a closed trajectory along which the same function decreases at every flip. More strongly, along any admissible drive sequence in this range, a physical configuration can be revisited only if no intervening flip occurred. There are at most 2^n-1 actual flips over the complete trajectory.

### Consequence for the present constructions

The unary one-neighbor construction has Delta=10 and range 9. Its recurrent examples work because the couplings are directed, not reciprocal. The arbitrary-prescribed-height sparse compiler uses Delta=10H_q and range H_q. Its counter-like examples likewise cannot be made reciprocal by merely symmetrizing the weights and retaining the same span/range regime. A reciprocal implementation would have to change at least one hypothesis of this obstruction.

The potential is a mathematical function for this threshold model. Calling its numerical value an experimentally measured energy would require an independently justified physical model and units.

## Mathematical scope and reproducibility controls

The test program evaluates the potential directly and compares it with the single-flip formula using exact rational arithmetic. It checks enabled flips in random symmetric networks and includes an outside-regime example where the reference energy can increase. This prevents accidentally reading the range-dependent theorem as an unrestricted no-go result.
