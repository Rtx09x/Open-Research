# Pairwise synthesis and exact finite feasibility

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
