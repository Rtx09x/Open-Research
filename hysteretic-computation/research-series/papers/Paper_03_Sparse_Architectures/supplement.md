# Technical Supplement

## Sparse Hysteretic Computation: Universality, Feedback and Architectural Resource Laws

Rudra Tiwari

University of Delhi, New Delhi, India

This supplement supplies the detailed mathematical constructions, proofs, and resource calculations for the manuscript. Units retain their own local equation and proposition labels. Switching budgets, allowed interactions, and driving contracts are stated before use; results are transferred between models only when the required hypotheses are preserved. The Scientific Companion contains the executable implementations and exact certificates.

# Unit 1. Two-register universality with unrestricted thresholds

Let \(W(m,q)\) denote the largest, over all \(q\)-command transition tables on \(m\ge2\) states, of the minimum number of switches needed with unrestricted fixed threshold tables. The stages are ordered by increasing height of the same scalar pulse. Put \(k=\lceil\log_2 m\rceil\). The construction below and the worst-case lower bounds give
\[
 \max\{q+1,\ \lceil\log_2(m(q+1))\rceil\}
 \;\le W(m,q)\le q+2k+1.
\]
Thus \(W(m,q)=\Theta(q+\log m)\), uniformly in both parameters. The upper bound uses one common span, strict single-bit events and fixed integer thresholds. The lower bounds also apply to deterministic aligned avalanches. This is a growth law for worst-case switch count; the minimum characterization treats individual machines. Unrestricted interaction order matters: a full threshold table can be expensive to implement.

## Construction

Use two \(k\)-bit registers \(D,T\), one separator bit \(A\), and stage bits \(M_1,\ldots,M_q\). At baseline only \(D\) is populated with the binary label \(i\) of the logical state.

On the rising leg, set \(M_1\), copy the one bits of \(i\) into the initially empty \(T\) register in increasing order, and set \(A\). Fill every remaining zero in \(D\) in increasing order. Command 1 ends its rise here. To advance to command \(s\), additionally set \(M_2,\ldots,M_s\) in order. Before \(A\) is set, \(D=i\) identifies the source, and after \(A\) is set \(T=i\) does. All rising paths therefore have a unique successor where a further rise is required. A shorter command stops at an earlier prefix of its source's longest path.

On descent, remove \(M_1\) first. Retaining \(T,A\), and \(M_2,\ldots,M_s\), delete every data bit absent from \(f_s(i)\). Now remove \(A\). Holding the final \(D\) fixed, remove the remaining tag and marker bits in a fixed global order. When \(M_1=0,A=1\), the saved source and retained marker prefix identify the target until trimming is complete. When \(M_1=A=0\), the data register already holds the final target, so any overlapping cleanups have the same subsequent path. Each used falling state has a unique required successor.

Every rise other than the initial \(M_1\) activation takes place with \(M_1=1\), while every fall other than its first removal takes place with \(M_1=0\). The two directions on the \(M_1\) edges have different \(A\) contexts. Thus no cube edge is prescribed in both directions. The rise takes \(k+s+1\) events, because copying takes \(|i|\) and filling takes \(k-|i|\). The descent takes \(k+s+1+|i|-|f_s(i)|\), by Hamming weight conservation.

## Strict timing

Number an upward event by its position \(p\) on its row's rising path. Give that edge upper threshold \(2(p+1)\) and use command height \(H_s=2(k+s+2)+1\). The final rising event occurs exactly one unit below its intended height, and the following stage's event lies one unit above. On a selected downward edge from \(Y\) set the lower threshold to \(1+|Y|/(n+1)\). These levels decrease strictly along descent. Take common span \(8(n+2)\) and give every unused edge lower threshold \(-1\). Rising-edge lower thresholds are negative. Both falling and unused upper thresholds exceed the highest command. These facts, unique winners and the disjoint edge property prove full post-event stability and correct endpoints. Multiplication by \(n+1\) gives integral parameters.

## Lower bounds

Use alternating swap and identity on a pair of states, adding inert states if necessary. Each of the two rows needs an addition at every stage. If both shortest pulses used only one addition, their peaks would have to contain both baselines. If the baselines are incomparable, a single addition forces both peaks to be their union. If one baseline contains the other, moving from the smaller to the larger with one addition makes the larger baseline itself a peak, although that baseline moves under its own short command. These contradictions give some row with at least \(q+1\) additions on its longest rise and hence at least \(q+1\) switches. Full activity argument

Separately, on all \(m\) states alternate an \(m\)-cycle and identity, starting with the cycle. Every row changes output at every sampled height. At the same height, the \(m\) peaks are distinct because their descent endpoints form a permutation. A peak at height \(s\) cannot equal a peak at height \(s'>s\). If it did, the common configuration would be strictly stable at both heights and would stay there on the first row through \(s+1\), contrary to its next output change. No peak is a baseline: stability at zero and at any peak would keep that baseline fixed under its own first command. Thus the \(m\) baselines and \(mq\) peaks are distinct configurations. This proves the logarithmic bound. Different tables can furnish the two lower bounds on a worst-case maximum.

## Reproduction

The constructive program builds the edge threshold table without optimization. Its independent integer event simulation checked all tables in five small shapes and additional random tables, including the zero data label, fixed outputs, 1,000 states, and 64-command alphabets. The 413 runs are supplementary checks; the construction proves the bound at all sizes. Replay receipt


# Unit 2. Near-information-limit unary realization

The construction proves
$$
\lceil\log_2m\rceil\le W(m,1)\le \log_2m+O(\log\log m)
$$
for freely chosen, strictly separated one-bit events with a common positive hysteresis span and unrestricted lower threshold functions of the other switches. The proof applies to every unary function, including noninjective ones and functions with several components. The size improvement uses one exceptional high Gray bit. The earlier squared-logarithmic tag estimate is unnecessary.

## Address and tag bounds

Let $h=\lfloor\log_2m\rfloor$. Cut one cycle arc in each weak component of the functional graph. The remaining edges point toward the chosen root. Put the largest child last at every vertex in preorder. Each light child has size at most half its parent's subtree, including ties for the largest child.

Set $L_v$ to one plus the total size of the light-child subtrees at $v$. On any union $U$ of complete child subtrees, $\sum_{v\in U}L_v\le |U|(1+h)$ because a vertex is charged by itself and by at most $h$ light ancestors in $U$. This also applies to each entire component before changing its root's alignment. Each address increment is at most $2^{a_v}$, including the first address measured from zero. The root override in each component adds at most the component size to the charge. Consequently the maximum address is at most $m(h+2)$.

For a child $x$ of $v$, all intervening vertices between $v$ and $x$ are complete preceding child subtrees of $v$, each light. Their total alignment charge is at most $(L_v-1)(1+h)$. Adding $2^{a_x}$ bounds the address difference. With $A=\max(a_v,a_x)$ this is at most $(2h+3)2^A$ because $L_v<2^{a_v+1}$ even under the root override. For a restored cycle arc from root $r$ to $c$, both endpoints lie within the preorder interval for that component and the charge after the root is at most $s_r(1+h)$. The root's alignment guarantees $s_r<2^{a_r+1}$, so the same difference bound applies. A self-loop has zero difference.

Use $k=\lceil\log_2(m(h+2)+1)\rceil$ address bits. Put $\ell=\max(0,A-1)$ for an arc of maximum alignment $A$. An address divisible by $2^A$ has reflected Gray bits zero below position $\ell$, so at least one endpoint has all-zero low suffix. For integer addresses $x,y$, their Gray prefixes after dropping $\ell$ bits are exactly the Gray codes of the floor quotients $x/2^\ell,y/2^\ell$. These integer quotients differ by at most $B=4h+6$. Drop $b=\lceil\log_2(B+1)\rceil$ more quotient positions. What remains are the Gray codes of equal or adjacent integers, hence differs in at most one bit. Missing positions can be treated as zero.

A tag records the suffix length, which endpoint has the empty suffix, the ternary change pattern in the $b$-position quotient window, and at most one exceptional high position with a sign. There are at most $2(k+1)(1+2k)3^b$ possible tags. When both suffixes are empty choose the source-empty mode. Encoding the tags as fixed-width binary identifiers takes $O(\log\log m)$ extra switches. This count allows the all-zero tag, since marker $R$ or $A$ is present in every state where that tag must be decoded.

## Trace conflicts and merged paths

Use two markers $R,A$, the tag block, and data $D$. At a baseline both markers and the tag are zero. On rise add $R$, load the tag while retaining the source, add $A$, and add missing target data in a fixed coordinate order. During the data phase the source is recovered by clearing the tag's prescribed high additions and zeroing the low suffix in source-empty mode. In target-empty mode the low suffix still contains the original source. Thus two rise paths sharing a physical state in this phase have the same source and its uniquely determined requested continuation. The same holds in the tag-loading phase because the full source data are intact.

On descent first remove $R$. With $A$ and the tag present, remove the prescribed high removals and, in target-empty mode, all occupied low positions. The final data can be recovered at every point in this phase from the current data by exactly those erasures. Thus distinct sources with identical tags can merge at a falling state only if they carry the same target and use the same remaining deletion choices. After completing the erasures remove $A$ and clear the tag in a fixed coordinate order. In that phase the current tag may be a prefix or submask of several tags but no decoding is necessary. Zero markers and zero tag form the terminal baseline.

Every selected cube edge belongs to one direction. Rise uses $R=1$ for tag, $A$, and data changes. The corresponding falling edges have $R=0$. The $R$ rise edge has $A=0$ and zero tag, and the $R$ fall edge has $A=1$. Every peak has both markers set and no further selected rising edge because the source is recoverable there and its additions are finished. Every baseline has no selected falling edge. These checks cover self-loops and zero tags as well as branches that merge.

## One common span

For $N$ physical switches, assign the lower threshold of a selected rising edge from $S$ to $S+i$ as $-N-3+|S|$. Assign the lower threshold of a selected falling edge leaving $T$ as $|T|$. Every other edge gets lower threshold $-1$. The assignment is to an undirected cube edge, so the two switch branches depend on precisely the same environment of the other switches. Choose $\Delta=3N+10$ and $H=\Delta-2$.

Selected rise levels are positive, strictly increasing along ascent, and below $H$. At most one selected rising edge leaves any physical rise state, and all other outgoing upper thresholds exceed $H$. Every lower threshold is at most $N$, below every upper threshold. At the peak the selected falling edge has the unique positive occupied lower threshold. Along descent that threshold drops strictly with cardinality. After a deletion the drive is at most $N$, so every upper threshold remains above it. At the terminal code all occupied lowers are negative, so it survives down to zero. These comparisons establish endpoint and post-event strict stability as well as the order of events.

The proof is combinatorial and uses the freedom to populate unrestricted threshold tables. Each table can be expanded as a multilinear function on the other bits, with no asserted degree, fan-in, or coefficient bound. The information lower bound follows from the required injection of $m$ baseline states into $2^N$ configurations. No numerical search is needed.


# Unit 3. Growing command alphabets and entropy bounds

Let $W(m,q)$ be the largest, over all ordered tables of $q$ maps on $m$ states, of the smallest number of hysterons in a realizing device. The device uses one shared quasistatic scalar pulse $0\to H_s\to0$ for each command, with selectable heights $0<H_1<\cdots<H_q$. Lower thresholds may be arbitrary functions of the other bits, and upper thresholds use one common positive span. Commanded rises add bits and falls delete bits. Winners and post-event stability are strict. The upper constructions below satisfy these strict requirements. The lower bounds use stable sampled peaks and deterministic evolution from the current configuration, drive and direction. They also apply to same-direction avalanches with this form of tie resolution.

Write $h$ for the binary entropy function and $k=\log_2 m$. For $\alpha\ge0$, let $\lambda(\alpha)$ be the unique real $\lambda>\alpha$ satisfying

$$
\lambda h\!\left(\frac{1-\alpha/\lambda}{2}\right)=1.
$$

**Growing-alphabet law.** If $m\to\infty$, $q\to\infty$ and $q/k\to\alpha<\infty$, then

$$
\frac{W(m,q)}{k}\longrightarrow 1+\lambda(\alpha).
$$

In particular, $W(m,q)=(2+o(1))\log_2m$ when $q\to\infty$ and $q=o(\log_2m)$. When $q/\log_2m\to\infty$ and $m\ge2$, $W(m,q)/q\to1$. For example, $q\sim\log_2 m$ gives a leading coefficient of approximately $2.517615$, compared with 3 from the separate source and stage registers. The formula with $\alpha=0$ still requires $q\to\infty$. For any fixed $q\ge2$ and $m\ge256$, the two-permutation obstruction below gives the finite lower bound

$$
W(m,q)\ \ge\ \frac{2\log_2m}{1+h(17/32)}\ >\ (1+1/1024)\log_2m.
$$

For all $m\ge2,q\ge1$ there is also the lower bound $W(m,q)\ge q+2$. A single encoded state needs no switches. With no commands, the storage answer is $\lceil\log_2m\rceil$.

## Upper bound from disjoint increasing chains

For $m\ge2,q\ge1$ let $L_*$ be the smallest integer $L\ge q-1$ such that

$$
\binom{L}{\lfloor(L-q+1)/2\rfloor}\ge m.
$$

Then

$$
W(m,q)\le \lceil\log_2m\rceil+L_*+2.
$$

A symmetric chain in the Boolean lattice on $L$ bits is a saturated chain from rank $r$ to rank $L-r$. The whole lattice partitions into such chains. For an elementary induction, from an old symmetric chain $C_0\subset\cdots\subset C_j$ and a new bit $u$, take one new chain $C_0\subset\cdots\subset C_j\subset C_j+u$ and a second $C_0+u\subset\cdots\subset C_{j-1}+u$ when $j>0$. Both new chains have symmetric endpoint ranks and partition the two copies of the old chain. Start from the empty cube. Put $a=\lfloor(L-q+1)/2\rfloor$. Each symmetric chain through rank $a$ also reaches rank $a+q-1$, and the number of those chains is exactly $\binom La$. Thus pick one disjoint increasing chain of $q$ consecutive vertices $X_{i,1},\ldots,X_{i,q}$ for each logical source $i$.

Use a $\lceil k\rceil$-bit data register $D$, the $L$ scratch bits, and two flags $M,A$. Encode the state by its binary data word, with scratch and flags off. To rise from $i$, set $M$, fill the scratch register to $X_{i,1}$ and set $A$. Then fill all missing data bits. The first peak has full data, both flags on and scratch $X_{i,1}$. Each subsequent height adds the one scratch bit that advances from $X_{i,s}$ to $X_{i,s+1}$. Before $A$ turns on the unchanged data identifies the source. Afterwards, the disjoint scratch chains identify the source and stage. Within a row all rising successors are specified in this sequence, so the same device serves all heights.

On descent turn off $M$, then use $A=1$ and the fixed scratch word $X_{i,s}$ to trim the full data word to the logical output $f_s(i)$. Turn off $A$, then clear scratch in increasing coordinate order. Different rows and stages can meet in this cleanup phase only once their final data value agrees, and the same remaining scratch always prescribes the same cleanup. No descent can reach a different phase with the same flag values. The resulting configurations match the next canonical baseline exactly.

The selected rising and falling cube edges are disjoint. The $M$ edge rises with $A=0$ and falls with $A=1$. The $A$ edge rises with $M=1$ and falls with $M=0$. Data and scratch rise with $M=1$ and only fall with $M=0$. Hence threshold assignment can treat the two directional schedules separately despite a common span. Choose increasing integer upper levels at or above 3 for the preparatory rise, with bands for copying, activating $A$, and filling data. All rows finish by $H_1$. Give each later scratch step one increasing upper level strictly between the adjacent heights. Give every selected falling edge, from its upper endpoint $Y$, lower threshold $1+|Y|/(n+1)$. Use span $\Delta>H_q+1$, and use upper threshold $H_q+1$ on unused edges. All selected rising and unused edges have negative lower thresholds, and all selected falling edges have uppers above $H_q$. Every descending state has only its designated positive lower threshold. Along each fall the levels strictly decrease with rank. The rising levels are above all lower levels and the falling levels below all uppers. Baselines are strictly stable, and all events have strict winners and stable landing states. Scale by $n+1$ for integer thresholds.

For comparison, using $\lceil k\rceil$ fixed scratch address bits and $q-1$ dedicated step bits gives the familiar $2\lceil k\rceil+q+1$ upper bound. One can use the cheaper of the two bounds at any finite parameters. The integer replay checks all symmetric-chain partitions through dimension eight and 1,776 exact pulses on twelve arbitrary-map and permutation tables. The smallest integer margin was one, including on a three-state, fifty-command table.

## General lower bound from saturated coordinates

Let $m\ge2$. Choose an integer $r\le q$ and $\delta\in(0,1/2)$ such that $r\delta^2>\ln 3$. There are $r$ permutations $f_1,\ldots,f_r$ of $[m]$ for which every $S\subseteq[m]$ with $|S|\ge\delta m$ satisfies

$$
\left|S\cup\bigcup_{s=1}^r f_s^{-1}(S)\right|>(1-\delta)m.
$$

Indeed, choose independent uniform permutations. A violating set produces disjoint sets $S,W$, both of size at least $\delta m$, with $f_s(W)\cap S=\varnothing$ for every $s$. The probability of avoidance for one random permutation is at most $(1-|S|/m)^{|W|}\le e^{-\delta^2m}$ by sampling without replacement. There are at most $3^m$ disjoint ordered pairs $(S,W)$. Their total bad probability is below one. If further commands are required, alternate $f_r$ and a fixed-point-free permutation of its outputs, starting with the latter. Every command remains a permutation and each subsequent command changes every row.

Consider a realization of this table on $n$ switches. Let $E_i$ be the encoded baselines, and $P_{i,s}$ the sampled peak configurations. Write $a_j$ for the density of occupied bit $j$ across the baselines. If $i\in S_j=\{i:j\in E_i\}$ or some $f_s(i)\in S_j$ for $1\le s\le r$, then $j\in P_{i,r}$. The latter follows because the earlier peak contains the destination baseline, and the common rising prefix makes it a subset of the later peak. Thus every coordinate in

$$
\mathcal A=\{j:a_j\ge\delta\}
$$

has occupation probability at least $1-\delta$ at both sampled peaks $r,q$. Write $A=|\mathcal A|$ and $L=n-A$. The other $L$ coordinates have baseline occupation probability below $\delta$. Since the $m$ baselines are distinct, binary entropy subadditivity gives

$$
k\le A+Lh(\delta).
$$

At either peak stage, the $m$ peak configurations are distinct because the corresponding output map is a permutation. Let $u$ and $v$ be the average occupation fractions of the $L$ remaining coordinates, at stages $r$ and $q$ respectively. For $L>0$, the entropy of these uniform peak distributions is $k$, so subadditivity and concavity give

$$
k\le Ah(\delta)+Lh(u),\qquad k\le Ah(\delta)+Lh(v).
$$

Every row has at least one additional rising bit between successive heights after $r$. Otherwise the two samples from that row would have the same peak and identical descending outcomes. Therefore the difference in the mean total ranks at stages $r,q$ is at least $q-r$. Coordinates in $\mathcal A$ can contribute at most $A\delta$ to the difference. Consequently $L(v-u)\ge q-r-A\delta$. With $z=(q-r-A\delta)_+$, feasibility requires $z\le L$. At least one of $u,v$ is at distance at least $z/(2L)$ from $1/2$, yielding the finite inequality

$$
k\le Ah(\delta)+Lh\!\left(\frac{1-z/L}{2}\right).
$$

When $L=0$ these peak entropy inequalities simply read $k\le Ah(\delta)$. A simpler finite corollary, valid without separating the late commands, is $n\ge 2k/(1+h(\delta))$. For each coordinate either its baseline or its stage-$r$ peak has entropy at most $h(\delta)$, while the other marginal has entropy at most one.

## Passage to the leading law

Suppose $m,q\to\infty$ and $q/k\to\alpha<\infty$. Take $r=\lfloor\sqrt q\rfloor$ and $\delta=\sqrt{2/r}$ once these give $\delta<1/2$. The earlier upper bound makes the optimum of the chosen hard table $O(k)$, so both $A,L$ are $O(k)$. The inequality for baseline entropy implies $A\ge k-o(k)$. The peak inequality implies $L\ge k-o(k)$, in particular $L>0$ eventually. Furthermore $z=q-o(k)$ because $r=o(k)$ and $A\delta=o(k)$. On any subsequence where $L/k\to\lambda$, the peak inequality gives

$$
1\le\lambda h\!\left(\frac{1-\alpha/\lambda}{2}\right).
$$

Here $\lambda\ge\alpha$ by $z\le L$, and equality is impossible at a positive $\alpha$ because the right-hand side would vanish. For $\alpha=0$ the expression equals $\lambda$. For each fixed $\alpha$, the expression is continuous and strictly increasing for $\lambda>\alpha$, tending to infinity. Its unique root at one yields the lower bound $\liminf W/k\ge1+\lambda(\alpha)$. This argument works on every subsequence, including sequences with very slowly growing $q$.

For the upper bound, take $L=\lceil(\lambda(\alpha)+\varepsilon)k\rceil$ for fixed $\varepsilon>0$. Then $a/L$ tends to $(1-\alpha/(\lambda(\alpha)+\varepsilon))/2$. The standard binomial estimate

$$
\frac{2^{Lh(a/L)}}{L+1}\le\binom La\le 2^{Lh(a/L)}
$$

follows by evaluating a binomial distribution with parameter $a/L$ at one of its modes, $a$. The lower estimate exceeds $m$ eventually because the exponent divided by $k$ tends to a value strictly above one. Thus the scratch-chain realization supplies $\limsup W/k\le1+\lambda(\alpha)+\varepsilon$. Letting $\varepsilon$ go to zero proves the claimed limit.

For $q/\log_2m\to\infty$, the lower bound $q+2$ and the upper bound $q+2\lceil k\rceil+1$ give $W/q\to1$. This also covers fixed $m\ge2$ and $q\to\infty$. For $q+2$, use two logical states swapped on the first command, then alternate identity and swap on that pair. A nontrivial short pulse needs a rise. If both swap directions had exactly one addition, both peaks would equal the union of their baseline supports. They must each strictly contain both supports because both baseline states move under the short command. A baseline stable at the peak and at zero would have held on its own short pulse. Thus one source needs at least two additions on the first pulse, and at least $q+1$ on the longest. The other needs at least $q$. On only $q+1$ switches their source weights would be respectively zero and one, and their two longest peaks would both be full, contradicting their distinct outputs.

## An explicit obstruction from just two permutations

Set $d=\lfloor m/16\rfloor$. For every $m\ge256$, two permutations can be chosen so every set $S$ of size $s\in[15m/32,17m/32]$ has

$$
|S\cup f_1^{-1}(S)\cup f_2^{-1}(S)|>s+d.
$$

For fixed $S$, if this fails then some set $T\supseteq S$ of size $s+d$ contains both inverse images. For a fixed $T$, two independent random permutations have that property with probability $[\binom{s+d}s/\binom ms]^2$. Summing over $S,T$ of those sizes bounds failure at size $s$ by

$$
\frac{\binom{m-s}{d}\binom{s+d}{d}^2}{\binom ms}.
$$

The upper binomial entropy bounds can use $m-s\le17m/32$, $s+d\le19m/32$ and $d\le m/16$. For these ranges $B h(D/B)$ increases with both the number of available coordinates $B$ and the number $D$ of choices, as $D/B\le1/2$. Consequently the numerator exponent per $m$ is at most $(17/32)h(2/17)+(19/16)h(2/19)$. The denominator exponent per $m$ is at least $h(15/32)$ apart from the polynomial $m+1$. The elementary inequalities $h(2/17)<11/20$, $h(2/19)<1/2$, and $h(15/32)>49/50$ show a difference strictly greater than $3/32$. Summing over possible $s$ bounds the total bad probability by $(m+1)^2 2^{-3m/32}<1$ for every $m\ge256$. Each rational entropy comparison also has a direct integer-power check in the replay.

Use these two maps, repeating the second at any additional heights. On a coordinate whose baseline density is outside $[15/32,17/32]$, baseline marginal entropy is at most $h(17/32)$. Inside that interval, the longest peak marginal occupation is greater than $a_j+1/16\ge17/32$, by the just-proved expansion. In either case the sum of baseline and peak marginal entropies is at most $1+h(17/32)$. Both the baselines and the final peaks are injective collections, giving the stated switch lower bound. Finally, $h''(p)=-1/(p(1-p)\ln2)\le-4/\ln2$ gives $1-h(17/32)>(2/32^2)=1/512$, and therefore $2/(1+h(17/32))>1+1/1024$.

For fixed $q\ge2$ this establishes a strict leading obstruction above the storage rate and leaves the sharp asymptotics open. The separate unary result gives a leading coefficient of one for $q=1$.


# Unit 4. A fixed-alphabet entropy obstruction

Use the ordered common-span pulse model. Write $W(m,q)$ for the worst minimum switch count over ordered $q$-command tables on $m$ states. Let $h$ denote binary entropy in bits and let $H(a,w)$ denote the entropy of the three probabilities $(a,w,1-a-w)$. For $a,w\ge0$ and $a+w\le1$, define

$$
S(a,w)=h(a)+h(w),\qquad I(a,w)=S(a,w)-H(a,w),\qquad
\Psi_q(a,w)=(q+1)H(a,w)-qS(a,w).
$$

For every fixed $q\ge2$, define the finite-dimensional quantity

$$
F_q=\max\{S(a,w):a,w\ge0,\ a+w\le1,\ \Psi_q(a,w)\ge0\}.
$$

Then

$$
\liminf_{m\to\infty}\frac{W(m,q)}{\log_2m}\ge\frac2{F_q}>1.
$$

For two commands this implies a lower factor strictly greater than $220/219\approx1.004566$. The entropy bound tends to 2 at the rate

$$
\frac2{F_q}=2-\frac{2(\log_2q+\log_2e)}{q}+o(1/q)
\qquad(q\to\infty).
$$

This last statement describes the variational lower bound as the fixed alphabet size changes. It also bounds the worst-case fixed-$q$ coefficient within $O(\log q/q)$ of 2 from below. The two-register upper bound gives $\limsup_{m\to\infty}W(m,q)/\log_2m\le2$ for each fixed $q$. Exact fixed-$q$ coefficients remain undetermined.

## The forbidden density region

Choose $q$ independent uniform permutations $f_s$ of $[m]$. For disjoint sets $A,B\subseteq[m]$ of fixed sizes $am,wm$, the probability that every $f_s$ maps $B$ into the complement of $A$ is

$$
\left(\frac{\binom{(1-a)m}{wm}}{\binom{m}{wm}}\right)^q.
$$

This probability follows because each image $f_s(B)$ is a uniformly chosen $wm$-subset. The number of disjoint ordered pairs with these sizes is at most $2^{mH(a,w)}$ by the multinomial entropy bound. The binomial entropy bounds give

$$
\frac{\binom{(1-a)m}{wm}}{\binom{m}{wm}}
\le (m+1)2^{m[(1-a)h(w/(1-a))-h(w)]}=(m+1)2^{-m I(a,w)}.
$$

Boundary cases follow by continuity or by evaluating the binomial coefficients directly. Hence at these sizes the probability of even one avoiding pair is at most $(m+1)^q2^{m\Psi_q(a,w)}$. There are at most $(m+1)^2$ possible pairs of sizes. It follows that some $q$ permutations have no avoiding pair with

$$
\Psi_q(a,w)<-\varepsilon_m,\qquad \varepsilon_m=\frac{(q+3)\log_2(m+1)}{m}.
$$

Now take any realization of those permutations. For a given physical bit, let $A$ be the set of rows whose baseline has the bit on, and $B$ the set of rows whose highest peak has the bit off. The sets are disjoint because rise only adds. Also $f_s(B)\cap A=\varnothing$ at every height. If the bit is on at the earlier output $f_s(i)$, it must already be on at the earlier peak and therefore at the highest peak. So every physical bit produces a pair $(a,w)$ satisfying the above entropy constraint.

The $m$ baselines are distinct. The $m$ highest peaks are also distinct, because the last map is a permutation and descent from the same peak gives the same output. Each of the two uniform configuration distributions therefore has entropy $\log_2m$. Subadditivity of entropy gives

$$
2\log_2m\le \sum_{j=1}^{n}S(a_j,w_j)\le n\max_{\Psi_q(a,w)\ge-\varepsilon_m}S(a,w).
$$

For fixed $q$, $\varepsilon_m\to0$. The domain of the last maximum is in the closed probability simplex. By compactness and continuity, any accumulation point of maximizing pairs is feasible for $F_q$, so the relaxed maximum converges to $F_q$. The only candidate for $S=2$ is $(a,w)=(1/2,1/2)$, where $\Psi_q=1-q<0$. Therefore $F_q<2$ for $q\ge2$. The point $(a,w)=(0,1/2)$ is feasible with $S=1$, and nearby points with $a>0$ have $S>1$ and are still feasible.

The variational definition has a one-dimensional version. For each $0<w<1$, $\Psi_q(0,w)=h(w)>0$ and $\Psi_q(1-w,w)=(1-q)h(w)<0$. Holding $w$ fixed, its second derivative in $a$, multiplied by $\ln2$, is

$$
-\frac1a-\frac{q+1}{1-a-w}+\frac q{1-a}<0.
$$

Thus there is a unique root $a_q(w)\in(0,1-w)$, and the feasible $a$ are exactly the interval from zero through that root. Maximizing $h(a)$ on it reduces the formula to

$$
F_q=\max_{0\le w\le1}\bigl[h(w)+h(\min(1/2,a_q(w)))\bigr],
$$

with axis limits $a_q(0)=1$, $a_q(1)=0$. The formula can be evaluated by one-dimensional root bracketing and maximization.

## Explicit constants

For the two-command case, write $z=1-a-w$. The entropy curvature inequality $1-h(x)\ge2(x-1/2)^2/\ln2$ gives $2-S\ge z^2/\ln2$ by Cauchy–Schwarz. If $S\ge219/110$, then $z^2\le\ln2/110<(2/25)^2$, using $\ln2<7/10$. By conditioning on the third of the three categories, $H\le1+h(z)-z$. The function $h(z)-z$ is increasing below $1/3$. Thus

$$
H<1+h(2/25)-2/25<53/40<\tfrac23\cdot219/110.
$$

Here $h(2/25)<81/200$ is equivalent to the integer inequality $25^{200}<2^{97}23^{184}$. The displayed bound contradicts $\Psi_2\ge0$, which would require $H\ge2S/3$. This proves $F_2<219/110$. Larger values of $q$ only shrink the feasible region because $I\ge0$.

For a simple estimate uniform in $m$, take $q\ge120$ and $\delta=12/q$. Random permutations can be chosen so there is no avoiding disjoint pair with $aw\ge\delta/10$. There are at most $3^m$ ordered disjoint pairs, and the probability of avoiding any particular such pair is at most $e^{-qawm}\le e^{-6m/5}$. The union bound is below one. Therefore every bit whose $a\ge\delta$ has $w<1/10$, and every bit whose $a\ge1/10$ has $w<\delta$. If $a<\delta$ or $a\ge1/10$, at least one of its two marginal entropies is at most $h(\delta)$. In the remaining range, both densities are below $1/10$, so $S\le2h(1/10)<1$. The same entropy argument gives the finite bound

$$
W(m,q)\ge\frac{2\log_2m}{1+h(12/q)}\qquad(q\ge120).
$$

## Sharp asymptotics of the entropy bound

By symmetry consider a maximizing pair with $a\le w$. Its entropy sum is at least one, forcing $w\ge1/10$ because $2h(1/10)<1$. The feasible inequality is $qI\le H$. Since

$$
I=h(w)-(1-a)h\!\left(\frac{w}{1-a}\right)
\ge a\log_2\!\left(\frac1{1-w}\right)
\ge \frac{aw}{\ln2},
$$

where the first inequality is the tangent bound for concave $h$ at $w$, and $H\le\log_23$, it follows that $a=O(1/q)$. In turn, $h(a)=O(\log q/q)$ and $h(w)\ge1-O(\log q/q)$. Entropy curvature yields $w=1/2+O(\sqrt{\log q/q})$. Using these estimates again in $qI\le H\le S$ gives

$$
a\le \frac{1+O(\sqrt{\log q/q})}{q}.
$$

Concavity of $h$ at $1/q$ bounds the excess of $h(a)$ over $h(1/q)$ by $O((\log q)^{3/2}/q^{3/2})=o(1/q)$. Hence $F_q\le1+h(1/q)+o(1/q)$.

For the matching entropy-envelope lower estimate, take $w=1/2$, $a=1/q$. At this fixed $w$, the smooth expansion at $a=0$ gives $I=a+O(a^2)$. Thus $qI=1+O(1/q)$, whereas

$$
H=1+\tfrac12h(2/q)=1+\frac{\log_2q+O(1)}q.
$$

So $qI\le H$ eventually and $F_q\ge1+h(1/q)$. The two estimates prove the claimed expansion. They do not assert that an optimal encoding achieves this entropy-envelope bound for fixed $q$.


# Unit 5. A directed fan-in-three compiler

Let $f_1,\ldots,f_q$ be arbitrary maps on $m$ logical states, with $m,q\ge1$. Command $s$ is a single quasistatic pulse $0\to H_s\to0$ on one shared scalar drive, with $H_1<\cdots<H_q$. Each switch has a lower threshold affine in other switches and an upper threshold equal to that lower threshold plus the same positive span. Fan-in counts the other switches with nonzero coefficients in one threshold. Encode logical state $i$ by the single occupied data switch $D_i$.

**Theorem.** Every such table has a directed pairwise realization of maximum fan-in three with at most $6m+2mq+3q$ switches. All commanded rises and descents have aligned single-bit events, strict winners, strict post-event stability, and stable returns to the one-hot encoding. The common span and the magnitudes of the directed coefficients can be bounded independently of $m,q$. The rational separation between events may shrink with size.

## A Boolean decoder on the descending leg

Use one source signal $I_i$ for each input row and markers $M_1,\ldots,M_q$. During command $s$, exactly $I_i$ and the marker prefix $M_1,\ldots,M_s$ will be set among these signals. Use complement signals $N_t$ for stages $2\le t\le q$. They will evaluate to $1-M_t$ before the circuit evaluates. The Boolean circuit has stage selectors

$$
V_t=M_t\wedge N_{t+1}\quad(t<q),\qquad V_q=M_q,
$$

terms $Y_{it}=I_i\wedge V_t$, and outputs

$$
R_j=\bigvee_{(i,t):\,f_t(i)=j}Y_{it}.
$$

Implement the disjunctions by two-input OR trees. Use the single term itself when there is one, and an empty OR gate with value zero when there are no terms. All AND gates are either stage selectors or row-stage terms. List the resulting $G$ gates in topological order. On the evaluated inputs exactly one $R_j$ is true, for $j=f_s(i)$.

All gate bits charge to one on the rise, in reverse topological order while their external inputs are still off. Once the inputs are available, the descending leg deletes the gates whose Boolean values are zero. After the data state is written, a controller returns the gates to their charge thresholds. Once their inputs clear, the gates remaining on also clear in topological order.

## Threshold parameters

In the formulas a switch symbol denotes its current zero or one value, and every displayed threshold is a **lower** threshold $\ell$. Add the common span $\Delta=21000$ to each for its upper threshold. Set $K=1000$ and use heights

$$
H_s=\Delta+50+\frac{s+1/2}{q+1}\qquad(1\le s\le q).
$$

Use two shared control bits $B,C$, and four source-selection bits $F_i,P_i,Q_i,I_i$ per state. For $d_j=-1+j/(m+1)$, assign

$$
\begin{aligned}
\ell_B&=-5+85C,&\ell_C&=70-30B,\\
\ell_{D_j}&=d_j+98C-110R_j,&\ell_{F_i}&=-2-8D_i+(K+100)B,\\
\ell_{P_i}&=12+100B-20F_i-120Q_i,&\ell_{Q_i}&=120-100P_i,\\
\ell_{I_i}&=120-94P_i,&\ell_{M_s}&=50+s/(q+1),\\
\ell_{N_t}&=30+t/(q+1)+K M_t&&(2\le t\le q).
\end{aligned}
$$

For gate $g$ let $\epsilon_g=1-g/(G+1)$ and $b_g=5+\epsilon_g$. Let $E$ be 300 for a stage-selector AND, 120 for a row-stage AND, and 100 for an OR. Put $A_g=2E+1+\epsilon_g$ for an AND and $A_g=E+\epsilon_g$ for an OR. With $\mathcal I_g$ the zero, one or two input switches of gate $g$, assign

$$
\ell_g=b_g+(A_g-b_g)C-(E+1)\sum_{x\in\mathcal I_g}x.
$$

All these lower functions depend on at most three other bits. The absolute values of the coefficients are at most 1100. In every configuration every lower threshold lies between $-700$ and $1200$, so all upper thresholds exceed $20300$. Consequently any upward event is far above every possible lower threshold. Any downward event is far below every possible upper threshold. Only same-direction event comparisons remain to be checked.

## Rise and stable peaks

At baseline $D_i$ is the only occupied bit, with strictly negative lower threshold. All inactive upper thresholds are positive. In the following lists for the rise, the actual event field is $\Delta$ plus the listed value.

- Only $F_i$ has the earliest value $-10$. Other $F$ bits have value $-2$. After $F_i$ turns on, $P_i$ has value $-8$. Then $B$ turns on at $-5$. With $B$ occupied, all other $F$ and $P$ bits are blocked above the largest command height. Even after all data bits are on, an inactive $F$ has lower value at least $K+90$, an inactive $P$ has value 112, and inactive $Q,I$ have value 120.
- Every missing data bit now turns on at its distinct $d_j\in(-1,0)$. The armed source remains $i$, because no other source can activate through the lock. Every decoder gate then charges at its $b_g\in(5,6)$. At the charging event for gate $g$, every predecessor gate is still off by reverse topological order. The external inputs $I,M,N$ are off throughout gate charging. An already charged gate can change its threshold when a predecessor charges later, and the all-configuration bound keeps it stable.
- From $P_i=1$, the only available $Q$ and $I$ are $Q_i$ at 20 and $I_i$ at 26. The complement rails $N_t$ charge at their distinct values $30+t/(q+1)$. After these events all gates have been charged and only the desired row input is on. The controller $C$ turns on at 40 because $B=1$. All markers are still off. The upward changes in occupied lower thresholds caused by $C$ remain below this rising field.
- The markers then turn on at their strictly increasing levels $50+s/(q+1)$. At $H_s$, exactly the first $s$ markers are on. Any corresponding changes in complement and decoder thresholds affect already charged switches. The next marker is beyond the chosen height, and all inactive nonselected row switches are blocked. Thus the peak is strictly stable.

In particular, the preparatory rise and the stage markers form a common rising prefix across all command heights. The three controller bands separate source capture, decoder charging and command selection without a second externally actuated signal.

## Descent, readout and strict cleanup

At the peak the unique armed $F_i$ has lower threshold $K+90$. It deletes first. The occupied $P_i$ remains, because $B=Q_i=1$ leave its post-event threshold at $-8$. The source input $I_i$ thus continues to identify row $i$. For $t$ with $M_t=1$, the complement $N_t$ now deletes at its distinct threshold $K+30+t/(q+1)$. The other $N$ bits have lower thresholds between 30 and 31 and stay on. These complement deletions all occur above the decoder bands.

During decoder evaluation $C=1$. An AND gate whose inputs are both one has lower threshold $-1+\epsilon_g<0$. Otherwise its positive threshold is $E+\epsilon_g$ or $2E+1+\epsilon_g$. An OR gate with any true input has negative lower threshold, while an all-false OR has positive threshold $100+\epsilon_g$. Stage-selector ANDs therefore evaluate before row-stage ANDs. The row-stage ANDs evaluate before the OR trees. False ORs are ordered topologically by decreasing $\epsilon_g$ within their common band. In each AND layer the gates have no dependencies within the layer, and all possible positive levels are distinct.

To verify that this computes the Boolean circuit, each gate begins at one. During evaluation its inputs only decrease toward their final Boolean values. If its final value is one, monotonicity means its perceived output never becomes false. If its final value is zero, its predecessors have settled by its evaluation band or topological position, so it deletes at its unique positive threshold. After deleting any gate, a  enabled downstream deletion is strictly below the current event. This gives strict post-event stability through the entire decoder. In particular $R_{f_s(i)}=1$ and all other $R_j=0$ before the data switches can delete.

Each nontarget data bit now deletes at its distinct value $98+d_j\in(97,98)$. The target has negative lower threshold and stays. No deleting data bit alters the decoder or source latch. The only affected row-selector threshold is for an already inactive $F$ bit. Above this data band, $B,C$, all marker bits and all retained row and decoder bits are still stable.

After the data readout, $B$ deletes at 80. This raises $C$'s lower threshold from 40 to 70, still strictly below the current field, so $C$ deletes next at 70. Dropping $C$ returns every decoder lower threshold to at most its $b_g<6$, and leaves the target data bit held even if $R_{f_s(i)}$ clears. The remaining cleanup consists of the following strictly separated phases.

- Clear the occupied $M$ bits at their distinct levels between 50 and 51. This can only decrease the lower thresholds of their already inactive corresponding $N$ bits. Any change in the decoder from a cleared positive input leaves its lower threshold at most $b_g<6$.
- Clear the remaining $N$ bits between 30 and 31, then $I_i$ at 26 and $Q_i$ at 20. Clearing $Q_i$ leaves $B=F_i=Q_i=0$, giving $P_i$ threshold 12, below 20. Then $P_i$ deletes at 12. The $Q_i,I_i$ thresholds increase only after those switches are already off. The external decoder inputs are now all zero.
- All still-occupied decoder gates clear in topological order at their distinct bases $b_g$. In fact the first remaining bit has all predecessors off and reaches its full base, while all other still-occupied gates have thresholds at most their smaller bases. A deletion can only raise a downstream gate to its own smaller base. All gates are ultimately off because their Boolean operations preserve zero, including the empty OR.

Throughout this descent no upward threshold is reachable, by the global separation of the two branches. At the final singleton the remaining data bit has lower threshold $d_j<0$, and every inactive upper threshold is positive. The device can therefore accept any next command from this canonical state.

## Resource bound and actuation comparison

There are $5m$ data and row-control bits, two global control bits, $q$ markers, $q-1$ complement bits, $q-1$ stage gates, $mq$ row-stage gates, and at most $mq+m$ OR gates. This sum is at most $6m+2mq+3q$. Every pulse uses at most that many individual flips per leg by monotonicity. The fixed span and rational coefficients can be scaled to integers with factor $\operatorname{lcm}(m+1,2(q+1),G+1)$. The number of switches and coefficient bound do not imply a uniform positive event margin across all table sizes. Fan-out is unrestricted.

The retained dense pairwise compiler already handles the identical single-scalar quasistatic protocol. Its lower thresholds sum over row and stage markers, so its fan-in is unbounded as the table grows. The earlier [public preprint](https://github.com/Rtx09x/Open-Research/tree/5b1144efe553072e6e999f85fd45a16d153b1b71/applied-physics/hysteretic-state-machines) covers multiple aligned heights under the one-addition/one-deletion budget and gives sparse unary pairwise constructions. The supplied sharp ordered-alphabet activity result uses unrestricted threshold tables. The result here changes the incoming interaction bound for arbitrary ordered tables under the same actuation. Experimental scalar-pulse machines and general quasistatic transition graphs provide the related model context. [Liu et al.](https://doi.org/10.1073/pnas.2308414121) · [Teunisse and van Hecke](https://doi.org/10.1098/rsos.250753)

Exact integer compiler and replay checks initial and final stability, both branches at every event, uniqueness of every winner, closure on the specified transition table, and the maximum fan-in. Run it with Python 3.9 or later and assertions enabled.

## Lift of an arbitrary acyclic logic decoder

The hardware controller also lifts any finite acyclic circuit of binary AND and OR gates on the rail set $I_i,M_s,N_t$, provided its outputs on these valid rails indicate the selected data bit. The argument no longer requires the direct table's two AND layers. Give each gate its topological index $g$ and depth $d$ from the external inputs. If the maximum depth is $D$, replace $E$ in the gate formula by $E_d=100\cdot3^{D-d}$. Keep the same $\epsilon_g$ and $b_g$. All positive lower thresholds at depth $d$ lie in $[E_d,2E_d+2)$, and every gate with a true evaluated input condition has negative lower threshold. The bands for adjacent depths are disjoint because $E_d=3E_{d+1}$. Inside a depth, distinct fractional parts $\epsilon_g$ make all positive thresholds distinct, and there are no gate dependencies within that depth. Thus the same proof processes gates in increasing depth during evaluation and in topological order during cleanup. The charging proof is unchanged.

For this lift use $K=3E_1+100$ and $\Delta=20K+1000$. The false complement rails delete above every gate band even at more than two AND depths, and the source tag deletes above all the complements. The all-configuration magnitudes of lower thresholds remain below $K+120$, so the common span still separates the two event directions. The count is exactly $5m+2q+1+G$ switches when the outputs are wired to existing rails or gates. An empty OR gate supplies an additional false constant when needed. The executable function `compile_circuit` exposes this construction.

A binary dual-rail interface costs only $O(m+q)$ additional gates. First generate the one-hot stage rails $V_s$ with $q-1$ AND gates as above. For either the row or stage list, pad to the next power of two with a shared false rail and form the complete OR tree. At each tree depth, the OR of all left children and the OR of all right children give the two rails for that binary digit. The total size of all such collections is bounded by a constant times the number of leaves. The OR of all source signals supplies a true rail on the valid inputs. Binary AND becomes AND on its true rails and OR on its false rails. Binary OR exchanges those roles, and NOT exchanges its two wires, so every Boolean logic circuit has a monotone dual-rail realization with constant-factor overhead. To restore one-hot data outputs from binary target rails, compute prefixes along the binary tree of target labels, extending each prefix via one AND with the next literal. This adds $O(m)$ gates. The generic compile and replay in `fanin3_compiler.py` exercise these three binary interfaces through an independent lookup circuit.


# Unit 6. A directed fan-in-two compiler

Every finite ordered table of maps $f_1,\ldots,f_q$ on $m$ logical states has a strict realization by positive scalar pulses with one common positive hysteresis span and directed pairwise fan-in **two**. A direct one-hot construction uses at most
$$
4m+2mq+3q+1
$$
switches. Each baseline has just its labeled data switch occupied. The construction also lifts the Shannon–Lupanov decoder, so the bounded-wiring order extends to every fixed fan-in $k\ge2$.

## A decoder with disjoint OR inputs

On command $s$ the evaluated external rails are the one-hot input $I_i$, the occupied marker prefix $M_1,\ldots,M_s$, and the complements $N_t=1-M_t$ for $2\le t\le q$. Take
$$
V_t=M_t\wedge N_{t+1}\quad(t<q),\qquad V_q=M_q,
\qquad Y_{it}=I_i\wedge V_t .
$$
Exactly one $Y_{it}$ is true on any valid input. Each output $R_j$ is the OR of the terms assigned to $j=f_t(i)$. Use binary OR trees, direct wiring for a single term, and an empty OR for an unused output. Every settled OR therefore has at most one true operand. The proof also allows unary ORs and outputs wired directly to a valid input rail.

The same property holds in the Shannon–Lupanov construction. The categorical encoders OR disjoint one-hot signals, the low-block subset table ORs distinct low minterms, and output rail accumulators OR terms guarded by distinct high minterms. The final categorical decoder uses AND. Hash-consing may merge identical functions. If two inputs intended to be disjoint coincide under this merging, they vanish on valid inputs, or a repeated operand is removed before constructing an OR. The resulting circuit has no overlapping pair of true OR inputs.

## A two-input gate evaluates and clears at different fields

Order the $G$ physical gates topologically, and give gate $g$ the unique positive hold level
$$
b_g=10+\frac{g}{G+1}.
$$
At depth $d$ from the external inputs set $E_d=100\cdot3^{D-d}$, where $D$ is the maximum depth, at least one. For an AND and an OR respectively use lower thresholds
$$
\ell_{\rm AND}=2E_d+b_g-E_d(x+y),\qquad
\ell_{\rm OR}=E_d+b_g-E_d\sum_{x\ {\rm input}}x .
$$
The gates depend only on their inputs. In an all-off input environment their thresholds are their positive charge bases. They charge on ascent in reverse depth, while all external rails are off. A  charged gate can change thresholds only at deeper gates, which have already charged. During descent they start charged and evaluate in forward depth. A false gate has lower threshold between $E_d+10$ and $2E_d+11$. A gate whose final Boolean value is true never has lower threshold above $b_g$ during evaluation, because the operands decrease monotonically toward their final values. The depth bands are disjoint, so every false gate deletes after its operands have settled and before deeper false gates. The distinct fractions in $b_g$ separate every event within a band.

After evaluation all occupied ORs have exactly one occupied input. A retained AND has two. Thus every occupied gate has lower threshold exactly $b_g$. Keeping the external inputs fixed through this cleanup band makes the remaining gates delete in **reverse topological** order. A deletion changes only downstream thresholds, and every occupied downstream gate has already deleted at its strictly larger hold level. This avoids any cleanup cascade without a third control input. An OR allowed to keep both inputs on would instead have lower threshold $b_g-E_d$, so disjointness matters at this step.

## Source capture, rail scheduling, and readout

Let $K=3E_1+100$ and use common span $\Delta=20K$. Write $\eta_i=i/(m+1)$ and $\zeta_s=s/(q+1)$ with indices starting at one. Choose pulse peaks
$$
H_s=\Delta+K+25+\frac{s+1/2}{q+1}.
$$
Use three shared controller bits $B,C,J$, two auxiliary bits $F_i,I_i$ per data bit $D_i$, and the external marker and complement rails. Their lower thresholds are
$$
\begin{aligned}
\ell_B&=1,&
\ell_C&=-90+(6K+90)B,&
\ell_J&=-80+100B,\\
\ell_{D_i}&=-1+\eta_i+50J-60R_i,&
\ell_{F_i}&=5+\eta_i-50D_i+4KB,&
\ell_{I_i}&=3+\eta_i+3KC-2KF_i,\\
\ell_{M_s}&=5+\zeta_s+(K+20)C,&
\ell_{N_t}&=7+\zeta_t+(K+5)C+2KM_t .
\end{aligned}
$$
Every function uses at most two other bits. Every lower threshold at any configuration lies strictly above $-2K$ and at most $6K$, so every upper is above $18K$. All rising events occur at fields at least $\Delta-90>6K$. The first falling event is $6K$, after which no upper threshold is reachable. This leaves only same-direction comparisons to check.

**Rise.** Measured in offsets from $\Delta$, $C$ and $J$ turn on at $-90,-80$. This raises the inactive data thresholds into $(49,50)$ before any data filling. From a singleton $D_i$ the only early source tag is $F_i$ in $(-45,-44)$. Then $B$ turns on at one, pushing all other tag thresholds above the highest peak offset. All remaining data bits fill in $(49,50)$.

The decoder gates charge next, below $K$, in the reverse-depth order described above. Their external inputs are still zero. The only eligible source rail is $I_i$ at $K+3+\eta_i$. Then every complementary rail charges at $K+12+\zeta_t$, with its marker still off. The prefix of markers turns on at offsets $K+25+\zeta_s$. At $H_s$ it is exactly the desired prefix. Other source rails, tags and the next marker cannot rise. All occupied thresholds are below the field.

**Fall and readout.** $C$ falls at $6K$, which reduces every marker threshold to $(5,6)$ and every false complement threshold to $2K+7+\zeta_t$. The selected tag $F_i$ then falls at $4K-45+\eta_i$. Its source rail stays on because its new lower threshold is $3+\eta_i$. The false complement rails fall in $(2K+7,2K+8)$. Other complement rails remain on. These events all occur above the decoder bands.

The decoder evaluates in forward depth. All nontarget data bits then delete in $(49,50)$, and the unique target holds its negative lower threshold. $J$ falls at 20, so the target remains stable even after its output rail clears. Every true gate deletes in reverse topological order at its $b_g$. Clear true complements in $(7,8)$, markers in $(5,6)$, the selected source input in $(3,4)$, and finally $B$ at one. Each marked $M_t$ already has its matching false $N_t$ off before it clears, so the corresponding threshold change cannot cause a new deletion. The final data singleton is strictly stable at zero.

## Uniform coefficients for the direct decoder

The direct decoder has two AND layers followed by OR trees. Give stage-selector ANDs $E=400$ and row-term ANDs $E=150$. For each OR use
$$
F_g=101-\frac{g}{G+1},\qquad
\ell_g=F_g-(F_g-b_g)\sum_{x\ {\rm input}}x.
$$
False OR levels decrease with topological index, while true levels increase. On ascent all ORs thus charge in reverse topological order before the row-term ANDs, which charge before the selectors. On descent the selector false thresholds are at least $410$, the row-term false thresholds lie between $160$ and $311$, and the false OR thresholds lie between $100$ and $101$. This processes the AND layers in order, then the false ORs topologically. A  exposed false OR in a downstream part of the tree has its own strictly lower $F_g$. Every true OR still has exactly one occupied input after evaluation, so the same reverse-topological cleanup applies.

Use $K=1300$ and $\Delta=26000$ for this direct compiler. All false decoder thresholds remain below $K$. The remaining controller inequalities stay valid. Every interaction coefficient has magnitude at most $7890$, and slopes and offsets have a common denominator dividing $\operatorname{lcm}(m+1,2(q+1),G+1)$. Every strict gap is therefore at least the reciprocal of this integer and is bounded below by an inverse polynomial in the table size.

## Counts and checked scope

The controller, data and external rails use $3m+2q+2$ switches. There are $q-1$ stage gates, $mq$ row-stage terms, and at most $mq+m$ OR gates. This proves the displayed direct bound. In the generic depth-band version the maximum coefficient can grow with circuit depth. Neither version requires a fan-out bound or reciprocal wiring.

Replacing the direct decoder with the disjoint Shannon–Lupanov circuit retains the common pulse protocol, pairwise fan-in two and $O(m+q+G)$ hardware. The earlier counting lower bound therefore gives
$$
W_k(m,q)=\Theta_k\!\left(q+\frac{mq\log_2m}{\log_2(mq)}\right)
\quad(m,q\ge2,\ k\ge2).
$$
The argument does not cover fan-in one.

The compiler scales the rational thresholds to integers. Its replay checks both instability branches, strict chronology, unique winners, stable landings, return states and fan-in. The separate logic check evaluates every stated OR on every valid fixture input before physical replay. It includes all small direct tables, seeded larger direct and binary lookup tables, and an empty and unary OR chain with the final output wired to an external true rail. Compiler · Exact replay


# Unit 7. Sharp hardware order under bounded incoming degree

Let \(W_k(m,q)\) be the largest, over all tables on \(m\) logical states with \(q\) ordered scalar pulse commands, of the least number of installed switches. Lower thresholds are affine functions of at most \(k\) *distinct other switches*, directed with either sign. Upper thresholds add one common positive span. Each pulse starts and ends at the same baseline drive. The heights, thresholds and injective logical encoding are free. We require unique operating winners, strict separate events, and the correct stable endpoint for every start and command. There is no flip cap, numerical precision cap, or bound on outgoing connections.

**Theorem.** For every fixed \(k\ge3\), uniformly over \(m,q\ge2\),
\[
 \boxed{W_k(m,q)=\Theta_k\!\left(q+
                  \frac{mq\log_2 m}{\log_2(mq)}\right).}
\]
The constants can depend on \(k\). In particular for two commands, bounded incoming wiring forces linear worst-case hardware in the number of states. Full threshold tables permit logarithmic worst-case hardware at the same two commands. For \(2\le q\le m^C\) with fixed \(C>0\), bounded wiring gives \(\Theta_{k,C}(mq)\). When \(q\) is very large, storing every output as a separately wired case can cost more than the actual optimal order. The lower bound also applies to deterministic aligned avalanches. The strict upper construction is admissible in that model. Unrestricted hardware bound · Pairwise fan-in-three controller

## Lower bound respecting free encodings

First, \(W_k(m,q)\ge q\) by any row whose output changes at all \(q\) stages relative to its starting state. Each change requires that its common monotone rising path add a new switch before that peak. Alternating a cycle and the identity gives such a row.

Fix command 1 to be the labeled cycle \(0\to1\to\cdots\to m-1\to0\). All other \(q-1\) maps are arbitrary. This produces \(m^{m(q-1)}\) tables. Put \(N=W_k(m,q)\), which is finite by the upper construction. Pad any smaller witness to \(N\) switches using isolated, never-triggered coordinates. Once the physical device and the baseline code for state zero are chosen, all the other *labeled* encodings are forced by repeatedly running command 1. A single device with a chosen starting code therefore realizes at most one table in this family. This step accounts for arbitrary choices of embedding, which a bare count of threshold parameters would miss.

There are at most \((N+1)^{kN}\) choices of directed input lists (pad unused slots). At most \(2^k\) lower values are ever queried per switch, over all possible occupancies of its chosen inputs. Name both threshold branches at every such environment, all pulse heights, and the baseline. The total number of names is at most \(S=2^{k+1}N+q+1\). Their weak order, including equality, determines every comparison during the deterministic pulse evolution. The order can be encoded by an integer rank between 1 and \(S\) for each name. Giving every order a chance overcounts self-consistent affine designs, which is valid for this upper count. Finally there are at most \(2^N\) possible initial codes. Hence
\[
 m^{m(q-1)}\le 2^N(N+1)^{kN}S^S.
\]
Since \(q\le N\), this implies \(N\log_2(2N)\ge c_k m(q-1)\log_2m\). The simple strict fan-in-three compiler has \(N=O(mq)\) and \(q-1\ge q/2\). Combining with \(N\ge q\) proves the lower order. The argument explicitly needs \(q\ge2\).

## Matching compiler

The controller latches the source, identifies a command from one pulse height, precharges a binary monotone circuit, evaluates it during descent, writes a single target data bit, and clears its circuit before the next pulse. The controller plus a circuit of \(G\) gates takes \(5m+2q+1+G\) switches. Every gate uses at most two data inputs plus the evaluation control. A free common span and depth-dependent evaluation bands realize any such acyclic circuit. Monotone here refers to AND/OR gates over both bit-value rails. Complementary values are supplied as explicit wires.

To convert an exact one-hot choice among \(h\) labels to binary with both values of each bit available, pad to the next power of two and form a balanced OR tree. At each level OR together its left-child outputs and similarly its right-child outputs. These two signals identify the value of that binary digit. The total number of nodes summed across all levels is \(O(h)\). The one-hot stage labels themselves take \(q-1\) gates on prefix and complement markers. Thus we have positive and negative binary rails for \(a=\lceil\log_2m\rceil\) source bits and \(b=\lceil\log_2q\rceil\) command bits at cost \(O(m+q)\).

Write \(L=a+b\). The truth table for the target has \(a\) output bits and \(P=2^L<4mq\) addresses, including irrelevant padded addresses assigned an arbitrary target. For \(L\ge2\) choose a low block of \(u=\lfloor\log_2(L/2)\rfloor\) bits, so \(L/4<2^u\le L/2\). Form every low minterm (both input values available) and all high-block minterms by binary prefix trees. There are \(2^{L-u}=O(P/L)\) high minterms. Precompute the OR corresponding to *every subset* of the low minterms. Reusing the subset with one term removed costs at most one additional gate per subset, or \(2^{2^u}\le2^{L/2}=O(P/L)\) gates total. The case \(u=0\) has a single logically true low minterm, available as the OR of source rails during evaluation. The empty disjunction is a false gate. Both clear with the controller.

For each target bit and value and each high minterm, look up the low subset containing precisely the addresses yielding that value. AND its precomputed signal with the high minterm, then OR these terms across the high minterms. This uses \(O(aP/L)\) gates including both rails. Recover categorical target labels with a binary prefix tree of \(O(m)\) AND gates. All gates use at most two operands. The asymptotic saving is the usual Shannon–Lupanov truth-table sharing argument, spelled out here for this pulse model. [Lupanov's circuit synthesis paper](https://www.mathnet.ru/php/archive.phtml?jrnid=tm&option_lang=eng&paperid=1277&wshow=paper)

The total switch count is \(O(m+q+mq\log m/\log(mq))\). For \(m,q\ge2\), \(mq\log m/\log(mq)\) already absorbs \(m\) since \(\log(mq)\le q\log m\). This proves the upper bound. Threshold precision, maximum activity and outgoing degree are unconstrained in this order theorem. The word *exact* for the per-table frontier refers to a terminating resource calculation. The present result gives a sharp growth order over tables, with numerical constants still free.

## Replay and examples

The lookup compiler builds all rail and subset gates and feeds them to the same strict integer physical controller as the direct table decoder. It checked 369 input–output entries on 24 tables, including non-powers of two, and ran 144 exact physical pulses. The simpler direct controller has a separate independent verification on 1,044 tables. Independent physical verification · Independent counting and circuit audit

~~~sh
python shannon_compiler.py
python fanin3_compiler.py
~~~


# Unit 8. Sparse synthesis at prescribed pulse heights

The two-neighbor decoder is extended to prescribed numerical pulse heights. Its coefficients provide two-input realization in the stated amplitude regime and three-input realization for any finite strictly ordered list of positive peaks.

All statements use the strict directed affine common-span model in `MODEL_AND_CLAIM_SCOPE.md`. The peaks are strictly ordered positive rational numbers. Equal peaks can only name identical actions; otherwise determinism alone rejects the specification. No efficiency or exact hardware minimality is inferred from a sufficient construction.

## 1. Decoder and hardware count

Let the table be f_s(i), with m>=1 and q>=1. Encode logical state i by the single occupied data bit D_i. All auxiliaries start and end at zero. Use controllers B,C,J, source tags F_i and row rails I_i, marker rails M_s, and complements N_s for s=2,...,q.

At the readout time, the intended values are I_i=1 for the original source i only, M_r=1 exactly for r<=s, and N_r=1-M_r. Form

\[
V_r=M_r\wedge N_{r+1}\quad(r<q),\qquad V_q=M_q,
\]

\[
Y_{ir}=I_i\wedge V_r,\qquad
R_j=\bigvee_{f_r(i)=j}Y_{ir}.
\]

Use binary OR trees, an empty OR gate for an empty list, and the term itself for a singleton. The G gates are indexed topologically. At settled evaluation exactly one term Y is true. Consequently every true OR has exactly one active operand. This exclusivity is used in cleanup; an arbitrary overlapping Boolean OR network cannot be substituted without a new proof.

Let z be the number of destinations with no terms. There are q-1 stage ANDs, mq term ANDs, and mq-m+2z OR gates. Thus

\[
G=2mq+q-m+2z-1,
\]

and including all controllers and rails,

\[
N=3m+2q+2+G
 =2m+2mq+3q+2z+1
 \le4m+2mq+3q+1.
\]

Write eta_i=i/(m+1), zeta_s=s/(q+1), and use a positive unit u. Define

\[
b_g=(10+g/(G+1))u.
\]

For a stage AND take E=400u; for a term AND E=150u. Its evaluation lower threshold is

\[
L_g^{\rm eval}=2E+b_g-E(x+y).
\]

For an OR let A_g=(101-g/(G+1))u and use

\[
L_g^{\rm eval}=A_g-(A_g-b_g)\sum x.
\]

Write these expressions uniformly as A_g plus a sum of one or two input terms, with the evident empty-input OR case.

False stage ANDs clear in bands (410,411)u or (810,811)u; false term ANDs in (160,161)u or (310,311)u; false ORs in (100,101)u. These bands order logical dependencies correctly. False ORs in a tree clear in topological order because A_g decreases with g. A true gate has lower threshold b_g after settling. True gates therefore clear in reverse topological order in (10,11)u, before their still-true inputs clear. The one-active-operand property makes that assertion valid for ORs as well as ANDs.

## 2. Two incoming connections: arbitrary prescribed peaks below a factor-two spread

### Theorem

For every table and prescribed

\[
0<H_1<\cdots<H_q<2H_1,
\]

there is a strict realization with at most N as above and at most two incoming threshold connections per switch. Adjacent peak gaps can be arbitrarily unequal or arbitrarily small. The physical peaks are not rescaled or replaced.

### Coefficients

Put L=H_1, H=H_q and

\[
\delta=L-H/2>0,\quad u=\delta/10000,\quad
\Delta=(L+H/2)/2,
\]

\[
c_C=H/2,\qquad T=H-\Delta+\delta/4.
\]

Equivalently Delta=L-delta/2, c_C=Delta-delta/2, and T=c_C-delta/4. Set the following **lower** thresholds:

\[
\begin{aligned}
\ell_B&=u,\\
\ell_C&=-90u+(c_C+90u)B,\\
\ell_J&=-80u+100uB,\\
\ell_{D_i}&=(-1+\eta_i)u+50uJ-60uR_i,\\
\ell_{F_i}&=(5+\eta_i)u-50uD_i+(T+45u)B,\\
\ell_{I_i}&=(3+\eta_i)u+TC-(T-1300u)F_i.
\end{aligned}
\]

Select marker event levels

\[
a_1=(\Delta+1400u+L)/2,\qquad
a_s=(H_{s-1}+H_s)/2\quad(s\ge2).
\]

Use

\[
\ell_{M_s}=(5+\zeta_s)u+
[a_s-\Delta-(5+\zeta_s)u]C,
\]

\[
\ell_{N_s}=(7+\zeta_s)u+1305uC+2600uM_s
\quad(s\ge2).
\]

Each decoder gate uses its evaluation lower threshold L_g^eval directly. Upper thresholds add the same Delta.

### Rising trajectory

All baselines are strictly stable. Only the original source tag F_i activates. The ordered preparation events occur at

- C: Delta-90u;
- J: Delta-80u;
- F_i: Delta+(-45+eta_i)u;
- B: Delta+u;
- the missing data bits: Delta+(49+eta_j)u;
- decoder charging, in reverse dependency order: ORs near Delta+100u, term ANDs near Delta+310u, stage ANDs near Delta+810u;
- I_i: Delta+(1303+eta_i)u;
- all N_s: Delta+(1312+zeta_s)u;
- marker prefix M_1,...,M_s at a_1,...,a_s for command s.

When B rises, an inactive F_j is locked. After all data bits fill, its upper threshold is Delta+T+eta_j u > H. The other I_j have upper threshold Delta+T+(3+eta_j)u > H. They therefore remain off at every commanded peak, not merely the smallest one.

Before their charging events, a gate's internal predecessors and external inputs are zero. Charging descendants before predecessors is valid because all input coefficients in the decoder are negative: subsequent input rises can only lower the threshold of an already occupied descendant. All decoder lower values remain in bands well below the rising field.

We have Delta+1400u=L-0.36delta and a_1=L-0.18delta. Thus all preparation is below a_1, and a_1<H_1. For s>=2, a_s is strictly between H_{s-1} and H_s. Exactly the requested prefix is charged. Large shifts in tag and control thresholds are safe because their resulting occupied lower thresholds stay below the event field. In particular T<c_C<Delta and all gate/complement bands are small compared with Delta.

### Descending trajectory

The controller C first clears at c_C. Indeed every active marker has lower a_s-Delta < H-Delta < c_C, the active tag is at T+eta_i u<c_C, and complement and decoder levels are much lower. C clearing moves the marker lower thresholds to (5+zeta_s)u and moves the complements to their evaluation levels. It also lowers the selected I_i threshold; inactive I_j remain stable because their post-C upper thresholds exceed c_C.

F_i clears next at T+eta_i u. This places I_i at lower (3+eta_i)u without losing its row signal. The identity of the original source remains available through evaluation.

The false N_s clear at (2607+zeta_s)u. The remaining N_s equal 1-M_s. The decoder then deletes false gates in the bands from Section 1. Consequently only R_{f_s(i)} is true at data readout. Every wrong data bit clears at (49+eta_j)u; the desired one has negative lower threshold and stays on.

J clears at 20u. This makes the selected data bit stable even after its output rail clears. True decoder gates clear in reverse topological order at their b_g values, then the remaining N_s near 7u, markers near 5u, I_i near 3u, and B at u. This returns every auxiliary to zero. When B clears, all reopened inactive upper thresholds remain far above u. No removed bit reactivates.

All same-band values have distinct rational offsets. At every event the opposite thresholds are safely separated in the stated bands. The strict endpoint, winner, and post-event inequalities therefore hold. The ending state is exactly the one-hot target. Induction proves correctness for every input sequence.

## 3. Why this architecture cannot simply be retuned past factor two

### Proposition: a template obstruction, not a global degree-two obstruction

Suppose m>=2 and a design retains the following features of the direct architecture:

1. B is autonomous, zero at every baseline, and turns on and off under the smallest pulse.
2. Every data bit D_j and B are one at each commanded peak.
3. The tag F_j reads only D_j and B and is one exactly when j was the source.

The coefficients and event times may otherwise be retuned arbitrarily. Such a strict device necessarily satisfies

\[
H_q<2H_1.
\]

**Proof.** Since B is autonomous and clears strictly before baseline zero, its fixed lower threshold is positive. Its upper threshold is below H_1, so Delta<H_1.

Fix a tag F_j and let lambda_j be its lower threshold in environment (D_j,B)=(1,1). From source j it is on at peak H_1, hence lambda_j<H_1. From another source it is off at peak H_q in the same parent environment, hence lambda_j+Delta>H_q. Combining gives H_q<lambda_j+Delta<2H_1. QED.

Section 2 achieves every strict ratio below two with this architecture. The boundary is thus exact for that design pattern. It rules out the idea that a harmless rescaling of its constants settles the full prescribed-height question. It does **not** rule out a different two-neighbor device, a different encoding, additional auxiliaries, or a different capture/readout scheme.

## 4. Three incoming connections suffice at every prescribed positive height

### Theorem

For every table and arbitrary prescribed rational 0<H_1<...<H_q, a strict common-span realization exists with the same direct bound N<=4m+2mq+3q+1 and maximum incoming degree three. Only decoder gates need the third input. Every height is used in its original units.

### Coefficients

Put

\[
u=H_1/10000,\qquad \Delta=10H_q,\qquad K=2H_q.
\]

The symbol u here is the small physical unit, not an upper threshold. Define

\[
\begin{aligned}
\ell_B&=80u-\Delta+(\Delta-50u)C,\\
\ell_C&=8u+(992u-\Delta)B,\\
\ell_J&=20u+(80u-\Delta)B,\\
\ell_{D_i}&=(90+\eta_i)u-\Delta+(\Delta-40u)J-60uR_i,\\
\ell_{F_i}&=(140+\eta_i)u-\Delta-100uD_i+(\Delta+20u)B,\\
\ell_{I_i}&=(3+\eta_i)u+(1097u-\Delta+K)C-KF_i.
\end{aligned}
\]

With H_0=0, set a_s=(H_{s-1}+H_s)/2 and

\[
\ell_{M_s}=(5+\zeta_s)u+
[a_s-\Delta-(5+\zeta_s)u]C,
\]

\[
\ell_{N_s}=(7+\zeta_s)u+(1193u-\Delta)C+(\Delta+800u)M_s.
\]

For decoder gate g let v_g=(901-g/(G+1))u. If its evaluation lower threshold from Section 1 is A_g+sum_x w_gx x, assign

\[
\ell_g=v_g-\Delta+(A_g+\Delta-v_g)C+\sum_x w_{gx}x.
\]

Thus each decoder gate has its at most two operands plus C. Every other switch still has at most two incoming connections. No many-body coefficient is introduced.

### Rising trajectory

The only source tag F_i charges at (40+eta_i)u. B charges at 80u, locking other tags and enabling the following clock. All missing data bits fill at (90+eta_j)u; J then charges at 100u. The decoder gates charge at their distinct v_g in (900,901)u in reverse topological order, while their external inputs are still zero. This is possible because their charge lower thresholds are shifted down by Delta when C=0.

C charges at 1000u. It replaces each already occupied gate's charge threshold with its evaluation threshold, which is at most 811u. It therefore causes no reverse event. The selected row input charges near 1100u, all complements near 1200u, and markers at a_s. Since a_1=H_1/2=5000u, all preparation has completed before any marker or commanded peak.

An unselected source rail has upper threshold K+(1100+eta_j)u>H_q. An unselected tag has upper at least Delta+(60+eta_j)u>H_q after the data fill. The source is therefore retained for arbitrarily large peak ratios. When a marker turns on it raises its already occupied complement's lower threshold only to (2000+zeta_s)u, below the marker field >=5000u.

The controller pair follows 00 -> 10 -> 11 on ascent, using B at 80u and C at 1000u. Its occupied lower thresholds are safe after each event.

### Descending evaluation and reset

1. False complements clear near 2000u. Active markers themselves have negative lower thresholds a_s-Delta and do not erase this input information prematurely.
2. False stage ANDs, term ANDs and ORs clear in the bands of Section 1. The target output becomes one-hot.
3. The active source tag clears at (60+eta_i)u. I_i stays occupied: even after this change its lower threshold is (1100+eta_i)u-Delta+K<0.
4. Wrong data bits clear at (50+eta_j)u, while the true output holds the desired data bit.
5. B clears at 30u. This raises the lower thresholds of J and C to 20u and 8u respectively, both below the current field. Tag upper thresholds reopen only above 40u, so all cleared tags stay off.
6. J clears at 20u, protecting the target data bit against loss of its output rail.
7. True decoder gates clear at b_g in reverse topological order, using the one-active-input OR property.
8. C clears at 8u. All gates are already off. Their new upper thresholds are v_g plus input terms; even with two active stage-AND operands this exceeds 100u, so none can reactivate. I_i's lower becomes (3+eta_i)u. True N_s lower to (7+zeta_s)u, and active M_s lower to (5+zeta_s)u.
9. The remaining N_s, markers and I_i clear in that order. Only the correct data bit survives.

Every event band is strictly separated. The row, gate and marker offsets separate all events within a band. Input loss after false or true gate removal raises rather than lowers that gate's upper threshold, except at C reset; the explicit 100u bound handles that exception. The selected data lower threshold remains negative after J and after its target rail clear. Thus all post-event and final stability requirements hold.

The independent controller is now a two-switch clock instead of an autonomous lock. Accordingly the architecture no longer forces Delta<H_1. The third connection on each gate supplies its charge/evaluate phase change. These are exactly the changes that bypass Section 3's obstruction.

## 5. One fixed device for uncertain amplitudes

Let command s have a closed allowed interval [L_s,U_s] with

\[
0<L_1\le U_1<L_2\le U_2<\cdots<L_q\le U_q.
\]

For the two-neighbor theorem additionally require U_q<2L_1. In its formulas use L=L_1 and H=U_q. Keep a_1 as before, and for s>=2 use a_s=(U_{s-1}+L_s)/2.

For the three-neighbor theorem no spread restriction is required. Use u=L_1/10000, Delta=10U_q, K=2U_q, a_1=L_1/2 and a_s=(U_{s-1}+L_s)/2 for s>=2.

All coefficients are chosen once, independent of the actual heights. Every allowed peak for command s lies after marker s and before marker s+1. No preparation or cleanup event moves with the chosen height. All earlier inequalities used only the extreme L_1,U_q bounds, so the same strict trace and target hold throughout the box. Different occurrences of a command may use different heights in its interval: canonical return makes the proof compositional.

This is an amplitude-uncertainty result. It does not cover arbitrary within-leg drive jitter, finite switching delay, or unlimited coefficient errors. For a fixed design, its minimum strict comparison slack gamma also supplies an absolute coefficient-noise margin: with incoming cap k, perturbing each existing coefficient, bias, common span and commanded endpoint by less than gamma/(2k+6) preserves the trace. This conservative bound follows by comparing at most two perturbed thresholds, each involving at most k parent coefficients and the common span. Absent links must remain absent. No size-independent optimal manufacturing tolerance is claimed.

## 6. Tests and remaining boundary

`code/compilers.py` contains the rational formulas and an exact integer event simulator. `code/run_tests.py` checks the reference construction and both prescribed-height compilers; `code/robust_controls.py` checks uncertain-height designs at corners and interior points. The retained witness for the three-neighbor theorem uses commanded heights 10^-12, 1 and 10^12, demonstrating that the implementation is not silently replacing a wide-range input by closely spaced surrogate pulses.

The finite replays exercise the formulas; the all-size and whole-interval statements follow from the inequalities above. Full two-neighbor universality at arbitrary prescribed peaks remains open in this extension. The three-neighbor theorem is not a disguised answer to that two-neighbor question.


# Unit 9. Unary machines with one predecessor and one successor

## Theorem

Let f be an arbitrary map on a nonempty set X of m logical states. There is an explicitly constructible affine hysteron device implementing f under the same pulse 0 -> 9 -> 0, with common span Delta=10, such that:

- every switch depends on at most one other switch;
- every switch influences at most one other switch in this construction;
- the interaction graph is a disjoint union of directed paths, directed rings, and isolated memory bits;
- every event is a strict, aligned, single-bit event;
- every command ends at the canonical encoding of f(x);
- all nonzero couplings are positive in the lower-threshold convention and less than 7 in absolute value;
- the number of switches is at most

\[
N\le 2m+\lceil\log_2 c\rceil,
\]

where c is the number of weak components of the functional graph of f. For m=1 the empty device is permitted.

This is a general synthesis theorem, not a minimum-hardware formula. It covers one command repeated arbitrarily often. It does **not** establish one-neighbor universality for an arbitrary alphabet.

## 1. One-parent physical elements implement two greedy sweeps

Let D denote the number of nonlabel elements. Assign each such element a distinct rising rank r_j and a distinct falling rank d_j, both permutations of 1,...,D. Write

\[
u_j=5+\frac{r_j}{D+1},\qquad
c_j=2-\frac{d_j}{D+1}.
\]

For an element with parent p(j), define

\[
\ell_j(x)=u_j-10+\bigl(c_j-u_j+10\bigr)x_{p(j)}.
\]

For a parent-free path root use ell_j=u_j-10. The upper threshold is ell_j+10. Thus an element whose parent is zero has upper threshold u_j in (5,6) and negative lower threshold. With parent one its lower threshold is c_j in (1,2) and its upper threshold is above 11.

All used starting words are independent: no child and its parent are simultaneously occupied. These words are strictly stable at zero. On ascent to 9, the physical dynamics execute the elements in rising-rank order, setting an element if its parent is zero; an already occupied element stays occupied. A parent's rise can only raise its child's lower threshold into (1,2), safely below the current rising field in (5,6), and raise its empty child's upper threshold. It cannot cause a reversing flip or an avalanche.

On descent to zero, the elements execute in falling-rank order, clearing an element if its parent is one; otherwise it remains as it is. When a parent clears, its child's lower threshold decreases below zero and its upper threshold becomes a value in (5,6), safely above the falling field in (1,2). Again there is neither a reversing flip nor an avalanche. Distinct ranks give strict winners in both directions.

Consequently the physical pulse exactly implements these Boolean sweeps:

- in rising order, replace x_j by x_j OR NOT x_parent;
- in falling order, replace x_j by x_j AND NOT x_parent.

The autonomous root is simply SET during the rising sweep. These are descriptions of the proved physical trajectory, not extra software updates applied to the device.

All subsequent components use this same span and pulse. Their ranks can be concatenated globally: preserve each component's desired local order and put distinct global ranks on every element. Components do not influence one another, so interleaving or concatenation of their events cannot change the resulting maps.

## 2. Rings realize cycles of every length

### 2.1 Rotation lemma

On a directed ring of n elements, let parent(j)=j-1 modulo n, and use the forward order 0,...,n-1 on both sweeps. Consider a cyclic binary word x containing neither 11 nor 000.

Let R be its configuration after the rising sweep. At j=0,

\[
R_0=x_0\lor\neg x_{n-1}=\neg x_{n-1},
\]

because adjacent ones are absent. Inductively,

\[
R_j=x_j\lor\neg R_{j-1}
    =x_j\lor x_{j-2}=\neg x_{j-1}.
\]

The last equality uses both forbidden patterns: if x_{j-1}=1 its neighbors are zero, while if it is zero at least one neighbor is one. This argument includes the cyclic boundary indices.

At the start of the falling sweep,

\[
y_0=R_0\land\neg R_{n-1}=x_{n-2}.
\]

Induction gives

\[
y_j=\neg x_{j-1}\land\neg x_{j-3}=x_{j-2}.
\]

Thus one pulse rotates this class of ring words by two positions.

### 2.2 A p-cycle and an unused fixed state

For p>=3, take n=2p and the cyclic word

```
001001 (01)^(p-3).
```

There are exactly two occurrences of 00, beginning at positions 0 and 3. A rotation by an even number cannot exchange these two positions modulo the even length 2p. It can preserve their set only by fixing them, which requires a multiple of 2p. The orbit under rotation by two therefore has exactly p distinct words. The alternating ring word 0101... is a fixed point and is not one of those p words.

For p=2 use a four-element ring with rising order (0,2,1,3) and falling order (1,0,3,2). In least-significant-bit node convention, the exact sweep table is

| Baseline | After rise | After fall |
|---:|---:|---:|
| 2 | 11 | 8 |
| 8 | 14 | 2 |
| 5 | 5 | 5 |

All three baseline words are independent. Thus 2 and 8 form a two-cycle and 5 is an available fixed state.

Each desired nontrivial logical cycle of length p can therefore be represented by a separate 2p-element ring. When the logical state lies in another component, put that ring in its unused fixed state.

## 3. Paths realize finite countdowns with an absorbing end

Fix h>=0. First consider a virtual directed path with nodes 0,...,2h+1. Its virtual node 0 is permanently zero; one can think of its parent as permanently one. For d=0,...,h put a single double-zero wall at the even position

\[
p=2(h-d).
\]

Define the code by x_j=j mod 2 for j<=p and x_j=1-(j mod 2) for j>p. The special absent code is the fully alternating background x_j=j mod 2.

Both sweeps run from left to right. The same recurrence as above, now with the left boundary x_{-1}=1, x_0=0, gives y_0=0, y_1=1 and y_j=x_{j-2} for j>=2. The wall advances two sites. Hence

\[
d\mapsto d-1\quad(d>0),\qquad 0\mapsto\mathrm{absent},
\qquad \mathrm{absent}\mapsto\mathrm{absent}.
\]

Delete the identically zero virtual node 0 and its virtual support. The first retained element becomes an autonomous SET element. The resulting physical countdown uses exactly 2h+1 elements, with no external fixed input or hidden auxiliary node. Its codes remain independent. All its required updates are therefore implemented by the physical sweep lemma.

## 4. Encode an arbitrary functional graph

Every finite unary map decomposes into directed cycles with transient in-trees. Let t be the number of transient vertices. For a transient vertex v define height(v) as the maximum number of edges from a transient descendant to v. If v has transient children, select a child of greatest height as its heavy child.

A heavy-path root is a transient vertex a whose successor is cyclic, or which is not the heavy child of its successor. Starting at each such a and repeatedly following heavy children gives disjoint paths partitioning the transient vertices. A path beginning at a contains height(a)+1 vertices. Therefore, with k heavy-path roots,

\[
\sum_a(\operatorname{height}(a)+1)=t.
\]

For each root a install the countdown of Section 3 with h=height(a). In logical state x its countdown value is the number of f-steps until x reaches a; set it to absent if x never reaches a. A transient vertex cannot be revisited by forward iteration, so applying f has exactly the required countdown action.

These countdown coordinates distinguish all transient vertices. To see this, take a transient x and the root a of its heavy path. Its finite distance to a distinguishes x from every state with a different or absent distance. If y differs from x but reaches a in the same number of steps, y's route must join x's heavy path through a nonheavy child b. That child is itself a heavy-path root. The b-coordinate is finite for y and absent for x. Thus the two codes differ. A transient code has at least one finite countdown; every cyclic code has all countdowns absent.

For a cyclic component with cycle length p>=2, index its cycle 0,...,p-1 in successor order. If x reaches cycle position j after d steps, assign phase

\[
\phi(x)=j-d\pmod p.
\]

Then phi(f(x))=phi(x)+1 modulo p. Use the corresponding orbit word of the ring from Section 2. In all other components use that ring's fixed word. A one-vertex cycle needs no ring.

Finally assign distinct binary labels to the c weak components. Each label bit is an isolated hysteron with lower threshold -1/2 and upper threshold 19/2, still of span 10. Either occupancy is stable throughout the whole pulse [0,9], so these labels never flip. They distinguish components without affecting any other element.

Concatenate all countdowns, rings and component labels. The resulting encoding is injective. Every component has exactly the update required by f, so one physical pulse takes the encoding of x to that of f(x). No external decoding or changing of couplings occurs during a pulse.

## 5. Hardware, coefficient, and robustness bounds

The countdown hardware totals

\[
\sum_a(2\operatorname{height}(a)+1)=2t-k.
\]

The rings use twice the total size of the nontrivial cycles. The labels use ceil(log2 c). Thus

\[
N=2t-k+2\sum_{\text{cycles }p\ge2}p+\lceil\log_2c\rceil
 \le2m+\lceil\log_2c\rceil.
\]

This counts all physical elements, including labels. The construction is explicitly computable in polynomial time; the supplied implementation prioritizes clarity over optimal asymptotic compilation speed. Its canonical encoding table can itself contain O(mN) bits. The cost of preparing or decoding those codes is not included in N.

Each dynamic coupling is c_j-u_j+10, lying strictly between 5 and 7. Dynamic biases lie in (-5,-4); frozen label biases are -1/2. The span and peak are independent of m.

Put

\[
\gamma=\min\{1/2,1/(D+1)\}.
\]

Every relevant strict stability, event-order, and endpoint comparison has slack at least gamma. Rank comparisons have this separation; other bands have constant separation, and the label endpoint margin is 1/2. If each bias, each existing coupling, the shared span, and the peak change by less than epsilon<gamma/8, every such comparison remains strict. A lower threshold shifts by at most 2epsilon and an upper by at most 3epsilon; a comparison of two event thresholds shifts by at most 6epsilon. Induction preserves the same trace and canonical endpoints. This assumes absent links remain absent, the drive remains monotone on each leg, and the common span stays common. It is not a theorem about dense parasitic interactions or finite-rate material dynamics.

### A prescribed single positive height

The chosen numerical peak 9 is a normalization, not an input restriction. For any prescribed rational H>0, multiply every bias, coupling, and the common span by H/9 and use peak H. Each strict inequality scales by the same positive factor. The hardware, encoding, and connection bounds are unchanged. This covers every prescribed *single* positive pulse height, but does not solve several independently prescribed heights with one neighbor.

## 6. Minimum incoming connectivity for unary universality

Zero incoming connections cannot implement a two-cycle under a single positive pulse. Any independent switch that varies over the logical codes must have L<0<U. A positive pulse either leaves that coordinate alone or sets it to one, after which return to zero does not erase it. Its pulse action is idempotent. Independent coordinates therefore yield an idempotent logical action on any invariant injectively encoded state set. Constant baseline coordinates cannot change that conclusion.

The construction above realizes every unary map with one incoming connection. Consequently the minimum incoming-degree cap that is universal for finite unary machines is exactly one. This is a connectivity threshold, not a proof that our switch count is minimal.

## 7. Reproducibility and scope

`code/unary_fanin1.py` compiles the construction. `code/test_unary.py small` checks every labeled map through five states. The medium and large modes include more branching, disconnected components, cycles, chains, resets and identity maps through 100 states. A separately supplied waveform checker replays selected fixtures from the explicit thresholds rather than trusting the sweep description. The result files report exact completed counts.

The construction combines functional-graph decomposition with directed domain-wall motion under one fixed positive pulse. Its resource bounds count all path, ring, and component-label switches.


# Unit 10. Feedback, causal depth, and cycle restrictions

These deductions concern fixed deterministic hysteron devices with no hidden state beyond the counted binary switches. Commands are prescribed finite scalar waveforms returning to the same baseline. Operation on the designated codes and all their command sequences is well defined. The principal application uses strict aligned switching, positive common span, and no self-interaction. The depth argument does not require pairwise thresholds: a row may depend arbitrarily on its declared predecessors, provided it remains a two-threshold relay with positive gap.

A dependency edge j -> i means that switch j can affect i's thresholds. Graph statements below concern this **physical dependency graph**, not the logical transition graph. Errors that change arbitrarily from one repetition to the next are excluded: a repeating command must supply a repeating forcing to a subsystem whose upstream state has settled.

These are applications and extensions of familiar cascade ideas, not a claim to have invented automata decomposition. The one-parent unary construction in Unit 9 and the unrestricted-threshold construction in Unit 1 supply the constructive comparisons below.

## 1. The one-relay lemma

Fix the complete time-dependent forcing and threshold history experienced by one relay, independently of that relay's starting value. Its map on the two possible initial states is identity, constant zero, or constant one; it cannot be NOT.

**Proof.** Couple two trajectories with initial values 0 and 1 to the same forcing. Before they meet they retain these values. The first event of either makes them equal: an upward event sets the zero trajectory to one, or a downward event sets the one trajectory to zero. They cannot switch past each other at the same instant because the gap is positive. Once equal, determinism keeps them equal. Hence the final map preserves 0 <= 1, and the only such maps on two points are the stated three. In particular it is idempotent. On a restricted feasible initial set the same conclusion holds by restriction. ∎

## 2. Depth theorem

Let the physical dependency graph be acyclic, and let d be its maximum directed path length, measured in edges. For any finite command word w, let P_w be the return map for that entire word, on an invariant set of valid baseline configurations. Then

P_w^(d+1) = P_w^(d+2).

Thus repeating **any whole word**, not merely a single command, has no nontrivial eventual cycle.

**Proof.** A root receives the same forcing every block w. The one-relay lemma implies that its baseline value is fixed after one block. Its complete within-block trajectory therefore repeats from the second block onward.

Inductively suppose every predecessor of a depth-r node has a fixed baseline value after r blocks, and hence a repeating within-block trajectory thereafter. From block r+1 onward that node receives the same forcing on every block. Its induced one-relay map is idempotent, so its baseline value is fixed after block r+1. This induction reaches all nodes by d+1. No downstream switch can alter an upstream trajectory, by the definition of the dependency graph. ∎

### Logical consequence

If a machine is encoded injectively in this device, every transformation induced by a command word is eventually idempotent, with exponent at most d+1. Checking only the individual command maps is insufficient: a product of individually settling maps can have a nontrivial cycle.

For example, on four states let f=(0,1,0,1) and g=(3,2,2,3). Both are idempotent, but f after g swaps states 0 and 1. Therefore this two-command machine cannot be implemented without feedback, even though each command individually settles after one application. No claim that every aperiodic multi-command machine has a scalar-driven feedforward hysteron realization is made here.

### Transient-depth lower bound

If repeated application of some word changes a logical state for L consecutive applications before reaching a fixed point, then

d >= L-1, and N >= L.

Indeed P_w^L != P_w^(L-1), so the exponent supplied above must be at least L; a DAG of depth d has at least d+1 vertices.

For a unary chain on m states, 0 -> 1 -> ... -> m-1 -> m-1, this gives N >= m-1 in every feedforward realization, with arbitrary encodings, helpers, and threshold interaction order.

## 3. A constructive unary classification

A finite unary machine has a feedforward realization in the freely designed directed model **if and only if** all its cycles are fixed points.

Necessity follows from the depth theorem. For sufficiency use Unit 9. It decomposes unary machines into countdown paths, directed rings for nonfixed cycles, and isolated component labels. When every cycle is fixed, no ring is installed. The remaining dependency graph is a disjoint union of directed paths and isolated vertices, and its proof gives strict pairwise common-span operation.

This construction uses relay paths and isolated component labels rather than a general feedforward logic circuit.

## 4. A linear-versus-logarithmic resource separation

Unit 1 constructs any m-state q-command table with

N <= q + 2 ceil(log2 m) + 1

when arbitrary threshold tables are permitted. Combining it with the chain lower bound gives:

- feedforward m-state chain: at least m-1 switches;
- feedback permitted, unrestricted threshold tables: at most 2 ceil(log2 m)+2 switches.

For m=100 these numbers are **at least 99 versus at most 16**. The reference 16-switch constructor has been replayed on all 100 transitions by its own checker and an integer checker (`check_extended.py`).

The 16-switch design is **not** claimed pairwise, sparse, or hardware-optimal. Its interaction tables carry substantial complexity. Nevertheless, since the feedforward lower bound already allows arbitrary interaction order, the difference demonstrates an essential role of feedback, not merely of the number of inputs per threshold function.

## 5. Strongly connected blocks and prime periods

Partition the physical graph into strongly connected components (SCCs). Contracting them gives a DAG. Let r_C be the number of switches in component C.

For repetition of any fixed command word, every prime divisor p of an eventual logical period satisfies

p <= 2^(max_C r_C).

More precisely, the full physical period can be built by successive multipliers k_C satisfying 1 <= k_C <= 2^r_C; singleton components with no self-interaction have multiplier one.

**Proof.** Process components in a topological order. Suppose the already processed upstream subsystem has settled into period T blocks of the external word. A new component is then forced by an exactly T-periodic input trajectory. Sample it once every T blocks. Its return map acts on at most 2^r_C internal states, so after transients it has period k_C <= 2^r_C. The enlarged prefix has period T k_C (or a divisor). If r_C=1, the one-relay lemma makes this k_C equal to one. Continue through the condensation DAG. Every prime divisor of the final period divides one of the k_C. A logical cycle returns to its exact encoded physical state, so the same bound applies. ∎

**Example.** A 97-state counter requires an SCC of at least seven switches. No number of isolated switches, or independently small SCCs with at most six switches each, can replace that missing feedback block. This is a necessary bound, not a seven-switch construction or an exact minimum.

## 6. Congruences expose where information must be stored

An equivalence relation ~ on logical states is a transition congruence if x~y implies f_s(x)~f_s(y) for every command s. In any autonomous upstream-closed physical subsystem, equality of its projected baseline codes defines such a congruence: equal subsystem states receive equal commands and must have equal subsystem outputs.

Order physical SCCs topologically. The successive prefix projections therefore give a descending chain of logical congruences, ending in equality because the whole code is injective. If a new component has r bits, it can split each existing congruence class into at most 2^r subclasses.

If a logical machine has **only the universal and equality congruences**, the first prefix that distinguishes any two logical states must distinguish all of them. All preceding components were constant on the logical codes; consequently that single new SCC must contain at least ceil(log2 m) bits.

This is stronger than merely requiring a connected component of that size. It remains valid with arbitrary downstream auxiliaries and alternative encodings. It does not determine the minimum fan-in inside that SCC.

## Checks and limits

`check_structural.py` checks the depth exponent on 1,501 sampled physical DAG devices and 21,014 word transformations with exact fractions. `check_extended.py` checks the period-prime implication on 1,500 abstract cascades and 4,023 orbits. The latter are tests of finite-state mathematics, not claimed physical implementations. The all-size statements rest on the proofs above.

The cascade connection is useful precisely because it supplies architecture-wide restrictions. It does not by itself compile a general abstract cascade into the original scalar-drive, common-span physics. Treating the Krohn–Rhodes decomposition as such a compiler would omit the main physical difficulty.


# Unit 11. State-separating modules and restricted reciprocal pairs

## Scope

Pairwise thresholds are l_i=a_i+sum_j W_ij x_j, upper=l_i+Delta, with one common positive Delta. No self-coupling. Strict aligned positive pulses have peaks 0<H_1<...<H_q, and every command returns to zero. Baseline encodings are injective for the entire machine; a subsystem projection need not be injective. All auxiliaries count.

Reciprocal degree at most one means **an undirected matching plus isolated vertices**. It is not directed fan-in at most one: the latter permits arbitrarily large directed rings and is a different unresolved problem for multiple commands.

## 1. Two-switch absorption theorem

For any reciprocal two-switch device, its pulse return maps on a valid invariant set obey

P_s P_t = P_max(s,t),

where composition means apply P_t first, then P_s. This includes P_s^2=P_s. Consequently every command sequence is equivalent to its strongest command, relative to the same initial state.

### Direct physical explanation

Write the biases a<b and the shared coupling w. The equal common span gives the same bias ordering for upward thresholds. A strict finite implemented table with a=b can be perturbed slightly to split the tie without changing any of its finitely many strict operating guards, so this ordering loses no possible strict logical table.

Write 10 for the first switch occupied, and 01 for the second occupied.

- A stable 11 cannot change under a positive pulse: there is no available addition and both downward thresholds were already below zero.
- From stable 10 the only possible addition is the second switch, at b+w+Delta. If 11 is baseline-stable, a sufficiently high pulse ends at 11. Otherwise the second switch is the first to fall, since b+w>a+w, and the pulse returns to 10. Thus 10 never maps to 00 or 01.
- From stable 01 the first switch may turn on at a+w+Delta. If 11 is baseline-stable the result is 11. Otherwise the second switch falls first and the result is 10. Paths with an unstable landing are excluded by the stated strict model.
- From 00, if a switch activates, the first is switch one. If a<0, an intermediate pulse can end at 10; increasing the peak can only leave the output at 10 or move it to stable 11. It cannot restore 00 because, after switch two is removed, switch one's lower threshold is a<0. If a>=0, intermediate pulses return to 00, and a larger pulse can only leave that output unchanged or end at stable 11.

A pulse ending at 11 remains there under every later command. A pulse sending 01 to 10 did so in the regime where 11 is not baseline-stable, so no larger pulse can subsequently move that 10. The only possible nontrivial successive outputs from 00 are 00 -> 10 -> 11, and the second transition occurs at the same threshold whether reached directly or after the smaller pulse. These cases give both absorption orders. ∎

### Exhaustive exact certificate

To remove reliance on an informal case omission, `two_bit_absorption.py` independently enumerates:

1. every failure of idempotence at either peak;
2. every failure of a small pulse after a large pulse to equal the large pulse;
3. every failure of a large pulse after a small pulse to equal the large pulse alone.

Every baseline mask, every peak superset, and every ordering of additions and deletions on two bits is included. The resulting **3,120 raw trace cases** give **1,517 distinct homogeneous strict linear systems** in

(a_0,a_1,w,Delta,H_small,H_large).

For every system A theta>0, the supplied certificate has positive integer coefficients y with y^T A=0. Each contradiction uses at most three rows. Verification reconstructs the entire case set and checks every integer identity. No floating-point infeasibility assertion is trusted. The certificate finder may use SciPy; checking the delivered certificates needs only the standard library.

The proof concerns arbitrarily many logical states embedded in a larger **disjoint union of these blocks**, via the following product argument. The finite certificate alone is a complete two-bit statement, not an all-architectures exclusion.

## 2. Complete classification for reciprocal degree one

Let a finite table F=(f_s) have ordered positive commands. With freely designed common span, it is realizable by reciprocal degree-at-most-one hardware **if and only if**

f_s f_t = f_max(s,t) for every s,t.

Necessity follows by applying the pair theorem and the independent-bit lemma componentwise and restricting to the injective logical code. Sufficiency follows from the independent-switch synthesis theorem: every table obeying these identities has an independent realization, which is automatically reciprocal degree zero. This remains true at arbitrarily prescribed distinct positive peaks when the common span can be chosen greater than the largest peak.

At a **fixed prescribed span**, the displayed identities remain necessary but are not asserted sufficient at arbitrary prescribed peaks. Fixed-span physical feasibility is included in the factor test below.

This classification answers a general multi-command question for this architectural class. It does not prove or disprove unrestricted reciprocal multi-command universality, and does not settle directed one-parent universality.

## 3. Same computational class, different minimum hardware

Consider four states 0,1,2,3 and two commands:

| State | Small command | Large command |
|---|---|---|
| 0 | 1 | 3 |
| 1 | 1 | 3 |
| 2 | 2 | 3 |
| 3 | 3 | 3 |

This table obeys the absorption identities. Its exact independent-switch minimum is three, by the autonomous formula. The first stage has largest fiber two and leaves three image states; the second merges those three into one. Thus the minimum is ceil(log2 2)+ceil(log2 3)=3.

Two reciprocal switches implement the same table with

a=(-3,-2), W_01=W_10=1, Delta=5,
    H_small=5/2, H_large=9/2,

and the four binary masks as codes. Every trace is checked exactly in `check_structural.py` and `check_extended.py`. Four different states need at least two switches, so this construction is hardware-optimal.

**Conclusion:** mutual pair coupling cannot enlarge the behavioral class above independent switches, yet it can reduce the exact hardware minimum. Abstract command algebra is therefore an obstruction and a decomposition tool, not by itself a complete physical cost measure.

## 4. Exact factor-cover minimum for bounded independent components

Fix rational shared waveforms and common span. Fix a maximum component size b and allowed architecture within each component, such as reciprocal pairs for b=2. Parameters within separate components are independently designable; no rigid cross-component parameter equalities or prescribed positive error tolerance are imposed. Biases are free locally, or lie inside open admissible ranges. Local traces are strict.

A **physical factor** is a profile phi:X -> {0,1}^r, 1<=r<=b, together with a valid r-switch implementation of

P_s(phi(x)) = phi(f_s(x)) for every x,s.

The profile need not distinguish every logical state. It separates the unordered pairs {x,y} for which phi(x)!=phi(y), and costs r switches.

Let F_b be the finite library of all physically feasible profiles, retaining the smallest feasible r/allowed architecture for duplicate profiles. Then the exact minimum number of switches in a device whose disconnected components have size at most b is

minimum sum_{phi in S} cost(phi),
    subject to every distinct pair of logical states being separated by some phi in S.

The empty cover is valid for one logical state. If some pair cannot be separated by any physical factor, the architecture is impossible at every hardware size.

### Why this is exact

**Necessity.** Project any implementing code to each disconnected component. Its autonomous response implements a physical factor. The combined code is injective precisely when the component profiles collectively separate every pair. The sum of component sizes is the hardware cost.

**Sufficiency.** Place chosen factor devices side by side and concatenate their profiles. Outputs are correct componentwise and the cover makes the code injective. A possible issue is coincident events in distinct components. Because there are finitely many local traces and every local guard is strict, each block has an open neighborhood of valid bias values. Adding the same sufficiently small offset to every bias in one component shifts all its event fields by that offset without altering its local switching order. Choose separate small generic offsets avoiding the finite set of cross-component event coincidences. All local endpoints remain strict. Thus the combined device meets global strict-event rules at the fixed shared waveforms/span. ∎

### Finite exact synthesis

There are finitely many profiles for r<=b. For each, enumerate local strict traces; every bit flips at most once per monotone leg. An affine or fixed-degree threshold parameterization gives rational linear strict feasibility conditions, including reciprocity where required. Their feasibility is decidable exactly. This constructs the library; the remaining weighted separating-pair cover is finite.

If feasible, at most m-1 nonconstant factor profiles suffice: begin with the indiscrete partition of X and repeatedly add a profile that splits a currently unseparated pair. Every step increases the number of equivalence classes, at most to m. Consequently there is a universal hardware ceiling

N <= b(m-1)

for this bounded-component architecture at the prescribed shared numerical controls whenever it is feasible. This bound is not claimed sharp.

This is a genuine exact subclass minimum characterization. It is **not** a polynomial-time general optimizer. The implementation supplied here checks the cover principle on an explicit complete independent-bit library and the verified paired example; a complete general local-trace LP library generator is not implemented in the scientific companion.

### Why robustness needs additional constraints

Local robustness does not automatically compose into global strict robustness. Error intervals for events in different blocks may overlap, producing a tie for some allowed error realization. Arbitrarily small generic offsets solve nominal ties, not a prescribed nonzero uncertainty gap. For a concrete obstruction, let two independent bits both have to SET from the all-zero state under a pulse of height H=3 epsilon, with independent static bias errors of radius epsilon and a sufficiently large span. Each bit alone can place its event strictly inside the interval (epsilon,H-epsilon). But that interval has width only epsilon, whereas two globally strict uncertain events need nominal separation greater than 2 epsilon. The two individually robust factor implementations therefore cannot be combined into this globally strict robust device at that height. A robust version must jointly schedule event intervals or relax the strict-event model. The cover theorem above is deliberately nominal.

## 5. Algebraic obstruction for bounded components

For every physical factor, equality of phi-values is a congruence of the logical table. If the only logical congruences are equality and the universal relation, every nonconstant factor must be injective. Therefore no component-size-b architecture can realize such an m-state machine when m>2^b, regardless of the total number of components.

The five-state unary cycle has only those two congruences; hence reciprocal degree-one components cannot realize it, however many pairs are supplied. The stronger pair theorem already excludes even a toggle in this common-span positive-pulse model. The congruence argument remains useful for other bounded-component architecture classes.

This connects physical minimum synthesis to separating quotient families. It extends the scientific companion's independent-profile pair-cover method to  coupled blocks; it must not be presented as a  discovered replacement for the scientific companion's already general minimum theory.


# Unit 12. Compression of autonomous factors

Let a device realize a finite table of $q$ ordered pulses on $m\geq1$ encoded states. Use the strict aligned model, with stable zero baselines, stable peaks, unique single-bit crossings at interior drives, and strict post-event stability. Write every lower threshold in the canonical multilinear occupancy basis, as a constant plus terms $c_{j,S}\prod_{k\in S}x_k$ with nonempty $S$ and $j\notin S$. Put $h$ equal to the total number of nonzero nonconstant terms over all target thresholds. The upper threshold is the lower threshold plus one common span $\Delta>0$.

**Compression.** There is a realization of the same table on at most $(m+1)h+m-1$ bits with the same pulse heights and span. It uses at most the original number of terms and parent incidences, and has no greater degree. For each source and command, its two event lists are obtained from the original by dropping deleted bits. Every retained event keeps its original drive. Thus all per-trace upper flip caps are preserved, including when some legs have no cap. If the threshold degree is at most $r$, preserving all source-target incidences instead gives at most $(r+1)h+m-1$ bits.

## Why the conjunction needs at most $m$ witnesses

Retain every bit with a nonconstant threshold, at most $h$ bits. All other bits have constant lower thresholds $\ell_j$ and constant uppers $\ell_j+\Delta$. Call these bits autonomous. For a particular monomial, consider only its autonomous factors $A$. If $A$ is empty, its autonomous conjunction is already one.

Let $\ell_*=\max_{j\in A}\ell_j$. The common span means that upper thresholds of autonomous bits have the same order as their lower thresholds. A constant-branch threshold is reached at its own fixed drive whenever an eligible branch crosses it. Other bits can add events to that leg, while strict stability prevents them from deferring a fixed crossing to a higher rising drive or a lower falling drive.

- **$\ell_*>0$.** Keep one autonomous maximizer $a_*$. It is off in every stable zero baseline. Along any rise it is last among the autonomous factors that were initially off, if its crossing is reached. Hence the conjunction equals $x_{a_*}$ throughout the rise. If the conjunction is zero at a peak, that bit is off and remains off on descent. If it is one, all factors are on and $a_*$ is the first to turn off, at lower threshold $\ell_*>0$. The conjunction again equals $x_{a_*}$ through the descent.
- **$\ell_*=0$.** Keep a factor with lower threshold zero. It cannot be on in a stable zero baseline. Once switched on it cannot turn off at any strictly positive falling level. Turning off at zero would violate the interior-event condition, and keeping it on at zero would violate strict terminal stability. Thus it stays off in every realized command and the entire conjunction is zero.
- **$\ell_*<0$.** No autonomous factor can turn off on descent because its lower threshold is negative. For each source whose code omits one or more factors, keep a maximum-$\ell$ factor among those initially off. This factor is the last initially off factor to turn on, if reached. For any command from that source its value agrees with the conjunction through the entire rise, and both retain that value during the fall. A source where all factors start on needs no witness.

Ties do not require simultaneous events. If two maximizing positive factors have the same upper threshold, they are both off at every source baseline. A commanded rise that reached this common threshold would violate strict uniqueness, or strict peak stability if it ended exactly there. Therefore on every allowed rise in that case the tied bits remain off, and either is a valid witness. In the negative case, the same argument applies to ties among factors that are both initially off in the source under consideration. A maximal factor tied with a bit that is already on does not compete for its rising crossing. Zero-level avalanches are outside the model and are explicitly excluded by the preceding zero-threshold argument.

## Projection preserves all retained threshold values

Take the union of the chosen witnesses over all monomials and sources. There are at most $mh$ witnesses, including the cases with one global witness. At each microstate, the retained autonomous factors already determine the original conjunction. When it equals one, all original factors are one. When it equals zero, at least one retained witness is zero. Keeping more factors for other terms therefore preserves this equality.

Add at most $m-1$ further original coordinates to separate the baseline codes. At each step, if two codes still agree on the retained coordinates, keep one original coordinate distinguishing them. This increases the number of distinct projected codes by at least one until all $m$ are distinct.

Delete the remaining bits and substitute one for their variables in the retained thresholds. The nonautonomous factors in every term were all retained, and the retained autonomous factors have the correct conjunction value on the original traces. Consequently every retained threshold, including both branches, has exactly its original value at every projected original microstate. Empty supports can be folded into biases, and repeated supports can be merged. No operation increases degree, term count, or the number of distinct source-target incidences.

A deleted event leaves the projected configuration unchanged. It therefore leaves all retained thresholds unchanged as well. Between events the projection is stable wherever the original retained bits were stable. At an omitted event, every retained bit is strictly stable on both sides because the original crossing had a unique winner and the post-event state was stable. At a retained event the original winning value and all retained comparisons are unchanged. Induction on the events thus shows that the projected trace is the actual strict trajectory. Endpoint injection gives the correct logical transition. The resulting bit count is at most $h+mh+m-1$. Keeping the union of all targets and original source incidences directly gives the alternative $(r+1)h+m-1$ bound.

For $m=1$, the only logical table consists of identity commands. With an empty-bit device allowed, its optimum is zero bits, zero terms and zero flips, agreeing with the bound at $h=0$. If the convention requires at least one switch, the optimum is one permanently off autonomous bit with its upper threshold above every peak. Under that convention replace a zero upper bound on the number of bits by one. More generally the compression preserves upper flip caps because lengths can decrease. It does not prescribe a positive lower bound or an exact number of flips.

## Exact controls

The replay script checks the elementary per-leg conjunction rule on 55,808 cases covering every monotone traversal of the five-dimensional Boolean cube and every conjunction. It separately checks both the per-leg rule and the maximum-lower-threshold rule on 40 exact devices. The devices exercise higher-degree conjunctions, transient positive-threshold factors, zero lower thresholds, permanently occupied factors, tied upper thresholds above the peaks, and switches with negative lower thresholds whose baseline occupancy varies by source. The remaining-event replay compares exact drives and outputs, and verifies every individual retained monomial at every projected state.

The maximum-lower-threshold rule removed 712 switches in aggregate and omitted 3,984 original events while preserving the retained events and the logical table in every control. Replay script · Exact control summary
