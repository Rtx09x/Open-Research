# Strict reset constructions and finite-budget formulas

Let a deterministic device consist of $n$ hysterons with strictly ordered thresholds $U_i^-<U_i^+$, each allowed to depend on the other bits. Drive it with one quasistatic pulse $0\to H\to0$. Rising moves only turn bits on, and falling moves only turn bits off. Budget $(a,b)$ allows at most $a$ and $b$ individual flips on the two legs, including avalanche flips. Each encoded state starts strictly stable at zero. The reset target $R$ belongs to the code and must reset to itself.

## Exact characterization at a prescribed target

Identify configurations with their occupied subsets of $[n]$. Call $\mathcal D$ a family rooted at $R$ if it contains $R$, every $P$ in the family satisfies $R\subseteq P$ and $|P\setminus R|\le b$, and every $P\ne R$ in the family has a one-bit deletion in the family. In the formulas below the family is denoted $\mathcal D$.

Define

$$
\mathcal N_a(\mathcal D)=\{S\subseteq[n]:\exists P\in\mathcal D,\ S\subseteq P,\ |P\setminus S|\le a\}.
$$

**Theorem.** The maximum reset code size for a given $n,a,b,R$ is

$$
\max_{\mathcal D\text{ rooted at }R}\bigl|\mathcal N_a(\mathcal D)\setminus(\mathcal D\setminus\{R\})\bigr|.
$$

Every candidate family in this expression has a realization with a single common span, integer threshold data after scaling, and strict one-bit events. The upper bound also permits same-direction avalanches.

**Necessity.** Take $\mathcal D$ to consist of all configurations encountered on the descending legs, including the peak and final target of each pulse. Every falling leg is a deletion path to $R$ of length at most $b$, so the family is rooted at $R$. No configuration on it other than $R$ can be an encoded state. At a strictly zero-stable state all occupied elements have lower thresholds below zero, so no next deletion is possible at a nonnegative field. Each encoded state $S$ reaches some peak $P\in\mathcal D$ by at most $a$ additions, hence is in $\mathcal N_a(\mathcal D)$. These facts imply the upper bound.

**Sufficiency.** Fix a rooted family and encode $R$ and all states outside it in $\mathcal N_a(\mathcal D)$. For $S$ outside the family with finite distance $d(S)=\min_{P\in\mathcal D:S\subseteq P}|P\setminus S|\le a$, choose one addition edge $S\to T$ with $d(T)=d(S)-1$. No addition edge is chosen from a member of the family. Choose one deletion $P\to Q$ within the family for each $P\ne R$. The two kinds of selected edges are disjoint, because selected additions start outside the family and selected deletions stay within it.

For each Boolean cube edge write its endpoints as $x,y=x\cup\{i\}$. Its two thresholds share the same environment, so one assignment to the edge specifies both values. Use pulse height $H=9$, span $20$, and upper threshold

$$
U_i^+(x)=
\begin{cases}
6+|x|/(n+1), & \text{if }x\to y\text{ is the selected addition},\\
21+|y|/(n+1), & \text{if }y\to x\text{ is the selected deletion},\\
15, & \text{otherwise}.
\end{cases}
$$

Set $U_i^-=U_i^+-20$. An encoded state has no selected downward exit. Its addition path occurs between 6 and 7 at strictly increasing rank, terminating inside the family in at most $a$ steps. No member of the family has an enabled addition. The chosen deletions on descent occur between 1 and 2 at strictly decreasing rank and take at most $b$ steps. All other on thresholds are negative in each direction except the selected positive deletion at a family member, where it lies below every rising event field. All encoded states are strictly zero-stable and $R$ has no event. Thus the entire stated code is realized with exact strict comparisons. Multiplying all thresholds and the pulse height by $n+1$ gives integer data.

This theorem optimizes in the general threshold-table model. The compiler does not impose pairwise interaction or a fixed polynomial degree. A table can be represented by its unique multilinear polynomial in the other $n-1$ bits.

## An exact five-switch improvement

Allow one rising flip and five falling flips. For a nonempty target of weight $k$ the exact capacity is

$$
1+k\sum_{j=0}^{5}\binom{5-k}{j}=1+k2^{5-k}.
$$

Indeed, a primary source misses one target bit and has at most five outside bits. A source strictly containing $R$ requires an auxiliary addition. For each such extra source $Y\supsetneq R$, pick a fixed $i\in R$ and charge the excluded primary source $Y\setminus\{i\}$. If this primary source were encoded, its sole required addition would reach $Y$ at the peak, contradicting that $Y$ is a distinct baseline reset source. The charge is injective. Equality follows by encoding $R$ and all primary sources and using the whole allowed upper subcube as a rooted family. This is the nonempty-target argument specialized to $a=1$. The best nonempty target permits 17 codes.

The empty target permits **20 codes**, and 20 is the global maximum at $n=5,(a,b)=(1,5)$. One explicit rooted family, with subsets written as integer bitmasks, is

```
0, 1, 2, 4, 12, 13, 14, 17, 19, 23, 27, 28, 31
```

Under the compiler above its encoded states are

```
0, 3, 5, 6, 7, 8, 9, 10, 11, 15, 16, 18, 20, 21, 22, 24, 25, 26, 29, 30
```

The exact upper bound follows from a layer dynamic program. Write $L_j=\{S:|S|=j\}$ and $D_j=\mathcal D\cap L_j$. Starting with $D_0=\{\varnothing\}$, enumerate every $D_{j+1}\subseteq L_{j+1}$ in the upward shadow of $D_j$. This is precisely the condition that each selected node has a selected deletion parent. For each adjacent pair the number of non-target code states in layer $j$ is the size of the downward shadow of $D_{j+1}$ minus $D_j$, taking set difference before counting. Add the fixed target once. The recurrence maximizes the sum of these independent layer contributions, with zero at the last possible peak layer. The integer-only checker computes the maximum and directly replays all pulses for the displayed construction.

## A single rising flip can reset almost every Boolean configuration

For growing falling allowance, the effect is asymptotic. At budgets $(1,n)$ the maximum is

$$
M_{1,n}(n)=(1-o(1))2^n.
$$

It already holds with an empty target and $b=\lceil n/2+\sqrt{n\log n}\rceil+1$ for large $n$. For comparison with the earlier fixed-budget result, maximizing the feedforward expression $1+k2^{n-k}$ at $b=n$ gives $1+2^{n-1}$. The fixed-$b$ asymptotic and the growing-$b$ regime have different hypotheses.

To prove the asymptotic, put $L=\lfloor n/2-\sqrt{n\log n}\rfloor$ and $U=\lceil n/2+\sqrt{n\log n}\rceil$. Start the rooted family with all sets of rank at most $L$. Sample each set of rank $L+1,\ldots,U+1$ independently with probability $p=12\log n/n$. For each sampled set add an arbitrary monotone deletion path to rank $L$. The result is a valid rooted family. The initial lower tail has $O(n^{-2})2^n$ members by the standard binomial exponential tail bound, and the expected number of added members is at most $p(U+1-L)2^n=O((\log n)^{3/2}/\sqrt n)2^n$. Every set of rank $L\le j\le U$ has at least $n/3$ eligible immediate supersets for large $n$. The probability none is sampled is at most $(1-p)^{n/3}\le n^{-4}$. The layer tails together have $O(n^{-2})2^n$ members. Thus the expected deficit from $2^n$, counting all family members, all uncovered middle-layer states, and the tails, is $O((\log n)^{3/2}/\sqrt n)2^n$. Some particular choice of family has at most this deficit. The exact characterization then gives the lower bound, and Boolean storage gives the upper bound.

## Relation to previous work

The one-addition/one-deletion reset minimum is a special case of the bounded-activity problem. The descending-kernel characterization covers low target weights through a finite combinatorial optimization and identifies cases where a feedforward target-restoration construction is not capacity-achieving. For general transition-graph design inequalities, see Teunisse and van Hecke, Royal Society Open Science 12, 250753 (2025).
