# Growing command alphabets and entropy bounds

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
