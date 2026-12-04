# Exact switch minimum for ordered command tables

Let \(F=(f_s(i))\) specify the output of each of \(q\ge1\) ordered scalar pulses on \(m\ge1\) states. A pulse starts at zero, rises to its chosen height, and returns to zero. Encodings are injective sets of physical switches. A rise adds switches and a fall deletes them. At any choice the smallest upward threshold or largest downward threshold wins uniquely. Baselines and peaks have strict margins. In **strict-event** mode every event is separated from the next one. In **aligned-avalanche** mode further switches can flip in the same direction at the current field after a threshold changes. Heuristics, feedback between pulses, and variable device parameters are unnecessary.

For arbitrary fixed threshold tables, the minimum number of switches equals the minimum size of a separating family of subsets in the finite construction below. Its entire physical feasibility condition is an acyclicity test. The formula takes the whole transition table as input. It applies to fixed points, transient states, permutations and multiple commands. It also decides feasibility with finite rise and fall budgets. The search can be exponential. For directed pairwise thresholds the affine theorem supplies the corresponding positive-circuit test, an integer parameter bound and a universal pairwise construction.

## The finite invariant

Form one abstract rising chain for each source. Mark \(q\) nondecreasing prefix lengths on that chain, including its last vertex. From each mark attach a falling chain ending at the baseline vertex named by \(f_s(i)\). Chain lengths are unknown finite integers, and a chain can have zero edges. Identify repeated occurrences of physical configurations by taking all equivalence relations on the resulting abstract vertices, keeping the \(m\) baselines distinct. The resulting directed edges each carry their rise or fall designation. Orient each rising edge along its traversal and each falling edge *opposite* its traversal; every oriented edge points from smaller to larger switch sets.

For a given quotient graph \(G\) let \(\mathcal U(G)\) be all upward-closed vertex subsets for that orientation. Choose an indexed family \(\mathcal B\) of members of \(\mathcal U(G)\) satisfying the following discrete conditions.

1. For every oriented edge \(v\to w\), exactly one member contains \(w\) and omits \(v\).
2. Each pair of distinct vertices is separated by at least one member containing exactly one of them.
3. Give vertex \(v\) the coordinate set \(E_v=\{B\in\mathcal B:v\in B\}\). Build the threshold comparison graph below on these sets. It must be acyclic.

Then the exact minimum is
\[
 n_{\min}^{\mathrm{table}}(F;A,D)=
 \min_{G,\mathcal B}\ |\mathcal B|,
\]
where the chains respect the per-trace activity caps \(A_{is},D_{is}\), and an empty feasible family of candidates gives infinity. In the uncapped version omit the activity conditions and use the finite limits below.

Each chosen subset has a physical meaning. It identifies every visited configuration in which one particular switch is on. Conversely a physical switch determines exactly such an upward-closed subset. A pattern crossing any traversed edge has multiplicity at most one, by condition 1. Patterns constant along all traversed edges can distinguish different components. The indexed family permits two copies of such a pattern because they can keep each other stable. If three or more switches have that same frozen pattern, retain two, copy its value into each removed input when defining thresholds for the remaining switches, and make each retained twin stay fixed in response to the other. An off twin can be given an upper threshold above the highest command and an on twin a lower threshold below zero using the original common span. Thus two copies suffice. A column constant on every visited state can be absorbed into the other thresholds and removed. These observations bound the multiplicities before the search. The acyclicity condition uses every potential competitor at a visited state, including untraversed edges whose endpoints are both visited.

## The threshold comparison graph

Thresholds have the form \(U_e=L_e+\Delta\), one shared positive span for every edge of the Boolean cube. An edge \(e=(S,S\cup\{j\})\) is keyed by its off environment and bit. Include every edge incident on any visited state. Make a comparison vertex for each \(L_e\), one for the baseline level \(Z=0\), and vertices \(P_s=H_s-\Delta\) for the translated pulse heights. Draw \(a\to b\) whenever \(a<b\) is required.

- Order \(P_1<\cdots<P_q\). At every baseline put \(L_f<Z\) for every edge that could delete a currently occupied bit.
- At every rising state put the selected edge below every other available addition edge. Put each rising edge on command \(s\) below \(P_s\). At the actual command peak put every further available addition edge above \(P_s\).
- At every falling state put the selected edge above every other available deletion edge. Put every selected falling edge above \(Z\). The endpoint is the required stable baseline.
- In strict-event mode add increasing inequalities between consecutive rising-edge levels and decreasing inequalities between consecutive falling-edge levels. Aligned-avalanche mode omits these chronology inequalities.

**Necessity.** Subtracting the common span from all upper-threshold comparisons gives exactly the rising inequalities. Each addition before a strictly stable peak has upper threshold below that height. Every deletion before returning to a strictly stable baseline has positive lower threshold. The physical winner comparisons and strict-event timing give the remaining edges. We use events in the interiors of their pulse legs. Under a convention permitting a switch exactly at the command height, strict stability after settling gives a positive margin to the next event, so the freely chosen height can be raised slightly while preserving all rows. A sufficiently small common upward translation of thresholds and heights also moves a zero-triggered deletion into the interior without changing any stable zero endpoint. These adjustments apply to finitely many strict operating comparisons. An actual set of real levels therefore forbids directed cycles.

**Sufficiency and a physical realization.** Assign distinct integer ranks to all comparison vertices by a topological ordering, translated so \(Z=0\). Let \(M\) bound their absolute values and take \(\Delta=3M+2\). Use \(L_e\) equal to its rank and \(H_s=\Delta+P_s\). Choose rank zero on unused cube edges. All upper thresholds and all peaks now lie above *every* lower threshold and above zero. The baseline is stable. Along a rise the prescribed minimum is the next event, or an immediate continuation when the field already passed it. Each such threshold lies below the peak and the post-peak additions lie above the peak. On a fall the prescribed maximum wins, either after lowering the field or as an immediate continuation, and each chosen threshold lies above zero. The uncommanded opposite-direction events cannot occur because the two ranges of field levels are separated. Before the first falling event the peak remains stable against additions. At its endpoint the correct baseline is stable. Strict chronology removes the immediate continuations when it is imposed. These checks determine every output of every command and hence all finite input sequences. With at most \(h\) comparison symbols, ranks of magnitude at most \(h\) suffice and all absolute thresholds and heights are at most \(4h+2\).

If thresholds can have independent positive spans \(U_e-L_e\) at different environments, give every cube edge two comparison symbols. Use one on all rising constraints, the other on falling constraints. Shift all rising levels and peaks upward at the end by \(3M+2\). This enforces every positive span and proves the independent-span variant by the same argument. A preassigned set of numerical pulse heights or a bound on span or energy would impose additional constraints.

## Finiteness without assuming a physical dimension

For the uncapped minimum at \(m\ge2\), \(N=\min\{m(q+2),\,2\lceil\log_2m\rceil+q+1\}\) suffices by the pairwise construction and the two-register construction. The latter gives the tight worst-case growth order \(\Theta(q+\log m)\) for unrestricted threshold tables. Monotone paths in a minimum device therefore have length at most \(N\) on either leg. Enumerate only abstract chains of at most \(N\) events and indexed families of at most \(N\) columns. For the trivial one-state constant table zero switches suffice if an empty device is allowed.

For a specified array of finite caps, let \(c\) be the number of weak components of the logical transition graph with arcs \(i\to f_s(i)\). Write \(b(1)=0\) and \(b(c)=1+\lceil\log_2 c\rceil\) for \(c>1\). Any feasible threshold-table device has a realization, with exactly the same commanded event counts, on at most
\[
  N_{\rm cap}=\sum_i A_{iq}+\sum_{i,s}D_{is}+b(c)
\]
switches. Retain the union of all switches that ever flip. The longest rise from a source contains all its shorter rises. The displayed sums bound the resulting number of active coordinates. All other original bits were unchanged on every prescribed path and thus constant on each weak component, though their patterns can distinguish components. Replace those patterns by \(c\) binary labels of even parity on \(b(c)\) bits. They have pairwise Hamming distance at least two. Given the other label bits, each label bit's value is uniquely determined on all the chosen labels. Set its upper threshold above the largest height whenever it must stay off, or its lower threshold below zero when it must stay on, using the original positive span. The two requirements never address the same environment. For each retained active switch, the new label determines all original frozen bits, so its old threshold table can be copied on the relevant environments. Unvisited entries can be completed freely. This preserves injectivity and proves the cap. If the transition graph is strongly connected, every switch that falls on some arc also rises somewhere on a directed return path. In that case the total number of active switches is already bounded by \(\sum_i A_{iq}\).

Together these bounds make both the set-family formula and the direct cube algorithm finite, independently of the unknown optimum. Where rise and fall caps are symmetric and freely optimized, the exact minimum activity is the least feasible cap using this same invariant. The preceding \(R\) versus \(R+1\) result reduces that decision to one feasibility test at \(R\). For pairwise thresholds a component-specific affine bias can instead be represented by a locked pair of bits for each nondefault component. Pairwise completeness and integer alternatives

## Replay and scope

The reference solver uses direct cube enumeration, equivalent to enumerating the possible coordinate families. It returns a minimal switch count, a design with integer thresholds, and an exact event simulation, or an exhaustive infeasibility verdict for the given finite caps. The examples use Python 3.10 or later. The optional search limit gives a bounded verdict if it stops below the mathematical ceiling. This implementation accepts uniform activity caps; the theorem allows them to vary by source and command by filtering individual chain lengths.

~~~sh
python order_search.py '[[1,0],[0,1]]' --rise 3 --fall 3 --out example.json
python check_order_search.py
python pairwise_compiler.py
~~~

For the two-state machine whose short pulse swaps and long pulse fixes the states, the solver finds four switches under the three-flip cap. The integer witness runs through the independent event simulator. The tests also exercise unconstrained hardware, infeasible activity budgets, both timing conventions and both span models.

The repository already included exact geometric and finite-synthesis results for its one-pulse, one-flip setting. The ordered arbitrary-table formula above extends the encodings, per-leg activity and number of commands, explicitly eliminates the real threshold variables and bounds the physical dimension for infeasible as well as feasible finite-budget programs. The pairwise construction gives a second all-size realization route. This characterizes modeled switches and flips; no fabrication or energy cost is modeled. [Rudra's public physical-computing baseline](https://github.com/Rtx09x/Open-Research/tree/5b1144efe553072e6e999f85fd45a16d153b1b71/applied-physics/hysteretic-state-machines)
