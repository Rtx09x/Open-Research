# Unary machines with one predecessor and one successor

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
