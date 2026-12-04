# Finite-menu approximation thresholds

## 1. A circuit-compiler corollary with a 24-value menu

Restrict the logical circuit to gates whose nonzero input weights are +1 or -1. This includes AND, OR, NOT and constants; every ordinary fan-in-two Boolean circuit has a constant-overhead conversion to this basis. Thresholds may differ from gate to gate. The increment operation can be implemented with an O(k)-gate circuit in this basis, without weight-2 XOR gates.

For q=2, inspection of the reference physical compiler gives the following complete list of possible nonzero edge values. Its symbols retain the meanings in the reference construction:

-L_D, +20, -eps, K, +eps,
    -L_H, +A, -A, Lambda, -20,
    F, 1-a_R-F, 50-a_R-F, 49-F, -49-F,
    4-z_R-F, -F, R_C,
    R_P0/2, R_P1/2, R_Q0/2, R_Q1/2,
    -L_C, -L_M.

There are 24 entries. Coincidences or zero entries only reduce the count. Different roles use distinct edge pairs in the compiler, so summation of two roles cannot silently create extra values. Arbitrary logical fan-out reuses +/-eps; it does not create new edge values.

Bias variation is deliberately NOT bounded. All values can depend on k, circuit size and the shared logical normalization. Uniform positive field scaling and span lifting preserve the menu bound.

**Lemma 1.** Every two-command ordinary Boolean circuit has a reciprocal hysteretic implementation with O(k+G) switches and at most 24 distinct nonzero edge values. The circuit description and physical parameters have polynomial bit length for the circuits used here.

`code/boolean_bridge.py` provides the Boolean front end and a symbolic numerical reconstruction of all 24 menu entries, checked against every actual edge. This is a corollary for unit-weight circuits, not a fixed-menu claim for arbitrary real-weight threshold circuits.

## 2. The sharper count

Fix any constant K>=24, and let mu_K(T) be the minimum over devices using at most K values. For n switches there are at most

(K+1)^[n(n-1)/2]

assignments of palette labels or zero to edges. After such an assignment, every threshold is linear in only

P = n+K+3

real parameters: n biases, K menu values, span and two peaks. The same S=n2^n+3 and D=binom(S,2) comparisons suffice. Counting all sign strata and the cycle-anchored encoding gives

M_K(N) <= sum_{n=1}^N 2^n (K+1)^[n(n-1)/2]
                 * sum_{j=0}^{min(P,D)} 2^j binom(D,j)
             <= 2^{C_K N^2}

for a constant C_K. Thus uniform g on m=2^k states satisfies

Pr[mu_K(T_g)<=N] <= min(1,2^{C_K N^2-mk}).

This permits freely selected real menu values and arbitrary real biases. It is not a quantized-grid argument.

## 3. Stronger approximation obstruction

**Theorem 2.** If secure pseudorandom functions exist, then for every fixed K>=24 and fixed 0<epsilon<1/2, no randomized polynomial-time algorithm can always achieve, with success probability at least 2/3,

mu_K(T) <= v <= m^{1/2-epsilon} mu_K(T)

on explicit two-command tables with a full-cycle command.

**Proof.** Repeat Unit 2 with exponent beta=2 instead of beta=3. Lemma 1 ensures the secret-key branch has polynomial-size designs inside the SAME menu-restricted class being minimized. Choose k=ceil(a log_2 lambda), a>4(c+1)/epsilon, so its optimum is <=m^{epsilon/4}. An alleged approximation outputs <=m^{1/2-3epsilon/4}. Use threshold t=floor(m^{1/2-epsilon/2}). A random table has optimum <=t with probability at most

2^{C_K m^{1-epsilon}-mk},

which is negligible. The same polynomial-time distinguisher contradicts the assumption. QED.

Restricting a problem can sometimes make it harder or easier; the proof does not infer this theorem merely from unrestricted hardness. It proves a count and an efficient small-design branch within the restricted class itself.

## 4. An existing algorithm matches the power of m, not the exact ratio

The reference compact table compiler uses at most 18 values for q=2, hence is available for every K>=24. For k=ceil(log_2 m) its explicit bound is

U(m) = 4k+6 + min_{a=2^u<=m} [a+ceil(m/a)+4ak].

Selecting the best u is polynomial-time; constructing its device is polynomial in the full input size. For m>=1+4k,

U(m) <= 4k+7+3 sqrt(m(1+4k)) = O(sqrt(m log m)).

Every injective physical encoding needs at least ceil(log_2 m) switches. Therefore this existing compiler is a guaranteed

O(sqrt(m/log m))

approximation algorithm for mu_K on all nontrivial two-command tables.

Under Theorem 2, its exponent 1/2 cannot be improved by ANY fixed positive amount by a polynomial-time universally guaranteed algorithm. In standard asymptotic shorthand:

achievable ratio:              m^{1/2+o(1)},
    impossible guaranteed ratio:   m^{1/2-epsilon} for each fixed epsilon>0,

assuming one-way functions exist.

This identifies the best polynomial exponent of a worst-case approximation guarantee for every fixed K>=24. It does NOT fix logarithmic factors, leading constants, exact instance minima, or practical behavior on structured inputs. It is not an analogous matching approximation theorem for unrestricted edge values: there the present conditional lower exponent is 1/3, while the available explicit algorithm gives an exponent 1/2.

## 5. General principle

The two proofs instantiate the same statement. Suppose an architecture family:

1. implements ordinary Boolean circuits with polynomial physical overhead;
2. admits at most 2^{O(N^beta)} cycle-anchored two-command tables at hardware budget N.

Then ordinary PRF security excludes polynomial-time universal approximation within m^{1/beta-epsilon}. Choose the domain polynomially large in the security parameter so the short-rule branch has m^{epsilon/4} hardware, while almost all random tables exceed m^{1/beta-epsilon/2}.

This is an adaptation of classical pseudorandomness-versus-minimization reasoning. The physical architecture determines beta and whether the small-circuit implementation remains inside the same resource class.
