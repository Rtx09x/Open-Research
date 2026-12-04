# An exact state-separating pair cover

Consider the strict common-span model at zero interactions. Given prescribed rational signed waveforms and a logical transition table, this solver returns the exact minimum number of independent switches, a rational device attaining it, and a checkable lower-bound proof. It also certifies infeasibility at every switch count.

The earlier Möbius rule counts encodings and can impose activity caps. The solver here minimizes switches with activity unrestricted. It searches one-coordinate profiles and residual sets of pairs without enumerating full encodings or iterating over the partition lattice.

## Reduction

Removing a coordinate that is constant on the logical baselines preserves every prescribed output and all distances between distinct baselines. A remaining coordinate has \(L<0<U\), and \(U-L=\Delta\) for the same positive span \(\Delta\) on every coordinate. The earlier rule supplies the finite threshold types. Sample each open span interval cut out by positive differences of measured levels. At a sample, cut \((0,\Delta)\) at all measured levels \(h\) and translated levels \(h+\Delta\). Inside one open cell each command acts on a coordinate as HOLD, SET, or RESET. Strict margins allow all threshold and span cut equalities to be perturbed away while keeping the measured traces.

For a fixed cell, a compatible coordinate is a Boolean function \(x\) on the logical labels. HOLD on command \(f\) gives equalities \(x(i)=x(f(i))\). SET or RESET forces \(x\) on the image of \(f\) to one or zero. Close the HOLD equalities, then apply all forces. Contradictory cells yield no coordinates. In each surviving family, every free class can choose its bit independently. Forced classes of the same value can be treated as one label.

For a coordinate \(x\), form the set \(C_x=\{\{i,j\}:x(i)\ne x(j)\}\). A collection of coordinates is an injective logical encoding exactly when its sets cover every distinct pair. These coordinates respond independently and all come from cells at the same span. Selecting distinct rational upper thresholds within those cells makes all used upper thresholds distinct. The common span also makes all lower thresholds distinct. Every aligned winner is then unique and each event keeps the other switches stable. Conversely each realizing device supplies such a cover at some span sample. The minimum is thus the smallest set-cover optimum over the sampled spans.

Two checks avoid even enumerating the individual coordinate columns in many cases.

- Two labels have a separating column at a span exactly when their family labels differ in at least one family. If they have the same family signature, that pair certifies infeasibility at the span.
- A single family whose labels are all distinct attains the universal storage bound \(\lceil\log_2 m\rceil\). Pick distinct words of that width for its classes, reserving all zeros or all ones where forced. All columns of the resulting code belong to the family.

The first check alone decides autonomous realizability in polynomial time. There are quadratically many sampled spans in the number of distinct measured levels, linearly many cells per span, and each cell's coordinate family follows from equality closure. A span with distinct family signatures is realizable. Greedily separate one unresolved pair at a time using the free labels of a family that distinguishes it. Each coordinate increases the number of distinct encoded words, so this gives a polynomial construction on at most \(m-1\) switches.

The remaining cases use exact memoized pair covering. To disprove that \(k\) further switches suffice for a residual set of unresolved pairs, pick one residual pair. The proof covers every possible one-coordinate cut through that pair, then requires a child proof with one fewer switch. Once selected coordinates induce equality blocks, each unresolved pair belongs to a clique of labels with equal projected codes. If one such block has more than \(2^k\) labels, storage alone closes the branch. The certificate checker reconstructs the finite geometric types and verifies this branching proof without running the minimum search. Its upper witness is checked by the independent physical replayer.

## A common-span obstruction

Use four states \((s,t)\) with one positive and one negative excursion. The \(+a\) pulse sets \(t=1\) and the \(-b\) pulse resets \(t=0\), while both preserve \(s\). Here \(a,b>0\). A coordinate assigned SET/HOLD is forced to one everywhere. A HOLD/RESET coordinate is forced to zero everywhere. A SET/RESET coordinate represents \(t\), and a HOLD/HOLD coordinate can distinguish the two values of \(s\). Both kinds are required. SET/RESET needs \(\Delta<a+b\) and HOLD/HOLD needs \(\Delta>a+b\). There is no autonomous realization with a common span. Combining coordinate options from different spans would incorrectly accept.

## Run and verify

Run these commands from this directory with Python 3.10 or newer.

```sh
python3 independent_cover.py example_two_stage.json > result.json
python3 verify_cover.py example_two_stage.json result.json
python3 cover_checks.py
```

The two-stage example requires three switches on four logical states. The lower proof has four branch nodes across its sampled spans. The controls also check all 772 tables in three small signed waveform families against exhaustive numeric devices, reject a proof with a missing child, and solve the 64-state single reset in six switches through the storage shortcut. A local six-state reset run took about 0.3 ms for the solver and proof checker, compared with 33 ms for the prior Möbius count at the first feasible width. The count computes extra information. Cases that reach exact pair covering can still require exponentially many one-coordinate options or proof nodes.
