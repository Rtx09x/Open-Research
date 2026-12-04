# Bounded time-varying parameter displacements

## 1. Scope

Static fabrication errors are controlled by robust guard inequalities. Here the guarantee is extended to **time-varying**, adversarially coordinated parameter displacements and applied to the reciprocal unary construction.

The field is still a quasistatic monotone rise and fall. Switching occurs at threshold crossing without an unmodeled finite response delay. Errors may be piecewise continuous in time, with jumps; their evolution must admit a well-defined event process. They need not be random, independent, slowly varying, or fixed during a command. This is not a theorem about arbitrary unbounded thermal noise, fatigue, inertia, switching latency, noisy nonmonotone drive waveforms, or every possible physical material.

A construction can remain correct in this error model without being optimal in tolerance. The bounds below are sufficient; they do not solve the general robustness-optimization problem.

## 2. General trace-tube lemma

Take a finite nominal strict aligned operating trace. Suppose a number `gamma>0` lower-bounds all of its:

* baseline and endpoint stability gaps;
* consecutive event-field gaps;
* separation of each chosen event from all same-direction competitors;
* post-event stability gaps for every bit;
* distances between events and the relevant leg endpoints.

At every configuration visited by the nominal trace, suppose the actual lower and upper threshold of every bit stays within `eta` of its nominal value, at every time. The error may change immediately after a switch and may be correlated across all bits.

If

\[
\boxed{2\eta<\gamma,}
\]

then the actual event process follows the **same bit sequence and the same directions**, with each event occurring in the field interval of radius `eta` around its nominal event field. Every landing state remains stable, no reverse flip or extra avalanche occurs, and the final encoded state is unchanged.

### Proof

Start at the nominal initial configuration. Its stability gaps remain positive, because an adverse threshold displacement costs at most `eta`.

Assume the actual path has followed the nominal path through the previous event. Consider the next nominal rising event at field `h_k` and bit `i`. No error can make bit `i` cross earlier than `h_k-eta`, and by crossing `h_k+eta` it must be enabled. Every other empty bit has nominal upper threshold at least `h_k+gamma`, hence actual upper threshold at least `h_k+gamma-eta>h_k+eta`. Thus none can preempt it. The old occupied bits remain stable: increasing field strengthens their occupied-state inequality, and any state-dependent errors are already covered by the uniform bound.

Immediately after `i` flips, the actual field differs from the nominal event field by at most `eta`. The threshold error at the new configuration costs at most a further `eta`. Every nominal landing-state gap therefore remains at least `gamma-2eta>0`. This argument covers even a jump in the perturbations at the flip. In particular, the selected bit cannot immediately reverse and no other bit can avalanche.

Consecutive event windows are disjoint because their nominal spacing is at least `gamma>2eta`. The same argument, with upper/lower and min/max interchanged, handles a falling event. Events cannot cross an endpoint, and no extra event can be created after the last scheduled event, because endpoint and last-event gaps remain positive. Induction proves the whole trace.

Threshold equality at a trigger uses the usual quasistatic crossing convention. Strict positivity is required for all nontrigger guards and all landing states; the positive tube separation makes the result independent of an infinitesimal crossing convention.

The proof is an all-error guarantee. It does not infer temporal robustness from Monte Carlo testing.

## 3. Application to the universal reciprocal unary compiler

The construction for `H>Delta` has nominal margin

\[
\gamma=d=\min\{\Delta/2,(H-\Delta)/8\}
\]

and no more than five occupied bits anywhere on its operating paths.

Allow the actual parameters to be

\[
\widetilde a_i(t)=a_i+e_i(t),\qquad
\widetilde W_{ij}(t)=W_{ij}+e_{ij}(t),\qquad
\widetilde\Delta_i(t)=\Delta+e_{\Delta,i}(t),
\]

where every individual error has absolute value at most `rho`. The errors on nominally **absent** edges are included. There is still no self-interaction term. Reciprocity may be preserved by requiring `e_ij=e_ji`; the correctness bound itself also permits small asymmetric perturbations. Individual span perturbations are allowed even though the nominal device has one common span.

At a visited state with at most five occupied bits,

\[
|\widetilde\ell_i-\ell_i|\le \rho+5\rho=6\rho,
\]

and

\[
|\widetilde u_i-u_i|\le7\rho.
\]

Thus `eta=7rho` is valid. In particular, the easy conservative condition

\[
\boxed{\rho<d/16}
\]

implies `2eta=14rho<d`, so every transition remains correct for all time-varying errors in this box.

This uniform guarantee does **not deteriorate with the number of logical states**. Although the wiring is dense, only five occupied switches can contribute row-wise coupling error at a time. The many off switches still need protection, but the nominal margin is uniform over all of them. The guarantee simultaneously covers all rows and all transitions; no union-bound probability argument is used.

With `Delta=8,H=16`, all coefficients are signed ten-bit integers, the nominal margin is one, and any per-parameter error magnitude strictly below `1/16` satisfies this conservative guarantee. With `Delta=1,H=2`, the equivalent error bound is `rho<1/128`.

The error model is expressed in the stated `0/1` threshold coordinates. In a physical `-1/+1` spin representation, changing coordinates can turn coupling errors into additional bias errors. Those induced bias errors must also obey the stated bound. Constant occupancy does not automatically control unmodeled forces exerted by nominally off physical components.

A bounded error in the achieved **peak value**, while each leg remains monotone and the baseline is fixed, is also tolerated by reserving its magnitude from the endpoint margin. For example, peak error at most `rho` fits inside the same conservative `rho<d/16` choice: threshold and peak errors cost at most `8rho<d`. This does not license an arbitrarily noisy drive path.

## 4. Bias-only errors and the natural robustness scale

If only biases vary, with `|e_i(t)|<=epsilon`, both thresholds move by at most `epsilon`. The same proof gives the sufficient condition

\[
\epsilon<d/2
=\min\{\Delta/4,(H-\Delta)/16\}.
\]

There are two distinct necessary scales for universal operation with adversarial bias jumps and strict post-event stability.

### 4.1 An individual hysteresis gap must absorb a bias jump

Take an upward flip made with bias error `-epsilon`. Immediately afterward, an adversary may change that bit's bias error to `+epsilon`. No other bit needs to change. At the trigger, the new occupied-state gap is `Delta-2epsilon`. If this is nonpositive, strict stable landing cannot be guaranteed; when negative, the bit is immediately driven back down. Thus any nontrivial strict trace robust to this jump adversary requires

\[
\Delta>2\epsilon.
\]

This is specifically a **dynamic-error** obstruction and is not asserted for a permanently fixed bias offset.

### 4.2 A recurrent machine needs room inside the pulse range

The supplied static-bias analysis already gives the necessary recurrence condition

\[
H>\Delta+2\epsilon.
\]

For completeness, in a strict robust connected bias box, the selected trace cannot change without a tie, endpoint event, or loss of strict stability. Varying the selected bit's own bias by `+/-epsilon` therefore requires every nominal event field to lie strictly inside `(epsilon,H-epsilon)`. The potential proof in the classification note then shows that every flip strictly decreases the midpoint potential when `H<=Delta+2epsilon`, excluding a nontrivial logical cycle. A dynamic guarantee includes this static subcase.

Consequently, universal unary operation against the stated bias-jump adversary requires

\[
\epsilon<\tfrac12\min\{\Delta,H-\Delta\},
\]

while the explicit compiler works for

\[
\epsilon<\min\{\Delta/4,(H-\Delta)/16\}.
\]

These bounds identify the same scaling in the smaller of the intrinsic span and the excess pulse amplitude, within a constant factor of at most eight. The exact optimal constant is not established. The necessity at equality depends on the strict stable-landing convention, which is part of the model here.

## 5. Settling-only machines below the boundary

For the acyclic compiler at `H<=Delta`, the nominal margin is at least `H/8` and at most three bits are occupied. With simultaneous bias, edge, and individual-span errors bounded by `rho`, upper-threshold displacement is at most `5rho`. Thus

\[
\rho<H/80
\]

is a sufficient all-size dynamic-error guarantee for this compiler. Its parameter **magnitudes** grow with transient depth, so this absolute-error statement should not be mistaken for a constant relative-precision or constant-dynamic-range result.

## 6. What this adds, and what remains open

The extension covers bounded time-varying offsets, bounded coupling drift, parasitic couplings on nominally missing edges, and arbitrary correlations within the error box, under quasistatic instantaneous switching. The 60 perturbed-device tests provide additional checks of the implementation; they are static corner-sign stress tests, not proof of the time-varying theorem.

Still unresolved are optimal tolerance for every machine, noise with unbounded support, failure probabilities over a lifetime, temperature-dependent rates, finite switching speeds and races, realistic driving bandwidth, inertial effects, fatigue, fabrication constraints on realizable couplings, and a general physically validated material implementation.
