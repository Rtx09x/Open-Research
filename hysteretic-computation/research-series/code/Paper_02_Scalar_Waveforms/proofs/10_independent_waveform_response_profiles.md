# Independent waveform response profiles

Use the strict waveform model with prescribed rational leg endpoints, a stable zero baseline, and a shared positive span $\Delta$. An autonomous bit has fixed lower threshold $L$ and upper threshold $U=L+\Delta$. The input consists of a finite set of waveforms and their requested logical maps $f_w$ on $m\ge1$ labels. We count each physical leg event in its own measured leg. Chosen events are strictly interior to that leg. The formula below gives exact feasibility under arbitrary **upper** per-leg activity caps, the minimum switch count, and the entire switch–activity frontier. It does not enumerate the baseline encodings.

## Finite threshold types

Only bits varying across the baseline codes are needed for an autonomous optimum. Removing a baseline-constant bit cannot affect any other bit or endpoint and only reduces activity. Each varying bit has $L<0<U$, since both occupancies have to be stable at zero. Equivalently, $0<U<\Delta$.

Collect every measured endpoint $h$, including zero. For a fixed span, cut $(0,\Delta)$ at the values $h$ and $h+\Delta$ that lie inside it. Within each open cell the comparisons of $U$ and $U-\Delta$ against all endpoints are fixed. Hence each waveform has a fixed one-bit map $\rho_w$ and a fixed event count $e_{w,\ell}(v)\in\{0,1\}$ on each leg, conditional on initial bit $v\in\{0,1\}$. A rise crossing $U$ sets the bit, and a fall crossing $L$ clears it. Thus $\rho_w$ is either identity, SET, or RESET, determined by the last threshold crossing if any. To measure activity, count only those crossings that actually change the bit. This accounts for arbitrarily many reversals.

It suffices to sample one rational span in each open interval cut out of $(0,\infty)$ by the positive differences between measured endpoint values. The order of cuts can change only at such a difference. Within a span interval the cell types and their event lists are constant. A strict feasible system of bits can first perturb its individual thresholds to avoid the finitely many cut equalities and then perturb its common span off the critical differences. All realized events are interior, and every measured endpoint is strictly stable for the occupancy that occurs there. These finite margins preserve every commanded trace and its measured activity. Even a cut equality that never triggers is removable, since its corresponding branch is inactive at the affected endpoints. The selected samples therefore cover every relevant strict device.

## Möbius formula for injective encodings

Fix one sampled span. Use a formal variable $z_{i,w,\ell}$ for the number of flips from logical source $i$ on leg $\ell$ of command $w$. Let $\Pi_m$ be the partition lattice of the logical labels ordered by refinement, with $\hat0$ the singleton partition. For $\pi\in\Pi_m$ and for one threshold cell, impose equality among all logical bits in each block of $\pi$. For an identity-response command also equate $i$ with $f_w(i)$ for every $i$. Take equivalence closure of these requirements. For every SET-response command force the bit on its image $f_w([m])$ to be 1. For every RESET-response command force it on that image to be 0. Conflicting force requirements give no choices. These are exactly the one-coordinate constraints for the requested table.

For each resulting equivalence class $C$, let $V_C\subseteq\{0,1\}$ contain its permitted values. The cell contributes the polynomial

$$
\prod_C\left(\sum_{v\in V_C}\prod_{i\in C}\prod_{w,\ell}
    z_{i,w,\ell}^{e_{w,\ell}(v)}\right).
$$

Let $W_\pi(z)$ be the sum of these contributions over the threshold cells. It enumerates all one-bit label profiles of the cell types for which $\pi$ is enforced. Then the generating polynomial for injective encodings on $n$ ordered straddling bits is

$$
\boxed{
P_n(z)=\sum_{\pi\in\Pi_m}\mu(\hat0,\pi)W_\pi(z)^n,
\qquad
\mu(\hat0,\pi)=\prod_{B\in\pi}(-1)^{|B|-1}(|B|-1)!.
}
$$

In particular every coefficient is a nonnegative integer. The count uses cell types and ordered bits, so different real parameter values within a cell are represented by one type.

To prove the formula, a product in $W_\pi^n$ chooses each coordinate independently, adds the corresponding leg activities and enforces equality on every block of $\pi$. For a fixed ordered assignment of these coordinate profiles and cell types, let $\lambda$ be the equality partition of its full encoded words. Its monomial occurs precisely in the contributions for $\pi\le\lambda$. The sum of their Möbius weights is $1$ if $\lambda=\hat0$ and zero otherwise. This argument is coefficientwise, so cancellations never obscure feasibility at a specified activity vector. It also applies to the empty device through $W_\pi^0=1$.

Every counted assignment has an actual strict realization. Select distinct upper thresholds inside their assigned open cells, even when several bits use the same cell. Their lower thresholds are distinct too, since the span is shared. At each commanded endpoint all bits are strictly stable in the required occupancies, by their one-bit traces. Within a rise, an occupied bit's lower threshold cannot be crossed in the unstable direction. Within a fall, an inactive bit's upper threshold cannot be crossed in the unstable direction. Thus the distinct thresholds give strict unique winners and the cell event counts are exact. Choosing rational values inside the cells gives a rational device at the prescribed drive levels.

## Resource decisions and checks

For any upper cap array, look for a positive coefficient of $P_n$ whose exponents are componentwise below the caps, at any sampled span. A test for maximum activity $B$ checks exponents bounded by $B$. A test for another monotone resource, such as total up or down events, sums the relevant exponents instead. For an optimum one only needs $0\le n\le m-1$. From any injective encoding keep one coordinate that separates a currently indistinguishable pair, and repeat. After at most $m-1$ steps the retained coordinates still distinguish every label. Autonomous dynamics project exactly and all upper activity caps survive. Thus no larger $n$ can be required to attain an undominated switch–activity point. The same deletion first discards any constant baseline coordinates that do not straddle zero. This is why the rule covers all autonomous optima, even though its polynomial need not count devices padded with irrelevant constant coordinates.

The rule decides when interactions are necessary on any table already known to be realizable by the general waveform quotient. It permits autonomous maps that do not commute for signed commands. For example, one positive pulse can SET and one negative pulse can RESET on the same bit, with the order of occurrences deciding the last written value. Conversely an autonomous swap is impossible under any single waveform because no one-bit map reverses a bit. The simple four-state one-pulse reset has switch–maximum-leg frontier $(2,2),(3,1)$.

Exact independent replay compared 3,097 table–span–size polynomials against exhaustive numeric devices with explicit rational thresholds and strict event simulation. The cases include signed multi-reversal commands, zero-event holds, impossible swaps, and 230 nonempty count polynomials. This validates multiplicities and full leg-activity exponent vectors, not just the minimum switch count.
