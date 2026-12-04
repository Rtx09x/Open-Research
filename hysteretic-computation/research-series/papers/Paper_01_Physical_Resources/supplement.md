# Technical Supplement

## Physical Resource Complexity of Hysteretic State Machines

Rudra Tiwari

University of Delhi, New Delhi, India

This supplement supplies the detailed mathematical constructions, proofs, and resource calculations for the manuscript. Units retain their own local equation and proposition labels. Switching budgets, allowed interactions, and driving contracts are stated before use; results are transferred between models only when the required hypotheses are preserved. The Scientific Companion contains the executable implementations and exact certificates.

# Unit 1. Strict unary universality with two events per half-pulse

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


# Unit 2. Bounded switching budgets and exact pairwise reset capacity

## 1. Model and scope

There are n binary hysterons, with configuration x in {0,1}^n. Hysteron i has upper and lower thresholds U_i^+(x_{-i}) and U_i^-(x_{-i}), with U_i^- < U_i^+. Thresholds do not depend on the element's own bit. The common scalar drive follows a quasistatic pulse 0 -> H -> 0. All counted up-leg events are 0 -> 1; all counted down-leg events are 1 -> 0. Opposite-direction events are not permitted in the model considered here. A relaxation avalanche is allowed, but every individual flip counts toward the budget. The response is deterministic. All encoded states are strictly stable at drive zero. The constructed examples have either distinct event levels or an explicitly resolved, unambiguous avalanche.

An (a,b)-budget means at most a individual flips on the rising leg and b on the falling leg, **including auxiliary switches**. A reset family includes a target state R, and every state in the family, including R itself, returns to R after one complete pulse. All source states use the same physical device and pulse.

The upper bounds below allow arbitrary configuration-dependent thresholds. The constructions require only directed pairwise interactions and a common positive hysteresis span. Reciprocity, energy-derived interactions, arbitrary initial-state control, and manufactured-device robustness are not assumed.

## 2. Complete realizability classification by symmetric flip budget

### Theorem 1

Let f be any map on m >= 1 labeled states.

* Budget (0,0) realizes only the identity on the encoded states.
* Budget (1,1) realizes f if and only if f has no directed two-cycle between distinct states.
* Budget (2,2) realizes **every** f. At most m+1 hysterons suffice, with pairwise interactions, common span one, pulse 0 -> 1 -> 0, and rational coefficients drawn from a fixed finite alphabet independent of m. If f has no two-cycle, the auxiliary element can be omitted, giving m elements and budget (1,1).

Consequently every symmetric budget (b,b) with b >= 2 is universal for finite one-input maps when the number of elements may increase with m. This is not a statement of optimal switch count for every map.

### Construction

Encode state i as data vector e_i with auxiliary bit q=0. Choose one endpoint of each directed two-cycle and call the set of chosen endpoints A. Let B=f(A). The sets A and B are disjoint, and f pairs them bijectively. One canonical choice is the smaller label in each two-cycle.

For distinct data indices k,i define

T[k,i] = 4/3, if i belongs to A and f(i)=k;
             2/3, otherwise if f(i)=k;
             4/3, otherwise if f(k)=i;
             3,   otherwise.

The order of these cases matters. Define

delta[k] =  2/3 for k in A,
               -2/3 for k in B,
                  0 otherwise.

Set

U_k^+(x,q) = 1/2 + sum_{i != k} (T[k,i]-1/2) x_i + delta[k] q,
    U_k^-       = U_k^+ - 1.

For the auxiliary element set

U_q^+(x) = 5/6 + (1/3) sum_{i not in A} x_i,
    U_q^-    = U_q^+ - 1.

The data-data coefficients belong to {1/6,5/6,5/2}; the flag coefficients belong to {0,2/3,-2/3}; and the data-to-flag coefficients belong to {0,1/3}. The biases are 1/2 and 5/6. Directional interactions need not be reciprocal.

### Proof of the construction

All encoded states are strictly stable at zero: the active data element has lower threshold -1/2; inactive data upper thresholds are at least 2/3; and the auxiliary upper threshold is at least 5/6.

**Fixed point.** If f(i)=i, no other data element has the incoming-transition threshold 2/3 in state e_i. Every inactive data threshold is at least 4/3, and the auxiliary threshold is 7/6. No event occurs.

**Ordinary transition.** Suppose i is not in A and j=f(i) differs from i. At e_i, j is the unique element with upper threshold 2/3. Every other inactive data threshold is at least 4/3, and the auxiliary threshold is 7/6. At drive 2/3, j switches on. In e_i+e_j, the old element i has lower threshold 1/3, while j has lower threshold -1/3. The special first case in T ensures this also holds when i is the B endpoint of a two-cycle.

No third data element k can turn on: because f(i)=j != k, at least one of T[k,i],T[k,j] is at least 4/3 and the other is at least 2/3. Its upper threshold is therefore at least 3/2. The auxiliary threshold is at least 7/6. On descent, i alone turns off at 1/3. The remaining state e_j is stable; its inactive thresholds are all above 1/3. Thus the pulse implements i -> j with one up and one down flip.

**Flagged two-cycle direction.** Suppose i belongs to A and j=f(i) belongs to B. At e_i the auxiliary upper threshold is 5/6, while j's upper threshold is 4/3. The auxiliary turns on first, at drive 5/6. This lowers j's upper threshold to 2/3, so j immediately turns on at the same drive: a two-event rising avalanche. The old active element i remains stable during this avalanche. Immediately after the flag turns on but before j turns on its lower threshold is 1/6, well below 5/6.

Other B elements cannot turn on: their unflagged threshold in state e_i is 3, so their flagged threshold is 7/3. Other A elements only have their upper threshold increased; all remaining elements retain upper thresholds at least 4/3. After j turns on, no off element becomes unstable.

At the top configuration e_i+e_j+q, the lower thresholds of i, j, and q are respectively 1/3, -1/3, and 1/6. On descent, i turns off at 1/3. Removing i does not change the flag threshold, because the coefficient from every A element to q is zero. The flag then turns off at 1/6. The surviving data state is e_j. No inactive data upper threshold is reached on either descending step. Thus this direction uses exactly two up and two down flips.

These cases exhaust all states and prove the construction for every finite map. They also demonstrate that the full finite alphabet of coefficients suffices, without a size-dependent separation of event levels.

### Necessity at budget (1,1)

A nontrivial pulse from a strictly low-stable state must contain an up flip. Otherwise the configuration remains unchanged on the rise; all its active lower thresholds are below zero, so it also cannot change on the descent.

With at most one up and one down flip, every nontrivial transition therefore has nonnegative change in Hamming weight. In a two-cycle both changes must be zero. Each direction consequently uses one up and one down flip, and its two endpoint states differ by exchanging one occupied and one unoccupied coordinate. Both rising trajectories must reach the same peak configuration, the union of their endpoint supports. Determinism gives the same descending outcome from that configuration, contradicting a two-cycle. The no-two-cycle construction above, with no auxiliary element, proves sufficiency.

### Robustness of this construction

All event-order and stability comparisons used above have positive slack. The smallest comparison slack is 1/6: notably between the flag trigger 5/6 and the  enabled target threshold 2/3, and between the old-source and flag descending thresholds 1/3 and 1/6.

If the upper and lower threshold values at every configuration encountered in this construction are perturbed by less than eta < 1/12, those comparisons retain their signs (a comparison between two moving levels loses at most 2 eta). Endpoints remain stable and the same event sequence is realized.

In particular, keeping the common span fixed, perturbing every bias and every pairwise coefficient by less than epsilon < 1/48 suffices. Every visited configuration has at most three occupied elements; each threshold evaluation therefore changes by at most 4 epsilon. This is a sufficient, not optimized, robustness bound. It is dimension-independent only for the encoded trajectories and does not promise correct behavior from arbitrary off-protocol configurations.

## 3. Exact reset capacity at budget (2,2)

Write T_k=k(k+1)/2. Let M_2(n) be the maximum number of distinct strictly low-stable encoded states that an n-element device can reset to one included target in one pulse, with budget (2,2).

### Theorem 2

For every n >= 0,

M_2(n) = max_{0 <= k <= n} { 1 + T_k (1 + T_{n-k}) }.

Equivalently,

M_2(0)=1, M_2(1)=2, M_2(2)=4,

and for n >= 3,

M_2(n) = 1 + T_{ceil(n/2)} (1 + T_{floor(n/2)}).

The optimum is attainable with directed pairwise interactions and a common hysteresis span. The upper bound permits general configuration-dependent interactions, so allowing higher interaction order cannot improve this reset capacity within the stated flip-budget model.

### Upper bound

Fix a target support R of size k; let r=n-k. For any source support S write

A=R\S,    B=S\R.

Every bit of A must be switched up, so |A| <= 2. Every bit of B must be switched down, so |B| <= 2. The primary source possibilities have 1 <= |A| <= 2 and 0 <= |B| <= 2. There are exactly

P=(k+binom(k,2)) (1+r+binom(r,2)) = T_k(1+T_r)

such configurations.

Any additional non-target source must have A empty, hence strictly contain R. A nontrivial pulse needs an up flip; since no target bit is missing, every such up flip creates a temporary bit that must also be removed. The two-down budget leaves room for at most one original extra bit. The only additional possibilities are therefore y_b=R union {b}, for b outside R.

Suppose k >= 2. Choose once and for all a fixed two-element subset D of R. For each additional included source y_b, consider the primary candidate

x_b=(R\D) union {b}.

It cannot also be a valid reset source. If it were, its entire two-up budget would be consumed restoring D, so its peak state would have to be exactly y_b. A state reached as the final peak state is stable at the peak. But y_b is also an encoded state and is stable at zero. With fixed thresholds in that state, stability at both endpoints means that a pulse beginning at y_b produces no flips at all. It therefore cannot reset to R != y_b. This is a contradiction.

Different b give different excluded primary candidates x_b. Thus each added superset source forces the loss of at least one primary source. Including R itself, the total is at most 1+P.

It remains to cover k=0 and k=1. If k=0, the elementary bound is 1+n. If k=1 and r=n-1, the elementary bound is

1+(1+r+binom(r,2))+r = 2+r(r+3)/2.

For n>=2 both are at most the attainable value with target weight 2:

C_2=1+3(1+(n-2)+binom(n-2,2)).

For k=1 the difference is (n-2)(n-3), which is nonnegative for every integer n>=2. For k=0 the domination is immediate. The cases n=0,1 follow from the total number of Boolean configurations. This proves the global upper bound in the theorem.

The argument uses stability and counted flips, not pairwise linearity, coefficient magnitudes, or an assumption that avalanches are absent.

### Matching construction

Choose k target elements and r=n-k outside elements. Let the target state contain all target elements and no outside elements. Encode R itself and every state obtained by deleting one or two target elements and adding zero, one, or two outside elements. This family has exactly 1+T_k(1+T_r) states.

Use pulse 0 -> 1 -> 0 and common span h=4. Give each target element i a distinct constant upper threshold alpha_i in (3/5,3/4). Its lower threshold is alpha_i-4.

Give each outside element j a distinct beta_j in (1/4,1/3), and set

U_j^+(x) = 4 + beta_j - k + sum_{i in R} x_i,
    U_j^-(x) = beta_j - k + sum_{i in R} x_i.

These are pairwise, feedforward threshold interactions. For an encoded non-target source with a missing target bits, a is 1 or 2. Every initially active outside element has lower threshold beta_j-a<0. Every inactive outside upper threshold is at least 4+beta_j-2>1. Target lower thresholds are negative, so all encoded states are strictly stable at zero.

On the rise, precisely the missing target elements turn on, using at most two up flips. No outside element turns on. Once all target bits are present, every active outside element has lower threshold beta_j, which is still below the last target activation level. On the descent, exactly the initially present outside elements turn off, using at most two down flips. Their thresholds do not depend on one another, so distinct beta_j give an unambiguous event sequence. The final state is R. Starting at R produces no flips.

This attains the upper bound.

### Maximizing over the target weight

The quantity to maximize, apart from the added 1, is

F(k,r)=T_k(1+T_r),   k+r=n.

If k<r then F(r,k)-F(k,r)=T_r-T_k>0, so an optimum has k>=r. For fixed k+r, the difference on moving from (k,r) to (k+1,r-1) is

((k+1)/2) [r(r-k-1)+2].

For n>=3 this is nonpositive once k>=r, including the r=1 endpoint. Hence a maximizing choice is k=ceil(n/2), r=floor(n/2). The sole small exception to that balanced prescription is n=2, where choosing k=2 gives four states rather than three.

### Exact minimum and examples

The exact minimum number of switches to reset m states is

n_reset,2(m) = min { n >= 0 : M_2(n) >= m }.

Every m below the capacity is attained by retaining an arbitrary m-member subset of the construction that contains the target.

Capacities for n=1,...,16 are

2, 4, 7, 13, 25, 43, 71, 111,
    166, 241, 337, 463, 617, 813, 1045, 1333.

Thus a one-pulse reset of 1,000 encoded states needs exactly 15 switches in this model: 14 allow only 813, whereas 15 allow 1,045. This is a **reset** result, not a claim about a 1,000-state cycle.

The asymptotic resource law is

M_2(n)=n^4/64+O(n^3),
    n_reset,2(m)=2 sqrt(2) m^(1/4)+O(1).

## 4. General bounded-budget reset law

For fixed positive integers a,b define

C_{a,b}(n,k)
      = 1 + [sum_{i=1}^a binom(k,i)] [sum_{j=0}^b binom(n-k,j)],

where a binomial coefficient outside its usual range is zero.

### Proposition 3

1. C_{a,b}(n,k) reset states are attainable for every k with budget (a,b), directed pairwise interactions, and a common hysteresis span.
2. If k>=a, C_{a,b}(n,k) is the exact maximum for a target of weight k, even with general configuration-dependent thresholds.
3. If b=1, the global exact capacity is max_k C_{a,1}(n,k), without a restriction on k.
4. For fixed a,b and n tending to infinity, the global maximum satisfies

M_{a,b}(n)
      = [a^a b^b / (a! b! (a+b)^(a+b))] n^(a+b)
        + O(n^(a+b-1)).

Consequently the minimum switch count has leading term

[a! b! (a+b)^(a+b) m / (a^a b^b)]^(1/(a+b)) + O(1).

### Proof

For attainability, use exactly the preceding target/outside construction, allow up to a missing target elements and b outside elements, and choose common span h=a+2. Outside upper thresholds are h+beta_j minus the number of missing target bits, so they remain above the peak; their lower thresholds are negative until every target bit has appeared. The same event argument gives at most a up and b down flips.

For the upper bound, sources with a nonempty missing-target set obey |A|<=a and |B|<=b and are precisely the primary configurations counted in C-1. Additional sources have A empty and 1<=|B|<=b-1, since at least one temporary up flip must later be undone. If k>=a, choose a fixed a-element subset D of R. For each additional source y_B=R union B, its distinct primary predecessor x_B=(R\D) union B is forbidden by the peak-state argument: restoring D uses every allowed up flip, making y_B its peak. This gives an injection from extra sources to excluded primary configurations. If b=1, there are no extra sources at all, so no condition on k is needed.

For general k the elementary bound exceeds C by at most sum_{j=1}^{b-1} binom(n-k,j)=O(n^(b-1)). The largest leading term of C is k^a(n-k)^b/(a!b!), maximized at k/n=a/(a+b). The claimed leading constant follows, with rounding and the lower-degree terms contributing O(n^(a+b-1)). Inverting this polynomial asymptotic gives the stated switch count, with O(1) rounding error.

For a=b=1 this recovers 1+max_k k(n-k+1)=1+floor((n+1)^2/4), and hence the one-up/one-down reset cost ceil(2 sqrt(m-1))-1 for m>=2. For a=b=2, Theorem 2 strengthens the asymptotic statement to the exact all-n formula.

## 5. An explicit eventual exact formula for every positive budget pair

### Theorem 4

For all fixed positive integers a,b, the global reset capacity satisfies

M_{a,b}(n) = max_{0<=k<=n} C_{a,b}(n,k)

whenever n >= 4(a+b)^2. The stated threshold is sufficient and not asserted to be optimal. For b=1 the same formula holds for every n, and for (a,b)=(2,2) Theorem 2 establishes it for every n with a closed maximizer.

### Proof

Proposition 3 already gives equality for each target weight k>=a and gives constructions for every k. We only need to show that no target of weight k<a beats an attainable target of weight a.

Put s=a+b, let S_b(N)=sum_{j=0}^b binom(N,j), and set A=2^(a-1). For any k<a the elementary source-count bound gives

capacity(k) <= (2^k-1) S_b(n-k) + S_{b-1}(n-k)
                <= (A-1) S_b(n) + S_{b-1}(n).

Let rho=b/(n-b+1). Since n>=4s^2 and s>=2, rho<=1/7. Ratios of successive descending binomial coefficients are at most rho. Consequently

S_b(n) <= (7/6) binom(n,b),
    S_{b-1}(n) <= (1/6) binom(n,b).

Also

binom(n,b)/binom(n-a,b)
       = product_{j=0}^{b-1} [1+a/(n-a-j)]
       <= [1+a/(n-s+1)]^b
       <= 1/[1-ab/(n-s+1)]
       <= 14/13.

The penultimate inequality follows by expanding the binomial and bounding binom(b,j)<=b^j; the last uses ab<=s^2/4 and n-s+1>=4s^2-s+1>=(7/2)s^2.

Therefore every k<a has capacity at most

(14/13) [ (7/6)(A-1) + 1/6 ] binom(n-a,b)
      = ((49A-42)/39) binom(n-a,b).

This is strictly smaller than

(2A-1) binom(n-a,b)
      <= 1+(2^a-1) S_b(n-a)
      = C_{a,b}(n,a),

because (2A-1)-(49A-42)/39=(29A+3)/39>0. Thus the optimum cannot occur at k<a. Exactness for the remaining target weights proves the theorem.


# Unit 3. Exact reset capacity from descending kernels

## 1. Model, objective, and statement

A configuration of n binary hysterons is identified with its active support S ⊆ [n]. The upper and lower thresholds of bit j depend on the other bits but not on j itself. A command is a quasistatic scalar pulse 0 → H → 0, H > 0. All relaxation is completed at each drive level. An off bit switches at h ≥ U⁺ and an on bit switches at h ≤ U⁻. Encoded states are strictly stable at zero. Every flip is counted. On encoded trajectories, rising flips are only upward and falling flips only downward. Auxiliary elements, if used, are among the n counted elements.

Let M_{a,b}(n) be the largest cardinality of a set F of encoded states, including a designated target R, such that every S ∈ F returns to R after one pulse with at most a rising and b falling flips. Interactions may be arbitrary fixed functions of the other bits. The construction below uses a common span and proves the same optimum is attained in that subclass. We do not impose reciprocity, bounded interaction order, bounded fan-in, a fixed geometry, or a bound on the description size of the thresholds.

A **descending kernel rooted at R** is a finite family K of Boolean configurations satisfying:

1. R ∈ K and R ⊆ C for every C ∈ K;
2. |C \ R| ≤ b for every C ∈ K;
3. for every C ∈ K \ {R}, there is a j ∈ C \ R with C \ {j} ∈ K.

Condition 3 means that every kernel state can descend one bit at a time to R while staying in K. It is weaker than being a down-set.

Define its a-step lower shadow by

\[
\mathcal D_a(K)=\{S:\exists C\in K,\ S\subseteq C,\ |C\setminus S|\leq a\}.
\]

**Theorem RK1 (exact capacity, every size and every budget).** For nonnegative integers n,a,b,

\[
\boxed{M_{a,b}(n)=1+\max_{R,K}\bigl(|\mathcal D_a(K)|-|K|\bigr),}
\tag{1}
\]

where the maximum is over the descending kernels above. For a prescribed target R, the same formula holds with only K maximized.

This is a finite combinatorial characterization with a constructive optimum, not a closed elementary expression or a polynomial-time algorithm. It replaces optimization over continuous threshold functions and physical trajectories by a finite family-of-subsets problem. Once a maximizing kernel is supplied, explicit fixed thresholds realizing the capacity follow directly.

In particular,

\[
 n_{\mathrm{reset},a,b}(m)=\min\{n:M_{a,b}(n)\geq m\}
\tag{2}
\]

is an exact characterization of the minimum number of elements for this **reset** task. Evaluating it can be expensive. It is not the unrestricted optimal compiler problem.

## 2. Upper bound: every reset device contains a kernel

Take any valid device and reset family F. Let K be the union of all configurations occurring on the falling portions of the prescribed trajectories, including the relaxed peaks and the final target.

Because falling trajectories only delete bits and finish at R, every C ∈ K contains R. At most b falling deletions occur, so |C \ R| ≤ b. Every nonterminal such state has a one-deletion successor in K. Hence K is an admissible descending kernel.

A non-target encoded state cannot belong to K. To see why, suppose an encoded state T is reached on a falling trajectory at a nonnegative drive. Strict zero stability says every active lower threshold in that configuration is negative. There can therefore be no further downward event before zero unless another event first changes the state. The aligned model does not permit an upward event on that leg. It follows that T cannot subsequently reach a distinct R. Thus

\[
 F\cap K=\{R\}.
\tag{3}
\]

This argument also covers transient avalanche configurations. Were such a configuration an encoded state, its negative active lower thresholds would prevent the next allowed falling event.

For each source S ∈ F, let C be its relaxed peak. Its rising leg only adds bits and uses at most a events, so S ⊆ C and |C \ S| ≤ a. As C ∈ K, S ∈ D_a(K). Equation (3) now gives

\[
 |F|\leq |\mathcal D_a(K)|-|K|+1.
\tag{4}
\]

No pairwise-linearity, interaction-order, or coefficient-precision assumption is used here. The no-reversing-events assumption is essential.

## 3. Matching construction with a fixed three-value threshold alphabet

Take any admissible K. For S ∈ D_a(K), define

\[
 \delta(S)=\min_{C\in K,\ C\supseteq S}|C\setminus S|.
\]

For every S outside K in that shadow, choose one missing bit j with δ(S ∪ {j}) = δ(S) − 1. Such a bit exists by taking the first step toward a minimizing C. These choices form an upward forest that enters K after exactly δ(S) ≤ a additions.

For every C ∈ K \ {R}, choose one permitted downward parent C \ {j} ∈ K. These choices form a downward forest rooted at R because weight decreases at every step.

An edge of the configuration cube is specified by a bit j and its other-bit context B, connecting B to B ∪ {j}. Assign its upper threshold as follows:

| Cube edge | Upper threshold | Lower threshold |
|---|---:|---:|
| Chosen upward-forest edge | 2 | −2 |
| Chosen downward-kernel edge | 5 | 1 |
| Every other edge | 7/2 | −1/2 |

Use common span 4 and pulse 0 → 3 → 0.

These assignments do not conflict. Every chosen upward edge has its lower endpoint outside K. Both endpoints of a chosen downward edge belong to K. Thus no edge is assigned both roles. Every vertex outside K has only one chosen outgoing upward edge; every C ∈ K \ {R} has only one chosen outgoing downward edge.

Encode precisely

\[
 F=(\mathcal D_a(K)\setminus K)\cup\{R\}.
\tag{5}
\]

All these states are strictly stable at zero: active edges have negative lower thresholds, and every inactive upper threshold is positive. The target has no selected downward edge.

At drive 2, a non-target source follows its upward forest, possibly as one avalanche, and enters K after at most a flips. No downward threshold is reached on that rise. In K there is no selected outgoing upward edge, while every other upper threshold exceeds 3. The peak is therefore stable.

On descent to 1, the selected downward forest is followed to R. Every such path has |C \ R| ≤ b steps. No off bit can turn on because its upper threshold is at least 2. R has no selected downward successor and stays stable to zero. Starting from R makes no changes.

This proves the lower bound matching (4), and hence (1). Both instability directions are respected; the simulator need not suppress reverse events.

**Threshold-value margin.** If every evaluated upper and lower threshold is shifted together by a fixed, context-dependent amount of magnitude less than 1/4, the same reset paths and budgets remain valid. Upward edges then trigger in (7/4,9/4), default uppers remain above the peak 3, and downward thresholds lie in (3/4,5/4). The upward forest finishes before 9/4 and the downward forest before zero, with no reverse instability. This is a size-independent tolerance for threshold-function values, NOT for independently perturbed coefficients of an expanded many-body implementation.

When D_a(K) is the whole cube, F in (5) is exactly the set of strictly zero-stable configurations of the device. Every other configuration is a non-root kernel state with a downward instability at zero and relaxes through K to R. Thus the near-full-capacity construction is not hiding additional zero-stable memory states that fail its reset operation.

The construction uses fixed threshold functions, not a controller that reads S and chooses a path at runtime. The forests are compiled into the functions. Their potentially large interaction tables are a real resource cost not measured by n.

## 4. Exact finite constructions outside the old eventual binomial regime

For fixed switching budgets, the eventual capacity formula is

\[
 C_{a,b}(n,k)=1+\left(\sum_{i=1}^{a}\binom{k}{i}\right)
                 \left(\sum_{j=0}^{b}\binom{n-k}{j}\right)
\]

for n ≥ 4(a+b)², plus several stronger special cases. That expression is always a constructive lower bound, but it was not proved exact for all n,a,b.

The following explicit kernels show that its extension to all budgets and sizes would be false:

| n | a | b | max_k C_{a,b}(n,k) | New achieved reset-family size |
|---:|---:|---:|---:|---:|
| 5 | 1 | 5 | 17 | 20 |
| 6 | 1 | 6 | 33 | 42 |
| 6 | 2 | 5 | 49 | 52 |

The right column is a verified **achievable** capacity, not a claim that each number is the unrestricted exact maximum. No floating-point mixed-integer solver optimality flag is accepted as an upper-bound certificate.

For n=5 and R=∅, the first kernel consists of the following bit masks, with the least significant bit denoting element zero:

```
0, 1, 2, 4, 9, 13, 15, 18, 19, 22, 26, 29, 31
```

It has 13 members, is down-rooted, and its one-step lower shadow is the entire 32-state cube. Thus exactly 32−13+1=20 selected states reset with one upward event and at most five downward events.

The other exact kernels are supplied in `certificates/reset_witnesses.json`. The direct integer checker reconstructs their thresholds and verifies every encoded transition. A separate uniform-grid simulator uses the opposite event priority and also verifies every transition. Removing a required upward edge is rejected by a negative control.

These examples have optimizing target weights below a, outside the hypothesis of the feedforward fixed-target formula.

## 5. Useful universal obstruction

Put V_a(n)=Σ_{j=0}^{min(a,n)} binom(n,j). Every kernel state has at most V_a(n)−1 distinct proper lower-shadow states at distance at most a. Thus (3)–(4) imply

\[
 |F|-1\leq (V_a(n)-1)|K|,
 \qquad |K|\leq 2^n-|F|+1.
\]

Eliminating |K| gives

\[
\boxed{M_{a,b}(n)\leq
 \min\left\{2^n,\ 1+\left\lfloor\left(1-\frac1{V_a(n)}\right)2^n\right\rfloor\right\}.}
\tag{6}
\]

For a=1 this becomes 1+floor(n 2^n/(n+1)). For any fixed positive a it forces at least order 2^n/n^a configurations to remain outside a maximal reset family when n is large. The companion near-full-capacity theorem matches that order when b=n.

## Mathematical scope and reproducibility scope and limits

The all-size theorem is proved in Sections 2–3. Finite checks include exhaustive enumeration of all down-rooted kernels and target weights through n=4, with every rising budget and every relevant falling budget, followed by exact simulation of all encoded states. They reproduce the earlier exact (2,2) and b=1 formulas in that range.

The hypothesis of arbitrary fixed interactions is material. It does not prove a pairwise implementation with the same n, common-layout manufacturability, energy or speed advantages, or efficient loading of every encoded memory state. Threshold lookup tables are not free hardware.

The related theory of asymmetric covering codes is established mathematics. Cooper, Ellis and Kahng, *Asymmetric Binary Covering Codes*, Journal of Combinatorial Theory A 100 (2002), 232–249, DOI 10.1006/jcta.2002.3290, concerns lower shadows covering the cube. The additional descending connectivity, encoded-state exclusion, and physical threshold compilation are the ingredients used here. No first-in-literature claim is made without a broader expert comparison.


# Unit 4. Near-full reset capacity and connected covers

## 1. Statement and the change of regime

Retain the aligned, arbitrary-interaction model of the companion note. Fix a positive integer a, but now permit up to n downward flips. The falling budget therefore grows with device size. This is NOT the earlier fixed-(a,b) asymptotic regime.

**Theorem RC1.** For every fixed positive a,

\[
\boxed{2^n-M_{a,n}(n)=\Theta_a(2^n/n^a).}
\tag{1}
\]

Equivalently, one can reset a fraction 1−O_a(n^{-a}) of all Boolean configurations with at most a rising events and n falling events; no family can have an asymptotically smaller order of missing configurations. In particular,

\[
 M_{1,n}(n)=2^n\bigl(1-\Theta(1/n)\bigr).
\tag{2}
\]

This is an asymptotically sharp law, not an exact constant for the deficit or an elementary formula at every n. The missing configurations are used as transient reset pathways. The theorem does not promise that arbitrary many-body interactions cost little to implement.

## 2. The upper bound

Equation (6) of the kernel theorem gives

\[
 2^n-M_{a,n}(n)\geq \frac{2^n}{V_a(n)}-1,
 \qquad V_a(n)=\sum_{j=0}^{a}\binom nj.
\]

For fixed a, V_a(n)=n^a/a!+O_a(n^{a-1}). This proves the Ω_a(2^n/n^a) half of (1). It permits arbitrary target states and threshold interactions.

## 3. One-up covering blocks

Take a block of N_r=2^r−1 bits, r≥2, indexed by the nonzero binary r-vectors. For a set S of active coordinates, let σ(S) be the XOR of its coordinate labels. Let

\[
 C_r=\{S:\sigma(S)=0\}.
\]

Its density is c_r=2^{-r}. When σ(S)=s≠0, exactly one coordinate could be added to reach C_r: the coordinate labeled s.

Define E_r to be the exceptional states with σ(S)=s≠0 and that coordinate already active. They cannot reach C_r by one upward flip, but they **can** reach it by one downward flip, removing coordinate s.

Their exact density is

\[
 e_r=(1-2^{-r})/2\leq1/2.
\tag{3}
\]

To verify the count, fix s≠0 and fix its bit to one. The other nonzero columns span the whole r-dimensional binary space, including for r=2, so imposing their XOR to be zero leaves 2^{N_r-r-1} choices. There are 2^r−1 values of s, disjointly. States not in C_r or E_r have the required upward neighbor in C_r.

These are elementary Hamming-syndrome facts, not new coding-theory claims.

## 4. Downward completion of the first block at constant-factor cost

For even r, partition the nonzero r-bit labels into disjoint XOR-zero triples. An explicit order-three map on each consecutive pair of binary coordinates is

\[
 J(a,b)=(b,a+b).
\]

Applied componentwise, J has no nonzero fixed vector and J²+J+I=0. Its nonzero orbits are triples {v,Jv,J²v} with XOR zero. Thus the block has N_r/3 disjoint triples.

Let D_r consist of all configurations containing no complete triple. D_r is a down-set and

\[
 |D_r|=7^{N_r/3}.
\]

For every S ∈ C_r containing a full triple, choose one such triple in a fixed order and include the two intermediate states obtained while deleting its three bits. The endpoint is again in C_r, since the triple has XOR zero. When no full triple remains, the state is in D_r and can descend freely to empty.

This produces a down-rooted completion \widetilde C_r of C_r satisfying

\[
 |\widetilde C_r|\leq 3|C_r|+|D_r|.
\tag{4}
\]

Indeed, at most two intermediates are added per codeword. Every added intermediate continues to its prescribed zero-syndrome endpoint; cycles are impossible because weight decreases. The bound is a union bound and need not be tight.

## 5. Patching blocks while preserving a downward route

Use disjoint blocks with indices r_1,...,r_J, with r_1 even. Include in K every state whose first block is in \widetilde C_{r_1}, with all subsequent bits arbitrary.

For each j≥2, also include every state whose earlier blocks are exceptional (in E_{r_i}) and whose j-th block lies in C_{r_j}, with all later bits arbitrary. Finally include states whose every block is exceptional.

This K is down-rooted to empty:

* A state in the first part can clear its tail, then follow the completed first-block path.
* Every other included state has its first block exceptional. Deleting its syndrome-labeled active bit moves it directly into the first part, with the same tail.

Furthermore, every state outside K can reach it by **one upward flip**. Find the first block that is not exceptional. It cannot be a codeword, because that would already put the full state in K. Its syndrome-labeled bit must therefore be off. Adding that bit turns the block into a codeword and enters K. If every block were exceptional, the state would already belong to K.

Thus D_1(K) is the whole cube. The kernel theorem realizes all states outside K, plus empty, as a valid reset family.

## 6. Choosing block sizes: density O(1/n)

For even r≥4, use the list

\[
 r,r,r-1,r-1,\ldots,2,2.
\]

The total number of bits is

\[
 n_r=2\sum_{j=2}^{r}(2^j-1)=2^{r+2}-2r-6.
\tag{5}
\]

Ignoring the first-block completion, the disjoint first-nonexceptional-block construction has density

\[
 \sum_{j=1}^{J}\left(\prod_{i<j}e_{r_i}\right)c_{r_j}
    +\prod_{i=1}^{J}e_{r_i}.
\]

Since e_{r_i}≤1/2, the two blocks at level r-k contribute at most

\[
 (2^{-2k}+2^{-(2k+1)})2^{-(r-k)}
   =\tfrac32\,2^{-r-k}.
\]

Summing gives less than 3·2^{-r}. The all-exceptional term is at most 2^{-2r+2}. Completing the first block adds at most 2·2^{-r}+(7/8)^{(2^r-1)/3}. Therefore

\[
 \frac{|K|}{2^{n_r}}
 \leq5\,2^{-r}+2^{-2r+2}
           +(7/8)^{(2^r-1)/3}.
\tag{6}
\]

For even r≥8, the last term is at most 2^{-r}. One exact base check is 256·7^{85}<8^{85}; passing from r to r+2 raises that term to the fourth power and multiplies by 7/8, preserving the inequality. Also 2^{-2r+2}≤2^{-r}. Hence (6) is at most 7·2^{-r}.

For any n≥n_8=1002, choose the largest even r with n_r≤n and append unconstrained padding bits to the kernel. The product K×{0,1}^{n-n_r} remains down-rooted and one-up covering. It has the same density. Because n<n_{r+2}<16·2^r,

\[
 \frac{|K|}{2^n}\leq\frac{112}{n}.
\tag{7}
\]

The constant is deliberately loose; the explicit expression (6) is much better at the designed block lengths. Only the order is claimed sharp.

For illustration, using the exact block-density expression (before replacing e_r by 1/2) gives achieved fractions at least approximately 0.980789 at n=1002, 0.995144 at n=4070, and 0.998781 at n=16354. These are theoretical capacity guarantees, not manufactured hardware results or new numerical optimization records.

## 7. Fixed a by a Cartesian product

Partition n coordinates into a blocks of almost equal lengths. For n sufficiently large relative to fixed a, give each block a down-rooted one-up covering kernel from Section 6. Let K be their Cartesian product.

Any configuration reaches K by adding at most one bit in each block, hence at most a total. The product kernel is down-rooted: delete bits along one component's route at a time. Its density is the product of the component densities, which is O_a(n^{-a}). Therefore

\[
 |\mathcal D_a(K)|=2^n,\qquad |K|=O_a(2^n/n^a).
\]

Applying the kernel theorem gives

\[
 M_{a,n}(n)\geq2^n-O_a(2^n/n^a)+1.
\]

Together with Section 2, this proves RC1.

## 8. Interpretation and limitations

The theorem describes a transition from polynomial capacity when both event budgets are fixed, to almost full Boolean capacity when a fixed number of upward events may be followed by a long descending reset. It does not improve the old (2,2) formula under its old budget, and it does not say one flip performs the entire reset.

The reset uses the same fixed positive pulse and a fixed finite threshold alphabet in every size. But the threshold functions can depend on many other bits and have large description complexity. Nothing in the proof gives low-cost pairwise wiring, small chip area, fast switching, low dissipation, or an efficient write protocol for loading arbitrary encoded states.

Asymmetric covering codes of order 2^n/n^a are established in Cooper, Ellis and Kahng, JCTA 100 (2002), DOI 10.1006/jcta.2002.3290. The covering order is an established combinatorial ingredient. Here the explicit construction additionally supplies monotone downward connectivity and a hysteretic realization, and the physical necessity argument supplies the matching deficit order.

## 9. Checks

`check_connected_cover.py` exactly checks block counts and both directions of syndrome repair for r=2,3,4; verifies the triple partitions and downward completion; checks full one-up coverage of examples through 18 bits; simulates all encoded states of a 15-bit example; and checks a nontrivial Cartesian-product example. The proof of the asymptotic law is the analytic argument above, not an extrapolation from these instances.


# Unit 5. Strict reset constructions and finite-budget formulas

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


# Unit 6. Universal activity for an ordered command alphabet

## 1. The solved resource question

Consider m>=2 encoded states and q>=1 commands with a **prescribed ordering** of positive pulse heights H_1<...<H_q. Each command is a pulse 0 -> H_s -> 0 on one scalar drive. We permit any finite number of binary hysterons, arbitrary fixed threshold functions of the other bits, and deterministic quasistatic relaxation. The logical-state encoding is fixed and injective; encoded states are strictly stable at zero. On prescribed trajectories, flips are aligned: only 0->1 on a rise and only 1->0 on a fall. Every auxiliary flip is counted.

Let B(m,q) be the smallest integer b such that **every** m-state q-command transition table has some realization using at most b upward and b downward flips on each command pulse. There is no bound on the number of state components in this optimization.

**Theorem A1 (sharp universal activity).**

B(m,q)=q+1,       m>=2, q>=1.                           (A1)

The same value is the worst-case optimum when only rising activity is charged and falling activity is left unrestricted, within the aligned model.

This is an exact statement about **switching events per pulse**, not the exact number of physical switches, total chip area, energy, physical time, or minimum circuit size. The upper construction uses arbitrary other-bit threshold functions, which may require high-order interactions. It is not an improvement that can silently be substituted into our pairwise or bounded-fan-in models.

There is a stronger table-dependent guarantee. Put f_0(i)=i and define

r_i(s)=number of changes in (i,f_1(i),...,f_s(i)),
    r_i=r_i(q),       R=max_i r_i.

For any nonidentity table, the optimal worst-case rising activity a_* satisfies

R <= a_* <= R+1.                                      (A2)

The same sandwich holds for the optimal symmetric per-leg budget. Identity-only tables require zero flips. We do not characterize which tables attain the lower rather than upper endpoint of (A2).

## 2. Construction: preserve the source, then use one new marker per output change

Use m data bits x_1,...,x_m. Logical state i is the one-hot configuration {x_i}; every auxiliary is off.

For each row with at least one output change, introduce one source tag L_i. List its changed stages s_1<...<s_(r_i). At changed stage s_l, choose a new pivot p_(i,l):

- If the target f_(s_l)(i) has not appeared before in the row, counting i itself as already seen, use the target data bit x_(f_(s_l)(i)).
- Otherwise introduce a fresh private marker for this row and stage.

Thus every pivot is off before its assigned upward event. Let v_i be the number of distinct nonself targets occurring in row i. The component count is exactly

N=m+#{i:r_i>0}+sum_i(r_i-v_i)
      <=m+sum_i r_i <=m(q+1).                              (A3)

The comparison uses v_i>=1 for a row with r_i>0. The component estimate is sufficient, not a claimed optimum.

### Ascending paths

Before the first changed stage in a row, perform no event. Immediately before that stage, turn on L_i. At each changed stage, turn on exactly its pivot. The configuration at the corresponding peak is

P_(i,l)={x_i,L_i,p_(i,1),...,p_(i,l)}.                 (A4)

The current requested target bit is always present: it was either the initial bit, introduced at its first occurrence, or retained from an earlier stage.

### Descending paths

From P_(i,l), keep the selected target bit, L_i, and the most recent pivot p_(i,l). In a fixed index order remove every other active bit. Then remove L_i. Finally, if p_(i,l) is a private marker rather than the selected data bit, remove it.

The final state is exactly the selected one-hot target, with every auxiliary off. If the selected target equals the original source, its stage pivot must be private; retaining that marker until after the source tag is removed is essential.

## 3. Explicit fixed threshold assignment

It is enough to specify every edge of the Boolean configuration cube. For bit b, a context is a configuration with that bit omitted. Its upper threshold depends only on that context, not on b's own value.

Use the integer constants

D=4q+4,       H_s=4s+1.                               (A5)

D is the common span. Initially assign every edge upper threshold D-2 (and hence lower threshold -2).

For prescribed ascending edges, change the upper threshold to:

4s_1-1   for the source-tag activation,
    4s_l     for the pivot activation at changed stage s_l.

For every prescribed descending edge, set its upper threshold to D+1, hence its lower threshold to 1. Complete relaxation occurs at every drive level before moving the drive again. Off bits trigger at drive >= upper threshold; on bits trigger at drive <= lower threshold.

These are fixed finite lookup functions of the other bits. They have a common strictly positive span D at all configurations, including off-protocol configurations. A Boolean lookup function can equivalently be represented as a multilinear polynomial, but its degree and coefficient count are not bounded here.

### Why the assignments are consistent

Ascending paths within a row are one chain; different rows have different source tags after their initial encodings.

A descending path for prefix l retains its newest pivot. That pivot is absent from every earlier ascending prefix and earlier descending path in the same row. Until the tag disappears, it therefore distinguishes that path from all earlier ones. Paths belonging to other rows retain different tags. After the tag disappears, either the logical target has already been reached, or a unique private marker remains with it. Such a marker identifies its row and stage. Distinct paths can merge only at the same final logical endpoint.

No downward edge reverses a prescribed upward edge:

- Removing an old pivot happens in a context containing a newer pivot, which was absent when the old pivot was introduced.
- Removing a source data bit in its own row cannot reverse its activation: that data bit was initially on, not activated there. Other rows have other tags.
- A tag originally activates from its own one-hot source. If its terminal target differs from that source, tag removal has a different one-hot context. If the target is the source, a private final marker is still present during tag removal, again changing the context.
- A private final marker is removed only after its source tag disappears; its upward context contained that tag.

Thus no cube edge is assigned incompatible upward and downward schedules. No transient descending vertex has competing prescribed downward successors; our fixed removal order gives one.

## 4. Correctness and exact event counts

Every encoding is strictly stable at zero. Its active data bit has lower threshold -2, and every off bit has positive upper threshold. Before a row's first changed command boundary, no scheduled threshold is reached.

A command pulse activates the tag, then precisely those pivots whose changed stage is at most s. The upward threshold levels are separated and lie below the appropriate peak. All unscheduled off thresholds exceed the largest command peak. Every prescribed downward threshold is 1, below the entire nontrivial rising computation. Therefore no active element switches down during the rise.

At a peak, the tag and pivots describe exactly (A4). On descent, no event occurs before drive 1. At drive 1 the unique descending path is completed as an aligned avalanche. Every upward trigger is at least 3, so an off bit cannot reactivate during cleanup. The endpoint is the correct canonical target.

For a command with r_i(s)>0, upward activity is

1+r_i(s).

The initial and final configurations both have exactly one active bit. Hence downward activity is the same. When r_i(s)=0, no tag or pivot activates and both counts are zero. The canonical cleanup makes the construction composable for arbitrary finite command sequences.

This proves the upper halves of (A1) and (A2).

## 5. Lower bound from output variation

Starting from a fixed encoded state, the rising parts of pulses with different heights are prefixes of one deterministic ascending trajectory. Suppose adjacent sampled heights reach the same fully relaxed configuration. That configuration is stable at both heights; its thresholds are unchanged while the drive descends between them. The two descents consequently have the same endpoint.

Therefore every change between successive outputs in

i,f_1(i),...,f_q(i)

requires a rising flip in the corresponding disjoint height interval. Each row needs at least r_i upward events. This proves a_*>=R. It uses aligned switching and fixed response dynamics, not pairwise linearity or a particular encoding.

## 6. A two-cycle forces an extra upward event even with unlimited descent

**Lemma A2.** A single pulse cannot exchange two distinct strictly low-stable encoded states if each direction has at most one upward flip. There is no assumption that the downward budget is one.

A nontrivial pulse must have an upward event: otherwise its configuration never changes on the rise, and its active lower thresholds remain below zero throughout the fall. Let the two source supports be A and B. Because final target bits can only be added during the rise, |B\A|<=1 and |A\B|<=1.

If A and B are incomparable, both differences have size one. Each direction must use its single up flip to add the missing target bit, reaching the same peak A union B. Determinism gives the same descending endpoint, a contradiction.

If A is a strict subset of B, the A-to-B rise uses its sole up event to reach B. Since B is fully relaxed at the peak and strictly stable at zero, a pulse starting at B produces no events: for every fixed threshold, stability at both endpoints prevents an instability in between. This contradicts B-to-A. The other inclusion is symmetric. ∎

## 7. Matching worst-case lower bound

Take any two of the m states. The first command swaps them; successive commands alternate identity and that swap. Let every other state stay fixed.

By Lemma A2, at least one of these two source states uses at least two upward flips under the first pulse. Its requested output changes at every remaining amplitude boundary. The variation argument forces at least q-1 additional upward events by the largest peak. Thus some pulse requires at least q+1 up flips, regardless of component count, threshold complexity, encoding, or allowable number of downward flips.

The upper construction reaches q+1 on both legs, proving (A1).

The prescribed input ordering is material: regrouping identical command maps would change this hard example. There is nevertheless an order-independent subclass. For m=2^k and 1<=q<=m-1, choose q distinct nonzero XOR translations on k-bit state labels. Every command consists of two-cycles; every row has q different nonself successors in every command order. Whichever command comes first, Lemma A2 supplies two events for at least one source, and all remaining q-1 boundaries need another. Thus the same worst-case q+1 lower bound holds even when command ordering is a design choice for these parameters.

## 8. A robustness observation, with its units stated

For each fixed other-bit context, change upper and lower thresholds together by less than 1/4 in the integer drive units of (A5). The scheduled upward levels and command peaks retain their order; all down thresholds remain in (3/4,5/4), well below the smallest up threshold. Defaults retain negative lower thresholds and upper thresholds above the largest peak. A descending path may then occur in several small avalanches instead of one, but still finishes before zero. It follows that the same encoded transitions and counts remain correct.

This is a threshold-*value* bound. It is not a dimension-independent tolerance for independently perturbed multilinear coefficients. D and the allowed drive range grow with q; a normalization to fixed span rescales this absolute tolerance.

`optimal_activity.py` constructs the edge functions and simulates both instability directions. It passed 86,592 tables and 712,797 state-command transitions, including exhaustive enumeration through three-state/three-command and four-state/two-command tables and larger random cases.

`independent_activity_grid.py` uses a different, uniform-drive-grid scheduler. It passed 5,782 transitions across 1,049 small tables and 1,750 successive perturbed commands; a deliberately damaged required edge was rejected. It reads the compiler output as input but does not import its event scheduler. The grid scheduler provides a second implementation of event selection; the preceding argument establishes the all-size result.

The source-tag and pivot routing yields activity R+1. Together with the one-up two-cycle obstruction, it establishes the stated worst-case formula, including the case of an unrestricted downward budget.

Related literature develops transition-graph synthesis and interacting hysterons, including Liu et al., PNAS 121 e2308414121 (2024), and Teunisse & van Hecke, Royal Society Open Science 12 250753 (2025). The physical model does not impose the particular mechanical geometry used in those studies.

**Not solved here:** exact minimum component count for each transition table; the R versus R+1 classification for every table; a q+1 activity construction with only pairwise or bounded-fan-in interactions; optimal total flip count, energy, speed, wiring, or noise tolerance in a manufactured device.


# Unit 7. Task-dependent activity and one-hot path compatibility

Consider a finite logical state set $I$, a table $f_1,\ldots,f_q$ of pulse commands, and $f_0(i)=i$. The positive pulse heights are selectable and have the prescribed order. The same device serves every row. Every rising event adds one bit, every falling event removes one bit, and every commanded event has a strict winner and strictly stable post-event configuration. A one-hot baseline has exactly the logical data bit $i$ occupied. Arbitrarily many additional bits may be available, initially off at every baseline. Allow unrestricted other-bit threshold functions, subject to one common positive hysteresis span.

For row $i$, list its changed commands as $(s_{i,1},u_{i,1}),\ldots,(s_{i,r_i},u_{i,r_i})$, where $f_{s_{i,l}}(i)=u_{i,l}\ne f_{s_{i,l}-1}(i)$. Put $u_{i,0}=i$ and $R=\max_i r_i$. The activity of a realization is its largest number of flips on either leg of any commanded pulse. When $R=0$ the exact activity is zero. The criterion below decides between $R$ and $R+1$ for every other ordered table in the strict one-hot model.

## The finite criterion

A row is **critical** if $r_i=R$. For each critical row, stop at its first repeated changed target, counting its source as already seen. Include every prefix **before** that first repeat, and include the full row if there is no repeat. For such a prefix ending at change number $l$, form

$$
S_{i,l}=\{i,u_{i,1},\ldots,u_{i,l}\}.
$$

Include the empty change prefix $l=0$, whose support is $\{i\}$. Attach to this support the record consisting of its current target $u_{i,l}$ and its entire remaining list of changed pairs $(s_{i,h},u_{i,h})_{h>l}$. The remaining list includes any repeat and all subsequent changes.

**Criterion.** The exact activity is $R$ if both conditions hold. Otherwise it is $R+1$.

1. All records attached to the same forced support $S$ agree. Denote their common current target by $c(S)$.
2. Let $\mathcal V$ consist of all nonempty subsets of forced supports, together with every logical singleton. The prescribed colors $c(S)$ and $c(\{i\})=i$ extend to a partial coloring of $\mathcal V$ with the following property. Each colored $S$ has its color in $S$. Every colored nonsingleton $S$ has a one-bit deletion $S\setminus\{v\}$ of the same color. The partial coloring must color every forced support and every singleton, and may leave other sets uncolored.

This is a combinatorial decision formula in the transition table. The second test is a finite Boolean constraint problem on the downward closure of at most $|I|(R+1)$ supports of size at most $R+1$. For example, use one Boolean variable per pair $(S,u)$ with $u\in S$, at most one true color per $S$, forced color variables as unit clauses, and

$$
(S,u)\ \Longrightarrow\ \bigvee_{v\in S\setminus\{u\}} (S\setminus\{v\},u)
\qquad (|S|>1).
$$

One can solve this without guessing an element count or threshold coefficients.

## Necessity at activity $R$

From any row the pulses share one rising trajectory. If successive sampled peaks coincide, their descending outcomes coincide. A configuration that persists without a rise between two sample heights has the same descending path from both because the thresholds and stable configuration agree throughout the intervening field interval. A changed command therefore consumes at least one addition in its own height interval. A critical row under activity $R$ makes exactly one addition in every changed interval and none in any other interval. Until its first repeated target, its next desired data bit is absent and must turn on at that change. There is no free addition with which to preload a future data bit or auxiliary. The forced supports are consequently exact.

If two such supports are the same configuration, their next rising candidate, including its threshold, depends only on that configuration. Both occurrences are strictly stable at arrival and cannot arrive after that threshold. At the later arrival the earlier trajectory therefore still occupies that configuration, unless both occurrences share the same earlier arrival field, in which case they also coincide. From the later arrival onwards the ascending suffix is the same. Each occurrence persists at least to the first sampled height at which its prefix is used, by the one-addition-per-changed-interval property. Its descending output from that configuration is independent of the sample height that observes it. Thus current targets agree, and all remaining changed stages and targets agree. This proves the record test, including rows reaching the shared support at different stages.

On descent from a forced support, no auxiliary can appear and every intermediate configuration is a nonempty subset of that support. Give each such configuration the color of its terminal logical target. Every strict occurrence of the same descending configuration has the same continuation. Its largest lower threshold is a function of the configuration and its current drive lies strictly above that threshold. Once the first succeeding event occurs, field and configuration both agree between occurrences. Therefore different terminal targets cannot share a descending configuration. The induced partial coloring has the required deletion parent, with singleton colors prescribed. This proves the second test.

## Sufficiency and strict common-span realization

Assume both conditions. On data-only forced supports, use the recorded next change to add its target at the prescribed stage if that target is new. If the recorded next change repeats a bit already in that support, instead add a fresh tag private to that support. The record test gives at most one rising successor and next event stage per forced support. It also gives one common remaining suffix for all occurrences of that support, so the tag can safely be shared by the corresponding rows. Process the remainder of this tagged suffix once. At each later change add its target if absent, otherwise a fresh reserve bit private to that tagged stage. A critical row uses one addition per change, including the stage that inserts its tag. Each noncritical row with changes uses its own tag just before its first changed target, then adds one target or reserve bit per change. It uses $r_i+1\le R$ additions. Inactive rows stay put.

Choose one same-color deletion parent for each colored data-only nonsingleton. This gives all forced peaks a deterministic descending path to their targets. In the tagged part, from the first tagged critical peak retain its tag and target until all other bits are removed, then drop the tag. From every other tagged peak retain the tag, target, and newest pivot while removing every other bit in a fixed order. Drop the tag and then the pivot if it is a private reserve. For a noncritical row its first data pivot is its nonself first target, so this same rule applies from its first tagged peak. The newest pivot for a later tagged peak was absent from every earlier peak of that tag group. Thus two tagged descending paths in the same group cannot meet while retaining that later pivot, except at a shared final target. Distinct tag groups retain different tags, or a private reserve until the last removal. A tagged descent enters the data-only part only at its correct singleton. All encoded supports have weight one, so additions equal deletions on each pulse.

The chosen rising and descending cube edges are disjoint as unoriented edges. A chosen data-only rising edge joins two forced supports of different colors, since its stage changes the output. A color-consistent deletion cannot reverse it. A tag inserted at the first repeat of a critical row is added to a support of size at least two. When removed on a descent it leaves only the target and possibly a private reserve, so its insertion edge cannot be reversed. For a noncritical row a tag is inserted at the source singleton. A tagged descent returning to that singleton retains a fresh reserve while dropping the tag, so it does not reverse the insertion either. Finally, a tagged descent holds its newest pivot until the tag disappears. Removing an older pivot has a context that contains this newer bit, which was absent when the older pivot was introduced. A reserve removed after the tag vanishes has a context different from its tag-bearing rising context. Thus no pivot edge is selected in both directions.

Now use heights $H_s=4s+1$ and a common span $D=4q+4$. Give selected additions upper threshold $4s$, except that a noncritical row's initial tag uses $4s-1$ before its first changed stage $s$. Every chosen deletion from a support of size $w$ has lower threshold $1+w/(n+1)$, where $n$ is the finite number of available bits. All other edges have upper threshold $D-2$, and the common span gives the opposite threshold on each edge. These assignments are consistent by disjointness. Each rising decision has one chosen candidate below its appropriate height and every other candidate above the maximum pulse height. Along each rise the chosen thresholds increase in the prescribed stages. Each descending decision has one positive threshold, which strictly decreases as cardinality decreases. The occupied lower thresholds are below the first rising event, and available upper thresholds are above every descending event. Every baseline has negative occupied lower threshold and positive inactive upper thresholds. All prescribed events are strict and give the chosen trajectories.

For completeness, applying the same private-tag construction to every active row without any forced data-only prefix gives the upper bound $R+1$ for every table. This and necessity prove the claimed dichotomy.

## A three-state example requiring a genuinely different encoding

Use states $A,B,C$. The short map sends all three states to $C$. The long map swaps $A,B$ and fixes $C$. The two moving rows have $R=2$. One-hot encoding at activity 2 forces their short peaks to be $\{A,C\}$ and $\{B,C\}$. Their long peaks both contain all three data bits with no addition left for another bit. A shared peak cannot output both $A$ and $B$. The one-hot optimum is therefore 3.

A four-element device attains activity 2 with a different encoding. Write the physical bits as $a,b,x,y$. Use $A=\{a\}$, $B=\{b\}$, and $C=\varnothing$. The table below gives occupied configurations in event order. In each long command the rise includes its row's short prefix.

| Source | Short rise | Short descent | Long additional rise | Long descent |
| --- | --- | --- | --- | --- |
| $A$ | $a\to ax$ | $ax\to x\to\varnothing$ | $ax\to abx$ | $abx\to bx\to b$ |
| $B$ | $b\to by$ | $by\to y\to\varnothing$ | $by\to aby$ | $aby\to ay\to a$ |
| $C$ | Hold | Hold | Hold | Hold |

Use heights 5 and 9 and common span 20. The first and second selected rising edges in each moving row have upper thresholds 4 and 7. Give each first and second selected descending edge in a displayed descent lower thresholds 2 and 1 respectively. The selected rising and descending edge sets are disjoint. Set every unused upper threshold to 15 and use the common span for the other threshold. At each commanded rising state there is only the intended candidate below the relevant peak. At each descending state only its chosen deletion has a positive lower threshold. The falling thresholds strictly decrease, and the minimum rising threshold 4 exceeds every positive lower threshold. This verifies all trajectories by direct integer comparison. Both moving rows have short activity $(1,2)$ and long activity $(2,2)$, so the unrestricted optimum is exactly 2 by output variation.

The example isolates the information lost by reducing all encodings to one-hot codes. A target contained in both source supports can free a critical row's first addition for a private marker, even without spare activity across the full command sequence.


# Unit 8. Exact activity for two command families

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


# Unit 9. Counter, reset, and reversal: finite exact bounds

A short pulse runs from baseline zero to height $H_1$ and back. A long pulse uses $H_2>H_1$ and the same baseline and threshold device. On the rise only additions occur, and on the descent only deletions occur. Every baseline code is strictly stable at zero. The short command advances the logical state modulo $m$. The long command either resets every state to 0 or reverses one step modulo $m$.

The exact minima below apply to the following strict switching model. Thresholds are directed and pairwise with one common positive span, and every commanded trace has strictly separated single-bit events and strict stability after each event. There is no additional flip cap in these switch minima. The analytical counting inequalities below also allow same-direction avalanches with deterministic relaxation.

## Results

| Short command / long command | States | supplied switch count | Minimum or proved interval | New witness peak flip counts, short / long |
| --- | ---: | ---: | ---: | --- |
| Advance / reset | 3 | 3 | **3** | Existing $(1,1)$ / $(2,2)$ |
| Advance / reset | 4 | 4 | **4** | Existing $(1,1)$ / $(2,2)$ |
| Advance / reset | 5 | 5 | **4** | $(2,3)$ / $(4,4)$ |
| Advance / reset | 6 | 5 | **5** | Existing $(1,1)$ / $(3,3)$ |
| Advance / reverse | 3 | 7 | **4** | $(2,2)$ / $(3,3)$ |
| Advance / reverse | 4 | 7 | **5** | $(2,2)$ / $(3,4)$ |
| Advance / reverse | 5 | 7 | **5** | $(2,2)$ / $(3,4)$ |
| Advance / reverse | 6 | 9 | **5–6** | $(1,1)$ / $(3,3)$ |

Flip counts list the largest number of additions and of deletions on each pulse leg across the encoded states. The four-switch advance/reset witness for five states uses extra flips. The public one-up/one-down theorem gives a maximum short-pulse cycle length of four on four switches. The older five-switch witness therefore retains a separate resource advantage.

The integer replay independently computes the earliest rising and falling events from the stored threshold parameters. It checks every winner comparison, post-event stability, final state, common rising prefix, event order, and the exact minimum integer slack. All eight supplied witnesses passed. The new witnesses also passed. The six-switch reversal witness is a special case of the uniform pairwise construction. The lower bound at six logical states is five switches; five-switch feasibility remains open. the data came from `the scientific companion (1).zip`. The numerical search supplied only candidate parameters, and all positive claims depend on exact integer checks.

## Lower bounds from stable peaks

Write $E_i$ for a baseline code and $P_i$ for its short peak. The $P_i$ are distinct because the short output is a permutation and descent from a common peak would be identical. They are disjoint from the baseline code. A baseline state that was strictly stable at the peak as well as at zero would remain unchanged during its own pulse, whereas advance has no fixed state. Each $P_i$ therefore contains its distinct source and output as proper subsets, and has weight at least two.

It follows that $2m\le 2^n$. Equality cannot hold. The empty configuration cannot be a peak, and equality would force it to be a baseline code. To reach the empty code on a falling leg, the system must pass through a singleton before its last deletion. No singleton can be a short peak. That singleton also cannot be a baseline code, since every occupied bit of a baseline code has lower threshold below zero. This contradicts using all configurations as a code or peak. Therefore $2m+1\le 2^n$. This proves the optimality of the three-, four-, and five-state reset witnesses at 3, 4, and 4 switches respectively.

For advance/reverse with $m\ge3$, let $Q_i$ be the long peak. Determinism gives $m$ distinct long peaks because the long output is also a permutation. The common rising prefix gives $P_i\subseteq Q_i$ and the differing outputs imply strict inclusion. To see the latter, if the peaks coincided, the configuration at $H_1$ would stay constant until $H_2$. On descent it would return to $H_1$ without any flip, giving the same end state. More generally no $Q_i$ can equal any $P_j$. Such a configuration is stable at both heights, so the trajectory from $E_j$ to $P_j$ would continue unchanged to $H_2$, contradicting strict inclusion. As above none of the peaks can be a baseline code. Hence $3m\le 2^n$ and every long peak has weight at least three. This settles the four-switch minimum for three-state reversal and gives the five-switch lower bound for six states. In the five-state case with $n=4$, the long peaks would take all four triples and the full set. All short peaks would then have weight two, forcing the five baseline codes to be the empty set and all four singletons. Descent to the empty code through a singleton is impossible for the same reason as above. Five-state reversal requires at least five switches.

## Four logical states cannot reverse on four switches

Consider the strict model and assume four logical states on four switches. The four long peaks occupy triples or the full configuration. If they are all triples, keep them as they are. If one is full, consider its last configuration before the final addition and its first configuration after the initial deletion. Both are triples. The last rising triple cannot be one of the other long peaks, because those are stable at $H_2$ and would prevent the final addition. The first falling triple cannot be one of those peaks, because strict descent would then give the wrong output. Thus both are the same fourth triple, call it $T$. It strictly contains that row's short peak. Equality would give the same descending continuation for its two commands. In this row replace the full peak by $T$ for the purpose of comparing subsets and descending paths. The resulting four effective long peaks are all distinct triples with the same respective targets. Every short peak is a proper subset of its effective long peak, so every short peak is a pair and every baseline is empty or a singleton.

If the four baselines are singletons, use cyclic labels for their four bits. The short peaks are the adjacent pairs and the effective long peaks are the triples of consecutive bits. The triple of row $i$ must descend to bit $i-1$. The pair $\{i-1,i\}$ is the short peak of row $i-1$ and outputs bit $i$, so the only admissible intermediate is $\{i-1,i+1\}$. Rows $i$ and $i+2$ require different outcomes from that same pair, a contradiction.

Otherwise rotate the logical labels so the codes are the empty state, then singleton bits $a,b,c$. Let $x$ be the fourth bit. Every path to the empty code must pass singleton $x$, since the other singletons are baseline codes. Thus the last short peak is $cx$. The first, second, third and fourth effective long peaks are respectively $acx,abx,abc,bcx$. The second must contain $a,b$ and must contain $x$ to reach the empty output. The third must contain $a,b,c$. Then the first must contain $a,c$ and the fourth is determined by exclusion. The middle short peaks are $ab$ and $bc$. Long descent from $acx$ to $c$ must use the pair $ac$, because $cx$ goes to empty. The first short peak must therefore be $ax$ to end at $a$. Long descent from $abx$ to empty must use $bx$, because $ax$ goes to $a$. The last long peak $bcx$ cannot descend to $b$ through either $bc$ (which goes to $c$) or $bx$ (which goes to empty). This is the remaining contradiction.

## Exact four-switch exhaustion in the strict model

The independent geometry and certificate checker uses the following exhaustive enumeration. It requires only the Python standard library. Python must run with assertions enabled.

1. Enumerate injective encodings up to relabeling physical bits and, for reverse only, cyclic rotation of logical labels. A baseline weight can be at most $n-1$ for reset and $n-2$ for reverse, since there must be at least one addition on the short pulse and at least one further addition for reversal.
2. For each starting code, enumerate monotone paths on the Boolean cube to every potential long peak. Split each path into short and long segments. Enumerate falling paths from both peaks to their requested output codes. No rise can pass through another baseline code. Before $H_1$ this would merge two distinct short outputs. After $H_1$ the next rising threshold of that other baseline code lies below the current drive, which would violate strict post-event stability. A falling path cannot pass through any baseline code except its own terminal output.
3. Require disjoint short rising prefixes and distinct short peaks, because advance is a permutation. A long rising segment cannot visit a state on any pre-peak short segment. The next rising threshold there is below $H_1$ and would cause an immediate event. When two long rising segments intersect, their successor (or terminal status) must agree. Likewise whenever two falling paths meet, their successor must agree. At any strict event state the next candidate depends only on that configuration through the winning lower or upper threshold. For reversal the long rising segments are also disjoint because its output is a permutation.
4. On four switches, no geometry survives for four- or five-state reversal. For the six-state reset exactly 120 geometries survive. Translate every required comparison for each trace into $r\cdot\theta>0$, where $r$ is an integer vector and $\theta$ contains the 16 affine parameters, the common span, and the two heights. Each of the 120 stored certificates shows a nonzero positive-integer combination of comparison rows adding to the zero vector. Their strict positive combination is impossible. The checker associates every certificate with the corresponding exact trace, regenerates the rows, verifies the integer equalities, and checks full enumeration coverage.

Thus the four-state reverse witness and six-state reset witness establish exact minima in the stated strict switching model. Four-state reversal's exclusion is purely geometric within the strict model. Six-state reset's exclusion uses directed pairwise interactions and the common span.

The source threshold conventions and the one-input cycle benchmark are recorded in the public preprint. Aligned pulse alphabets are also studied experimentally by Liu and colleagues. [Public preprint](https://github.com/Rtx09x/Open-Research/tree/main/applied-physics/hysteretic-state-machines) · [Experimental finite-state materials](https://doi.org/10.1073/pnas.2308414121)


# Unit 10. Strict ordered-alphabet activity and both-leg lower bounds

Use $q\ge1$ ordered pulse heights $0<H_1<\cdots<H_q$, each returning to baseline zero. The heights are selected as part of the realization. The same deterministic threshold device handles every height and source. Each rising event turns on one bit and each falling event turns off one bit. Count individual flips through any avalanches. Encoded states are strictly stable at zero. Allow an arbitrary but finite number of hysterons and unrestricted configuration-dependent threshold functions.

**Theorem.** Every table of $q$ maps on a finite state set can be realized, using at most $q+1$ individual flips on each leg of every pulse. One common positive span and strictly separated single-bit events suffice. Conversely, some tables require at least $q+1$ additions and at least $q+1$ deletions on their respective worst commanded traces.

## Lower bound on both legs

Use two logical states and alternate swap, identity, swap, and so on as the height increases. From each source the short pulse is nontrivial and therefore needs a rising event. Every successive command changes its requested output. This requires a strict addition between successive peaks along the common rise, since a configuration stable at two pulse heights would produce the same descent from both heights if the rise stayed in that configuration. Each source therefore makes at least $q$ additions on the longest pulse.

If both sources made exactly $q$ additions, their shortest pulses would each make exactly one addition. Their short peaks strictly contain both encoded states: each peak contains its source and destination, and a peak cannot be either baseline code because both codes change under the short command. A code stable at zero and at the peak height would have stayed fixed over its entire pulse. A proper superset obtained from each code in one addition must equal their union. The two peaks would coincide, contradicting the two different outputs of swap. The two longest pulse traces thus make at least $2q+1$ additions in total. The longest-pulse map is a permutation on the two codes, so their total Hamming weight is unchanged. Total deletions equal total additions. Consequently at least one commanded trace needs $q+1$ additions and at least one needs $q+1$ deletions.

## Universal routing construction

Encode logical state $i$ as the one-hot data bit $e_i$. Give each source $i$ a private tag $F_i$ and give each source-height pair a reserve bit $B_{i,j}$. A rising trajectory first turns on $F_i$. At command stage $j$, turn on the prescribed target data bit $T=e_{f_j(i)}$ if it is currently off. Otherwise turn on $B_{i,j}$. Let $Z_{i,j}$ denote the  added bit. The peak at stage $j$ has $j+2$ bits on and contains $F_i,T,Z_{i,j}$. Thus the pulse has $j+1$ additions.

On descent from that peak, delete every bit other than $F_i,T,Z_{i,j}$ in increasing physical index order, then delete $Z_{i,j}$ if it is a reserve bit, then delete $F_i$. The endpoint is $T$ and the number of deletions is $j+1$. Descents from different source rows retain different private tags until they reach a baseline. Within a row, a later-stage path retains its newest bit, which is absent from earlier peaks, down to its final passage through $F_i+T$. If it meets an earlier path there, both paths terminate at the same $T$. This makes the deletion successor unique at every used nonbaseline state. Every rising successor is also unique, since the source tag keeps different rising chains disjoint after leaving baseline. There are at most $m(q+2)$ switches for $m$ logical states, including the unused reserve bits.

## Threshold realization with one common span

An edge between an off endpoint $x$ and its one-bit extension $y$ carries a lower threshold $L(x,y)$ and upper threshold $L(x,y)+10$ for that bit's common environment. Use heights $H_j=11+(j+1/2)/(q+1)$. For a selected rising edge, set $L=1$ at tag activation and $L=1+j/(q+1)$ at stage $j$. For a selected descending edge that is not a selected rising edge, set $L=3+|y|/(n+1)$. Give unused edges a default $L=5/2$ with the exceptions below.

An edge selected in both directions already has its rising value. There can be only two types. A descent may remove a source tag from $F_i+e_i$ to finish at its own encoded source. If the first command fixes $i$, its three-bit peak may drop its first reserve bit to reach $F_i+e_i$. In a later-stage descent, retaining the newest bit prevents visiting any shorter peak while deleting old bits. After dropping a reserve bit, the only possible shared upper endpoint has the form $F_i+e_i$. If the first descent has a  added data bit, it retains that target and cannot reverse its first-stage rising edge.

At each upper endpoint of a shared edge, set all competing lower thresholds to $-1$. A competing deletion from $F_i+e_i$ leaves $F_i$ alone. At a shared three-bit first-stage peak, any competing deletion leaves either a tag without data or a reserve bit without its tag. These lower endpoints lie outside every prescribed rising chain, so the exceptions do not enable unwanted rising events. Also set $L=-1$ for edges from the empty state to each one-hot baseline code, guaranteeing baseline stability.

Every selected rising threshold is between 11 and 12, and all competing upper thresholds at the prescribed rising states exceed 12. Each selected nonshared descending threshold lies between 3 and 4. At its state all other lower thresholds are at most $5/2$, so the next deletion is unique. Such chosen descending thresholds strictly decrease with rank. If a descent reaches a shared edge, the next threshold is below 2. The only possible second shared deletion removes the tag, whose threshold is strictly below the first-stage reserve threshold. All upper thresholds are at least 9, so descending never triggers an addition. This gives strict stability after each event. Scaling by a common denominator makes the entire table integral.

The stage-skipping construction reduces the switch count for particular command tables. The construction above instead gives strictly separated single-bit events and establishes the universal activity lower bound on each leg separately. Neither result minimizes the number of installed switches. At one command, the separate pairwise construction attains the two-event budget.
