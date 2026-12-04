# Unrestricted size, numerical precision, and robust capacity

## 1. Classical threshold-circuit input

Horne and Hush, *Bounds on the Complexity of Recurrent Neural Network Implementations of Finite State Machines*, NeurIPS proceedings paper, printed pp.359–366, state on printed p.362 their Lemma 1 attributed to Lupanov (1973): an arbitrary Boolean map with x inputs and y outputs has a feedforward threshold network of size

O( sqrt[y 2^x / (x-log_2 y)] )

in the regime where the denominator is positive. Their Theorem 1 already derives a square-root-in-state-count upper bound for a different recurrent-network architecture. The threshold-circuit synthesis theorem is used as a cited mathematical input.

Source: https://papers.neurips.cc/paper_files/paper/1993/file/afda332245e2af431fb7b672a68b659d-Paper.pdf

Lupanov reference as given there: O. B. Lupanov, *The synthesis of circuits from threshold elements*, Problemy Kibernetiki 26, 109–140 (1973).

This source's matching square-root LOWER bound assumes an optimally encoded feedback register. It is not a lower bound for our unrestricted physical encodings. We explicitly do not transfer it.

## 2. New physical corollary of the circuit bridge

For an m-state q-command table choose k=ceil(log_2 m), extend it arbitrarily to a closed map on all 2^k bit strings, and regard the q next-state maps as one k-input, qk-output Boolean function. For every FIXED q and sufficiently large k, k-log_2(qk)>=k/2. The classical theorem gives

G = O_q(sqrt(m)).

Integer representations may be used for its gates, since each finite Boolean threshold classification has a rational strict separator. Apply Paper 4, Technical Supplement, Unit 8 to obtain

N <= 8k + 4G + 2qk + 2q + 5 = O_q(sqrt(m)).

The finite number of small k values is absorbed into the constant.

**Corollary 2.1.** Every m-state table with a fixed number q of commands has a strict, pairwise-reciprocal, common-span hysteretic realization with O_q(sqrt(m)) switches and O_q(sqrt(m)) flips per command, at freely designed command heights, using unrestricted signed rational interaction strengths.

This improves the companion construction's O_q(sqrt(m log m)) sufficient-size bound by a square-root logarithmic factor in the guaranteed growth rate. It does not establish a finite numeric constant smaller than the table compiler on every table. The code implements the constant-overhead physical bridge and simple/structured circuit front ends; it does NOT implement Lupanov's size-optimal arbitrary-truth-table synthesis algorithm. The corollary is a theorem-level consequence of the cited circuit result, not a measured universal compression ratio.

The existing lower count for fixed q>=2 still gives

Omega_q((m log m)^(1/3)) <= worst-case N_min <= O_q(sqrt(m)).

The unrestricted exponents do not match. Nothing here proves that square-root size is the true unrestricted minimum.

## 3. A self-contained finite-choice coupling bound

Let q>=2 and N be fixed. Suppose each undirected edge weight is chosen from a prescribed set of L possible numerical values, including zero if absence is permitted. Biases, Delta, and command peaks remain arbitrary real numbers, separately chosen for each design. Encodings and counted helpers are unrestricted.

Set

E=N(N-1)/2
    P0=N+q+1
    S=N 2^N + q+1
    D=S(S-1)/2.

There are at most L^E coupling assignments. For each assignment the named upper/lower thresholds at all environments, the peaks, and zero are affine functions of P0 remaining variables. Pairwise equality defines at most D affine hyperplanes. The number of full-dimensional cells is at most

sum_{i=0}^{P0} binom(D,i) <= (P0+1) D^P0.

Within a cell all threshold/endpoint comparisons are fixed, so every strict aligned return map is fixed. Unvisited degeneracies need not be counted separately: any valid finite implementation has an open neighborhood in these P0 variables preserving all of its finitely many strict operational inequalities, hence admits a generic representative with the SAME fixed edge assignment. Identically equal affine forms can simply be omitted.

Consider the family where command zero is the prescribed labeled m-cycle 0->1->...->m-1->0, while the other q-1 command maps are arbitrary. There are exactly m^[m(q-1)] such tables. Once a physical return map and the physical code of logical state zero are specified, that fixed cycle determines the entire encoding. Thus one physical behavior can represent at most 2^N members of this labeled family. Arbitrary encoding does not cost 2^(Nm) in this argument.

**Theorem 3.1.** A necessary condition for size-N universality over this family is

m^[m(q-1)] <= 2^N L^E (P0+1) D^P0.

Equivalently, with b=log_2 L,

m(q-1)log_2 m <= N + E b + log_2(P0+1) + P0 log_2 D.  (1)

A family permitting fewer than N switches can be padded by stable, permanently off zero-coupled switches when zero belongs to the choice set. Alternatively sum the counts over n<=N; this changes no asymptotic statement.

For fixed q, log D=O(N) and P0=O(N). Consequently

N^2(b+1) = Omega_q(m log m),
    N = Omega_q(sqrt[m log m/(b+1)]).

This is a worst-case necessary condition, not a lower bound on every easy table. It assumes a common prescribed finite choice set; the adaptive finite-menu theorem separately handles adaptively chosen menu values. Equation (1) is stronger in a different direction: it allows arbitrary precision in every bias and still exposes the cost of limiting independently selectable edge values.

## 4. From bounded fabrication uncertainty to a precision lower bound

Suppose |W_ij|<=R, and the device is guaranteed to keep the same strict encoded transitions under ALL independent symmetric edge perturbations of magnitude <=epsilon, including edges intended to be zero. Biases, span, and peaks can remain exact and unrestricted. Assume R and epsilon are shared resource limits for the class.

Round each W_ij to a fixed grid of spacing epsilon covering [-R,R], allowing its last grid point to exceed R by less than epsilon. The nearest grid point is at distance at most epsilon/2. Robustness ensures that this rounded device implements exactly the same table with the same encoding. Its grid has

L = ceil(2R/epsilon)+1

values. The rounded matrix remains symmetric. Even if an endpoint lies just outside [-R,R], it is within the permitted perturbation box, which is all the argument needs.

Apply Theorem 3.1 to these rounded devices.

**Theorem 4.1.** Under the robustness assumption above, universality requires (1) with L=ceil(2R/epsilon)+1. In particular, for fixed q,

N^2 [1+log_2(1+R/epsilon)] = Omega_q(m log m).

Thus a universal family with N<=C sqrt(m) must, for sufficiently large m, allow log_2(1+R/epsilon)=Omega_{q,C}(log m), or equivalently polynomially growing range-to-error ratio. Fixed relative coupling precision does not support universal square-root hardware growth.

This does not contradict small logarithmic-size counters: such counters are a structured subset, not a family covering every table. It also does not prove that the bound is sufficient, optimal at every precision, or applicable to stochastic errors without a worst-case tolerance guarantee.

## 5. Compact rules can have exponentially many states

For k-bit increment modulo 2^k, let c_j be the AND of the j least significant bits. c_1 is the input bit x_0; c_j for j=2,...,k uses k-1 threshold gates. Use y_0=1-x_0, one gate, and for j=1,...,k-1 use

y_j = 1 iff x_j+c_j-2c_{j+1} >= 1.

Since c_{j+1}=x_j c_j, this is the required XOR/carry behavior and uses k-1 more gates. One constant-zero gate supplies every output of the reset command. Total G=2k gates, q=2. Paper 4, Technical Supplement, Unit 8 gives

N = 20k+9.

For k=32 this is a 649-switch device with 2^32=4,294,967,296 logical states and two commands: increment and reset. It is NOT a 649-switch implementation of every arbitrary table of that size. The constructor never expands the full logical table. The provided 32-bit witness is checked on sampled transitions, while the algebra and compiler proof establish all states.

Every injective encoding of 2^k states needs at least k binary switches. In this positive-pulse model one can sharpen this to k+1 for a nontrivial full cycle: if all 2^N configurations were used, the all-ones code would be included. Whenever it is baseline-stable, it cannot change under any positive up-and-back pulse: there is no off switch to add and its fixed lower thresholds are negative. It is therefore a fixed point, contradicting membership in a nontrivial full cycle.

Consequently this counter/reset family has

k+1 <= N_min <= 20k+9 < 20(k+1).

This is an explicit constant-factor guarantee and an exact Theta(log m) growth law for this family, not an exact switch count and not a claim to have invented compact counters. More generally, any fixed-q family with G=O(k) circuits receives an O(log m) reciprocal realization through the bridge.

## 6. What has not been proved

- No matching unrestricted lower bound or cube-root upper construction.
- No exact worst-case constants and no exact minimum for every table.
- No claim that an arbitrary real coupling supplies freely readable unlimited information.
- No fixed-precision, fixed-palette, sparse, or prescribed-height version of the square-root compiler.
- No implementation of the classical size-optimal truth-table front end.
- No transfer of a restricted neural-network lower bound to arbitrary hysteretic encodings.

The new connection is a physical compiler that permits established Boolean-circuit results to be used without replacing the reciprocal scalar-pulse dynamics by an external clocked directed network.
