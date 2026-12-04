# Common-device synthesis for uncertain waveform levels

A finite command template uses an ordered list of distinct drive labels. Supply each label with a closed rational interval $I_i=[\ell_i,u_i]$ and require $u_i<\ell_{i+1}$. The baseline label is the singleton $\{0\}$. Each command starts and ends at that label, and each leg is monotone from one occurrence to the next. A realization has one fixed encoding, one collection of fixed threshold functions, and one common positive span. It must realize the entire prescribed table for **every** admissible choice of drive values, with strict events and strictly stable measured endpoints. The device is chosen before the input values are known.

**Result.** A common robust realization exists exactly when the deterministic waveform quotient is compatible. With $V$ quotient vertices and $p$ adjacent label gaps, it has an unrestricted realization on at most $2V$ switches and a directed pairwise one on at most $V+10p$. The exact minimum switch count under switch, per-leg event, maximum-degree and total-term upper budgets is decidable. A separate exact oracle implements the search for small instances. Robust oracle

The theorem gives a concrete precision model for input amplitudes. The earlier rational-level and amplitude-region results optimize a design for an exactly specified point. Uncertainty changes the order of quantifiers. One design must work on the whole interval box. Exact amplitudes and amplitude regions

## One trace must serve the whole box

First let all occurrences of the same label use one shared variable, ranging in its interval. Fix a physical device and a logical source and command. A discrete trace records the ordered bits switched on each measured leg. Whenever it is valid at one input, the same trace is valid on a relative neighborhood of that input. To see this, the threshold comparisons for this trace are finite, strict, and continuous in the measured levels. Interior event levels, winners and post-event stability refer only to the fixed threshold functions and candidate Boolean states. Numeric cutoffs for the legs and stability at measured endpoints vary continuously. The strict comparisons remain true in a neighborhood, and they suffice for that trace.

A common robust device is valid throughout the box. Its trace is thus locally constant as a function into a finite discrete set. The box is connected, so its trace is constant. This conclusion applies separately to each encoded source and command. Degenerate intervals of zero width cause no problem.

For a fixed trace with thresholds as variables, robust conditions reduce to replacing every measured level by its appropriate extreme value. If $h_i$ is on the left of a strict inequality, substitute $u_i$. If it is on the right, substitute $\ell_i$. In particular:

- A configuration sampled at label $i$ is stable throughout its collar when every active lower threshold is below $\ell_i$ and every inactive upper threshold is above $u_i$.
- On a leg between labels $i<j$, a prescribed event must lie in $(u_i,\ell_j)$, whether the leg is rising or falling. Winner, event-order and post-event comparisons remain the same.

The extreme inequalities are necessary and sufficient because each comparison has at most one uncertain drive. Equivalently, a common fixed design with the **same trace** can be tested at all vertices of the box, but the endpoint reduction avoids enumerating its $2^p$ corners. Correct outputs alone at the corners can miss an interior endpoint instability. A single autonomous bit with baseline off and $(L,U)=(1,2)$ returns off under both peaks one and three, but it has an event exactly at the prohibited reversal for peak two.

The same criterion covers independent choices at repeated occurrences of one label. Necessity restricts attention to the shared choices just proved. Sufficiency follows from strict stability throughout a collar. A short motion between two occurrences of the same label adds no events, and endpoint values in a collar have no effect on other legs. The quotient and the trace search treat consecutive repetitions of one label as zero-event pieces.

## Place all events between the collars

Compatibility is necessary by choosing one point in the box. For the unrestricted upper bound, reuse the Boolean paths of the quotient compiler, and schedule its band-$i$ rising and falling edges respectively in the upper and lower halves of the open gap $(u_i,\ell_{i+1})$. Pick a span larger than the interval hull and give unused edges thresholds outside that hull. Ordered rising ranks and descending ranks behave as in the pointwise proof. Every canonical encoding is stable over its entire collar.

For the pairwise upper bound, relocate the five clock windows of band $i$ from the pointwise pair-clock compiler into the same open gap. A pilot must center the two mirrored data thresholds around the midpoint of that gap. Introduce auxiliary **bias levels** $B_i$ that are independent of the external drive values. Choose any rational $B_0$ and set
$$
B_{i+1}=u_i+\ell_{i+1}-B_i .
$$
Give each data upper threshold the pilot contribution
$$
\Delta/2+B_0+\sum_i (B_{i+1}-B_i)(r_i+s_i)/2.
$$
During band $i$, all lower pilots are complete, all higher pilots are off, and the active pilot has one bit on throughout the data operations. Its contribution centers the upper threshold at $\Delta/2+(B_i+B_{i+1})/2=\Delta/2+(u_i+\ell_{i+1})/2$. No assumption about the ordering of the internal bias levels is needed. Signed couplings are allowed. Take the span large enough to dominate the entire external field hull and the absolute values of all $B_i$. The idle data thresholds are then outside the hull on their dangerous branches. Scale the tiny data bias and link corrections with the smallest gap, and apply the original clock, write, fill, prune and clear inequalities to each gap. This preserves the $V+10p$ count and gives strict margin on every collar. The executable guarded construction reuses the reference compiler's unit-band wiring and relocates its thresholds by these formulas.

## Exact optimization and tolerance bounds

Enumerate injective encodings and one aligned bit trace per measured leg, source and command. The measured legs are the original template legs. Artificial subdivisions used to compute the quotient need no stability inequalities in the exact trace search. On a fixed threshold-polynomial support the robust endpoint comparisons and ordinary winner and stability comparisons form a rational strict affine system. Homogenizing by one positive variable and applying exact Fourier–Motzkin elimination yields a rational device if feasible.

Without resource caps the two robust compiler bounds give a finite search range. With arbitrary upper caps on the four resources, the waveform compression bounds still apply. By trace constancy the set of switches that ever move is the same for every admissible input. Removing frozen switches preserves the acquired histories on the whole box. The few-terms projection keeps the original threshold values at every retained visited configuration, uniformly over commands and their permitted drives. Hence both reductions preserve robust validity. The robust degree-one witness then supplies the same finite Pareto argument as at a prescribed point. The resulting oracle is exact and finite, with combinatorial enumeration still limiting larger queries.

For a numerical precision specification, start with rational nominal drives $a_i$ and rational nonnegative weights $w_i$ and allow $[a_i-rw_i,a_i+rw_i]$, with baseline weight zero. Keep the strict separation of neighboring intervals. For each trace and fixed support the robust conditions are affine in $r$ and the unknown threshold coefficients. The same finite device bound works for the entire ordered family of intervals. Consequently the supremal common tolerance under any of the four upper budgets is an exact rational number or infinity, if the feasible set is nonempty. For each strict-feasible trace system, the rational linear program obtained by closing its inequalities gives the same supremum. Convex combinations with a strictly feasible point approach every feasible point of that closed system. This argument computes a supremum. Strictness can exclude the limiting radius.

In a fixed interval query the oracle also reports the smallest positive slack of a recovered system. This is a quantitative input margin in the prescribed field units. A smaller further expansion of the input collars, limited by both that slack and half the minimum gap, preserves the same trajectory. It is a bound for measured amplitude uncertainty. Internal threshold noise, nonmonotone drive jitter within a leg, and finite-rate switching require further hypotheses.

## Individually optimal need not mean robustly optimal

Use logical states $(A,B)$. A positive pulse to $h\in[1,5]$ sets $B$, and a pulse to $6$ sets both. The three negative pulses to $-1,-2,-3$ respectively act as identity, clear $A$, and clear both. Thus the labels, including the fixed baseline, remain separated.

At each fixed $h$ a two-switch autonomous realization uses
$$
\Delta=h+2,\qquad L_A=-1.5,\quad L_B=-2.5,\qquad U_A=h+0.5,\quad U_B=h-0.5.
$$
Two is the pointwise minimum by storage. For a common two-switch device, all four cube vertices are encoded and stable at zero. Positive pulses only add on the outward leg, and negative pulses only delete on theirs. Strong set-both and clear-both identify the full and empty configurations. The two intermediate code labels identify the coordinate roles. For the edge from $01$ to $11$, positive identity on $A$ at amplitude five and activation by six give $U_A>5$. Clearing only $A$ at $-2$ but not $-1$ gives $-L_A>1$ on that edge. Its span exceeds six. For the edge from $00$ to $01$, setting $B$ already at amplitude one gives $U_B<1$. Clearing $B$ at $-3$ gives $-L_B<3$ on that edge. Its span is below four. A common span is impossible.

Three switches suffice uniformly. Use an autonomous $A$ switch with $(L,U)=(-1.5,5.5)$ and common span seven. Encode $B=0$ as the complementary doublet $(r,s)=10$ and $B=1$ as $01$. Use upper thresholds
$$
U_r(0)=-1.75,\quad U_r(1)=7.3,\qquad U_s(0)=4.5,\quad U_s(1)=0.6 .
$$
The setting process turns on $s$ at $0.6$ and turns off $r$ on the return at $0.3$. Clearing turns off $s$ at $-2.5$ and turns on $r$ on the return at $-1.75$. All three-switch states on the prescribed paths have strict margins. At most two switches flip on any one leg. This gives an exact robust switch minimum of three, even though every individual minimum is two.

As a smaller precision calculation, hold the first positive label at nominal value three with collar $[3-r,3+r]$. For two switches that shared positive label requires a span larger than $(3+r)+1$ for the $A$ edge and smaller than $(3-r)+3$ for the $B$ edge. Thus $r<1$ is necessary. It is sufficient with span five, $-L_A$ just above one, and $-L_B$ just below three, chosen so their uppers fall strictly on the required sides of the collar. The exact supremal two-switch radius is one and is excluded by the endpoint strictness.

## Time and reproducibility

The quasistatic rule specifies configurations at drive values. Its hypotheses contain no slew-rate limit or microscopic switch time. For a valid time-parametrized input $h(t)$, replacing it by $h(t/\lambda)$, with any positive factor $\lambda$, leaves all event levels, margins and resource counts unchanged while multiplying its duration by $\lambda$. Thus a physical computation-time bound cannot follow in this model, even with a positive input margin. Algorithmic runtime is separate. The oracle avoids exponential corner duplication, but hardware, path and polynomial-support enumeration can remain expensive. Pointwise solver runtime checks

Run the robust oracle on a JSON file with ordered "intervals", zero-based label-index "waveforms", and the usual source-by-command "table". Values can be integer drives or exact rational strings. The flags --switches, --flips, --degree and --terms have the same meanings as in the pointwise oracle. An optional --max-systems limit can return an inconclusive result.

~~~sh
python3 robust_inputs.py robust_input_example.json --degree 0 --flips 1
python3 robust_inputs_checks.py
~~~

The checks include exact one-switch interval synthesis, exact two-switch rejection of the precision gap, a three-switch common witness, strict rejection at the limiting radius, and a guarded pairwise realization through highly nonuniform signed intervals and repeated labels. The returned witnesses were replayed at selected endpoint assignments, including independently varied occurrences. The general validity comes from the extreme-inequality proof. Verifier · Replay
