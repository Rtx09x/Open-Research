# Temporary configurations and a storage obstruction

## 1. A multi-command peak-workspace lower bound

Let f_s:X->X be the commands, |X|=m. Define

U = union_s (image(f_s) \ Fix(f_s)).

**Theorem 1.** Every such N-switch implementation satisfies

2^N >= m + |U|,
    N >= ceil(log_2(m+|U|)).

**Proof.** Fix y in image(f_s) that is not fixed by f_s, and choose x with f_s(x)=y. Consider the pulse from the code of x.

If the pulse has no descending deletion, its peak is the code of y. That configuration is stable at both 0 and H_s. Thresholds do not change while its configuration is unchanged, and stability inequalities are affine in the scalar field; it therefore stays unchanged throughout a repeated pulse. This would give f_s(y)=y, a contradiction. Thus at least one deletion occurs.

Let P be the peak. Its first deletion occurs at a strictly positive lower threshold, so P is not baseline-stable. It cannot equal any required logical code, all of which must be baseline-stable.

Finally a peak P cannot serve two distinct target codes, even if obtained under different commands. If P is peak-stable at heights H and H', then while descending from the larger height to the smaller there is no event: all occupied lower thresholds are below both heights, and aligned descent does not add switches. From the smaller height onward the configuration and deterministic dynamics coincide. The final code is therefore the same.

Choosing one peak for each y in U gives |U| distinct noncode configurations in addition to m logical codes. Count the binary configurations. QED.

This extends the project's existing peak-counting arguments; it is not a claim to have invented transient-state counting. It does not apply unchanged to reversing avalanches, negative-first commands, or time-dependent parameters.

## 2. Saturated memory cannot perform a nonidentity permutation

For a permutation f on m=2^k states, image(f)=X. If f is nonidentity, U contains all its nonfixed states and is nonempty. Theorem 1 gives N>=k+1, irrespective of how freely the logical states are encoded.

An equivalent full-cube explanation is useful. If exactly k switches hold all 2^k distinct states, every binary configuration must be baseline-stable. For every environment of every switch this forces ell_i<0<ell_i+Delta. No positive-pulse descent can then delete a switch. Every return map is inflationary in physical bit inclusion. An inflationary permutation of a finite Boolean cube is necessarily identity.

This is stronger than invoking the absorbing all-ones state alone: a nonidentity permutation may have fixed points that an arbitrary encoding could place at all ones. The peak/full-cube argument handles that freedom.

## 3. Compact specification: an exact complexity barrier

Let phi be a CNF formula on n>=1 Boolean variables. Define a task on ALL 2^(n+1) states (x,b) by

F_phi(x,b) = (x, b XOR phi(x)).

The input is the formula/circuit, not an expanded exponential-size transition table. Every state is required distinctly, not merely the states reachable from one designated starting state. This is not language-equivalent DFA minimization and does not permit merging indistinguishable states.

F_phi is always an involutive permutation. If phi is unsatisfiable it is identity. Its exact physical minimum is then n+1: the storage bound is attained by independent switches with lower threshold -1, common span 2, and a command height strictly between 0 and 1.

If phi is satisfiable, F_phi exchanges at least one pair of states. Theorem 1 gives minimum at least n+2 for ANY encoding, wiring, helper scheme, or choice of parameters in the specified model. More precisely, |U|=2 times the number of satisfying assignments.

**Theorem 2.** On this compact-input family, deciding whether the task fits its storage minimum n+1 is equivalent to CNF-UNSAT. The restricted decision language is coNP-complete. General compact-description exact minimization is therefore coNP-hard; a polynomial-time exact optimizer would imply P=NP.

The standard SAT/UNSAT complexity fact is external classical mathematics, ultimately dependent on Cook's theorem; the physical reduction and its free-encoding lower bound are given above. This is not a proof that P differs from NP.

The reduction also produces polynomial-size existing physical implementations: implement each CNF clause with a threshold gate, conjoin the clauses, and implement XOR using an AND intermediate and a final threshold. Apply the reference polynomial-time forward compiler. Hence supplying a working device together with its compact logical-state specification does not remove this hardness.

### Approximation consequence

A fully polynomial-time approximation scheme for this compact minimization problem would also imply P=NP. Request relative error epsilon=1/(2(n+1)). If phi is unsatisfiable the guaranteed returned feasible cost is below n+2; if satisfiable any feasible cost is at least n+2. The required inverse accuracy is only linear in n. This excludes an FPTAS under P!=NP, not all constant-factor approximations or all useful heuristics.

### The crucial non-consequence

Expanding F_phi into an explicit transition table takes exponential size in the formula input. Therefore this reduction DOES NOT prove hardness of minimization when the input is already an explicit table. That frontier remains open in this work. It also does not prove hardness for every individual structured computation.

## 4. Verifying compact specifications

Given a rational device, a polynomially evaluable canonical code map, and a compact requested transition circuit, a counterexample consists of a logical state and a command. The code, desired output, and actual strict pulse can be evaluated in polynomial time: there are at most 2N events and exact rational arithmetic has polynomial bit cost.

Thus the universal correctness problem lies in coNP. For hardness, supply the forward-compiled device for F_phi but ask whether it implements identity on every required state. All those physical trajectories are promised valid by the forward theorem. The answer is yes exactly when phi is unsatisfiable. Universal verification of this compactly specified family is consequently coNP-complete, even with that validity promise.

This result does not say that a constructive all-size proof is computationally inaccessible. It says there is no general polynomial-time decision procedure for all such compact inputs unless P=NP.

## 5. Computational checks and scope

`code/families.py` implements the formula-to-threshold-circuit reduction and the peak lower bound. `code/run_tests.py` enumerates small formula assignments, verifies the involution and workspace counts, and exercises actual forward-compiled devices. `code/check_workspace.py` checks peaks on closed valid-state subsets of small devices and designated compiled tasks.

Finite checks are implementation tests. The reduction, minimum gap, and all-size lower bound rely on the proofs above.

## External dependency and additional scope guard

The classical complexity dependency is Stephen A. Cook, “The complexity of theorem-proving procedures,” STOC 1971, pp. 151–158, DOI 10.1145/800157.805047. Primary bibliographic record: https://dl.acm.org/doi/10.1145/800157.805047 . the scientific companion does not reproduce Cook's theorem.

The identity witness at the exact storage minimum uses a pulse below the common span. Therefore the physical reduction assumes free command heights (or an amplitude cap permitting both that identity witness and the compiled nontrivial devices). It is not a hardness proof for a separately imposed fixed pulse height above the span. When minimizing an existing device, redesigning heights is allowed, as in the model stated at the beginning.
