# Bounded switching budgets and exact pairwise reset capacity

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
