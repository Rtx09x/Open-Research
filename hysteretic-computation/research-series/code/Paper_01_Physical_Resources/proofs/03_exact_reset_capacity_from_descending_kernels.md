# Exact reset capacity from descending kernels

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
