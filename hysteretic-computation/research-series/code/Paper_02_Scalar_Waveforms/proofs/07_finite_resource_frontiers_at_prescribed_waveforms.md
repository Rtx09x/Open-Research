# Finite resource frontiers at prescribed waveforms

Use the strict aligned waveform model in the waveform synthesis theorem, with prescribed rational reversal levels. Represent each lower threshold by its canonical real multilinear polynomial in the other switches. Count $n$ installed switches, $\beta$ as the maximum number of events on any measured monotone leg, $d$ as the largest degree of a nonconstant threshold term, and $h$ as the total number of nonzero nonconstant terms. Constants do not count toward $h$. Let $\ell$ be the total number of measured nonconstant legs across all commands, before replicating commands over the $m$ initial states. Let $c$ be the number of weakly connected components of the logical transition graph.

## Few terms, with arbitrary reversal histories

**Compression theorem.** Any strict realizing device with $h$ terms has a realization on at most

$$
(m+2)h+m-1
$$

switches, at the **same prescribed levels and same span**, with no increase in term count, degree, or incoming wiring. The surviving events are exactly the original events of the retained switches and at their original levels. The alternative bound $(d+1)h+m-1$ follows if every original source incidence is kept.

**Autonomous dominance.** An autonomous bit has fixed lower and upper thresholds. Order two such bits $a,b$ by their lower values, $L_a\le L_b$. Common span gives $U_a\le U_b$. Whenever $x_a\ge x_b$, this inequality is invariant under all subsequent prescribed changes of drive. On a rise it could fail only if $b$ turns on while $a$ remains off. The threshold of $a$ is no higher, so it must already have turned on. A tie at its crossing would violate the strict winner hypothesis if both were still off. On a fall it could fail only if $a$ turns off while $b$ remains on, which is impossible by the reverse threshold order and the same tie reasoning. This proof applies for arbitrarily many reversals and for both negative and positive drive values.

**Witnesses for one conjunction.** Keep every bit with a nonconstant threshold, numbering at most $h$. Consider the autonomous factors of any one of the $h$ monomials. If there are none, the term needs no autonomous witness. Otherwise keep one of those factors $b$ with globally largest lower threshold. For each encoded source $i$, if some autonomous factor is initially absent, keep a factor $a_i$ of largest lower threshold among the absent ones. For drives beginning in source $i$, each initially present autonomous factor dominates $b$ throughout the trajectory. Each initially absent factor dominates $a_i$ throughout. Since $b$ and $a_i$ both belong to the product, the autonomous conjunction equals $x_b x_{a_i}$ at all times. Omit $a_i$ from this expression when no autonomous factor starts absent. If $b$ starts absent, choose $a_i=b$. Hence at most $m+1$ fixed original coordinates witness the conjunction on **all** commanded trajectories, independent of their lengths and reversals. Keeping more factors of the original term cannot spoil this relation.

Keep the union of these witnesses and at most $m-1$ extra original bits needed to distinguish the encoded baselines. The latter bound follows by keeping one bit that separates a currently indistinguishable pair, thereby increasing the number of equivalence classes of projected baselines by one or more at each step. Drop all remaining bits and substitute one for their variables in the retained threshold polynomials. At each projected original configuration, every retained threshold equals its original value because each removed autonomous group was witnessed. Empty supports fold into biases and identical terms can merge, so degree, term count and fan-in do not increase. Keeping all the original input factors instead uses at most $dh$ factors in addition to the targets and baseline separators.

To check the projected trace, an omitted event leaves the projected configuration unchanged and hence both thresholds of every retained switch unchanged. Every retained bit is stable across that omitted event by strict uniqueness and post-event stability in the original realization. At a surviving event, its two-state configurations and all relevant inequalities are reference, with the same trigger level. Between surviving events the projected thresholds are fixed, and the original states certify their stability at the corresponding values of the drive. Each reversal and baseline is still stable. Thus the projection is a realizing strict device on the same waveforms. All upper event caps survive, including an arbitrarily selected subset of measured legs.

A single global factor is insufficient over arbitrary reversal histories. For example, take two autonomous bits with $(L_a,U_a)=(-3,2)$ and $(L_b,U_b)=(-1,4)$ and baseline $(x_a,x_b)=(0,1)$. The pulse $0\to3\to-2\to0$ makes the conjunction successively $0,1,0$. Bit $b$ alone is wrong at the start and bit $a$ alone is wrong at the end. The two baseline supports $(0,1)$ and $(1,0)$ form a closed reset-to-$(1,0)$ table under this waveform. These thresholds share span five and all crossings are strict.

## Few events, without raising interaction costs

If a realizing device has per-leg cap $\beta$, retain every bit that ever switches on any commanded trajectory. There are at most $m\ell\beta$ such bits. Each remaining bit is fixed throughout every full command and therefore has the same baseline value at two logical states joined by a command arc. Its values form a Boolean profile on the $c$ weak components. Substitute any globally constant profile by that constant. From each nonconstant profile retain at most two original representatives. Every removed input of a retained threshold can be substituted by a representative of the same profile different from that target bit. If the target itself is a representative and a deleted bit in the same profile occurs in its threshold, the second representative exists. Products with repeated variables simplify using $x^2=x$.

Every retained threshold agrees at the original visited configurations, including throughout all monotone legs. No removed bit ever flipped, so strict trajectories are preserved with exactly the same events, levels and span. Distinct original codes remain distinct, because every removed bit equals either a retained representative or a constant on the prescribed trajectories. There are at most $2(2^c-2)$ frozen representatives, giving

$$
n'\le m\ell\beta+2(2^c-2).
$$

Substitution does not increase degree, term count or fan-in. If different finite caps are imposed on every leg, the sum of all those caps over sources and commands can replace $m\ell\beta$.

## Complete joint search from a degree-one witness

For a compatible table, let $N$ be the number of quotient classes and $p$ the number of adjacent drive bands. The pairwise clock compiler supplies a realizing device with at most $n_0=N+10p$ bits. Put $\beta_0=n_0$ and $h_0=n_0(n_0-1)$. A monotone leg uses at most $n_0$ flips, and the dense affine coefficient count is at most $h_0$. With such a witness, the full Pareto frontier of $(n,\beta,d,h)$ is attained on at most

$$
N_*=\max\left\{n_0,(m+2)h_0+m-1, m\ell\beta_0+2(2^c-2)\right\}
$$

switches. Indeed a nondominated point above $n_0$ cannot have $d\ge1$, $\beta\ge\beta_0$, and $h\ge h_0$ together. Otherwise the pairwise witness dominates it. If $d=0$ then $h=0$ and few-terms compression applies. In all other cases the nondominated point above $n_0$ has either $h<h_0$ or $\beta<\beta_0$, so one of the two compression bounds applies. The degenerate case where the witness itself has no terms can use $h_0=\max(1,n_0(n_0-1))$. With a single logical state the empty device suffices, and waveforms that are all constant require exactly storage for their compatible identity table.

The independent audit checks the pairwise band schedule, and the waveform replay checks it on the same signed multi-reversal quotients as the unrestricted compiler. For an incompatible table the deterministic quotient rejects before optimization. Enumerate $n\le N_*$, supports of multilinear polynomials and aligned strict trajectories, then apply the exact linear comparison test at the prescribed numerical levels in the waveform theorem. A monomial coefficient enters each threshold linearly on a fixed Boolean configuration, so imposing the supports leaves a finite rational linear feasibility problem. In this finite box $\beta\le n$, $d\le n-1$ and $h\le n(2^{n-1}-1)$ for $n>0$. Keep the feasible vectors not dominated by another. Any feasible resource vector dominates some nondominated vector, by descent on the sum of its four coordinates. Thus every upper-budget query on a subset of these four resources is decidable, including omitted upper bounds. Few-terms compression gives an independent terminating bound whenever the query has a finite term cap, even without a degree-one witness. For $h=0$ the autonomous rule replaces trace and encoding enumeration with a partition-lattice formula.

A fixed coefficient bound or reciprocity is a different restriction. Substituting frozen or autonomous inputs can merge monomials, which need not preserve such additional restrictions. The frontier here counts the four specified resources with directed arbitrary coefficients.
