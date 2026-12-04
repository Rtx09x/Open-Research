# Exact activity for two command families

Let $f_1,\ldots,f_q$ be the logical maps induced by increasing pulse heights, and put $f_0(i)=i$. Count individual flips, including auxiliary flips. The common device uses rising additions and falling deletions, with all baseline encodings strictly stable at zero. The supplied *Sharp switching activity* note gives the bound $R\le B\le R+1$ when the number of hysterons and the threshold interaction order are unrestricted. Here $R$ is the largest number of changes in $(f_0(i),f_1(i),\dots,f_q(i))$ in any one row, and $B$ is the optimal symmetric per-leg budget. Two exact subclasses follow.

## One output change per row

Suppose $R=1$. Then **$B=1$ exactly when the last command map $f_q$ has no directed two-cycle. Otherwise $B=2$.** The $B=1$ realizations use only directed pairwise interactions, one common span, and strictly separated events.

For necessity, a two-cycle in the last command cannot be performed with one addition from each code. Both peaks must strictly contain both encodings: a baseline code that is stable at the peak stays fixed during its own pulse, whereas both states in the cycle move. With only one addition per source, both peaks would equal their union. Determinism gives a contradiction. The packet's $R+1$ upper bound or the strict variant below attains 2 when this obstruction holds.

For sufficiency, write $f=f_q$. Every nonfixed row changes at its own first stage $s_i$ and keeps the same target thereafter. Use one-hot bits, common span 10, heights $H_s=2+s/(q+1)$, and onset $a_i=2+(s_i-1/2)/(q+1)$ for each changing row. For distinct bits $k,i$ set

$$
T[k,i]=\begin{cases}
a_i,& f(i)=k,\\
11,& f(k)=i,\\
20,&\text{otherwise}.
\end{cases}
$$

The two special cases cannot overlap because there is no two-cycle. Define $U_k^+(x)=1+\sum_{i\ne k}(T[k,i]-1)x_i$ and $U_k^-=U_k^+-10$. Encoded bits have lower threshold $-9$ while inactive upper thresholds exceed zero. At a row's onset only $k=f(i)$ can turn on. At the pair $\{i,k\}$, every other inactive upper threshold is at least $11+2-1=12$, because $f(i)=k$, so it exceeds every pulse peak. Bit $i$ has lower threshold 1 and bit $k$ has negative lower threshold. The descent deletes $i$ and leaves $k$. Below the onset the code is unchanged. This implements the whole ordered table, with one addition and one deletion on its changing pulses.

## Advance and reverse on a cycle

Let $q=2$. The short map advances one state and the long map reverses one state in a logical cycle of size $m\ge3$. Every row changes twice, so $R=2$. **The optimal symmetric budget in the strict threshold-table model is**

$$
B(m)=\begin{cases}
3,&m=3,4,\\
2,&m\ge5.
\end{cases}
$$

The lower bound at $m=3$ and the general lower bound of 2 use peak geometry and also allow aligned avalanches. The $m=4$ exclusion uses the fact that a visited descending configuration has the same continuation at each strictly descending occurrence. The upper bounds use a common span and strict one-bit events. The $m\ge5$ construction uses $m$ elements and general threshold tables.

### Consequences of assuming budget 2

Write $E_i$ for a baseline code, $P_i$ for its short peak, and $Q_i$ for its long peak. The rising prefix property and different outputs force at least one further addition between $P_i$ and $Q_i$. Consequently the short pulse has exactly one addition. It has at least one deletion because $P_i$ cannot be the other baseline code $E_{i+1}$. Indeed, strict stability of that code at the peak and at zero would make its own short command fixed. The sum of weight changes over the short cycle is zero. Thus every short pulse deletes exactly once, all $E_i$ have the same size $k$, and $P_i=E_i\cup E_{i+1}$ has size $k+1$. The short peaks are all distinct by permutation determinism. The long pulse has exactly two additions, so $Q_i$ has size $k+2$ and must contain $E_{i-1}\cup E_i\cup E_{i+1}$. Distinct long outputs require all $Q_i$ to be distinct. Any intermediate falling configuration at length two contains the desired baseline code.

### Three states

Fix $E_0$ and write $E_1=E_0-\{a\}+\{p\}$ and $E_2=E_0-\{b\}+\{q\}$. The latter two are also separated by one exchange. Therefore either $a=b$ or $p=q$. If $p=q$ the short peaks incident to $E_0$ are equal. The remaining possibility is a common core and three distinct additional bits. Each $Q_i$ must contain this same core plus all three bits, which already has size $k+2$. Thus the long peaks coincide. Budget 2 is impossible.

### Four states

Write the two neighbors of $E_0$ as $E_1=E_0-\{a\}+\{p\}$ and $E_3=E_0-\{b\}+\{q\}$. If $p=q$, the short peaks incident to $E_0$ coincide. If $a=b$, the common core $C=E_0\setminus\{a\}$ has size $k-1$. Either $E_2$ contains the core and all four codes are $C$ plus one distinct bit, or $E_2$ misses a core bit and contains both $p,q$, forcing $E_1\cup E_2=E_2\cup E_3$. The latter is impossible.

In the remaining case $a\ne b,\ p\ne q$, put $C=E_0\setminus\{a,b\}$. Any common neighbor $E_2$ of $E_1=C\cup\{b,p\}$ and $E_3=C\cup\{a,q\}$ contains $C$. If it missed a core bit, adjacency would force it to contain all four bits $a,b,p,q$, exceeding weight $k$. Hence it chooses one bit from each of the two disjoint pairs. The choices $\{a,b\}$, $\{b,q\}$, and $\{a,p\}$ respectively duplicate $E_0$ or duplicate one of its incident short peaks. The only valid code is $E_2=C\cup\{p,q\}$. In this square any three consecutive baselines have the same union of size $k+2$, forcing equal long peaks.

It remains to handle the common-core case. Label the four extra bits cyclically as $0,1,2,3$. Then $P_i=C\cup\{i,i+1\}$ and $Q_i=C\cup\{i-1,i,i+1\}$. To end at $E_{i-1}$ the descent from $Q_i$ has two potential intermediate configurations. The short peak $C\cup\{i-1,i\}=P_{i-1}$ leads to $E_i$, so it cannot serve. A strict descending occurrence of that configuration always has the same subsequent first deletion and continuation. This leaves $C\cup\{i-1,i+1\}$. The same intermediate is forced on row $i+2$, which requires a different output. This exhausts the four-state possibilities at budget 2.

### Matching upper bounds

For $m=3,4$, apply the common-span strict ordered-alphabet compiler with $q=2$, which uses at most three flips per leg.

For $m\ge5$, use one-hot codes and set $P_i=\{i,i+1\}$, $Q_i=\{i-1,i,i+1\}$, and $D_i=\{i-1,i+1\}$ with cyclic indices. Rise via $E_i\to P_i\to Q_i$. Descend from $P_i$ to $E_{i+1}$, and from $Q_i$ via $D_i$ to $E_{i-1}$. The peaks are distinct. The $D_i$ are distinct because equality for two different indices would require $4\equiv0\pmod m$, and no $D_i$ is a short peak. Thus all required successors are unique. The chosen rising edges and reversed descending edges are disjoint.

Use pulse heights 5 and 9 and common span 20. Assign upper thresholds 4 and 7 to the chosen short and additional long rising edge, respectively. Assign lower threshold 2 to each chosen $Q_i\to D_i$ deletion and 1 to the other chosen deletions. Set all unused upper thresholds to 15. The common span supplies the other threshold at every edge. Chosen additions are unique and above all positive lower thresholds. Chosen lower thresholds decrease on any two-step descent, and every unused or rising-edge lower threshold is negative. This gives the requested strict pulses, with exactly one and two flips per leg on short and long commands respectively. Integer replay and geometry checks cover the construction and independently enumerate the small Johnson-graph cases.

## Comparison with the supplied universal result

The supplied *Sharp switching activity* proof gives the optimal universal $q+1$ symmetric budget and the table-dependent $R+1$ upper bound using aligned avalanches. Its skip-unchanged-stage construction also admits strict one-bit descent at the same switch count and event count. Because none of its chosen deletion edges is a chosen addition edge, replace its lower threshold 1 on each selected deletion from $Y$ by $1+|Y|/(n+1)$, maintaining the same common span. Descending levels then strictly decrease as rank decreases, all are below the first possible rise level 3, and every corresponding upper threshold remains above the largest peak. The packet's alternating swap/identity lower example likewise bounds falling activity alone: on the two swapped codes the final command is a permutation, so their summed deletion count equals their summed addition count, which is at least $2q+1$.

## Pairwise reversal at every size from six

Directed pairwise thresholds with a common span suffice to realize advance/reverse on exactly $m$ elements for every $m\ge6$. The short pulse uses one addition and one deletion. The long pulse uses three of each. This provides a bound within one long flip of the threshold-table optimum while restricting interactions to pairwise form. The six-state witness improves the nine-switch construction to six. The switching-count lower bound is five, so six-state reversal still has a one-switch gap.

Let lower thresholds be

$$
U_j^-(x)=\alpha+\sum_{k\ne j}c_{j-k}x_k,
\qquad U_j^+=U_j^-+D,
$$

with indices modulo $m$ and a one-hot baseline at each $i$. For $m=6$ and every $m\ge8$, take $\alpha=-1$, $D=4$, $H_1=4$, $H_2=7$, and

$$
c_1=0,\quad c_2=3,\quad c_3=c_{-3}=c_{-2}=1,\quad c_{-1}=2,
$$

with $c_d=3$ at all other nonzero offsets. For $m=7$, use $\alpha=-3$, $D=11$, $H_1=6$, $H_2=9$, and $(c_1,\ldots,c_6)=(-3,5,0,0,-1,4)$.

By cyclic symmetry, start at $i=0$. The short rise adds 1 and its descent removes 0. The extra long rise adds $-2$, then $-1$. The long descent removes 0, 1 and $-2$, leaving $-1$.

For the first coefficient choice the rising event levels are $3,5,6$. At the singleton 0, the unique least incoming coefficient is $c_1=0$. At $\{0,1\}$ the candidate $-2$ has coefficient sum 2, the candidate $-1$ has sum 3, and the other candidates $j=2,\ldots,m-3$ have $c_j+c_{j-1}\ge3$. The latter inequality follows because the only zero is $c_1$, it pairs with $c_2=3$, and no two unit coefficients are consecutive among the remaining pairs in this index range. After $-2$ activates, the $-1$ candidate gains $c_1=0$ and keeps upper threshold 6. Each other inactive candidate gains $c_{j+2}\ge1$, strictly exceeding 6. When $-1$ activates they gain $c_{j+1}\ge1$ again, so they stay off through height 7. Occupied lower thresholds at the two-bit, three-bit, and four-bit configurations reached during the rise are respectively at most 1, 4, and 4. These stay below the corresponding rise levels.

For the short descent the lower thresholds of 0 and 1 at $\{0,1\}$ are 1 and $-1$. For the long descent the winning lower thresholds are 4, 3 and 1. At the four-bit peak the competing lower values are 3, 3 and 2. At the subsequent three-bit configuration the competitors have lower thresholds 2 and 0. At the final pair the other active bit has lower threshold $-1$. Any two active bits contribute at least 1 to the upper threshold of an inactive bit, since at most one contribution is zero and all others are positive. With three active bits the contribution is at least 2. Thus no upward instability occurs during the descent. The single surviving bit has lower threshold $-1$, and all other bits have upper thresholds at least 3.

For $m=7$, direct substitution in the stated coefficients gives rising levels $5,7,8$, short deletion level 1, and long deletion levels $3,2,1$. The integer replay verifies all winner, stability and endpoint inequalities at that exceptional size and checks the general formula at every size from 6 to 40, and at 64 and 100. It can also generate a replayable witness for any specified $m\ge6$.

### Pairwise obstruction at two flips with one-hot codes

For $m\ge5$, the two-flip threshold-table scheme cannot be reproduced by affine common-shift thresholds under one-hot encoding, even with any number of extra bits that are fixed on or off in all baselines. Fixed-on bits stay occupied in every prescribed trace and contribute to the biases. At budget 2 the two additions on the long pulse must add the two distinct data targets, so fixed-off bits cannot participate. Thus the short and long peaks are forced to be the pair and triple described above. The first long deletion must remove $i$, since deleting $i+1$ first would reach $P_{i-1}$, whose short descent outputs $i$.

Write $J_{kl}$ for the influence of bit $l$ on the threshold of bit $k$, the same on both branches. Write $a_k$ for the lower bias and $D_k>0$ for the span. At baseline $i$, short addition $i+1$ beats candidate $i-2$. Summing these inequalities for all $i$, the biases and spans cancel, giving

$$
\sum_i J_{i+1,i}<\sum_i J_{i-2,i}.
$$

At the long peak $\{i-1,i,i+1\}$, the first deletion $i$ beats $i-1$. Summing their lower-threshold comparisons cancels the biases and the common sum of couplings from the cyclic successor into its predecessor. The remaining inequality is

$$
\sum_i J_{i,i-1}>\sum_i J_{i-1,i+1}.
$$

Relabeling the dummy index gives precisely the reverse of the first inequality. Thus for $m\ge6$ the three-flip pairwise construction is optimal among strict affine common-shift realizations with these encodings. The lower bound leaves general multibit encodings open.
