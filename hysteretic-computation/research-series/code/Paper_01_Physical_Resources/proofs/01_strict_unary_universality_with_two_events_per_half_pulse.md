# Strict unary universality with two events per half-pulse

Let a finite unary transition map be specified by $f:[m]\to[m]$. A physical configuration contains $m$ data bits and, when $f$ contains a two-cycle, one auxiliary bit $q$. Encode logical state $i$ by the one-hot data configuration $e_i$ with $q=0$. All thresholds in this construction have common span one, and the command is $0\to1\to0$. All events occur at distinct, strictly interior field values along each trajectory.

Choose one endpoint from each nontrivial two-cycle and put these endpoints in $A$; put their partners in $B=f(A)$. For distinct data indices $k,i$, define the ordered cases

$$
T_{ki}=\begin{cases}
4/3,&i\in A,\ f(i)=k,\\
2/3,&f(i)=k,\\
4/3,&f(k)=i,\\
3,&\text{otherwise}.
\end{cases}
\qquad
\delta_k=\begin{cases}2/3,&k\in A,\\-5/12,&k\in B,\\0,&\text{otherwise}.\end{cases}
$$

Set

$$
U_k^+(x,q)=\frac12+\sum_{i\ne k}(T_{ki}-\tfrac12)x_i+\delta_kq,
\qquad U_k^-=U_k^+-1,
$$

and

$$
U_q^+(x)=\frac56+\frac13\sum_{i\notin A}x_i,
\qquad U_q^-=U_q^+-1.
$$

When $A$ is empty the auxiliary bit and its incident terms are omitted. The interaction coefficients belong to a finite rational alphabet independent of $m$.

**Theorem.** Every finite unary map has a strict aligned realization with at most $m+1$ switches and at most two additions and two deletions per command. A map without a nontrivial two-cycle needs no auxiliary bit in this construction and uses at most one event on each half-pulse.

**Proof.** At each encoded state the occupied data bit has lower threshold $-1/2$, every off data bit has upper threshold at least $2/3$, and the off auxiliary has upper threshold at least $5/6$. Thus all codes are strictly stable at zero.

If $f(i)=i$, every inactive data threshold exceeds one and the auxiliary upper threshold is $7/6$. The state is fixed.

If $i\notin A$ and $j=f(i)\ne i$, only $j$ has upper threshold $2/3$. After its addition, the old bit $i$ has lower threshold $1/3$, while $j$ has lower threshold $-1/3$. Every other off data upper threshold is at least $3/2$, and the auxiliary remains off. The old bit is deleted at $1/3$, producing $e_j$. All remaining competitors are above that field. This uses one event on each half-pulse.

For the flagged direction $i\in A$, $j=f(i)\in B$, the auxiliary activates at $5/6$. The upper threshold of $j$ then becomes $4/3-5/12=11/12$, which is above the current field and below the peak. Thus the target activates at a separate strictly later event. The old bit remains lower-stable: its lower threshold is $1/6$ immediately after the flag activates and $1/3$ after the target activates. The target's lower threshold is $-1/12$, and the auxiliary's lower threshold is $1/6$ at the peak. A third data bit has upper threshold at least $13/12$ if it belongs to $B$, at least $3/2$ if it belongs to neither set, and still larger if it belongs to $A$. Hence no third addition occurs.

On descent, $i$ is deleted at $1/3$ and $q$ at $1/6$. Removing $i$ does not alter the auxiliary threshold, because its coefficient from an $A$-bit is zero. The surviving target remains stable. While $q$ is still present, no other $B$-bit can have the low successor threshold from $j$, since $f(j)=i\in A$; its upper threshold is therefore above the current field. Removal of $q$ restores the baseline thresholds. The final code is $e_j$ with no auxiliary occupancy. This uses exactly two additions and two deletions, at distinct fields. The cases exhaust all logical states. $\square$

The one-event lower bound is geometric: a nontrivial two-cycle would require both directions to rise to the same union of their endpoint supports, which cannot have two distinct deterministic descending outcomes. Thus the symmetric activity thresholds are exact: zero permits only identity, one excludes precisely nontrivial two-cycles, and two permits every unary map.

The smallest positive operational separation in the normalized construction is $1/12$. Threshold-value perturbations of magnitude less than $1/24$ preserve all strict comparisons. Since at most three bits are occupied, independent perturbations of each bias and interaction coefficient by less than $1/96$, with the span and pulse endpoints fixed, give a sufficient uniform parameter tolerance. This is a sufficient bound on the designated trajectories, not a claim about arbitrary initialization.

The companion implementation uses integer-scaled parameters with span and pulse height twelve and replays every unary table through five states, together with larger sampled tables. It recomputes the next event and checks stability after each flip.
