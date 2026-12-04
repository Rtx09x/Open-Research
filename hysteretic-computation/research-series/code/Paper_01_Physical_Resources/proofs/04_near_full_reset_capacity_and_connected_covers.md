# Near-full reset capacity and connected covers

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
