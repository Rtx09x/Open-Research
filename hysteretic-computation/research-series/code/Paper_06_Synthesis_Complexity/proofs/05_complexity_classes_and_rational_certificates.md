# Complexity classes and rational certificates

## 1. The decision formulation

Define HYSTERETIC-SIZE(T,N) to ask whether the complete table T has a realization using at most N switches. We consider nontrivial inputs m>=2. The input includes the full table and a binary budget N. All logical states remain distinct; this is not ordinary language-equivalent finite-automaton minimization.

The reference general compiler gives a polynomial size ceiling U(m,q), for example mq+3m+2q+2. If N>=U, a yes answer is immediate using that construction. Otherwise N is bounded by a polynomial in the full input length.

## 2. Why unrestricted real parameters do not prevent NP membership

A witness can contain:

- all m distinct binary codes;
- for each of mq source/command pairs, the ordered additions and deletions, at most N per half;
- rational biases, symmetric edge weights and peaks, with span normalized to one.

Once the codes and event orders are fixed, every operational condition is a rational linear equality or strict inequality in the numerical parameters: baseline stability, event positions, unique next winner, stable landing, strict peak and final stability, and the correct final code. The number of variables and conditions is polynomial in m,q,N. Coefficients have polynomial bit size; in the direct threshold form they are small integers.

A feasible strict rational linear system has a polynomial-bit rational witness. One way to see this is to introduce a common slack delta with 0<delta<=1 in every strict inequality and maximize delta. Splitting free variables into positive and negative parts gives an ordinary rational linear program with a finite optimum. Whenever the original system is strictly feasible, the optimum is positive. Choose a basic optimal solution; Cramer's rule and determinant bounds give polynomial bit length in the matrix description. Equalities and nonnegative slacks are included explicitly. The construction is about existence of a short witness, not an assumption that an arbitrary given real design is already short.

The verifier can instead replay the rational device directly. There are at most 2N events per pulse. All threshold sums, strict comparisons, validity tests and endpoint checks take polynomial bit time.

**Proposition.** HYSTERETIC-SIZE belongs to NP. For a fixed finite-menu version, the same conclusion requires either a polynomially bounded (in particular, unary-encoded) hardware budget or a polynomial universal hardware ceiling inside that menu class. Include edge palette labels in the witness and verify the numerical menu constraint. For two commands and at least 24 nonzero strengths, the bounded-weight Boolean circuit compiler provides such a ceiling. An unrestricted compiler ceiling alone does not justify the claim for a smaller menu.

This makes explicit the short-witness argument underlying the reference QF_LRA synthesis formulation.

## 3. Optimization with an NP oracle

The budget question is monotone: a smaller realization can be padded. Using the known polynomial ceiling U, binary search asks O(log U) NP decision queries to obtain the exact minimum count. Standard bounded-witness self-reduction then retrieves a rational design. Thus exact count is in FP^NP, and the search version has the corresponding oracle upper bound.

The witness-prefix queries here are general NP queries. This is not a claimed search-to-decision reduction using only the unaugmented HYSTERETIC-SIZE oracle.

This is a classification, not an efficient ordinary algorithm. Without the oracle, Unit 4 gives explicit finite enumeration procedures.

## 4. Status table

| Input and question | Status in the supplied research |
|---|---|
| Compact rule: attain the bare storage minimum | coNP-complete on the reference CNF family |
| Compact rule: universally fast exact optimization | would imply P=NP, by the reference reduction |
| Full explicit table: budget decision | in NP |
| Full explicit table: fast exact optimization | excluded assuming one-way functions exist, by Unit 2 |
| Full explicit table: approximation m^(1/3-epsilon), arbitrary weights | excluded under the same assumption |
| Full explicit table: approximation m^(1/2-epsilon), fixed K>=24 menu | excluded under the same assumption |
| Full explicit table: NP-hardness under ordinary reductions | NOT established here |
| Full explicit table: impossibility under only P!=NP | NOT established here |
| Full explicit table: unconditional superpolynomial or exponential lower bound | NOT established here |
| Parameterized exact synthesis | finite algorithms in Unit 4 |

The cryptographic assumption is not equivalent to P!=NP. In particular, the new explicit-table theorem must not be paraphrased as "an efficient optimizer proves P=NP." What it proves is that such an optimizer would rule out one-way functions through the indicated pseudorandom-function distinguisher.

## 5. Why an obvious NP-hardness transfer was not used

The forward compiler maps logical circuits to physical machines with a linear size overhead. The reverse compiler maps physical machines to circuits with a larger polynomial overhead. Those translations do not preserve a sharp size threshold in both directions. Therefore a generic claim that circuit minimization is hard does not automatically yield an ordinary many-one hardness reduction for the physical exact-minimum problem.

Unit 2 bypasses that gap: it directly counts small physical behaviors, handles arbitrary encodings with a cycle anchor, and translates efficiently evaluable pseudorandom functions into small physical designs. No size-preserving reverse compiler is needed.

## Mathematical scope and reproducibility and impossibility are separate tasks

Checking a proposed device for a complete table is polynomial. Proving that every smaller device fails need not have an equally short certificate. A solver timeout is no proof of impossibility. The small complete atlases in the scientific companion have exhaustive branching and exact dual certificates; that particular evidence standard must not be generalized to arbitrary solver UNSAT messages.
