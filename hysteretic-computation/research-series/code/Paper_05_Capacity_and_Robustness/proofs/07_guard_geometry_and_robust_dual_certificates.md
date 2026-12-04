# Guard geometry and robust dual certificates

## Synthesis as coupled discrete and continuous problems

A physical realization combines a state encoding, admissible transition paths, and numerical interaction parameters. Exact synthesis must account for all three choices; solving the parameter inequalities alone does not optimize the state encoding or architecture.

## 2. Three coupled layers

### Logical layer

The task is a finite set X with transformations f_s. Its command compositions, invariant equivalence relations, transient depths and periodic components constrain every realization. An external minimum state count is not the same as the physical switch count: the task's states are stipulated distinct unless the specification explicitly permits quotienting them.

### Representation and causal layer

Choose a fixed injective code c:X->{0,1}^N, the transient paths between codes, and the allowed dependency graph. A physical bit is a Boolean profile on the visited states. These profiles must separate required states and permit one-bit edges in the prescribed directions. The upstream-subsystem congruences and causal-depth theorems restrict which profile families are possible before any numerical thresholds are chosen.

The new modular cover theorem solves this layer exactly for disconnected bounded-size physical factors, by reducing the global code choice to separating profiles. General coupled architectures are not a product of independent factors and require more than that cover.

### Parameter layer

For a fixed code, support, architecture, and finite trace family, write every strict guard in physical field units:

g_r(theta)=a_r^T theta-b_r >0.

These include initial/end stability, event ordering, uniqueness, positive span and stable landings. Allowed pairwise or higher-order interactions select feature columns of A; reciprocal conditions tie columns; numerical input heights and span prescriptions enter fixed terms or equalities. Resource bounds constrain theta and its support.

The resulting feasibility problem is convex/linear for the stated additive affine parameter models. Choosing the right code, transient states, dependency graph and features is the remaining combinatorial part. Conflating these two parts is what makes a good parameter solver sound like a complete efficient minimum-hardware solver.

## 3. Robustness is a distance-to-failure problem on a fixed branch

Suppose additive uncertainty delta lies in a specified compact convex set U and guard r changes by c_r^T delta. Then strict validity for every delta is exactly

a_r^T theta-b_r > h_U(-c_r),

where h_U(z)=max_{delta in U} z^T delta is the support function.

For a box |delta_j|<=rho_j this is the box-error condition sum_j |c_rj|rho_j. For a centered ellipsoid delta=Lz, ||z||_2<=1, it is ||L^T c_r||_2. Correlations matter through U; they should not be silently replaced by independence or cancellation.

This fixed-trace result is standard robust convex optimization specialized to the physical guards, not a new robustness principle. For a connected uncertainty set with strict deterministic operation at every realization, a fixed finite input family cannot change its trace without crossing a forbidden tie/endpoint/landing boundary. That is the reason this branch formulation is useful. Disconnected uncertainty sets or permitted simultaneous events require separate treatment.

## 4. An exact design-versus-obstruction dual

Let Theta be a compact convex allowed parameter set for one fixed branch, and set d_r=b_r+h_U(-c_r). The best common guard margin is

Gamma = max_{theta in Theta} min_r (a_r^T theta-d_r).

Using a probability vector lambda over the guard rows and the finite-dimensional minimax theorem,

Gamma = min_{lambda>=0, sum lambda=1}
              [h_Theta(A^T lambda)-lambda^T d].

This follows by writing the minimum of finitely many numbers as their minimum convex combination, then interchanging max/min for the continuous bilinear objective over compact convex sets.

For Theta={theta:||theta||<=B},

Gamma = min_lambda [B ||A^T lambda||_* - lambda^T d].

Gamma>0 is equivalent to a strictly feasible robust design in that fixed branch. If Gamma<=0, the minimizing weights expose a combination of physical requirements that cannot all be satisfied within the parameter budget. The norm and guard-row scaling must be explicitly fixed; a numerical margin is not invariant under arbitrary rescaling of individual inequalities.

Without bounds or uncertainty, the homogeneous strict alternative reduces to the strict theorem of alternatives: A theta>0 is infeasible iff some nonzero lambda>=0 has A^T lambda=0. The reciprocal-pair certificate in the scientific companion is a concrete application, not a rediscovery of this alternative.

## 5. Feature support as an obstruction-hitting problem

For a homogeneous fixed branch let some columns be always available (e.g. permitted biases) and let the others be optional interaction features. For every nonzero lambda>=0 annihilating the mandatory columns, define

W_lambda={optional columns j : a_j^T lambda != 0}.

A selected support J is feasible **if and only if** it intersects every W_lambda. Otherwise lambda is an exact positive contradiction on the chosen columns. Conversely infeasibility of the chosen columns supplies just such a lambda by the strict alternative.

This is an exact obstruction-hitting characterization for a **fixed representation and trace family**. The witness family may be enormous and is described implicitly. It does not prove the unrestricted physical minimization problem NP-hard, and does not make the outer encoding search disappear.

It does explain resource substitution precisely at this level:

- adding an interaction feature can destroy a previous contradiction;
- tying reciprocal coefficients can create new contradictions;
- limiting incoming links constrains which obstruction-hitting column sets can be selected;
- widening uncertainty or reducing coefficient bounds can make the robust dual nonpositive;
- adding hardware changes the code/trace/feature space, not merely the value of one continuous parameter.

## 6. Useful connections, and forbidden shortcuts

**Automata cascades.** Reset/permutation decompositions explain why upstream blocks and feedback blocks should be separated. They yield the depth and periodicity arguments in the scientific companion. But an abstract cascade may use input-dependent control and state duplications that have not been realized by the required scalar pulses. No automatic physical compiler is assumed.

**Region-based net synthesis.** A bit profile is analogous to a region separating states; the state-profile formulation uses this separation condition. Petri-net state/event separation and its hardness results motivate methods. They do not establish equivalence to this physical synthesis problem, whose input paths, hidden transients, threshold features and strict dynamics differ. An explicit cost-preserving reduction is required to import hardness.

**Potential systems.** An energy-like decreasing quantity supplies architecture-wide impossibility. The weighted certificate enlarges the cases detectable this way. The failure of a particular potential ansatz is not proof of universality.

**Robust optimization.** Support functions unify several uncertainty models on a fixed trace. They do not model temperature, finite switching delay or arbitrary noise without additional physical dynamics.

## Scope

The dual characterization is exact for a fixed representation, trace family, parameter budget, and uncertainty set. Optimizing over representations and traces remains a discrete synthesis problem. Failure of a selected construction is not an impossibility theorem for all architectures.
