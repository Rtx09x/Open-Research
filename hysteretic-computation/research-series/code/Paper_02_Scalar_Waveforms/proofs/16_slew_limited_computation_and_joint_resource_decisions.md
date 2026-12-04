# Slew-limited computation and joint resource decisions

This theorem adds a specified controller and clock to the strict, aligned, common-span model. One freely designed device implements every transition from every encoded state. The fields, thresholds and couplings are ideal. The precision cost below belongs to the **controller's commanded levels**. It does not count coefficient bit lengths, analog measurement accuracy or fabrication tolerances. See the input-precision theorem and the independent clock audit.

## Controller and clock

An ordered alphabet of \(q\) positive commands has a distinct increasing peak for each symbol. Each goes from zero to its peak and back. The strongest peak is normalized to one. At bit budget \(b\), the allowed positive levels are \(j/2^b\), \(1\le j\le2^b\). Zero is the separate rest level, so one positive command is possible with zero selection bits. An alternative provision accepts a finite list of prescribed signed waveforms with rational reversal levels, finitely many measured monotone legs, and common baseline zero. Prescribed waves must pass the compatibility criterion.

Fix rational \(v>0\) in field units per unit time and \(\tau>0\) in time units. The controller travels at speed at most \(v\). It holds the field for at least \(\tau\) after each strict switching event, including the last, without overlapping another event or a ramp. The ideal post-event state is stable. A fastest allowed execution travels at \(v\) between events and holds exactly \(\tau\) at each event. Thus the attained time on command \(s\) from state \(i\) is
\[
 t_{is}=\operatorname{var}(H_s)/v+\tau f_{is},
\]
where \(f_{is}\) counts all flips of that whole command. For a single peak the variation is \(2H_s\). This defines a serial controller contract. Without a speed or delay law, quasistatic hysterons allow arbitrary time reparameterization and cannot predict a duration in seconds.

The resources are switch count \(n\), maximum flips on a measured leg \(B\), maximum interaction degree \(r\), number of interaction terms \(h\), controller bits \(b\), and worst duration \(T=\max_{i,s}t_{is}\). An optimum in one resource may require a compromise in another. The framework tests joint upper caps.

## Fixed-waveform and finite-precision optimization

Given exact fixed waves, a deadline \(L\) is exactly equivalent to one integer budget per command,
\[
 f_{is}\le e_s=\left\lfloor\frac{L-\operatorname{var}(H_s)/v}{\tau}\right\rfloor
 \quad\text{for every }i .
\]
Any negative budget rejects. Each qualifying design has at most \(m\sum_s e_s\) distinct switches that act on the specified runs from \(m\) states. The frozen-coordinate reduction retains at most \(2(2^c-2)\) more switches for \(c\) weak logical components. It preserves encodings, the trace on retained coordinates, and upper counts on interaction degree and terms. This finite switch ceiling applies even if the named resources omit hardware. Earlier compiler ceilings for a four-coordinate objective need not respect a deadline. Compression proof

Without a preset deadline, first test the original resource caps. A witness supplies a finite time ceiling \(U\). Every potentially better worst time is a member of the finite set \(\{\operatorname{var}(H_s)/v+j\tau: s\text{ a command},\ 0\le j\le\lfloor(U-\operatorname{var}(H_s)/v)/\tau\rfloor\}\). Exact deadline tests find the least achievable value. At that time ceiling, an increasing search on switch count gives a fastest design with minimum hardware among all fastest designs. At fixed digital precision there are only finitely many command level assignments, and testing all of them proves the global result across their union. The numerical size of each finite search is input dependent.

## A finite description even when precision is unbounded

Here the controller designs the ordered positive input heights. Take \(b_0=\lceil\log_2 q\rceil\). Choose \(q\) strictly increasing ticks ending at \(2^{b_0}\) and use the prescribed-level pairwise construction for this alphabet. The distinct single-peak crossing words leave their endpoints free to realize the specified table. This yields a computable reference design with resources \((n_0,B_0,r_0,h_0,b_0,T_0)\) and \(r_0\le1\). Write \(L=2q\) for the total number of nonconstant measured legs over the command list, and set \(Z=2(2^c-2)\). A sufficient hardware cutoff is
\[
 N_*=\max\{n_0,\,(m+2)h_0+m-1,\,m L\max(B_0,\lfloor T_0/\tau\rfloor)+Z\}.
\]
Indeed, for any device above that cutoff, the reference either meets or improves all six of its counts or the device must have fewer terms, smaller per-leg activity, or shorter running time than the reference. A degree-zero device has no terms. All devices require at least \(b_0\) bits. Fewer terms permit the existing term-wise compression, which preserves thresholds and event levels along the surviving trace. Lower activity permits the frozen-coordinate compression. Shorter duration bounds the number of events on each leg by \(\lfloor T_0/\tau\rfloor\) and allows that same compression. Deleting flips can only save settling time. These comparisons preserve the original output table, the upper resource caps and the permitted precision.

The finite cutoff bounds the encodings, permitted supports and possible ordered traces. For each such discrete choice the strict threshold comparisons and encoding stability constraints are rational linear inequalities on the coefficients, common width and input levels. Total time is the maximum of explicitly known affine functions of the heights on each trace type. Projecting the coefficients gives finitely many rational polyhedral descriptions with open or closed facets. To test a cap of \(h\) one allows all supports of size at most \(h\); coefficients declared exactly nonzero can instead be split into their two open signs. Enumerating types and removing domination describes the complete joint tradeoff, including any infinite sequence indexed by digital precision.

For an exact rational deadline and no prescribed bit cap, one must determine whether each allowed polyhedron contains a vector of dyadic **heights**. Split it into the relative interiors of its rational faces, retaining those consistent with all strict inequalities. For a nonempty retained face with affine hull \(Ax=d\), clear denominators. The Smith normal form decides whether its integer equations have a solution over \(\mathbb Z[1/2]\). On an affine hull with one dyadic point, dyadic combinations of an integer spanning set for the nullspace are dense. Every relatively open nonempty face in such a hull contains a dyadic point. Hence deadline feasibility remains decidable. When a feasible point exists, increasing grid resolution eventually recovers an exact rational witness. Project only continuous device coefficients before this test. Retaining height equalities matters, since an isolated height of one third cannot be selected by a finite dyadic controller.

For continuous time minimization with unbounded bit depth, compute the rational infimum of \(T\) on each retained face with dyadically accessible affine hull and minimize over the finite set of types. This works because the maximum of the trace durations is continuous. A separate exact feasibility test at that value decides attainment. At a finite bit cap the minimum is attained whenever feasible. At unbounded precision, a 32-state reset/identity machine gives an explicit nonattainment example with a seven-switch cap. Its exact best time is \(6+2^{1-b}\) at every input precision \(b\ge1\). Full lower proof and physical construction · Independent audit and eight-switch attainment The theory distinguishes these two outcomes even under an unbounded-bit query.

## Running and checking a design

The implementation uses Python 3.10 or newer. It treats rational numbers as exact integers or strings. The two calls below respectively design the pulse heights and use the exact waveforms in an input file.

~~~sh
python clocked_oracle.py oracle_example_swap.json --bits 0 --slew 1 --settle 1
python clocked_oracle.py oracle_example_swap.json --fixed --slew 1 --settle 1 --deadline 5
~~~

Both give a three-switch swap with a worst time of five units. For each direction of the swap the rising peak contains the union of the two baselines. The peaks are distinct because the same peak and falling input would give the same output. At least one therefore strictly contains that union. Since the baselines differ, that pulse has at least three events in total. The three-switch witness uses three in each direction, and the unit-height pulse contributes two travel units. In general its optimum is \(2/v+3\tau\). The example is one physical machine under the specified clock. It does not measure a manufactured switch's speed.

The executable solver covers fixed rational signed waveforms and bounded digital grids. The independent controls reconstruct times from physical witness traces, test exact deadlines and include a signed multileg command. The unbounded-bit polyhedral result above is a mathematical decision procedure. The supplied command-line solver implements the finite-grid and fixed-waveform cases.
