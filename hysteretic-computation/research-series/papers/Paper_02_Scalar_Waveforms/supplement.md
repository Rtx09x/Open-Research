# Technical Supplement

## Programming Hysteretic Matter with Scalar Waveforms: Realizability and Resource Frontiers

Rudra Tiwari

University of Delhi, New Delhi, India

This supplement supplies the detailed mathematical constructions, proofs, and resource calculations for the manuscript. Units retain their own local equation and proposition labels. Switching budgets, allowed interactions, and driving contracts are stated before use; results are transferred between models only when the required hypotheses are preserved. The Scientific Companion contains the executable implementations and exact certificates.

# Unit 1. Exact switch minimum for ordered command tables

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


# Unit 2. Pairwise synthesis and exact finite feasibility

Any finite table of $q$ ordered pulse commands on $m$ logical states can be realized with $m(q+2)$ switches, one common positive span, and strictly separated one-bit events. Command $s$ uses at most $2s+1$ additions and the same number of deletions. A finite search gives the exact minimum switch count, both without a flip cap and with arbitrary finite per-trace addition and deletion caps. The bounds and algorithm below also apply to noninvertible maps.

## Model

An encoding is an injection $C$ from logical states into subsets of the $n$ physical bits. The table entry $f_s(i)$ is the requested output starting from $C(i)$ under a pulse from zero to $H_s$ and back, with $0<H_1<\cdots<H_q$. The pulse heights are design parameters. For a physical bit $j$ at configuration $S$, the falling and rising thresholds are
$$
 \ell_j(S)=a_j+\sum_{k\in S\setminus\{j\}}J_{jk},
 \qquad u_j(S)=\ell_j(S)+\Delta,\qquad\Delta>0.
$$
The couplings $J_{jk}$ are directed and may have either sign. Stability at drive $h$ means $\ell_j(S)<h$ for every occupied bit and $h<u_j(S)$ for every unoccupied bit. All baselines and peaks are strictly stable, each event is a unique threshold crossing in the appropriate direction, and the post-event state is strictly stable at that same drive. Rising events only add bits and falling events only delete bits. Concatenated commands follow from the baseline property.

## Exact test for a fixed number of switches

For each injection $C$, enumerate one rising path for each source from baseline to its highest-command peak. This is an ordered list of distinct absent bits. Specify where each shorter command stops, using nondecreasing cuts along that same rising path. From each peak enumerate a sequence of deletions ending exactly at the requested code. Include the empty path when its endpoints agree. Discard any path tuple that violates the prescribed flip caps. Monotonicity bounds every leg by $n$ events, so there are finitely many such tuples.

For each surviving tuple put all $n^2$ affine coefficients, $\Delta$, and the $q$ heights in a vector $\theta$. Every comparison below is one homogeneous strict linear inequality. A comparison of the form $x>y$ contributes the coefficient vector of $x-y$.

| Location | Required rows |
| --- | --- |
| Global parameters | $\Delta>0$, $H_1>0$, and $H_{s+1}>H_s$ |
| Baselines | Strict stability at zero |
| Rise $S\to S+j$ | Put $h=u_j(S)$. Require the previous rising level $<h<H_s$, taking the first previous level to be zero. Require $h<u_k(S)$ for every other unoccupied bit $k$. Require strict stability of $S+j$ at $h$. |
| Peak | Strict stability of the peak configuration at $H_s$ |
| Fall $S\to S-j$ | Put $h=\ell_j(S)$. Require $0<h<$ the previous falling level, taking the first previous level to be $H_s$. Require $\ell_k(S)<h$ for every other occupied bit $k$. Require strict stability of $S-j$ at $h$. |
| Terminal state | Strict stability of the output code at zero |

These conditions are necessary for the prescribed trace. For sufficiency, the range of drives over which a configuration is stable is the interval between the maximum occupied lower threshold and the minimum unoccupied upper threshold. The required winner is the first endpoint reached on that leg, and the post-event rows make the resulting configuration strictly stable there. Induction follows the full trajectory. The peak and final rows close the intervals with no remaining events, including empty legs. Thus the path tuple is feasible exactly when its matrix $A$ satisfies $A\theta>0$.

All row entries are in $\{-1,0,1\}$ and each row has at most $2n+1$ nonzero entries for $n\geq1$. Each threshold uses at most $n$ lower-branch coefficients and a possible span term. If two upper thresholds are compared, the span cancels. For the trivial empty-bit device one can test its single possible code directly.

### Obstructions and bounded integer witnesses

Write $r=\operatorname{rank} A$. By the strict alternative, a path tuple is infeasible exactly when there is a nonzero $\lambda\geq0$ with $A^\mathsf{T}\lambda=0$. Equivalently, the convex hull of the row vectors contains the origin. In one direction, a nonnegative dependence gives a contradiction after taking the same combination of the strict inequalities. In the other, the closest point $v$ of the row hull to the origin, when nonzero, has $r_i\cdot v\geq\|v\|_2^2>0$ for every row $r_i$.

Take an infeasible tuple's obstruction with inclusion-minimal support of size $k$. Its supported rows have rank $k-1$. If the kernel on those rows had dimension at least two, one could perturb the strictly positive coefficient vector in a direction independent of it, preserving the relation, until the first coefficient reached zero. The resulting nonzero nonnegative relation would have smaller support. Thus $k\leq r+1$. Choose $k-1$ independent columns on those rows. Signed maximal minors of the resulting $k$ by $k-1$ matrix give a nonzero kernel vector proportional to the minimal positive relation. Make its sign positive. This gives a positive integer circuit certificate with coefficient magnitudes at most $(2n+1)^{(k-1)/2}$ by the determinant row-norm bound. For a zero row, take its coefficient to be one.

If $A\theta>0$ is feasible, rescale to $A\theta\geq\mathbf1$. Choose $r$ independent columns spanning the column space and set the other coordinates to zero. The reduced system $Bz\geq\mathbf1$ remains feasible and $B$ has full column rank. Starting at a feasible point, if the tight rows have rank below $r$, move on a line orthogonal to the tight rows in a direction that decreases some nontight row. Such a direction exists by full column rank, possibly after changing its sign. Stop at the first new tight row, increasing tight rank. At most $r$ iterations produce an invertible $r$ by $r$ tight subsystem $Mz=\mathbf1$. By Cramer's rule, multiplying by the positive integer $|\det M|$ gives integer parameters. The magnitude of each parameter is at most the determinant bound on a matrix obtained by replacing one column of $M$ by ones, hence at most $(2n+2)^{r/2}$. The final inequality margin is at least one. This also bounds all physical lower and upper threshold magnitudes by $(n+1)(2n+2)^{r/2}$. Thus the exact search for fixed $n$ can use linear feasibility or a box of explicitly bounded integers. A negative instance admits a finite certificate that lists one positive circuit per candidate path tuple.

## Universal pairwise construction

Use $m$ data bits $D_j$, $m$ row tags $F_i$, and one stage marker $M_{ik}$ for each source $i$ and command index $k$. Indices $i,j$ start at one. Encode $i$ by the singleton $\{D_i\}$. Put
$$
 B=m+q+1,\qquad K=q(6B+m+1)+1,\qquad
 \Delta=4K+20B,\qquad H_s=\Delta+2s+1/2.
$$
In source row $i$ let $S_{ik}=\{i,f_1(i),\ldots,f_k(i)\}$ denote the data labels seen through stage $k$, for $k=0,\ldots,q$. Define the intended data lower thresholds at that stage:
$$
 w_{ikj}=\begin{cases}
 -1,& k\geq1\ \text{and}\ j=f_k(i),\\
 2k+1,& k<q,\ j=f_{k+1}(i),\ j\notin S_{ik},\\
 6B+j,& \text{otherwise}.
 \end{cases}
$$
The two exceptional cases cannot coincide. In the expressions below a bit symbol in a sum denotes its zero or one value. Set
$$
\begin{aligned}
 \ell_{D_j}
  &=-K+\sum_i (K+w_{i0j})F_i
          +\sum_{i,k=1}^q (w_{ikj}-w_{i,k-1,j})M_{ik},\\
 \ell_{F_i}
  &=-K-2-D_i+(K+3+4B)M_{i1}
          +(K+3+2B)\sum_{\ell\ne i}F_\ell,\\
 \ell_{M_{ik}}
  &=2B+k+[2k-(2B+k)]F_i.
\end{aligned}
$$
The double sum in the first line runs over all sources $i$ and $1\leq k\leq q$. Each formula uses only other bits. Add the common span $\Delta$ for every upper branch.

**Rise.** At singleton $D_i$, its own tag has lower threshold $-K-3$, all other tags $-K-2$, and all other data bits $-K$. Markers without their tags have lower threshold $2B+k>2q+1/2$. The first addition is therefore $F_i$ at $\Delta-K-3>7B$. Other tags now have lower threshold at least $2B$, putting their upper branch above all peaks. Only row $i$'s markers are gated down to lower thresholds $2k$.

When $F_i$ and a prefix of $k$ markers are occupied, the data contributions telescope to $w_{ikj}$. The next marker has upper threshold $\Delta+2(k+1)$. If the next target has never been on, its data bit first adds at $\Delta+2k+1$. Every other inactive data bit has lower threshold $6B+j$ and stays off. The current target with lower threshold $-1$ is already occupied. When the next marker turns on, the same logic continues. Every occupied lower threshold along the rise is below $7B$, so each post-event state is strictly stable and each peak precedes the next event. At peak $H_s$, the occupied bits are precisely the stage-$s$ data set $S_{is}$, the tag $F_i$, and the first $s$ markers.

**Descent.** With the tag and marker prefix still present, the target's lower threshold is $-1$, and every occupied nontarget data bit has lower threshold $6B+j$. All nontarget data bits therefore delete first, in decreasing $j$, at levels strictly above any tag or marker lower threshold. The tag's lower threshold stays in $\{4B,4B+1\}$ according to whether source data $D_i$ is still on. The markers' lower thresholds during these deletions are $2k$.

Once only the target data bit remains, the tag deletes at $4B$ or $4B+1$. The active markers' lower thresholds jump to $2B+k<3B$, and they then delete in decreasing $k$. After tag deletion the surviving data bit's lower threshold is at most $-K+q(6B+m+1)=-1$ under any subset of the remaining markers. This prevents a surprise deletion at cleanup. Until the first falling event, the peak's inactive uppers remain above its drive. After that event the drive is below $7B$. Every inactive upper on the remaining trace is at least $\Delta-2K-3>7B$: each remaining marker contribution to a data row has absolute value at most $6B+m+1$, tag lower thresholds are at least $-K-3$, and marker lower thresholds are positive. Hence there are no rising instabilities during descent. These inequalities show strict stability immediately after every deletion and at the final singleton.

The first $s$ stages have one tag addition, $s$ marker additions, and one data addition for each distinct nonsource target through stage $s$. Since the endpoint and source have equal Hamming weight, both legs have exactly
$$
 1+s+\big|\{f_1(i),\ldots,f_s(i)\}\setminus\{i\}\big|\ \leq\ 2s+1
$$
flips. Double every parameter for integral heights and strict integer slack. The all-size proof is supplemented by exact signed-event replay on 1,022 tables. Compiler and replay · Replay result

## Termination with switch and flip budgets

With no prescribed activity limits, search the finite range $\lceil\log_2 m\rceil\leq n\leq m(q+2)$. The same upper bound applies whenever the compiler's per-trace counts fit the requested caps. With a fixed switch limit, the path search is finite irrespective of which flip limits are present.

Suppose instead that all per-trace addition and deletion caps $A_{is},D_{is}$ are finite. Let $c$ be the number of weakly connected components of the directed logical graph whose arcs are $(i,f_s(i))$. Any feasible device can be replaced by one using at most
$$
 N_{\mathrm{cap}}=\sum_i A_{iq}+\sum_{i,s}D_{is}+2(c-1)
$$
bits with exactly the same commanded flip counts. To see this, retain every bit that ever flips in a commanded trace. The longest rise from each source covers all its rising flips, so the union of flipped bits has size at most the first two terms. An original bit retained in this way keeps its original active-to-active couplings. Each discarded bit is unchanged on every trace and therefore constant on each weak component of the logical graph. Its influence on any retained threshold becomes part of a component-specific bias offset.

Use no bits to mark one default component and two new bits $P_c,Q_c$ for every other component, both occupied exactly on that component. Each marker inhibits the other according to
$$
 \ell_{P_c}=H_q+1-(H_q+2)x_{Q_c},\qquad
 \ell_{Q_c}=H_q+1-(H_q+2)x_{P_c}.
$$
Both lower thresholds are $-1$ when the pair is on and $H_q+1$ when off, so the pair is frozen at all pulse heights using the original $\Delta$. In an active threshold absorb the original default-component offset into the bias and couple $P_c$ with the difference of its component's offset from the default. The original active thresholds and traces remain identical. Within a component originally distinct codes must already differ in a retained bit. Across components the new pairs distinguish them. This proves the finite cap and makes infeasibility as well as the minimum switch count decidable under finite caps.

For partially unspecified activity limits, the Hamming-weight identity $u-d=|C(f_s(i))|-|C(i)|$ sometimes converts missing limits into finite ones. For instance, if additions are capped on all arcs of a strongly connected transition graph, append a directed return path to any arc. The total weight change around that cycle is zero, so the total addition cap on the cycle bounds that arc's deletions. The same argument exchanges the roles of the legs. A switch limit, a fitting universal witness, or such conversion suffices for finite termination. An arbitrary combination of unbounded switch count and partially finite activity limits on a non-strongly-connected graph is outside the termination bound proved here.


# Unit 3. Finite resource frontiers for ordered pulses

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


# Unit 4. Independent switches under positive pulses

Let \(X\) be a finite set of \(m\) logical states and \(f_s:X\to X\) the actions of \(q\) ordered pulse heights. Write \(f_0=\mathrm{id}\). Assume independent hysteretic bits with a common positive span, freely chosen thresholds, stable zero baselines and ordered positive peaks. A switch can remember a bit or change at a threshold on a pulse.

**Which machines can run without interactions?** Exactly those satisfying
\[
                 f_s\circ f_t=f_{\max(s,t)}
                 \quad(0\le s,t\le q).
\]
In particular each command is idempotent, and a larger command absorbs each smaller one in either order. For such a table let \(X_s=f_s(X)\). Put \(M_s=\max_{y\in X_s}|X_{s-1}\cap f_s^{-1}(y)|\). The exact minimum switch count is
\[
 n_{\rm independent}(F)
 =\left\lceil\log_2|X_q|\right\rceil+
   \sum_{s=1}^{q}\left\lceil\log_2 M_s\right\rceil. \tag{1}
\]
An impossible table has infinite cost under independent switching. With as many independent switches as needed, the exact minimum worst flip count on a leg is
\[
 B_{\rm independent}(F)=
      \max_{i\in X}\#\{s: f_s(i)\ne f_{s-1}(i)\}. \tag{2}
\]

**Physical derivation.** Any switch that varies across zero-field encodings must have lower threshold strictly negative and upper strictly positive. Otherwise one of its two baseline values fails stability. When a high enough positive pulse reaches its upper threshold, every initially absent such bit turns on and stays on after return to zero. Every sufficiently low pulse leaves it unchanged. It has an activation stage \(a\in\{1,\ldots,q\}\), or it remembers indefinitely (\(a=q+1\)). A bit constant in every encoding can be discarded, since its behavior cannot affect any other switch. Thus the command acts on an encoding \(C(i)\) by union with a fixed set, nested with increasing stage. Applying two commands gives the effect of the larger, proving necessity of the composition identity.

**Counting bits.** Under that identity the images are nested, \(X_s\subseteq X_{s-1}\), and \(f_s\) fixes \(X_s\) pointwise. The elements of \(X_{s-1}\) that merge at a particular \(y\in X_s\) are its children at stage \(s\), including the self child \(y\). On this fiber every earlier-stage coordinate is already one and every later-stage coordinate is preserved under \(f_s\), hence constant across its children. An injection must distinguish these children using coordinates of stage \(s\) alone, proving the \(s\)th contribution in (1). The terminal states in \(X_q\) must similarly differ on indefinite-memory coordinates.

To achieve (1), assign distinct terminal binary labels with \(\lceil\log_2|X_q|\rceil\) bits. For every \(s\) reuse the same block of \(\lceil\log_2 M_s\rceil\) bits to label the children separately within each fiber. Give its self child the all-ones label. Encode a state \(i\) by its terminal label and, at stage \(s\), the label of \(f_{s-1}(i)\) as a child of \(f_s(i)\). Reading the blocks backwards from the terminal state uniquely recovers \(i\). Applying pulse \(t\) fills exactly those blocks with \(s\le t\), which gives precisely the encoding of \(f_t(i)\). Choose distinct positive uppers in the prescribed height intervals and above the final peak for indefinite memory, then take one common span greater than every upper. Lower thresholds are negative and all rising events are strictly separated. Every falling leg has zero events.

Each nonself child must be assigned at least one zero in its own block, which is flipped by the highest command. Giving each nonself sibling a distinct label with just one zero makes the number of flips exactly the number of nonself steps on that state's chain. This proves (2). As an example, a reset of four states to one is realizable with two switches and two worst-case flips, or three switches and one flip.

**The complete switch–flip tradeoff.** For a proposed width \(w_s\) of each activation block, it suffices to consider
\[
       \lceil\log_2 M_s\rceil\le w_s\le M_s-1.
\]
Larger widths never improve the per-child cost below one. Start with cost \(D_0(i)=0\). For each parent \(y\in X_s\), keep \(D_{s-1}(y)\) as the cost of its self child. Sort the other children's subtree costs \(D_{s-1}(a)\) in decreasing order. Assign them, in that order, the shortest distinct nonempty zero masks on \(w_s\) bits. A mask of weight \(j\) is available with multiplicity \(\binom{w_s}{j}\). Set \(D_s(y)\) equal to the largest of the self cost and all sums of a child cost and its assigned mask weight. Children in different fibers may reuse the same masks.

For fixed widths this recursion minimizes the maximum number of flips. The self label must be all ones. For the other children, exchanging two assignments that pair a larger accumulated cost with a longer mask cannot increase the worst sum. Distinct local assignments have no effect on a different subtree's labels. Induction gives the optimum \(B=\max_{y\in X_q}D_q(y)\). The highest pulse suffices to attain the maximum because shorter pulses fill subsets of its blocks. Enumerate the displayed finite ranges of widths, add the terminal bits to their sums, and retain nondominated pairs \((n,B)\). This gives the entire zero-interaction face of the general resource frontier. The formulas depend only on the actual transition maps and their fibers.

Independent enumeration and checks · Replay summary


# Unit 5. Scalar-waveform realizability and the prefix quotient

Consider $m\ge1$ encoded states and a finite family of commands. Each command is a finite piecewise-monotone quasistatic waveform starting and ending at the common baseline zero. The same scalar drive acts on every hysteron. The reversal levels may be negative, repeated, or prescribed numerically. A rise may only add occupied bits, and a fall may only delete them. Each commanded event is separated in drive from the next event, has a unique winner, and leaves a strictly stable configuration. Baselines and reversal states must be strictly stable. Allow arbitrary fixed other-bit threshold functions and a single positive span $U_e-L_e=\Delta$ for every cube edge $e$. No resource cap is assumed unless specified.

**Theorem.** Normalize the commanded waveforms to words of directed crossings between consecutive designated drive levels. Construct their finite prefix automaton from every encoded source, identify each command endpoint with its prescribed target baseline, and close those identifications under equal-label successors. The requested transition table is physically realizable exactly when the closure keeps the $m$ distinct baselines distinct. If the closure has $N$ classes, then every realizable table has a strict common-span realization on at most **$2N$ hysterons**, even when all waveform levels are prescribed. This gives a terminating decision for unrealizable tables and a finite exact minimum-switch synthesis problem. The pairwise clock construction realizes the same quotient on at most $N+10p$ switches, where $p$ is the number of adjacent level bands. The independent pairwise audit verifies the band schedule.

The theorem generalizes ordered one-rise/one-fall synthesis to arbitrary finite words. The obstruction is the deterministic compatibility of the command words and endpoints. A different numeric assignment to the same ordered levels does not otherwise change unbounded feasibility.

## Normalize the waveforms and compute the quotient

Let $h_0<\dots<h_p$ be the distinct reversal levels of all commands together with the baseline. The index of zero can lie anywhere in this list. Delete constant segments, and subdivide each increasing or decreasing segment at every intermediate level in the list. Give a crossing from $h_r$ to $h_s$ with $|r-s|=1$ the letter $(r,s)$. This replaces each waveform by its complete directed-crossing word. Adding intermediate points to a monotone ramp does not change the quasistatic evolution.

For each logical source $i$, make a root $b_i$ and one vertex for every distinct nonempty prefix of a command word. Root and prefix vertices have a numerical layer given by the drive at the end of that prefix. Put a labeled edge from each prefix to its one-letter extensions. For each prescribed output $f_w(i)$, identify the full-word vertex for $(i,w)$ with $b_{f_w(i)}$. The empty word uses its root as its full-word vertex. Close the resulting equivalence relation by identifying two successors whenever their sources are equivalent and their labels coincide. No identification changes the layer, because the original identifications are at zero and every equal-letter crossing has the same destination level. There are at most

$$
N_0=m\left(1+\sum_w |w|\right)
$$

initial vertices. Identifications only reduce their number, so closure terminates. If two distinct roots are identified, reject. Otherwise keep the quotient with its partial deterministic labeled transitions.

Necessity follows by assigning the actual physical configuration to each prefix in any realization. At a given level after equilibration the next crossing is a deterministic function of the configuration and the directed letter. The prescribed endpoints and all resulting quotient identifications must therefore identify equal physical states. The $b_i$ must remain distinct by injectivity of the encoding. At an artificial subdivision point that coincides with an event drive, use the post-event stable state after full relaxation. This does not change the execution of the original monotone ramp. If one prescribes events strictly inside the original physical legs, no event at a true reversal is needed.

The test catches more than contradictory duplicate commands. For example, let $P=(0,1,0)$ and $Q=(0,-1,0)$. A two-state table where $P$ resets both sources to 0 and the longer command $PQ$ fixes both sources is impossible, even if $Q$ is never supplied as a standalone command. Both executions of $PQ$ must have the same physical state after $P$ and follow the same suffix. Also, $(0,1,2,0)$ and $(0,2,0)$ are the same normalized waveform and cannot prescribe different maps. General compatibility can require several rounds of quotient identification.

## Embed any compatible quotient into a Boolean cube

Take a compatible quotient and give every vertex $v$ two dedicated marker coordinates $v^+,v^-$. Orient every transition between neighboring levels from its lower endpoint to its higher endpoint, ignoring the transition's actual time direction. This orientation is acyclic because the numerical level strictly increases. Write $u\preceq v$ for its reflexive reachability relation. Define a vertex's occupied support by

$$
E_v=\{u^+,u^-:u\preceq v\}.
$$

For adjacent vertices $x$ at the lower level and $y$ at the higher level with an actual transition in either direction, $E_x\subseteq E_y$. Both markers of $y$ are absent from $E_x$. The only markers in $E_y$ at $y$'s own level are its own pair, and it contains no markers from higher levels. These facts distinguish all endpoint supports, including distinct vertices at the same level.

For an actual rising transition $x\to y$, start at $E_x$, add $y^+$, add all remaining missing coordinates of $E_y$ except $y^-$ in a fixed global coordinate order, and then add $y^-$. For an actual falling transition $y\to x$, start at $E_y$, remove $y^+$, remove all remaining extra coordinates outside $E_x$ except $y^-$ in the same fixed order, and finally remove $y^-$. The routes remain monotone and have these exact endpoints.

Several features ensure these paths give consistent local choices.

- A route's interior has a unique occupied marker at its highest occupied layer. That marker identifies the high endpoint and the band. In a rising interior it is $y^+$, while in a falling interior it is $y^-$. No interior can equal an endpoint support, which has both markers of its highest layer.
- Rising routes in a band that lead to different high endpoints cannot meet. Two rising routes to the same high endpoint may meet, but from their common configuration the remaining missing bits and fixed addition order coincide.
- Falling routes from different high endpoints cannot meet until they reach a low endpoint. Each high vertex has at most one prescribed falling successor in the band, by quotient determinism. Every endpoint choice in each direction is likewise unique.
- No physical cube edge is selected both for a rise and for a fall. An interior edge has disjoint phase markers on the two routes. At a low endpoint rising first adds $y^+$ and falling last removes $y^-$. At a high endpoint rising last adds $y^-$ and falling first removes $y^+$. The two boundary edges are distinct in both cases.

Thus all the chosen edges together are deterministic schedules in their respective directions on all prescribed reachable configurations. They require $n=2N$ bits, where $N$ is the number of quotient vertices.

## Compile the paths with one span at the prescribed levels

For the band $(h_r,h_{r+1})$, let $c_r=(h_r+h_{r+1})/2$. If a selected rising edge starts at $S$, assign it upper threshold

$$
U_e=c_r+(h_{r+1}-c_r)\frac{|S|+1}{n+2}.
$$

If a selected falling edge starts at $T$, assign it lower threshold

$$
L_e=h_r+(c_r-h_r)\frac{|T|+1}{n+2}.
$$

Rising thresholds are inside the upper half-band and strictly increase along adding paths. Falling thresholds are inside the lower half-band and strictly decrease along deleting paths. All chosen values are strictly interior. For every edge use common span $\Delta>h_p-h_0$. A chosen rising edge has its lower threshold below the entire drive range. A chosen falling edge has its upper threshold above the entire range. On an unused edge choose its lower threshold in $(h_p-\Delta,h_0)$, so both thresholds are outside the range. The separation of selected edge sets makes these assignments consistent.

A designated endpoint at level $h_r$ has no available chosen upward trigger below $h_r$ and no chosen downward trigger above $h_r$. Its next possible rising action is in the upper half of the band above $h_r$, and its next possible falling action is in the lower half of the band below $h_r$. An interior state has only its designated directional outgoing action in the drive range. Arrival at the high endpoint during a rise is strictly above that endpoint's trigger for falling back through the same band. Arrival at the low endpoint during a fall is strictly below its trigger for rising back through that band. In either direction, ranks give strict post-event stability along the interior. Unchosen competitors cannot fire. This establishes exact strict dynamics through every prescribed crossing and its stable endpoints. Concatenating the crossings realizes each command and returns to the correct zero-stable baseline, from which another command can be issued.

For rational designated levels, the construction is rational and uses those exact levels. For other exact real levels the same inequalities construct a real device. If the levels are selectable subject to ordering constraints, evaluate each allowed weak order of the finite collection and choose numerical representatives; feasibility depends only on the resulting normalized words. This does not claim that the **minimum** switch count for prescribed numerical levels depends only on their order.

## Exact finite optimization with prescribed levels

Assume all prescribed levels are rational. Compute the quotient first. If it rejects, the minimum is infinite. Otherwise enumerate $n=0,1,\ldots,\min(2N,N+10p)$ and, for each $n$, enumerate injective baseline configurations and all possible aligned single-bit paths for each commanded trace. One may use the original monotone segments to avoid requiring event times to avoid artificial intermediate levels. Each monotone segment has at most $n$ flips, so the set of candidate traces is finite.

For a chosen candidate, give each relevant cube edge a real lower variable $L_e$ and give the device a common span variable $\Delta>0$. A rising event uses $L_e+\Delta$, and a falling event uses $L_e$. Impose the following finite linear system.

1. All initial, reversal and final configurations are strictly stable at their prescribed field values.
2. At each selected event, its threshold precedes every competitor in that direction. At a rise its upper is strictly smaller, and at a fall its lower is strictly larger.
3. The chosen event levels lie strictly inside their monotone leg and are strictly ordered in its direction. If the convention permits one event exactly at the terminal drive of a leg followed by strict equilibration, use the corresponding weak terminal inequality instead.
4. The configuration after each event is strictly stable at that event level. The endpoint is the prescribed canonical code.

These comparisons are necessary and sufficient. Between events the configuration and all its thresholds are constant. Monotonicity and the winner inequality exclude any earlier event in the commanded direction. Stability of the previous configuration excludes an event in the opposite direction before the next event. Exact feasibility of rational linear inequalities, including strict inequalities, is decidable. For example, insert a positive common slack variable in every strict inequality and ask whether a positive value is feasible. A feasible rational system of this kind has a rational realization. The first feasible $n$ is the exact minimum. For fixed $n$, the same test can impose affine threshold interactions or a chosen polynomial coefficient support by substitution in the linear system.

When every commanded trace has a finite event cap, there is also a ceiling that preserves those caps. Retain every bit that flips in any commanded trajectory, at most the sum of the per-trace caps. Any discarded bit is fixed throughout those trajectories. Its value is constant on each weakly connected component of the logical transition graph, whose arcs are the commanded maps. Distinguish the $c$ components by even-parity label words of length $1+\lceil\log_2c\rceil$, using no labels for $c=1$. Give every label switch threshold values outside the entire drive interval that hold its specified value. This is possible with the original span because even-parity words differ in at least two coordinates, so the environment of a label switch determines its required value. The kept bits' threshold functions can recover all discarded values from the component label and reproduce the original traces. Baselines within one component remain distinct because discarded bits were constant there, and the new labels distinguish components. Thus the number of retained bits plus label bits is a finite ceiling under complete finite activity caps, even if it exceeds $2N$.

The entire Pareto frontier of switch count and **maximum total flips per command** is finite and decidable. A quotient construction uses $2N$ bits and at most $2N$ flips per monotone segment, so some feasible point has activity at most $B_0=2N$ times the largest number of original legs in one command. Any nondominated point with more than $2N$ bits must have activity below $B_0$. The capped compression bound applies there. For at most $2N$ bits, activity is already bounded by $B_0$. These bounds permit finite optimization. They do not supply a bound for every combination of only partially capped legs when other event counts are left unbounded.

## Mathematical scope and reproducibility

The ordered single-pulse synthesis theorem uses separated rise and fall fields and a uniform construction for all amplitude tables. Here the normalization and deterministic quotient supply the additional obstruction for shared waveform prefixes and a new construction across multiple prescribed bands. The supplied reset-kernel theorem instead optimizes reset capacity for one rising and one falling leg at a fixed switch budget. It does not use or require waveform congruence.

The compiler and exact replay verifies the unrestricted and pairwise constructions on the same quotients, with prescribed rational levels, signed stability at each event, branch ordering, overlapping prefixes and the two infeasibility controls above. The joint frontier theorem combines the pairwise witness with waveform-preserving compression. At zero interactions the autonomous rule gives an independent partition-lattice formula for every switch–activity minimum. The computable-input scope note shows why Cauchy names alone cannot replace exact rational data for general decisions or exact minimum-switch calculations.

Across all amplitudes of the same ordered words, the exact four-resource frontier is piecewise constant on a finite rational hyperplane arrangement. Four logical states give different sharp resource counts on two cells. Amplitude-region theorem · Independent lower bound and simultaneous optimum


# Unit 6. A strict pairwise compiler at prescribed reversal levels

The construction works for a finite ordered list of prescribed drive levels with a nonempty finite set of logical states at each level. A sweep to an adjacent level applies the specified deterministic map, with a separate arbitrary map for each direction. For $V$ total logical vertices and $L$ adjacent level bands it uses $V+10L$ hysterons, directed signed pairwise lower thresholds, and one common positive span. Every event and landing state is strict. The proof permits arbitrary merges and unrelated up/down maps. Concatenated sweeps and reversals at the prescribed level endpoints follow because the encodings are canonical there.

## Clock endpoint correction

For one clock $(r,s)$, write rising crossing levels $u_1,u_2$ for $00\to10\to11$, and descending crossing levels $d_1,d_2$ for $11\to01\to00$. The four edge thresholds can be assigned with the shared span $\Delta$ by taking
$$
U_r(s)=u_1+(d_1+\Delta-u_1)s,\qquad
U_s(r)=d_2+\Delta+(u_2-d_2-\Delta)r.
$$
This requires $d_1<u_2$ for stability immediately after reaching $11$, since the occupied $r$ then has lower threshold $d_1$. It also requires $d_2<u_1$ for stability immediately after reaching $00$, since the inactive $r$ then has upper threshold $u_1$. A large span separates opposite-branch instabilities and the other needed clock comparisons. It does not fix these two endpoint inequalities. Thus a dummy down window wholly above the same clock's actual up window in the original draft fails, regardless of span.

The revised clocks separate their own up and down windows. In coordinates from zero to one across each band, the verified schedule is

| Clock | Rising window | Falling window | Actual data threshold and operation |
|---|---:|---:|---|
| Pilot | $.50\to.96$ | $.49\to.04$ | Records the band and its midpoint |
| High data write | $.74\to.78$ | $.46\to.45$ | Rising upper near $.78$ |
| Low data fill | $.86\to.90$ | $.42\to.41$ | Rising upper near $.88$ |
| Low data prune | $.53\to.54$ | $.35\to.32$ | Falling lower near $.32$ |
| High data clear | $.56\to.57$ | $.20\to.16$ | Falling lower near $.18$ |

Each pilot is in its one-bit intermediate state throughout every operation of that band. The lower-band completed pilots and higher-band zero pilots remain unchanged throughout. After closing, a band's operation clocks have equal bits and contribute no data gating.

## Data thresholds and the two directional passes

At each logical baseline the data groups below it are all on, the current group is one-hot, and the higher groups are off. Each data upper threshold includes the common idle term
$$
\Delta/2+B,\qquad B=\lambda_0+\sum_i w_i(r_i+s_i)/2,
$$
where these pairs are the pilots, $\lambda_0$ is the lowest drive, and $w_i$ is the width of band $i$. Thus $B$ is the band midpoint whenever an operation runs. Choose $\Delta$ larger than twice the global drive range plus the small fixed data bias budget. Idle data thresholds then retain either bit value throughout the available drive range.

A data bit has upper correction $\epsilon(\eta-\text{number of occupied adjacent predecessors})$ plus the operation-gate terms. The predecessor relations encode both adjacent maps. The distinct $\eta\in(0,1/4)$ within each data group isolate every actual crossing, since each count is an integer. Take $\epsilon(V+2)\le w_{\min}/1000$. A gate of the form $A(r-s)$ centers a rising upper at a fraction $c$ of the band and centers its falling lower at $1-c$. Equivalently, a specified falling center fixes its reflected rising center. The dummy down windows lie above the mirrored lowers $.22,.12$, and the dummy up windows lie below the mirrored uppers $.68,.82$. The small data corrections fit inside each gap. A gate's opposite threshold remains safe by the large common span.

On rise the low group contains exactly the input and the group above the high group is empty. During the high write, only the mapped high bit gets the $-\epsilon$ predecessor term. Its upper lies just below $.78$, while every other upper lies strictly above $.78$. Hence exactly the desired high bit is on when writing ends. The later low fill window turns on every remaining low bit. Its neighbor counts are fixed during that window, and its widths absorb the full possible count.

On fall the high group initially contains exactly the input, and the group below the low group is full. For a low output bit $z$, let $C_z$ be its incoming up indegree from that full group. Shifting its prune coefficient on $(r-s)$ by $-\epsilon C_z$ adds $+\epsilon C_z$ to its falling lower, canceling the full group's contribution. Thus the requested low bit has lower just below $.32$ and every other low bit has lower just above $.32$. The prune window ends at $.32$ and retains precisely the requested bit. The later high clear removes the old high bit. During neither operation do the predecessor groups move, and the idle thresholds keep ungated groups stable. The endpoint consequently has the prescribed canonical encoding.

All clock thresholds depend on just the other clock bit. The data rows depend only on distinct bits in adjacent groups, pilots, and their gate pairs. The construction uses general directed pairwise wiring and unrestricted coefficient sizes. A prescribed reversal in the interior of a band would require a separate specification.

## Exact replay

The independent compiler assigns rational coefficient rows and rescales by a common denominator. The verifier determines rises and falls from both threshold branches at each visited configuration. It checks strict baseline and landing stability, unique forward winners, transition chronology, the common span, and the endpoint for every encoded source. It ran all 900 pairs of deterministic adjacent maps with one to three states per level, 40 nonuniform multilevel tables, and four targeted controls with negative fields, a roughly $10^{19}$ width ratio, singleton groups and level sets, full predecessor indegree, merges, and independent bidirectional maps.

All 6,077 directed transitions and 78,878 one-bit crossings passed. The smallest scaled integer slack was one. Run with assertions enabled and compare the output to the receipt. Independent compiler and verifier · Replay receipt


# Unit 7. Finite resource frontiers at prescribed waveforms

Use the strict aligned waveform model in the waveform synthesis theorem, with prescribed rational reversal levels. Represent each lower threshold by its canonical real multilinear polynomial in the other switches. Count $n$ installed switches, $\beta$ as the maximum number of events on any measured monotone leg, $d$ as the largest degree of a nonconstant threshold term, and $h$ as the total number of nonzero nonconstant terms. Constants do not count toward $h$. Let $\ell$ be the total number of measured nonconstant legs across all commands, before replicating commands over the $m$ initial states. Let $c$ be the number of weakly connected components of the logical transition graph.

## Few terms, with arbitrary reversal histories

**Compression theorem.** Any strict realizing device with $h$ terms has a realization on at most

$$
(m+2)h+m-1
$$

switches, at the **same prescribed levels and same span**, with no increase in term count, degree, or incoming wiring. The surviving events are exactly the original events of the retained switches and at their original levels. The alternative bound $(d+1)h+m-1$ follows if every original source incidence is kept.

**Autonomous dominance.** An autonomous bit has fixed lower and upper thresholds. Order two such bits $a,b$ by their lower values, $L_a\le L_b$. Common span gives $U_a\le U_b$. Whenever $x_a\ge x_b$, this inequality is invariant under all subsequent prescribed changes of drive. On a rise it could fail only if $b$ turns on while $a$ remains off. The threshold of $a$ is no higher, so it must already have turned on. A tie at its crossing would violate the strict winner hypothesis if both were still off. On a fall it could fail only if $a$ turns off while $b$ remains on, which is impossible by the reverse threshold order and the same tie reasoning. This proof applies for arbitrarily many reversals and for both negative and positive drive values.

**Witnesses for one conjunction.** Keep every bit with a nonconstant threshold, numbering at most $h$. Consider the autonomous factors of any one of the $h$ monomials. If there are none, the term needs no autonomous witness. Otherwise keep one of those factors $b$ with globally largest lower threshold. For each encoded source $i$, if some autonomous factor is initially absent, keep a factor $a_i$ of largest lower threshold among the absent ones. For drives beginning in source $i$, each initially present autonomous factor dominates $b$ throughout the trajectory. Each initially absent factor dominates $a_i$ throughout. Since $b$ and $a_i$ both belong to the product, the autonomous conjunction equals $x_b x_{a_i}$ at all times. Omit $a_i$ from this expression when no autonomous factor starts absent. If $b$ starts absent, choose $a_i=b$. Hence at most $m+1$ fixed original coordinates witness the conjunction on **all** commanded trajectories, independent of their lengths and reversals. Keeping more factors of the original term cannot spoil this relation.

Keep the union of these witnesses and at most $m-1$ extra original bits needed to distinguish the encoded baselines. The latter bound follows by keeping one bit that separates a currently indistinguishable pair, thereby increasing the number of equivalence classes of projected baselines by one or more at each step. Drop all remaining bits and substitute one for their variables in the retained threshold polynomials. At each projected original configuration, every retained threshold equals its original value because each removed autonomous group was witnessed. Empty supports fold into biases and identical terms can merge, so degree, term count and fan-in do not increase. Keeping all the original input factors instead uses at most $dh$ factors in addition to the targets and baseline separators.

To check the projected trace, an omitted event leaves the projected configuration unchanged and hence both thresholds of every retained switch unchanged. Every retained bit is stable across that omitted event by strict uniqueness and post-event stability in the original realization. At a surviving event, its two-state configurations and all relevant inequalities are reference, with the same trigger level. Between surviving events the projected thresholds are fixed, and the original states certify their stability at the corresponding values of the drive. Each reversal and baseline is still stable. Thus the projection is a realizing strict device on the same waveforms. All upper event caps survive, including an arbitrarily selected subset of measured legs.

A single global factor is insufficient over arbitrary reversal histories. For example, take two autonomous bits with $(L_a,U_a)=(-3,2)$ and $(L_b,U_b)=(-1,4)$ and baseline $(x_a,x_b)=(0,1)$. The pulse $0\to3\to-2\to0$ makes the conjunction successively $0,1,0$. Bit $b$ alone is wrong at the start and bit $a$ alone is wrong at the end. The two baseline supports $(0,1)$ and $(1,0)$ form a closed reset-to-$(1,0)$ table under this waveform. These thresholds share span five and all crossings are strict.

## Few events, without raising interaction costs

If a realizing device has per-leg cap $\beta$, retain every bit that ever switches on any commanded trajectory. There are at most $m\ell\beta$ such bits. Each remaining bit is fixed throughout every full command and therefore has the same baseline value at two logical states joined by a command arc. Its values form a Boolean profile on the $c$ weak components. Substitute any globally constant profile by that constant. From each nonconstant profile retain at most two original representatives. Every removed input of a retained threshold can be substituted by a representative of the same profile different from that target bit. If the target itself is a representative and a deleted bit in the same profile occurs in its threshold, the second representative exists. Products with repeated variables simplify using $x^2=x$.

Every retained threshold agrees at the original visited configurations, including throughout all monotone legs. No removed bit ever flipped, so strict trajectories are preserved with exactly the same events, levels and span. Distinct original codes remain distinct, because every removed bit equals either a retained representative or a constant on the prescribed trajectories. There are at most $2(2^c-2)$ frozen representatives, giving

$$
n'\le m\ell\beta+2(2^c-2).
$$

Substitution does not increase degree, term count or fan-in. If different finite caps are imposed on every leg, the sum of all those caps over sources and commands can replace $m\ell\beta$.

## Complete joint search from a degree-one witness

For a compatible table, let $N$ be the number of quotient classes and $p$ the number of adjacent drive bands. The pairwise clock compiler supplies a realizing device with at most $n_0=N+10p$ bits. Put $\beta_0=n_0$ and $h_0=n_0(n_0-1)$. A monotone leg uses at most $n_0$ flips, and the dense affine coefficient count is at most $h_0$. With such a witness, the full Pareto frontier of $(n,\beta,d,h)$ is attained on at most

$$
N_*=\max\left\{n_0,(m+2)h_0+m-1, m\ell\beta_0+2(2^c-2)\right\}
$$

switches. Indeed a nondominated point above $n_0$ cannot have $d\ge1$, $\beta\ge\beta_0$, and $h\ge h_0$ together. Otherwise the pairwise witness dominates it. If $d=0$ then $h=0$ and few-terms compression applies. In all other cases the nondominated point above $n_0$ has either $h<h_0$ or $\beta<\beta_0$, so one of the two compression bounds applies. The degenerate case where the witness itself has no terms can use $h_0=\max(1,n_0(n_0-1))$. With a single logical state the empty device suffices, and waveforms that are all constant require exactly storage for their compatible identity table.

The independent audit checks the pairwise band schedule, and the waveform replay checks it on the same signed multi-reversal quotients as the unrestricted compiler. For an incompatible table the deterministic quotient rejects before optimization. Enumerate $n\le N_*$, supports of multilinear polynomials and aligned strict trajectories, then apply the exact linear comparison test at the prescribed numerical levels in the waveform theorem. A monomial coefficient enters each threshold linearly on a fixed Boolean configuration, so imposing the supports leaves a finite rational linear feasibility problem. In this finite box $\beta\le n$, $d\le n-1$ and $h\le n(2^{n-1}-1)$ for $n>0$. Keep the feasible vectors not dominated by another. Any feasible resource vector dominates some nondominated vector, by descent on the sum of its four coordinates. Thus every upper-budget query on a subset of these four resources is decidable, including omitted upper bounds. Few-terms compression gives an independent terminating bound whenever the query has a finite term cap, even without a degree-one witness. For $h=0$ the autonomous rule replaces trace and encoding enumeration with a partition-lattice formula.

A fixed coefficient bound or reciprocity is a different restriction. Substituting frozen or autonomous inputs can merge monomials, which need not preserve such additional restrictions. The frontier here counts the four specified resources with directed arbitrary coefficients.


# Unit 8. Amplitude-dependent resource regions

Fix a logical transition table, the directions of the finite waveform segments and the identifications of designated levels. Allow the heights to vary in a specified strict order. For the deterministic, aligned, common-span model, the complete resource frontier is constant on the relatively open cells of a finite **rational polyhedral fan** in the height parameters. This gives one finite description for a continuum of signals. Even strictly ordered rational heights can move the minimum to a different cell without changing their order.

## Parameter theorem

Write the signed amplitudes in a vector $y$, with baseline zero. For each weak order of levels, the directed crossing words and their compatibility quotient are constant. In an incompatible order the entire region is infeasible. In a compatible order the compiler and compression bounds give a uniform finite switch cap for the full resource frontier, depending only on the words and table. Enumerate up to that cap, enumerate encodings, allowed monomial supports and strictly aligned event paths on each measured leg. Fix one such choice. The resource bounds on this choice are integers. At a fixed Boolean configuration every upper or lower threshold is linear in all its device parameters, with the common span included as one parameter. The start, end, winner, travel and post-event inequalities have the form
\[
 A\theta+B y>0
\]
with integer matrices. A projection to height parameters by Fourier–Motzkin elimination gives finitely many homogeneous rational strict linear inequalities on $y$. If one bound on an eliminated variable is missing, the other bounds alone can always be satisfied, so no equality convention is being imposed by the elimination. Equalities defining the level order or fixed baseline are retained separately. Thus each choice succeeds on a relatively open polyhedral cone, possibly empty. The union for any capped resource vector is finite. The common arrangement of all bounding hyperplanes and the ordering hyperplanes partitions the parameters into relatively open cells, including lower-dimensional faces. On each cell every choice, hence every achievable upper budget and every nondominated resource vector, has a constant truth value. Homogeneity also expresses the exact invariance under positive scaling of all drives. Fixed manufactured spans or biases change this statement. Finite search bound · Measured-leg inequalities

A feasible choice also admits a witness varying linearly with the heights on a finite refinement of these cells. Back-substitute after elimination, taking the midpoint of the largest lower and smallest upper bound when both exist. With only one side bounded add or subtract a strictly positive linear scale, for example the largest minus smallest designated height, and with neither side bounded use zero. Maxima and minima of finitely many linear functions are linear on a finite rational subdivision. The all-zero drive has only storage and is handled directly. Consequently a circuit and its thresholds can be synthesized across each nonconstant parameter cell without re-solving the original inverse problem at each point.

## Two switches or three, with the same finite command words

Use four logical states $00,01,10,11$ indexed by memory bits $a,b$. Use eight pulses based at zero. Four positive peaks $H_1<H_2<H_3<H_4$ respectively perform identity, set $a$, set $a$, and set both. Four negative peaks of magnitudes $K_1<K_2<K_3<K_4$ respectively perform identity, clear $b$, clear $b$, and clear both. The middle pulses make strict threshold windows observable.

**Exact two-switch criterion.** Two switches suffice if and only if the two open intervals
\[
  (H_1+K_3,H_2+K_4),\qquad (H_3+K_1,H_4+K_2)
\]
overlap. This criterion holds even when unlimited directed interactions are allowed.

An encoding into two switches occupies the entire Boolean square. Every switch in every context therefore has $L<0<U$, since both of the configurations adjacent to each edge are stable baselines. Positive pulses can only add bits and negative pulses can only remove them. The state reached by setting both must contain every source support, forcing logical $11$ to be the full configuration. Clearing both forces $00$ to be empty. The two middle states are now fixed up to renaming the physical bits. Along the edge $00\leftrightarrow10$, starting from $00$ under $H_1,H_2$ gives $U\in(H_1,H_2)$, and starting from $10$ under $-K_3,-K_4$ gives $-L\in(K_3,K_4)$. On the second edge $10\leftrightarrow11$ the corresponding intervals are $(H_3,H_4)$ and $(K_1,K_2)$. The two sums must contain the same span. Conversely any point of their intersection can be realized by an autonomous $a$ threshold and an autonomous $b$ threshold chosen inside these windows. Their drive windows are disjoint, so all events are strict and unique. Four states always require at least two switches.

For $H=K=(1,2,4,5)$ use $U_a=1.5,L_a=-4.5,U_b=4.5,L_b=-1.5$. The exact minimum is **two autonomous switches**. Now keep the same $K$ and choose $H=(1,2,9,10)$. The allowed span intervals become $(5,7)$ and $(10,12)$, excluding every two-switch device. **Three switches suffice**. Give all three span 11. Set $U_b=9.5$ and represent $a$ by two bits $r,s$, both equal to $a$ at the baseline. Use these upper thresholds.

| Target | Other bit off | Other bit on |
|---|---:|---:|
| $r$, depending on $s$ | 1.4 | 6.5 |
| $s$, depending on $r$ | 6.3 | 1.6 |

Starting at $r=s=0$, a strong enough positive pulse adds $r$ at 1.4 then $s$ at 1.6. On either falling branch both remain stable at zero. From $r=s=1$ a strong enough negative pulse removes $r$ at $-4.5$ then $s$ at $-4.7$. The independent $b$ switches up at 9.5 or down at $-1.5$. All these events have distinct triggers with strictly stable post-event states. The two directed affine terms implement the full machine. Exact replay

**Arbitrarily many independent switches cannot rescue the second choice.** Every autonomous switch is a Boolean profile on the four encoded baselines. A nonconstant profile must have value 1 at $11$, since on a nonnegative pulse an autonomous switch initially occupied at a stable zero baseline cannot fall. The negative version forces value 0 at $00$. This leaves only AND, OR and the two coordinate projections. On the set-$a$ command, AND would change from 0 to 1 from $01$ and remain 0 from $00$. An autonomous bit at 0 has a unique response to the same drive. On clear-$b$, OR would change from 1 to 0 from $01$ and stay 1 from $11$, likewise impossible. Distinguishing all baselines thus requires a copy of both projections. The same two disjoint span intervals apply to these autonomous thresholds for every switch count. Signal spacing creates a genuine interaction requirement even though the requested computation and the order of all peaks stay fixed. A separate proof excludes any device with just one dependent switch. A complementary encoding attains all four minima simultaneously, with three switches, at most two flips per measured leg, degree one, and two directed terms. Independent lower bound and joint witness

## Computable amplitudes with a known strict order and known separation

For eight nonzero peaks of fixed sign, put $H=(1,2,6-x,7)$ and $K=(1,2,4,5)$, with $0\le x\le1/4$. Every pair of distinct designated levels, including zero, stays at least one unit apart. The two span intervals are $(5,7)$ and $(7-x,9)$, so the true minimum is **two exactly when $x>0$**. At $x=0$ it is **three**. A three-switch witness has span eight, $U_b=6.5$, and the four upper thresholds for $(r,s)$ in the preceding table are respectively 1.4, 3.5, 3.3 and 1.6. It follows the same event order, with $b$ now turning on at 6.5. This device certifies realizability throughout the interval.

From a program construct $x=2^{-j-2}$ if it halts on step $j\ge1$, and $x=0$ otherwise. To approximate $x$ to $2^{-k}$, simulate $k$ steps and return the exact value if halting was observed, zero otherwise. This is a uniform Cauchy name of a rational number in the promised interval. Any algorithm accepting these approximation oracles that always returned the exact minimum would decide whether the program halts, which is impossible. All command words, their ordering, their number of extrema, the gap of at least one between distinct designated levels, and the realizability promise are fixed. The parameter can lie exactly on a resource boundary even though the signal peaks never coincide. Exact rational inputs in numerator/denominator form are decidable by the finite resource algorithm. With a Cauchy-name input, a supplied quantitative separation from every nonidentically-zero comparison hyperplane of the resource fan, together with exact boundary information where needed, suffices to select the cell. Earlier amplitude-equality example


# Unit 9. An exact amplitude-sensitive example

Use logical states $(A,B)\in\{0,1\}^2$. The four positive pulses implement identity, set $A$, set $A$, and set both. The four negative pulses implement identity, clear $B$, clear $B$, and clear both. Negative peak magnitudes are $K=(1,2,4,5)$ throughout. A positive pulse follows $0\to H_i\to0$, and a negative pulse follows $0\to-K_i\to0$. The model has strict aligned events, stable prescribed endpoints, and one common span $\Delta$.

The componentwise minimum resource vector $(n,\beta,d,h)$ is **$(2,2,0,0)$** for $H=(1,2,4,5)$ and **$(3,2,1,2)$** for $H=(1,2,9,10)$. Here $\beta$ counts the maximum events on a measured leg, $d$ is the highest threshold interaction degree, and $h$ counts nonconstant monomials. In the family $H=(1,2,6-\alpha,7)$, the first vector applies for every $0<\alpha\le1/4$, and the second applies at $\alpha=0$. All coordinates of each stated vector are attained in a single device. The term obstruction is stronger than a bound on degree or the number of installed switches. At the latter two amplitude choices at least two physical switches must have nonconstant lower thresholds, of arbitrary degree.

## Two-switch obstruction and amplitude boundary

Four distinct encoded states on two switches exhaust the Boolean cube. Every occupied lower is negative and every inactive upper is positive at every configuration, by zero stability. Thus positive pulses can only add on the outward leg and negative pulses can only delete on the outward leg. The return legs hold the peak configurations. Strong positive set-both identifies physical $11$ with logical $(1,1)$, and strong negative clear-both identifies physical $00$ with logical $(0,0)$. The two remaining logical states occupy the two singleton configurations. Permuting physical coordinates if needed identifies the physical and logical labels.

The edge $00\to10$ requires $U\in(H_1,H_2)$ and $-L\in(K_3,K_4)$. The edge $10\to11$ requires $U\in(H_3,H_4)$ and $-L\in(K_1,K_2)$. Both need the same $\Delta=U-L$, hence
$$
\Delta\in(5,7)\cap(H_3+1,H_4+2).
$$
The condition is also sufficient because additions and deletions can be set independently for each logical coordinate as autonomous switches once the two intervals overlap. With $H=(1,2,4,5)$, $A$ can use $(L_A,U_A)=(-4.5,1.5)$ and $B$ can use $(-1.5,4.5)$. With $H=(1,2,9,10)$ the intervals are disjoint. In the boundary family they intersect exactly when $\alpha>0$. For such $\alpha$ take
$$
\Delta=7-\alpha/2,\qquad
U_A=2-\alpha/4,\quad -L_A=5-\alpha/4,\qquad
U_B=6-3\alpha/4,\quad -L_B=1+\alpha/4.
$$

## Why a single interacting target cannot work

An autonomous switch has a fixed lower and upper threshold. If its encoded profile takes both values, its thresholds satisfy $L<0<U$. A positive pulse then either preserves its profile or sets it to one, and a negative pulse either preserves or clears it. The strongest commands force its profile to be zero at logical $(0,0)$ and one at $(1,1)$. The remaining two profile values leave only $A\wedge B$, $A\vee B$, $A$, and $B$. Under set-$A$, the AND profile would change to $B$, which is neither itself nor the constant one. Under clear-$B$, the OR profile would change to $A$, which is neither itself nor the constant zero. Thus every nonconstant autonomous profile must be $A$ or $B$. These two types have mutually exclusive span intervals at the separated amplitudes and at the boundary $\alpha=0$.

A switch with constant-zero encoded profile can temporarily activate on a positive pulse only if it can also deactivate before the final zero. Therefore $L>0$ and its outward trigger is $U>\Delta$. A constant-one switch can temporarily deactivate on a negative pulse only if it can reactivate before zero, requiring $U<0$ and outward magnitude $-L>\Delta$. Constant-one autonomous switches never move under positive pulses and constant-zero autonomous switches never move under negative pulses.

Now suppose the device has only one switch $x$ whose threshold depends on other switches. There must be at least one nonconstant autonomous profile. Otherwise $x$ alone distinguishes at most two baseline states. Since the spans for $A$ and $B$ cannot coexist, exactly one of the following cases applies.

**All nonconstant autonomous profiles are $B$.** Here $\Delta\in(H_3+1,H_4+2)$ exceeds even the largest absolute peak for the separated amplitudes or the boundary. All constant autonomous switches are therefore fixed throughout every commanded trace. Restrict to the two logical states with $B=0$, for which $x$ must distinguish the value of $A$. Their autonomous environment is fixed during the positive set-$A$ and all negative commands. In the fixed environment $x$ has $L_x<0<U_x$. The positive set-$A$ command forces its value to be $A$ on this fiber, and identity at $H_1$ together with set-$A$ at $H_2$ requires $U_x\in(1,2)$. The negative identity-through-$K_3$ tests and clear-both at $K_4$ require $-L_x\in(4,5)$. This forces $\Delta\in(5,7)$, a contradiction.

**All nonconstant autonomous profiles are $A$.** Here $\Delta\in(5,7)$ and no constant autonomous switch can move on a negative pulse, whose magnitude is at most five. Fix either value of $A$. The two logical states in that fiber have the same autonomous environment and must differ on $x$. The $K_2$ command clears $B$ while preserving $A$, and none of the autonomous thresholds move the encoded environment on that pulse. Since $x$ takes both baseline values in the fixed environment, $L_x<0<U_x$ there. A negative pulse can only clear its occupied value. Thus the assignment on each fiber is $x=B$, and the $K_1$ identity and $K_2$ toggle force $-L_x\in(1,2)$ separately for both fibers.

Compare the two rising legs at $H_3$ starting from $(1,0)$ and $(1,1)$. The $A$-type switches start on and stay on. All constant-zero switches remain off until at least $\Delta$, and constant-one switches stay on. In this common fixed environment $x$ therefore activates in the first run at $U_x=\Delta+L_x<\Delta-1<6$. This is below $H_3$ for both amplitude choices. The second run already has $x$ occupied. After the crossing the complete physical configurations agree at the same drive and phase. Their subsequent deterministic evolutions must agree. Yet $H_3$ preserves both of these distinct logical states. This contradicts the assumption of one interacting target.

For the special case of a single monomial into $x$, its active factors give the same conclusion. In the last comparison the autonomous factors all start either on or constant-zero. If the product includes constant-zero factors, it can first turn on only at the largest upward threshold among those factors, which exceeds $\Delta$. On descent, if all required factors were activated, it turns off at the largest corresponding lower threshold. Those events come too late to prevent the merger of the two $H_3$ prefixes. A term with only initially present factors is already constant throughout those prefixes. The collision argument also covers arbitrary functions of the autonomous environment.

It follows that every realization needs $d\ge1$ and $h\ge2$ in these cases. Separately, from logical $(0,0)$ the positive commands at $H_1,H_2,H_4$ have distinct outcomes. The shared ascending path must therefore have three distinct peaks. If two of those peaks were equal, the state would be stable in the whole intervening drive interval, and the longer descent would reach the shorter peak at the same configuration and drive. It would produce the same output. Three distinct ascending peaks force at least two rising events in one leg, giving $\beta\ge2$.

## Three switches attaining all bounds together

Use independent switch $b$ for logical $B$ and encode logical $A=0$ as $(r,s)=10$ and $A=1$ as $(r,s)=01$. Set
$$
U_r(0)=-2,\quad U_r(1)=\Delta+1,\qquad
U_s(0)=\Delta-4.5,\quad U_s(1)=1.5,\qquad
L_b=-1.5,\quad U_b=\Delta-1.5 .
$$
The arguments of $U_r,U_s$ are their partner bits. Use $\Delta=11$ for $H=(1,2,9,10)$ and $\Delta=8$ for $H=(1,2,6,7)$. Each of the thresholds for $r,s$ has one nonconstant affine interaction.

A positive set-$A$ pulse adds $s$ at $1.5$ and removes $r$ at $1$ on the return. A negative clear-$A$ pulse removes $s$ at $-4.5$ and adds $r$ at $-2$ on the return. The encodings already at the requested $A$ value stay unchanged. The independent switch implements exactly the required $B$ changes at $-\!1.5$ and $\Delta-1.5$. These are all distinct from the other event levels on the same leg. The post-event states are strictly stable under both branches. A leg makes at most two flips, even when both logical values change. This attains $(3,2,1,2)$, whereas the original $00,11$ doublet also works but uses three flips on some legs.

I ran exact rational dynamics for the matched autonomous case, both three-switch doublets at both nonoverlapping choices, and the positive deformations $\alpha=1/4,1/1024$. All 224 commanded traces passed. Each autonomous variant used 16 flips over its 32 traces. Each doublet variant used 24 flips, with maximum $\beta=3$ for the original encoding and $\beta=2$ for the complementary encoding.

## Consequence for Cauchy-name inputs

The signed designated drive levels, including zero, retain their strict order with every neighboring gap at least one for the entire deformation interval $0\le\alpha\le1/4$. Nevertheless the minimum switch count is two if $\alpha>0$ and three at $\alpha=0$.

Given a machine, define $\alpha=0$ if it never halts and $\alpha=2^{-(T+2)}$ if it halts after $T$ steps. This always lies in the permitted interval and is always rational. A uniform algorithm gives rational approximations within $2^{-p}$ by simulating for $p$ steps and returning zero if no halt has been found. Such approximation algorithms uniformly give Cauchy names of the prescribed levels. An algorithm which always returned the exact minimum switch count from those names would therefore decide halting. The obstruction holds under the stated promise of rational, separated levels and this fixed finite four-state, eight-command family. An explicit numerator-and-denominator representation provides stronger input and is the case covered by the exact rational oracle. Exact rational oracle


# Unit 10. Independent waveform response profiles

Use the strict waveform model with prescribed rational leg endpoints, a stable zero baseline, and a shared positive span $\Delta$. An autonomous bit has fixed lower threshold $L$ and upper threshold $U=L+\Delta$. The input consists of a finite set of waveforms and their requested logical maps $f_w$ on $m\ge1$ labels. We count each physical leg event in its own measured leg. Chosen events are strictly interior to that leg. The formula below gives exact feasibility under arbitrary **upper** per-leg activity caps, the minimum switch count, and the entire switch–activity frontier. It does not enumerate the baseline encodings.

## Finite threshold types

Only bits varying across the baseline codes are needed for an autonomous optimum. Removing a baseline-constant bit cannot affect any other bit or endpoint and only reduces activity. Each varying bit has $L<0<U$, since both occupancies have to be stable at zero. Equivalently, $0<U<\Delta$.

Collect every measured endpoint $h$, including zero. For a fixed span, cut $(0,\Delta)$ at the values $h$ and $h+\Delta$ that lie inside it. Within each open cell the comparisons of $U$ and $U-\Delta$ against all endpoints are fixed. Hence each waveform has a fixed one-bit map $\rho_w$ and a fixed event count $e_{w,\ell}(v)\in\{0,1\}$ on each leg, conditional on initial bit $v\in\{0,1\}$. A rise crossing $U$ sets the bit, and a fall crossing $L$ clears it. Thus $\rho_w$ is either identity, SET, or RESET, determined by the last threshold crossing if any. To measure activity, count only those crossings that actually change the bit. This accounts for arbitrarily many reversals.

It suffices to sample one rational span in each open interval cut out of $(0,\infty)$ by the positive differences between measured endpoint values. The order of cuts can change only at such a difference. Within a span interval the cell types and their event lists are constant. A strict feasible system of bits can first perturb its individual thresholds to avoid the finitely many cut equalities and then perturb its common span off the critical differences. All realized events are interior, and every measured endpoint is strictly stable for the occupancy that occurs there. These finite margins preserve every commanded trace and its measured activity. Even a cut equality that never triggers is removable, since its corresponding branch is inactive at the affected endpoints. The selected samples therefore cover every relevant strict device.

## Möbius formula for injective encodings

Fix one sampled span. Use a formal variable $z_{i,w,\ell}$ for the number of flips from logical source $i$ on leg $\ell$ of command $w$. Let $\Pi_m$ be the partition lattice of the logical labels ordered by refinement, with $\hat0$ the singleton partition. For $\pi\in\Pi_m$ and for one threshold cell, impose equality among all logical bits in each block of $\pi$. For an identity-response command also equate $i$ with $f_w(i)$ for every $i$. Take equivalence closure of these requirements. For every SET-response command force the bit on its image $f_w([m])$ to be 1. For every RESET-response command force it on that image to be 0. Conflicting force requirements give no choices. These are exactly the one-coordinate constraints for the requested table.

For each resulting equivalence class $C$, let $V_C\subseteq\{0,1\}$ contain its permitted values. The cell contributes the polynomial

$$
\prod_C\left(\sum_{v\in V_C}\prod_{i\in C}\prod_{w,\ell}
    z_{i,w,\ell}^{e_{w,\ell}(v)}\right).
$$

Let $W_\pi(z)$ be the sum of these contributions over the threshold cells. It enumerates all one-bit label profiles of the cell types for which $\pi$ is enforced. Then the generating polynomial for injective encodings on $n$ ordered straddling bits is

$$
\boxed{
P_n(z)=\sum_{\pi\in\Pi_m}\mu(\hat0,\pi)W_\pi(z)^n,
\qquad
\mu(\hat0,\pi)=\prod_{B\in\pi}(-1)^{|B|-1}(|B|-1)!.
}
$$

In particular every coefficient is a nonnegative integer. The count uses cell types and ordered bits, so different real parameter values within a cell are represented by one type.

To prove the formula, a product in $W_\pi^n$ chooses each coordinate independently, adds the corresponding leg activities and enforces equality on every block of $\pi$. For a fixed ordered assignment of these coordinate profiles and cell types, let $\lambda$ be the equality partition of its full encoded words. Its monomial occurs precisely in the contributions for $\pi\le\lambda$. The sum of their Möbius weights is $1$ if $\lambda=\hat0$ and zero otherwise. This argument is coefficientwise, so cancellations never obscure feasibility at a specified activity vector. It also applies to the empty device through $W_\pi^0=1$.

Every counted assignment has an actual strict realization. Select distinct upper thresholds inside their assigned open cells, even when several bits use the same cell. Their lower thresholds are distinct too, since the span is shared. At each commanded endpoint all bits are strictly stable in the required occupancies, by their one-bit traces. Within a rise, an occupied bit's lower threshold cannot be crossed in the unstable direction. Within a fall, an inactive bit's upper threshold cannot be crossed in the unstable direction. Thus the distinct thresholds give strict unique winners and the cell event counts are exact. Choosing rational values inside the cells gives a rational device at the prescribed drive levels.

## Resource decisions and checks

For any upper cap array, look for a positive coefficient of $P_n$ whose exponents are componentwise below the caps, at any sampled span. A test for maximum activity $B$ checks exponents bounded by $B$. A test for another monotone resource, such as total up or down events, sums the relevant exponents instead. For an optimum one only needs $0\le n\le m-1$. From any injective encoding keep one coordinate that separates a currently indistinguishable pair, and repeat. After at most $m-1$ steps the retained coordinates still distinguish every label. Autonomous dynamics project exactly and all upper activity caps survive. Thus no larger $n$ can be required to attain an undominated switch–activity point. The same deletion first discards any constant baseline coordinates that do not straddle zero. This is why the rule covers all autonomous optima, even though its polynomial need not count devices padded with irrelevant constant coordinates.

The rule decides when interactions are necessary on any table already known to be realizable by the general waveform quotient. It permits autonomous maps that do not commute for signed commands. For example, one positive pulse can SET and one negative pulse can RESET on the same bit, with the order of occurrences deciding the last written value. Conversely an autonomous swap is impossible under any single waveform because no one-bit map reverses a bit. The simple four-state one-pulse reset has switch–maximum-leg frontier $(2,2),(3,1)$.

Exact independent replay compared 3,097 table–span–size polynomials against exhaustive numeric devices with explicit rational thresholds and strict event simulation. The cases include signed multi-reversal commands, zero-event holds, impossible swaps, and 230 nonempty count polynomials. This validates multiplicities and full leg-activity exponent vectors, not just the minimum switch count.


# Unit 11. An exact state-separating pair cover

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


# Unit 12. Independent clamp maps and reciprocal restrictions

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


# Unit 13. Common-device synthesis for uncertain waveform levels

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


# Unit 14. Exact level representations and decision boundaries

The finite waveform quotient decides realization given the ordered reversal levels, and exact switch minimization is decidable for rational reversal levels supplied as rational numbers. This changes if the input gives only computable Cauchy names. The distinction already appears with a fixed piecewise-linear template and a single unknown height. The model throughout is strict aligned quasistatic switching with a freely selectable common positive span.

## One pulse suffices for undecidable feasibility

Given a program $e$, define a nonnegative computable real $a_e$ to be zero if $e$ never halts and $2^{-(T+1)}$ if it halts after $T$ steps. Its Cauchy name is uniform in $e$. To approximate it within $2^{-k}$, simulate $e$ for $k$ steps and return the known value if it halts, or zero otherwise. A future halting time makes the error less than $2^{-k}$. Connecting the three vertices $(0,0),(1/2,a_e),(1,0)$ gives a continuous waveform with a computable uniform Cauchy name. Even though every amplitude here is rational, its name does not necessarily reveal the numerator and denominator.

Prescribe a two-state reset with distinct baselines. If $a_e=0$, the drive is constant and strict baseline stability prevents every flip. The reset is impossible. If $a_e>0$, a single bit with upper threshold $a_e/2$ and any negative lower threshold resets both states to its occupied code. Thus a total exact realizability algorithm on these names decides halting. This applies when the input names may be inspected as program text as well as when they are accessed by an approximation oracle.

This argument uses collapse of the height to zero. For a single pulse with promised positive height, scaling all thresholds and the common span by the same positive factor makes the exact switch count independent of the height. A positive lower bound on this single amplitude therefore precludes this particular obstruction.

## Promised-realizable tables with exact minima of one or three

There is also undecidability of **exact switch count when every instance is realizable**. Use two states $X,Y$ and two prescribed commands. The first waveform is

$$
P=(0,1,0),
$$

and must act as the identity. The second is

$$
Q_a=(0,1+a,0,1/2,0),
$$

and must reset both states to $Y$. The two commands stay nonnegative and have only positive excursions of size at least $1/2$. Assign rational fixed times to their displayed vertices. Varying $a$ changes the uniform waveform by at most the change in $a$, so the halting-name construction remains computable. The terminal excursion of $Q_a$ is denoted $R=(0,1/2,0)$.

**If $a>0$, the minimum is one.** Encode $X$ as off and $Y$ as on. Use the upper threshold $1+a/2$ and a negative lower threshold. The first command leaves both values unchanged. The first excursion of $Q_a$ sets the bit on, and its terminal excursion retains that value. No zero-bit device can encode two distinct states.

**If $a=0$, the minimum is three.** As $Q_0$ is $P$ followed by $R$ and $P$ is the identity, $R$ itself must reset both baselines to $Y$. Write $S$ for the short peak of $R$ from $X$. It contains both encoded supports. It cannot equal the baseline of $X$, since a stable zero baseline cannot start deleting on the descending part of a nonnegative pulse. If it equaled the baseline of $Y$, that configuration would be stable at both zero and $1/2$. Rising from $Y$ to $1/2$ would then leave it unchanged. The two short peaks would coincide. Their longer rises would also coincide, contradicting the two different outputs of $P$. Hence $S$ strictly contains both baselines and has at least two occupied bits. The longer rise from $X$ must strictly extend $S$. If the two sampled peaks coincided, the two falls would have the same endpoint. So at least three bits are required.

For a matching three-bit device, use $X=\varnothing$, $Y=\{u\}$ and two more bits $v,w$. From $X$ the short rise adds $v$ then $u$, and the short fall removes $v$. The long rise adds $w$ after those two additions, and the long fall removes $u,v,w$ in that order. From $Y$, both excursions hold. Use common span 2. Set the upper thresholds of the three selected ascending edges to $1/10,1/5,3/4$. Give the short selected deletion lower threshold $3/20$. Give the three long selected deletions lower thresholds $3/5,3/10,1/20$. These chosen ascending and descending cube edges are disjoint. On every unused edge use upper threshold $5/4$. All comparisons are strict. In particular the last long deletion at $1/20$ leaves the empty code at a field below its earliest upper threshold $1/10$. This device realizes $P$ and $PR=Q_0$ as required. Exact replay checks 15 events with minimum field margin $1/20$.

Thus the exact minimum on the promised-realizable family is 3 when the two positive peaks are equal and 1 when they differ. Feeding $a=a_e$ to any total exact-minimum algorithm would decide halting. The obstruction is present with known template times and exact fixed nonzero excursions. It still uses a parameter-dependent equality of two reversal levels, so it does not establish undecidability under a known positive separation between all distinct reversal levels.

## What a finite skeleton still decides

A supplied finite list of monotone legs with the complete **weak order** of their endpoints determines the normalized crossing words. The quotient then decides unbounded realizability without needing magnitudes. If the endpoints are computable reals and a known $\rho>0$ separates each pair that is distinct, approximations of error less than $\rho/8$ determine that order, including which entries coincide. This restores the unbounded decision for that promise. It does not by itself provide the exact comparisons of linear combinations of levels used in fixed-hardware threshold optimization.

For exact rational levels those linear comparisons already give the finite minimum-switch search. With computable level names and strictly interior chosen events, feasibility at a fixed switch count is semidecidable. Enumerate discrete traces and rational threshold assignments and certify all their strict comparisons using increasing precision. Rational assignments suffice whenever the strict real feasibility region is nonempty. Such a search confirms realizations with a positive margin, while the example above explains why it cannot always certify the absence of smaller realizations. Unrestricted black-box continuous waveforms need not supply any finite skeleton at all. The two reductions here already apply within fixed finite templates, so no assumption about detecting turns in a more general input is needed.


# Unit 15. Quantized command amplitudes

A table specifies a finite set of logical states and \(q\ge1\) ordered commands. Command \(s\) rises from zero to a designed peak \(H_s\) and falls to zero. Work in the strict separated-event common-span model with ideal real threshold coefficients. Fix full scale by requiring \(0<H_1<\cdots<H_q=1\). At precision \(b\in\mathbb Z_{\ge0}\), the allowed positive levels are
\[
G_b=\{j2^{-b}:1\le j\le2^b\}.
\]
Zero is provided separately as the baseline. Count \(n\) installed switches, \(\beta\) as the greatest number of flips on any command leg, \(d\) as the largest interaction degree, and \(h\) as the number of nonconstant threshold terms. Precision \(b\) counts the grid resolution available to the command designer. In particular, \(q\) distinct positive peaks require \(b\ge\lceil\log_2 q\rceil\).

**Theorem.** The complete Pareto frontier of \((n,\beta,d,h,b)\) is computable exactly. In particular, any joint query on upper bounds for these resources is decidable, including queries that omit some bounds.

**Proof.** Use the four-resource theorem for designed positive pulses in strict mode to compute its frontier and retrieve a rational realization of each point. For each witness, divide all its field levels, threshold coefficients and common span by its largest peak. All physical comparisons and counted resources survive this positive rescaling.

Fix one normalized witness. Form a finite list of strict inequalities involving its peaks. Include positive adjacent spacings from zero through \(H_q\), each peak's strict stability inequalities against both threshold branches, and the inequalities placing every event below the peak of its command. For a stability check use the lower branch of an on bit and the upper branch of an off bit. Let \(\eta\) be one third of the smallest gap on this list. Any peak perturbation of magnitude less than \(\eta\) preserves every listed inequality, including spacings between two moved peaks. It preserves the full traces. The same rising events win at their original fields and are followed by the same stable peak configuration. Starting from that configuration above the first falling trigger, the descent has the same winning events in the same order. Winner margins, post-event stability, and baseline checks concern fields that have stayed fixed. The output codes and all four original counts therefore stay fixed.

Choose \(b\) with \(2^{-b}<\eta\) and round each \(H_s\) down to its grid point in \(G_b\). The rounded peaks remain positive and strictly ordered. The largest peak stays at one. For \(q=1\), use \(b=0\) directly. Let \(B\) be the maximum of these sufficient precisions over the finite four-resource frontier. The rational data permit exact comparisons when computing \(B\).

Every achievable four-vector is componentwise at least one original frontier point. This follows by descending on the sum of the four nonnegative integer counts. The rounded witness for that frontier point uses at most \(B\) bits. Accordingly any feasible five-vector at \(b>B\) is dominated, even if its four counts are already optimal.

For each \(0\le b\le B\), choose \(q-1\) distinct levels below one from \(G_b\), placing them in increasing order. There are \(\binom{2^b-1}{q-1}\) assignments, with zero assignments when \(q>2^b\). For each assignment, compute the complete four-resource frontier at prescribed rational reversal levels. Adjoin \(b\) to its vectors and take the undominated members of the finite union. Discarding a four-vector at a fixed assignment is safe because its dominator there uses the same grid. This proves both claims. \(\square\)

The cutoff uses margins of exact witnesses and can be conservative. The new coordinate accounts for command height quantization with an ideal device and exact prescribed grid levels. Threshold fabrication precision, drive jitter and measurement uncertainty require separate resource definitions.

## Exact controls

The standalone replay control uses exact rational arithmetic. It starts with an interacting three-switch device for a short reset and long identity, with peaks \((21/5,7)\). It verifies all nine events at those levels, after rescaling to \((3/5,1)\), and after rounding to \((19/32,1)\) using the conservative cutoff \(b=6\). The same device also works at the one-bit peaks \((1/2,1)\). A short peak at \(3/4\) is rejected because it coincides with the next trigger. Zero bits cannot specify two distinct positive peaks.

A separate two-state table has a short identity and long reset. Its complete five-resource frontier is the single point \((1,1,0,0,1)\). The one-bit grid and one autonomous switch attain it. Distinct logical baselines require at least one switch, the reset from the other state requires a flip, and the table needs two distinct positive peaks.

Run the controls with `python3 waveform/digital_input_precision_checks.py` from the `hysteretic` directory.


# Unit 16. Slew-limited computation and joint resource decisions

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


# Unit 17. Precision--time tradeoffs

A 32-state machine on at most seven switches has no fastest realization under the prescribed worst-case clock. Its runtime infimum is \(6\) and is approached from above. The example uses two positive single-peaked commands, one shared hysteresis span, positive settling time per flip, and no restrictions on the encoding beyond injectivity and the switch cap.

## Machine and clock

Take 32 logical states with a distinguished state \(R\). The short command resets every state to \(R\), while the height-one command is the identity. Both start and end at drive zero. The short height \(H\) may be freely chosen with \(0<H<1\). Impose \(n\le7\) installed switches and set \(v=\tau=1\) in the chosen units. For each trace with command height \(H_s\) and total flip count \(F_{is}\), its time is \(2H_s+F_{is}\). The measured time \(T\) is the maximum over both commands and all initial states.

Two versions of precision are useful.

| Precision cap | Exact optimal worst time at the cap |
|---|---:|
| Command heights are multiples of \(2^{-b}\). Thresholds are unrestricted in precision. | \(6+2^{1-b}\) for \(b\ge1\) |
| Command heights and all event levels are multiples of \(2^{-b}\). | \(6+14\cdot 2^{-b}\) for \(b\ge4\) |

These are cap conventions for fractional dyadic precision. The second construction puts all thresholds, including unvisited thresholds, on that same grid. Numerical magnitudes stay bounded independently of \(b\). In each version the displayed points are nondominated in the pair \((b,T)\) among all encodings and devices under the switch cap.

## Lower bound over all encodings

Identify each physical configuration with its set of occupied switches. Strict stability of a fixed configuration holds on an interval in drive, because its threshold values are fixed whenever the configuration is fixed. In particular, if two copies of that configuration are stable at different drive values, they have the same final state on a common monotone suffix. This uses no restriction on the threshold table beyond determinism and strict stability. Strict waveform model

Suppose the height-one command has at most four flips from each source. For each nonroot baseline \(A\ne R\), the short command must add at least one switch. With no rising event, \(A\) remains stable through the whole round trip and cannot reset. The high command must add at least one further switch after the short peak. Otherwise the two peaks are the same stable configuration and their descending suffixes agree, despite their different target baselines. Since high is the identity, it has equally many rises and falls. The four-flip cap now forces exactly one short addition and exactly two high additions and deletions.

For each \(A\ne R\), let \(x\) be its first addition and \(y\) its second. Its short peak \(P=A\cup\{x\}\) contains \(R\), since the short fall only deletes. Its high peak is \(Q=A\cup\{x,y\}\). On the high fall, removing \(y\) first would land at \(P\) with strict post-event stability. The common descending suffix would then return to \(R\), so high must remove \(x\) first and pass through \(C=A\cup\{y\}\). Each nonroot source therefore determines a Boolean square with vertices \(A,P,Q,C\).

The 31 squares are pairwise disjoint and avoid the root baseline. Here are the required noncoincidences.

- The \(P\) vertices are distinct because equal configurations at the short peak have a common rising suffix to height one and thus the same high target. The \(Q\) vertices are distinct by their high targets. The \(C\) vertices are likewise distinct by their stable high-fall suffixes.
- No \(P\) equals a \(Q\). A configuration stable at both peaks stays fixed on the rise between them, contrary to the further high addition. No \(P\) equals a \(C\), since they descend to \(R\) and a nonroot source, respectively. If \(Q_A=C_B\), their descending suffixes give \(A=B\), after which their different sizes rule out equality.
- No \(P_A\) is a baseline \(B\). Stability at both baseline and short peak would put the rise from \(B\) at that same short-peak configuration and give the same high target \(A\). Then \(B=A\), which has smaller size than \(P_A\). If \(Q_A\) equals a baseline, the argument from stability at zero and one is the same. If \(C_A\) equals a baseline, it must descend to that baseline unchanged, again contradicting its size and high target.

There are at least \(4\cdot31+1\) configurations, so exactly seven switches are necessary under the hardware cap in this four-flip branch. The 62 distinct vertices of types \(P,Q\) and the root are supersets of \(R\). If \(|R|\ge2\), there are at most \(2^5\) such supersets. Thus \(|R|\le1\).

**If \(R=\{r\}\).** No nonroot \(A\) contains \(r\): then both \(A\) and \(C\) would use extra distinct vertices in the \(r=1\) slice, which has only one unaccounted slot after \(P,Q,R\). Thus the first addition of every nonroot square is \(r\). The 31 pairs \(A,C\) are disjoint matching edges on the six-bit slice \(r=0\), and their translates by \(r\) are the pairs \(P,Q\). The squares leave two vertices unmatched in each slice. Since \(R\) is unmatched, the empty vertex in the \(r=0\) slice is unmatched. Every matching edge occupies one even- and one odd-weight vertex, so the other unmatched vertex has odd weight. The six-bit all-ones vertex has even weight and is matched. As a maximum vertex it must be of type \(C\), for an \(A\) of weight five. That source has one short addition and five short deletions, so its short flip count is six.

**If \(R=\varnothing\).** The 31 squares leave four unmatched vertices. Their weight polynomial is divisible by \((1+z)^2\), since the full cube has weight polynomial \((1+z)^7\) and each square contributes \(z^{|A|}(1+z)^2\). The unmatched vertices consequently have two weights of each parity, and the sums of their even and odd weights coincide. The empty vertex is unmatched. If the weight-seven vertex were unmatched as well, the other even weight would have to be \(7\) plus the remaining positive odd weight, impossible in seven bits. The weight-seven vertex occurs as a square top \(Q\), so its source \(A\) has weight five. The short reset then has seven flips.

Thus every encoding in the four-flip high branch has a short trace of at least six flips. It follows that \(T\ge6+2H>6\). Outside that branch some high trace has at least six flips, because an identity trace has an even total. Thus \(T\ge8\). These bounds hold over all encodings, not only the construction below.

## A matching device

Use five data switches \(d_1,\ldots,d_5\), a reset flag \(r\), and a continuation flag \(y\). Encode \(R\) by \(r=1\) with all other bits zero. Encode the other 31 states by the nonempty data subsets with both flags zero. Every edge has common span \(\Delta=2\). For any \(0<H<1\) choose levels

\[
0<\ell_1<\ell_2<\cdots<\ell_5<u<\min(H,1/2),\qquad
0<\ell<u,\qquad \max(H,1/2)<h_y<1.
\]

The full lower-threshold rules are

| Switch | Other-bit environment | Lower threshold |
|---|---|---:|
| \(d_j\) | \(r=1,y=0\) | \(\ell_j\) |
| \(d_j\) | Otherwise | \(-1/2\) |
| \(r\) | \(y=0\) | \(u-2\) |
| \(r\) | \(y=1\) | \(1/2\) |
| \(y\) | \(r=0\) | \(\ell\) |
| \(y\) | \(r=1\), data nonempty | \(h_y-2\) |
| \(y\) | \(r=1\), data empty | \(-1/2\) |

Every upper threshold is the appropriate lower threshold plus two. Unoccupied data bits therefore have upper thresholds at least \(3/2\) and never rise on either command.

From a nonroot baseline, \(r\) rises at \(u\), with all data stable because \(\ell_j<u\). On the short command the continuation flag stays off. The falling drive clears exactly the occupied data bits at their pairwise distinct levels, with \(r\) staying on. This reaches \(R\). On the high command \(y\) rises at \(h_y\) after \(r\). The data thresholds now hold their values throughout the fall. The descending drive clears \(r\) at \(1/2\) and \(y\) at \(\ell\). At the last event, \(r\)'s upper threshold returns to \(u\), which is strictly above \(\ell\), so no opposite event is induced. From \(R\), both commands have zero flips. The stable baselines, stable peaks, pairwise distinct event levels within each leg, and inequalities above give strictly stable landings throughout.

The largest short count is \(1+5=6\), and the highest count is four. Thus the exact optimum at a fixed height \(0<H<1\) is \(T=6+2H<8\). Letting \(H\) decrease proves real-runtime infimum six without attainment.

## Exact dyadic values

For height-only precision set \(H=2^{-b}\), \(u=3H/4\), \(\ell_j=jH/8\), \(\ell=H/8\), and \(h_y=3/4\), with \(b\ge1\). Every device in the four-flip high branch has \(H\ge2^{-b}\), so the construction attains the optimal time. Its time is at most seven and improves strictly with each additional bit. The other devices have worst time at least eight.

For common precision on all event levels, put \(\delta=2^{-b}\). The lower-bound trace has one short rise and at least five short falls. The first falling threshold must be strictly below the lone rising threshold, because the rise leaves a strictly stable configuration and there are no further additions before the peak. The falls are strictly decreasing at positive levels, so there are at least six distinct positive grid values strictly below \(H\). Thus \(H\ge7\delta\).

Take \(H=7\delta,\ u=6\delta,\ \ell_j=j\delta,\ \ell=\delta,\ h_y=3/4\) for \(b\ge4\). This makes all thresholds dyadic on the stated grid, gives \(H\le7/16\), and achieves the lower bound \(6+14\delta<8\). A smaller bit cap cannot give an equal or faster time in the four-flip high branch, and the other branch remains at least eight. Each of the infinitely many displayed points is therefore nondominated. The claims use the seven-switch cap and the specified additive clock.

An independent rational event replay checked all 32 initial states and both commands for height-only \(b=1,\ldots,8\), common-grid \(b=4,\ldots,8\), and the fixed-height example \(H=7/8\). All 896 traces had the requested endpoint, unique winners, strictly stable landings, and maximum short and high flip counts of six and four.

## All-size capacity and hardware at the fastest time

The square argument also gives an exact capacity theorem for any number of logical states. Write \(S_e(d)=\sum_{j=1}^e\binom dj\) for \(d\ge0\), with binomial coefficients zero outside their range. For an even integer \(e\ge2\) and \(n\ge2\), the largest reset/identity machine realizable on at most \(n\) switches, with short flip count at most \(e+1\) and high flip count at most four, has

\[
m_{\max}=1+S_e(n-2).
\]

The value is one for \(n=0,1\). Indeed a nonroot source would require the disjoint square and the separate root baseline, at least five vertices. These cases allow the empty device.

**Independent lower-bound audit.** For any nonroot baseline \(A\) the preceding square proof gives a disjoint square \(A,P,Q,C\), exactly one short rise, and \(|P\setminus R|\le e\) short deletions. If \(R\ne\varnothing\), both \(P,Q\) strictly contain \(R\). The disjoint edges \(P\to Q\) each use one distinct even-relative-weight vertex at weight \(2,4,\ldots,e\) in the Boolean cube above \(R\). If there is a nonroot source, this cube has positive dimension \(d'=n-|R|\). Pascal's identity gives

\[
\sum_{j=1}^{e/2}\binom{d'}{2j}=S_e(d'-1)\le S_e(n-2).
\]

The right side counts at least all those vertices, so \(m-1\le S_e(n-2)\).

If \(R=\varnothing\), each nonroot square has bottom weight \(a\) with \(1\le a\le e-1\). When \(a\) is odd, its two middle vertices have even weight in \(2,\ldots,e\). When \(a\) is even, its bottom and top vertices have even weights in the same range. The disjoint squares thus use two distinct even-weight vertices of those levels per nonroot source. Again use Pascal and then

\[
\left\lfloor\frac12\sum_{j=1}^{e/2}\binom n{2j}\right\rfloor
=\left\lfloor\frac{S_e(n-1)}2\right\rfloor
\le S_e(n-2),\qquad
S_e(n-1)=2S_e(n-2)+1-\binom{n-2}{e}.
\]

This gives the same upper bound. Applying the argument at the installed switch count also covers devices with fewer switches, by monotonicity of \(S_e\).

**Attainment.** Use \(d=n-2\) data bits and the two flags of the preceding construction. Use the root with \(r\) alone occupied and any \(m-1\) distinct nonempty data subsets of size at most \(e\). The short and high counts at a nonroot source with data support \(A\) are \(1+|A|\) and four. Both counts at the root are zero. For example take \(H=1/2\), \(u=3/8\), \(h_y=3/4\), \(\ell_j=j/[4(d+1)]\), and \(\ell=1/[8(d+1)]\) in the same threshold table. The argument works for every permitted subset and supplies any capacity below the maximum as well. The construction and counting agree at the first hardware sizes and saturate the total square count when \(e\ge n-2\).

| Installed switch cap \(n\) | Capacity for \(e=2\) | Capacity for \(e=4\) | Capacity for \(e=6\) |
|---:|---:|---:|---:|
| 0, 1, or 2 | 1 | 1 | 1 |
| 3 | 2 | 2 | 2 |
| 4 | 4 | 4 | 4 |
| 5 | 7 | 8 | 8 |
| 6 | 11 | 16 | 16 |
| 7 | 16 | 31 | 32 |
| 8 | 22 | 57 | 64 |

An exact rational event replay of the saturated constructions at \(n=2,\ldots,8\) and \(e=2,4,6\) checked 618 traces, with unique winners, stable landings, the requested output, and the stated flip counts.

**Fastest time.** For every \(m\ge2\), any nonroot state must add at least once on short and once more on high. High returns that source to itself, so it costs at least four flips and time six. To attain time six, positivity of \(H\) forces every short trace to use at most five flips. Apply the capacity theorem with \(e=4\). Conversely \(H=1/2\) and that construction give worst time six. Hence the exact fewest switches at the fastest time is

\[
n_{\rm fast}(m)=2+\min\left\{d\ge0:\ \sum_{j=1}^4\binom dj\ge m-1\right\},
\qquad m\ge2 .
\]

For \(m=32\), this is eight, since \(S_4(5)=30\) and \(S_4(6)=56\). The seven-switch infimum remains unattained, while an eight-switch device reaches the same time. For \(m=1\), the empty device gives the fastest time two, from the height-one slew alone.


# Unit 18. Dyadic timing: exact finite formulas

The finite switch cap and exact dyadic budget decisions are sound under the strict aligned model and the stated held-drive timing convention. The all-precision optimum is an infimum and requires a separate attainment test.

- **Clock convention.** With no prescribed dwell except the fixed delay at each strict flip, run each moving segment at speed \(v\). The total distance for command \(s\) is \(2H_s\). Add exactly one delay \(\tau\) for each of its \(F_{is}\) flips from source \(i\). The old activity \(B\) counts the maximum on a single leg, while runtime uses the sum of both legs within each trace. The formula describes the minimum completion time if \(v\) is a speed cap instead of an exact commanded speed. Thresholds respond to drive and switch configuration, with no extra dynamics during a hold.

- **Finite hardware reduction.** Let \(b_0=\lceil\log_2 q\rceil\). The peaks \((2^{b_0}-q+s)/2^{b_0}\) for \(s=1,\ldots,q\) are consecutive positive grid points ending at one. The band from zero need not have their common spacing. The pairwise clock compiler accepts these prescribed levels and gives a fixed reference. In larger hardware, a witness with no smaller value in any other coordinate can be replaced by it. If the witness improves \(B\), few-event compression applies. If it improves \(h\), or has \(r=0\), few-term compression applies. Use a positive reference upper bound on \(h\) to include the zero-term case. If it improves \(T\), every trace has fewer than \(T_0/\tau\) flips, so \(\lfloor T_0/\tau\rfloor\) is a safe integer cap. No allowable precision improves \(b_0\). Both reductions keep the original heights and each surviving trigger level. Deleted events remove their holds, so time never increases. This is a direct replacement argument for each feasible upper-cap query. With a charged finite \(b\), the sublevel below any fixed resource vector has only finitely many possible times. Pairwise clock · Few-event and few-term reductions

- **Dyadic feasibility and exact timing caps.** Fixing hardware and traces fixes their integer counts. Coefficient support sizes can be treated as upper bounds, or nonzero coefficients can be enforced by enumerating their signs. After eliminating coefficient variables and the span, cut by all rational affine bounding hyperplanes. On each accepted relatively open face the timing caps hold, including weak caps that cut out lower-dimensional pieces. For its affine hull, clear denominators to obtain \(Ax=d\) with integer \(A,d\). Smith normal form reduces dyadic feasibility to the odd parts of diagonal entries dividing the corresponding transformed right-hand sides, along with consistency of the zero rows. An equivalent computation without transformation matrices compares the column lattices of \(A\) and \([A\mid d]\). If ranks agree, the index is the ratio of their maximal nonzero determinantal divisors, and it must be a power of two. A single dyadic affine solution makes all dyadic points dense in the affine hull by rationally parametrizing the free Smith coordinates. Thus every accepted face with a dyadic-solvable affine hull contains a dyadic height vector. Threshold coefficients, span, and runtime remain rational coordinates. Only the command heights are subject to the dyadic condition.

- **Infimum and attainment.** Subdivide accepted faces by the identity of a maximizing affine time expression. On each dyadic-solvable part the infimum equals its real minimum on the closure, by density and continuity. Rational linear programming gives that value. Reimpose the resulting rational time as a weak cap and repeat the dyadic face test to check attainment. For instance \(H_1=1/3\) is a real feasible face that has no dyadic point, whereas \(H_1\le1/3\) with \(0<H_1<1\) contains dyadics. Exact rational time-cap input is used here.

## Hand controls and exact replay

Set \(v=\tau=1\). For two states, let the short command be identity and the long command reset both states to state 1. A changing longest trace requires at least one flip, giving \(T\ge3\). Also \(n,B,b\ge1\). A one-switch device with lower threshold \(-1/4\), upper threshold \(3/4\) and peaks \(1/2,1\) attains \((n,B,r,h,b,T)=(1,1,0,0,1,3)\). This is the complete frontier of that table.

A separate fixed-encoding control takes \(A=0000\), \(B=0011\), \(C=1111\). Both commands fix \(A,C\). The short command sends \(B\) to \(A\), and the long command sends \(B\) to \(C\). The short trace from \(B\) needs at least one addition before its return, since the starting baseline is strictly stable. It then has at least three occupied switches to clear. The long trace to the full word must make exactly two additions and no deletions. For \(x=H_1\), these bounds are attained simultaneously by rising through \(0111\) at \(x/2\) and \(1111\) at \((x+1)/2\), and by falling from \(0111\) through \(0101,0100,0000\) at \(x/3,x/4,x/5\). Use common span 2, set each chosen edge to its trigger, and use lower threshold \(-1/2\) on unused edges.

Thus the fixed-encoding optimum is \(4+2x\), the grid optimum is \(4+2^{1-b}\), and the all-precision infimum 4 is unattained. This controls the open-boundary optimization step with actual strict trajectories. It does not assert the same infimum when the encodings are free. The standard-library replay checks the one-switch case and all 120 short-peak placements at bit depths 1 through 6 through the independent exact waveform verifier. Exact control · Waveform replay

The separate clocked query matched the one-switch optimum at bit caps 1 through 3, accepted the exact weak deadline 3, and rejected both a deadline of 2.99 and an undersized bit cap of zero. The waveform oracle dependency uses Python 3.10 or newer.


# Unit 19. A simultaneous resource optimum for counter and reset

The short positive pulse advances a three-state counter, \(0\to1\to2\to0\), and the long pulse resets every state to zero. Both start and end at zero. With a unit slew and one time unit of held-drive settling per event, and with the longest peak fixed at one, the simultaneous resource minimum is

| Resource | Minimum |
|---|---:|
| Installed switches | 3 |
| Maximum events on a measured leg | 2 |
| Maximum interaction degree | 1 |
| Nonconstant threshold terms | 3 |
| Dyadic grid bits | 1 |
| Worst completion time | 6 |

A hand construction attains all six coordinates. The lower bounds allow arbitrary switch counts, arbitrary multilinear degree, any positive common span, and any permitted dyadic short peak. They use strict baseline and peak stability, deterministic crossings, and monotone occupation on each commanded leg. No threshold feasibility solver enters the proof or replay. Original table and hand witness · Exact verification receipt

## Cycle and ordered-height pruning rules

Write \(E_i\) for baseline \(i\) and \(P_i(H)\) for the stable peak reached by a pulse of height \(H\). For any permutation cycle of length \(m>1\) in one command, its \(m\) peaks are distinct since they descend to distinct destinations. No such peak equals any baseline \(E_j\). If it did, strict stability of \(E_j\) at both zero and \(H\) would make that configuration stable at every intermediate drive. The peak would descend to \(j\), and the command would fix \(j\), contrary to its belonging to the nontrivial cycle. The \(2m\) distinct configurations force at least \(\lceil\log_2(2m)\rceil\) installed switches. For this counter that means at least three.

For increasing heights \(H_s\), each source follows one rising prefix, so its peak masks are nested. If two consecutive outputs differ, their peak masks must differ. A common peak configuration would be stable between the two heights, and descent from the larger height would then reproduce the smaller-height output. Include the initial baseline as a zero-height sample with identity output. For each source and prefix of command heights, the number of output changes is a lower bound on the additions in the full rising excursion. If the last output is the source, every addition must also be undone on descent. These are direct per-row event and timing bounds, independent of the number of switches.

Here source zero has outputs \(0,1,0\) over the zero, short, and long heights. Its long trace must therefore add at least two switches and delete at least two. This gives the two-event leg lower bound and a worst time of at least \(2+4=6\) under the unit clock. Two distinct positive grid points ending at one require at least one bit.

## Why two interaction terms cannot count to three

An autonomous switch occupied at a stable zero baseline cannot turn off in a positive pulse, since its fixed lower threshold is negative. Thus its baseline value is nondecreasing around the counter cycle and must be constant on the three states. Starting at that common value, its entire history under the counter command is the same across all three sources. This allows autonomous switches to move. Only equality of their profiles across the sources at a fixed sample is used.

If there are at most two nonconstant terms, distinguishing the three baselines now requires exactly two dependent switches \(A,B\), each with one term. Both of their baseline bits vary. If either switch's term omitted the other dependent switch, that switch would see a fixed history of autonomous inputs under the counter. Given that history its binary trajectory depends only on its own initial bit. Iterating the command on its bit is then a deterministic map of a two-element set, which cannot carry a nonconstant period-three sequence. Thus each of the two terms contains the other dependent switch as a factor. This holds even if terms also have autonomous factors of arbitrary degree.

Project the baselines and the short peaks to \(A,B\). There are three distinct projected baselines and three distinct projected peaks because the autonomous profiles agree across the respective source samples. Each peak contains both endpoint baseline masks. A baseline of \(11\) would force both its incident peaks to be \(11\), so the three baselines must be \(00,10,01\). Name the two switches so the cycle is \(00\to10\to01\to00\). The middle peak must be \(11\). The other two peaks must be \(10\) and \(01\), respectively. In the trace \(01\to00\), switch \(A\) is off throughout by alignment. Switch \(B\)'s only term thus vanishes throughout, and its lower threshold is just its fixed bias. This bias is negative at the occupied zero baseline, so it cannot trigger a deletion at positive drive. This contradicts the counter and proves the three-term bound. It also rules out degree zero.

The replay independently enumerates the 576 assignments of distinct baseline masks and peak masks on two hypothetical dependent switches. Exactly six satisfy the inclusion conditions, and each has the constant-bias deletion obstruction. This enumeration checks the final small geometry without using the waveform solver. Independent replay

## Attainment and time replay

Use one-hot baselines \(a,b,c\), with successor order \(a\to b\to c\to a\), and common span \(1/2\). Write \(U_j\) for the upper threshold of target \(j\). For each target, \(U_j=3/8\) if its successor is off and \(U_j=1/2+\ell_j\) if the successor is on, with \((\ell_a,\ell_b,\ell_c)=(1/8,1/4,3/16)\). These are precisely three affine directed terms. The lower thresholds are \(U_j-1/2\).

On the rise to \(1/2\), add the successor at \(3/8\). On short descent remove the original bit at its positive \(\ell_j\). If the rise continues to one, the missing bit turns on at its upper threshold \(1/2+\ell_j\). The long descent then removes \(b\) at \(1/4\) and \(c\) at \(3/16\), leaving \(a\) from every source. The exact replay finds 18 events over the six traces with minimum strict margin \(1/16\). Each short trace takes \(1+2=3\) time units, and each long trace takes \(2+4=6\).

The same hardware and event counts work at any prescribed positive heights \(0<H<K\). Choose common span \(H\), select \(0<\ell_a<\ell_c<\ell_b<\min(H,K-H)\), and use any \(u\in(\ell_b,H)\) as the upper threshold when the target's successor is off. When its successor is on set its upper threshold to \(H+\ell_j\). The same event ordering holds. The independent row bound then gives exact worst time \(2K/v+4\tau\) for slew \(v>0\) and settling \(\tau>0\).

Replay from the research root with `python3 -B hysteretic/waveform/optimality_certificates/check_counter_reset.py`. The checker uses Python's standard library and the scientific companion's standalone exact event verifier. Event verifier


# Unit 20. Encoding-free waveform bounds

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


# Unit 21. Exact waveform feasibility and reconstruction

The waveform oracle returns an exact minimum switch count subject to any supplied upper bounds on switches, events per leg, threshold degree and total interaction terms. It also returns an exact physical witness. The switch search has a finite ceiling even when no switch cap is given. The search is intended for small examples.

## Run a query

From this directory, use Python 3.10 or later with assertions enabled. The implementation uses only the standard library.

~~~sh
python3 waveform_oracle.py oracle_example_swap.json --degree 1 --terms 3
~~~

The input file contains one list of waveforms and one table of zero-based output labels. Table rows are logical sources and columns are commands in the same order as the waveform list. For example, this file asks for a swap of the two encoded states.

~~~json
{"waveforms": [[0, 1, 0]], "table": [[1], [0]]}
~~~

Every waveform starts and ends at zero. Supply rational drives as integers or strings such as "1/3", "-3/7", or "0.25". Decimal JSON numbers with a fractional part are rejected to avoid silently using their binary floating-point representation. Each consecutive unequal pair of supplied values is a measured leg. Equal adjacent values contribute no events. A supplied interior knot is a required stable sample even if the direction does not change there. The implementation permits a crossing at the drive of an artificial subdivision introduced solely by the quotient.

The four independent query options are:

| Flag | Upper bound |
|---|---|
| --switches | Installed switches |
| --flips | Events on any one measured leg, over all sources and commands |
| --degree | Maximum degree of a nonconstant monomial in any lower threshold |
| --terms | Total nonzero nonconstant monomials across the lower thresholds |

The model uses one positive common span, strictly stable encoded baselines and measured endpoints, aligned one-bit events, strict winners, and strictly stable post-event configurations. Every event lies strictly inside its measured leg. Biases do not count toward --terms. Degree zero or zero terms permits autonomous constant thresholds. The oracle does not impose coefficient magnitude, reciprocity, physical wiring locality, or per-command total flip caps.

The default output is the full result. With --out FILE it saves the exact witness there and prints a summary. The witness gives the encoding as bitmasks and gives span and coefficients as rational strings in the original drive units. A term is [target_bit, input_bitmask, coefficient]. Its contribution is present exactly when all bits in the input mask are occupied. Biases are indexed by target switch, and adding span yields every upper threshold. The event list is flattened by source and then command. In each trace, the entries are measured legs containing pairs [bit, exact_drive]. The resource vector is [switches, max_leg_events, degree, nonconstant_terms].

An incompatible quotient rejects before search. A completed negative query is reported as infeasible within the supplied caps. The optional `--max-systems` stops before examining more than the specified number of candidate support systems. A stopped run reports inconclusive unless an earlier certified bound has already resolved the query. `linear_systems` counts examined support systems, and `exact_eliminations` counts those that reached Fourier–Motzkin elimination after cheap rejection. The limit is not a wall-time limit. Use `--baseline` to disable the new pruning for comparison.

## Independently verify a saved witness

The standalone checker takes the original input JSON and a saved feasible solver result or its raw `witness` object. Pass any original caps with the same four flags so the receipt checks those restrictions. The checker needs only Python 3.9 or later and the standard library. It does not import the solver or its search and elimination code.

~~~sh
python3 check_waveform_witness.py oracle_example_swap.json oracle_example_swap_witness.json \
  --switches 3 --flips 2 --degree 1 --terms 3
~~~

The supplied swap witness gives the verification receipt, with two pulses, six events, and minimum strict field margin $1/13$. The checker recalculates both threshold branches after every event, checks the unique winner and strict stability, compares each final code with the requested output, and reports the actual resource counts. It also checks any recorded traces or resource vector in the file. Exit status zero certifies a realizing device under the supplied caps. The exact minimum still uses the oracle's separate search. Exit status one gives a rejection reason. Acceptance and corruption controls exercise signed drives, empty devices, wrong outputs, tampered traces, ties, unstable landings, strict boundary events, and exceeded caps.

## Why the search covers every device

Rational inputs are normalized only to obtain the deterministic waveform quotient. A compatible quotient with $V$ vertices and $L$ distinct adjacent drive bands has a degree-one device on $n_0=V+10L$ switches by the pairwise compiler. A measured monotone leg has at most $n_0$ events and a dense pairwise device has at most $h_0=\max(1,n_0(n_0-1))$ nonconstant monomials. Thus the resource compression theorems bound the switches of every nondominated feasible vector by
$$
\max\{n_0,(m+2)h_0+m-1,\;m\ell n_0+2(2^c-2)\},
$$
where $m$ is the number of encoded states, $\ell$ counts measured nonconstant legs before replication over sources, and $c$ is the number of weak logical components. If any feasible vector satisfies the requested upper bounds, a nondominated vector below it does as well. The oracle also uses applicable direct term, factor or event compression bounds. The unrestricted $2V$ compiler applies when no interaction or activity cap is requested. The report exposes the bounds that were applied. The smaller applicable bound can replace a larger requested switch cap without losing a minimum.

Search starts at $\lceil\log_2 m\rceil$. It enumerates injective encodings modulo permutations of the physical switches. This reduction is exact because all four resource counts and the dynamics are unchanged by renaming switches. To construct each next baseline, partition positions by their occupancy profiles in previously assigned baselines. Those positions can still be permuted within each class. Only the number of occupied positions in each class therefore matters. Recursively refining the classes enumerates one representative per orbit.

For every encoding and source-command pair, enumerate monotone paths on the original measured legs. A rise selects distinct currently absent bits and a fall selects distinct currently occupied bits, in arbitrary order up to the cap. The final configuration must be the requested encoded output. The optimized search uses four exact reductions.

1. The waveform quotient supplies encoding-free lower bounds before any baseline injection is enumerated. These can skip whole switch counts or reject impossible event and term caps. The optional exact Boolean-cover relaxation has a bounded search budget, with a smaller budget for tight hardware limits.
2. After choosing an encoding, its equal-column bit classes are still permutable. Require their first physical uses in the table of traces to occur in bit-index order. A simultaneous physical relabeling preserves the encoding, thresholds and budgets, so this removes only equivalent search branches.
3. Two same-direction legs beginning from the same configuration at the same numerical drive obey the same deterministic path. The shorter leg is a prefix of the longer one. The path generator enforces these requirements as the legs are chosen, and honors winning bits already bound at the same configuration and direction. Required final additions and deletions must still fit the remaining corresponding event budget. Cached trace comparisons are bounded in memory.
4. Each partial collection of traces must have an acyclic strict comparison order, including the order of prescribed levels and the positive-span comparison $L_e<U_e$ for each relevant context. Integer bitsets maintain forward and reverse reachability, so a  forced cycle immediately rejects the branch. For each interaction support, two configurations of the same target with the same enabled monomials have equal threshold values on each branch. The solver identifies those symbols and checks for new strict cycles before linear elimination. This is a necessary filter. Full numerical common-span feasibility still uses the exact linear system.

For each surviving set of paths, enumerate all allowed polynomial supports at the requested degree and term count. It suffices to enumerate supports of the greatest allowed cardinality. A smaller support is represented by extending it with allowed zero coefficients. For each fixed support use the following strict linear comparisons:

- Every start, supplied knot, and final configuration is stable at its prescribed drive.
- Each event wins against all other candidate switches in its direction.
- Event levels lie inside the leg and follow its strict chronology.
- After each event, both threshold branches certify stability at that event's drive.

A switch's lower threshold is linear in its allowed coefficients at a fixed Boolean configuration. An upper threshold adds the one span variable. The prescribed numerical drives enter as affine constants. Homogenize them with one additional positive variable $\tau$, replacing each drive $h$ by $\tau h$. After solving the strict rational system with exact Fourier–Motzkin elimination, divide the coefficients and span by $\tau$. This preserves the original drives exactly. Conversely every physical witness gives a homogeneous solution by setting $\tau=1$.

The comparisons are sufficient because thresholds are fixed whenever the configuration is fixed. On a monotone interval the previously stable state remains safe on the opposite branch, and the winner constraints force the next event on the commanded branch. Post-event and endpoint inequalities close the induction. A separate event replay from the recovered coefficients recomputes both branches and checks each entire trace independently of the comparison construction. The first feasible switch count is the minimum.

All enumeration domains are finite. The state, route and coefficient-support counts can grow exponentially, and Fourier–Motzkin can generate many inequality combinations. This is an exact decision procedure for the prescribed model. Finite theoretical ceilings can be far beyond practical search sizes. Use tight budgets and --max-systems when exploring larger inputs.

## Measured speedup

The benchmark alternates baseline and optimized searches in one process, using the same caps. The receipt records five measurements per mode on Apple Silicon with Python 3.13, plus 60 conclusive comparisons against either the baseline or the independent autonomous formula.

| Query | Baseline median | Optimized median | Fourier–Motzkin eliminations |
| --- | ---: | ---: | ---: |
| Three-switch swap, at most two terms | 0.283 s | 0.0156 s | 6,356 → 0 |
| Exact three-term interacting swap minimum | 0.0235 s | 0.00195 s | 559 → 1 |
| Shared-prefix identity/reset, two commands | 0.757 s, stopped | 0.00705 s, exact minimum 3 | 12,000 → 3 |
| Three-state counter/reset, two heights | 0.247 s | 0.0264 s | 2,049 → 2 |

The three completed comparisons show speedups of 18.1×, 12.1× and 9.35×. For the shared-prefix case the baseline stopped inconclusively at the common 12,000-system cap. The optimized run returned a replayed three-switch, four-term witness and certified minimality. The oracle still faces exponential configuration and support counts, and some compatible comparison orders require expensive exact elimination.

~~~sh
PYTHONHASHSEED=0 python3 benchmark_waveform_oracle.py --write
~~~

## Exact examples

| Query | Result |
|---|---|
| Three identity states on a signed waveform | Minimum two autonomous storage bits |
| Two signed multi-reversal commands implementing autonomous SET and RESET | Minimum one switch, one event per measured leg, zero interaction terms |
| Commands (0,1,2,0) and (0,2,0) given different maps | Incompatible before any switch search |
| A reset command and a longer command with that reset prefix but distinct required outputs | Incompatible before any switch search |
| Positive-pulse swap with independent switches | Infeasible for every switch count |
| Positive-pulse swap with at most one event per leg | Infeasible for every switch count |
| Positive-pulse swap with degree one and at most three terms | Minimum three switches, with an exact three-term witness |
| Positive-pulse swap on at most three switches and at most two terms | Infeasible, with all coefficient systems rejected before Fourier–Motzkin elimination |

The switch lower bound for the swap can be seen directly. Each of the two peaks strictly contains both baseline supports. Equality with either baseline would make that baseline stable at both zero and the peak so it could never move under the pulse. On two bits both peaks must therefore be the full configuration, which cannot descend to two different outcomes. If both rises used only one event, the two baselines would have equal sizes and each peak would be their union. This again makes the two outcomes identical. At degree zero, an occupied zero-stable switch cannot turn off under a nonnegative pulse, so an autonomous swap is impossible.

The example witness has common span $10/13$ and uses the original peak at one. The tests verify the queries, compare encoding orbits and three-leg routes to direct small enumeration, and replay a valid event exactly at an artificial subdivision. Exact replay receipt


# Unit 22. Certified design brackets

design_bounds.py takes a fixed rational waveform table. It builds a physical device, independently replays it, and returns the verified device with a lower and upper bound on the minimum switch count. The constructive mode does no exact hardware search. An optional exact refinement can tighten the bracket without losing the working device.

Use the usual pointwise oracle input format. For example, from this directory:

~~~sh
python3 design_bounds.py design_bounds_counter_reset.json --out counter_reset_design.json
python3 check_waveform_witness.py design_bounds_counter_reset.json counter_reset_design.json
~~~

For optional exact refinement, add --max-systems 16. The bound counts candidate coefficient systems. It does not set a wall-time timeout, and enumeration can still take time before reaching a candidate. Omitting the flag requests constructive mode.

## What the result proves

The deterministic quotient first rejects incompatible waveform commands. A compatible quotient gives a pairwise common-span device using the singleton-interval instance of the guarded compiler. An identity table uses only the minimum storage bits. The independent verifier recomputes switch count, maximum flips per measured leg, threshold degree, term count and strict operating margin from the saved coefficients and measured drive levels. The witnessed count is a proved upper bound. Storage and encoding-free lower bounds supply the initial floor.

The refinement searches only dimensions strictly below the incumbent. A feasible exact result is a better and globally minimum device. An exhausted search proves the incumbent minimum. If the search halts at its candidate cap while considering dimension $n$, every smaller dimension has already been cleared. The lower bound increases to at least $n$, and the independently verified incumbent still supplies the upper bound. The output records both numbers, their difference, and whether they prove an exact minimum.

The query minimizes installed switches at the prescribed rational drives, with no other resource caps. The other resource counts belong to the returned device. To impose a flip, degree or term cap on the optimization itself, use the exact waveform oracle.

## Replayed examples

The three-state control performs a cycle at the smaller positive peak and resets at the larger one. The 32-state example has a positive permutation, a negative permutation and their shared-prefix composition.

| Query | Certified switch interval | Verified witness $(n,\beta,d,h)$ | Refinement |
|---|---:|---:|---|
| Three states, construct only | $[2,32]$ | $(32,29,1,158)$ | None |
| Three states, zero support systems | $[3,32]$ | $(32,29,1,158)$ | Inconclusive after clearing hardware through two |
| Three states, at most 16 support systems | $[3,3]$ | $(3,2,2,7)$ | Exact after 10 candidate systems |
| 32 states, construct only | $[5,116]$ | $(116,42,1,1044)$ | None |

The 32-state device passed independent replay of all 96 source-command pairs and 10,752 events, with minimum strict drive margin $1/141135000$. The bracket is wide for that example. It supplies a working design without making a minimum claim. Checks · Replay receipt


# Unit 23. Finite synthesis with deterministic reversing avalanches

This is a theoretical decidability extension, not a new efficient optimization implementation. It builds on the supplied waveform-compatibility theorem and its aligned realization. The relaxation rule must be specified: unspecified race outcomes are not a deterministic mathematical device.

## 1. Extended model

Keep binary, state-dependent thresholds with one positive common span. The external field is quasistatic. At an instability it is held fixed until all elements are strictly stable. During this relaxation either flip direction is permitted, including a down flip on a rising leg or an up flip on a falling leg.

Use a fixed deterministic rule to choose among enabled flips. For definiteness the checker uses the smallest enabled element index. An empty element is enabled when h>=U_i(x), and an occupied one when h<=L_i(x). A relaxation that never settles is invalid. Baselines and actual reversal points must be strictly stable; events are interior to the prescribed legs.

The same finite bounds apply if one requires that precisely one bit be unstable at each relaxation step. More general fixed deterministic selection rules are also admissible when their choices can be encoded by finitely many linear threshold comparisons. None of these conventions claims to reproduce the dynamics of every physical material.

## 2. Uniform finite bound at fixed hardware

**Lemma.** In any admissible n-bit device, one monotone leg has fewer than 4^n flips.

**Fixed-field part.** At a held field, the next configuration is a deterministic function of the current n-bit configuration. Repeating one before relaxation completes would create an infinite cycle. A settling avalanche therefore has at most 2^n-1 flips.

**Ramping part.** A stable configuration cannot recur after it has been left on the same monotone leg. On a rise, its departure field is the least upper threshold among its empty elements, a fixed number depending only on the configuration. Returning at that or a higher field would leave that same element enabled, so the configuration would not be strictly stable. The falling case is the reversed lower-threshold argument. There are at most 2^n stable departure configurations on a leg, hence at most that many avalanches. Multiplying yields the conservative bound

\[
B(n)=2^n(2^n-1)<4^n.
\]

This bound does not say a finite avalanche has aligned flips. It counts all reversals and revisits of unstable states at *different* fields.

## 3. Exact finite feasibility with a prescribed hardware count

For fixed n, enumerate the injective baseline encodings and, on every original monotone leg, all flip-index words of length at most B(n), with a partition into fixed-field avalanches. The bit direction in each word is determined by its current occupancy. Each avalanche begins with the appropriate increasing- or decreasing-drive threshold of its source configuration. Its remaining events occur at that same field.

For each candidate trace write the following comparisons:

1. Baselines, reversals and relaxed configurations are strictly stable.
2. The next drive-triggered event occurs strictly after the preceding held field and strictly before the leg endpoint. Its relevant threshold is no later than any competitor's, with ties resolved by the chosen rule.
3. Each selected held-field flip is enabled. With smallest-index priority, every lower-index bit is stable at that held field. Other enabled bits may remain for subsequent steps.
4. The proposed end of each avalanche has no enabled bits. Final codes equal the specified target codes.

On a fixed Boolean configuration every threshold is linear in its unknown coefficients. An event field defined by a selected threshold is linear too. These constraints are finite rational linear equalities and strict/weak inequalities. Exact feasibility is decidable; any nonempty such rational system has a rational point. Affine support, reciprocity, and rational coefficient bounds can also be imposed at this fixed n as linear restrictions or finite support choices.

Necessity follows by enumerating the actual trace and the lemma's bound. Sufficiency follows by induction through the ramp and the prescribed deterministic relaxations. Thus the test is sound and complete for this stated fixed-n relaxation model. A failed sampled route is not a proof of infeasibility: the complete test quantifies over every candidate encoding and bounded event word.

## 4. Removing the hardware cap in the unrestricted directed synthesis problem

The scalar-waveform realizability theorem constructs a finite deterministic prefix quotient from all commanded waveforms, identifying their endpoints with target logical states. A collision of distinct logical baselines is necessary for impossibility solely by deterministic continuation from an equilibrated configuration. This necessity does not use alignment: it applies equally to the extended model, provided every encountered relaxation settles and the rule is fixed.

Conversely, whenever the quotient is compatible, the strict aligned compiler already supplies a valid device. Aligned strict traces are a special case of the extended model and obey every deterministic priority rule because they have unique events and stable post-event states. The supplied pairwise compiler gives at most N+10p switches, where N is the quotient vertex count and p the number of adjacent prescribed-level bands. Its unrestricted-threshold construction gives 2N.

Consequently, **assuming the general waveform construction**, unbounded directed affine realizability has the same compatibility test in the extended model. For a compatible problem, run the exact fixed-n test of Section 3 for n from zero through N+10p. The first feasible value is the true minimum within the specified avalanche model; it need not equal the aligned minimum. With arbitrary threshold tables, 2N is an alternative ceiling.

This settles termination and mathematical optimal synthesis for that deterministic extension. It does not make the search practical: the per-leg route bound is exponential before enumeration begins. The executable artifact here is an exact extended-model simulator, not a completed large-instance minimum optimizer.

The hardware ceiling cannot automatically be used with extra constraints such as reciprocity, a fixed coefficient bound, or a one-neighbor restriction: the known sufficient device may violate them. Fixed-n feasibility still applies to those restrictions, but an unbounded constrained minimum needs its own sufficient bound or obstruction. Likewise the entire joint Pareto frontier does not follow just from this event-count lemma; earlier aligned compression proofs must be rechecked before reuse.

## 5. Explicit reversing example and nontermination control

Take two elements with common span 1 and

\[
\ell_0=1+10x_1,\qquad \ell_1=3.
\]

From 00 under 0 -> 5 -> 0 the exact events are

| Drive leg | Field | Event |
|---|---:|---|
| Rising | 2 | element 0 turns on |
| Rising | 4 | element 1 turns on |
| Held at 4 | 4 | element 0 turns off |
| Falling | 3 | element 1 turns off |
| Held at 3 | 3 | element 0 turns on |
| Falling | 1 | element 0 turns off |

The system returns to 00 and every relaxation settles. There are three events on each monotone leg despite only two switches. This demonstrates why the old aligned bound of at most n events per leg cannot simply be reused.

For a negative control take ell_0=4x_1, ell_1=2-4x_0, span 1. From 00 the first rise to field 1 generates the unique sequence 00 -> 10 -> 11 -> 01 -> 00, which repeats forever. The checker rejects this as a nonterminating avalanche, rather than silently advancing the field or reporting a valid machine.

`code/avalanche_checks.py` replays these examples, replays constructed strict devices under the extended rule, and exercises sampled settling and nonsettling networks with exact arithmetic. The finite tests do not themselves certify the exhaustive optimizer or independently re-prove the quotient construction.
