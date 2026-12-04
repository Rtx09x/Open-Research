# Worst-case hardware and finite-menu resource laws

All statements below concern the strict, aligned, common-span, pairwise model. They are worst-case resource results, not exact minima for every individual transition table.

## 1. Definitions that prevent an accidental change of claim

Let W_rec(m,q) be the maximum, over all ordered q-command tables on m labeled states, of the minimum number of switches in a reciprocal realization. All codes, helper switches, graph topologies, threshold biases, coupling magnitudes, span, and ordered command heights are designable.

Let W_rec,K(m,q) add only this restriction: **at most K distinct nonzero numerical coupling strengths occur anywhere in the device**. The K values themselves are freely chosen for each device. Their magnitudes and precision are unrestricted. Every individual bias is still an unrestricted real number, degree is unrestricted, and zero edges are allowed. This is a bound on the diversity of interaction strengths, not a bound on the number of edges or on precision.

The compiler uses no more than K_q=2q+14 values, independently of m. Consequently it supplies universal upper bounds for every K>=K_q.

## 2. Why free encodings must be accounted for

Fix command 1 to be the labeled m-cycle

0 -> 1 -> ... -> m-1 -> 0.

Choose the other q-1 transition functions arbitrarily. This gives exactly

m^[m(q-1)]                                             (7)

different labeled tables, for q>=2.

For any particular physical device and a chosen baseline configuration representing logical state 0, all other logical encodings are forced by iterating command 1. Thus a device together with one initial binary configuration realizes at most one table in this family. There are at most 2^N choices of that configuration. This handles arbitrary encodings and auxiliaries; charging zero for encoding choices, or simply counting table parameters without this anchoring, would not be a valid argument.

This anchoring technique was already used in the supplied bounded-incoming-wiring proof. The new step here is the parameter-space count for dense interactions and shared interaction values.

## 3. Counting behavior through parameter-space cells

For N switches, list every lower and upper threshold at every possible environment of its N-1 other bits, the q command heights, and zero. There are at most

S = N*2^N + q + 1

named numerical quantities. Every comparison made by strict quasistatic pulse evolution is a comparison of two such quantities. In particular, this covers baseline stability, next-event selection, stable landings, peak cuts, and chronological event ordering.

If the numerical model has P continuous parameters and every named threshold is affine in them, the nonidentically-zero comparisons give at most

D = S(S-1)/2

hyperplanes in parameter space. On every open cell of their arrangement, all relevant comparisons, hence all valid return maps, are unchanged.

A strict realization uses finitely many strict guards over its finitely many source/command paths. It has an open neighborhood in its allowed parameter space. It can therefore be perturbed away from every nonidentical comparison hyperplane while keeping all implemented transitions valid. Comparisons that are identically equal are fixed structural identities; they cannot be strict operating winners and need not be included as hyperplanes. This justifies counting full-dimensional cells even when unvisited configurations have threshold ties.

The standard elementary arrangement bound is

number of cells <= sum_{j=0}^P binom(D,j) <= (P+1)D^P.   (8)

For completeness, adding one hyperplane can split only those old regions it intersects. The induced arrangement on that hyperplane has dimension at most P-1. Induction on D and P gives the binomial sum via Pascal's recurrence. The second bound follows by bounding every binomial coefficient by D^j<=D^P, with zero terms when j>D.

Any smaller valid device can be padded to N by isolated permanently off switches, without increasing its coupling palette. This lets the count bound all devices using at most N switches.

## 4. A general lower bound with arbitrary real pairwise interactions

For reciprocal interactions the number of free continuous parameters is

P_full = N + N(N-1)/2 + q + 1
           = N(N+1)/2 + q + 1.

The parameters are N biases, all undirected edge weights, q peaks and one span. Multiplying (8) by the encoding factor gives the necessary condition for universality at size N:

m^[m(q-1)] <= 2^N (P_full+1) D^P_full.                  (9)

Independently, universal ordered q-command computation requires N>=q. To see this, use a row whose outputs alternate between two distinct logical states at all q stages, starting from f_0=id. Each output change requires a new physical addition on the common rising path between those peaks; an aligned rising path has at most N additions. Storage also requires N>=ceil(log2 m).

For N>=q>=2, log2 S=O(N) and P_full=O(N^2), so (9) implies

W_rec(m,q) = Omega( [m(q-1) log2 m]^(1/3) ).            (10)

Together with storage and command-stage constraints,

W_rec(m,q) = Omega(max{ q, log m, (mq log m)^(1/3) }), q>=2.

The same cube-root order holds for arbitrary directed pairwise systems, with N(N-1) edge parameters instead. This is an all-architectures counting obstruction; it does not assume the compact compiler, a particular state code, bounded degree, fixed precision, or one-hot memory.

In particular, for two commands, worst-case pairwise hardware cannot be merely logarithmic in the number of states. The richer unrestricted threshold-function model in the scientific companion is a different resource model and is not contradicted.

## 5. Interaction diversity produces a sharper law

For a fixed assignment of K palette labels or zero to undirected edges, the continuous parameters are only

P = N + K + q + 1.

There are at most (K+1)^[N(N-1)/2] such assignments. Palette values may be freely chosen; that freedom is already included in the K parameters. Applying the same arrangement argument yields

m^[m(q-1)]
       <= 2^N (K+1)^[N(N-1)/2] (P+1) D^P.                (11)

Equivalently, with T=m(q-1)log2 m,

T <= N + [N(N-1)/2] log2(K+1)
           + log2(P+1) + P log2 D.                        (12)

This is a joint worst-case resource restriction connecting hardware count, alphabet size, and the number of distinct interaction strengths. It includes arbitrary graph topology and arbitrary real bias precision.

For fixed K and q, the right side is O_K,q(N^2). Hence

W_rec,K(m,q) = Omega_K,q(sqrt(m log m)), q>=2.         (13)

### Matching construction

From the previous proof, with k=ceil(log2 m),

W_rec,K(m,q) <= 4k+2q+2 + min_{a=2^u<=m}
                      [ a + ceil(m/a) + 2aqk ],          (14)

provided K>=2q+14. Let c0=1+2qk. When m>=c0, choose a power of two with

(1/2)sqrt(m/c0) < a <= sqrt(m/c0).

Then a*c0 + ceil(m/a) <= 3sqrt(m*c0)+1, and therefore

W_rec,K(m,q) <= 4k+2q+3+3sqrt(m(1+2qk)).              (15)

For every fixed q>=2 and every fixed K>=2q+14, (13)-(15) prove

W_rec,K(m,q) = Theta_K,q(sqrt(m log m)).              (16)

This is a matching **worst-case growth theorem**. Every table has a realization at that order; some tables require at least that order. It is not an exact numerical minimum formula for each table and does not determine the leading constant.

For two commands, a palette of at most 18 nonzero strengths suffices for the upper bound. The lower bound permits those 18 values, all biases, the span, and both command heights to be real numbers of arbitrary precision. Thus (16) is not achieved by silently quantizing the model or restricting encodings.

### What happens without the palette condition?

The result is the honest gap

Omega((m log m)^(1/3)) <= W_rec(m,q)
                            <= O_q(sqrt(m log m))

for every fixed q>=2. Allowing every edge its own arbitrary strength enlarges the design class, so the finite-palette lower bound must not be applied to that class. Closing this exponent gap is unresolved here.

## 6. Larger command alphabets and finite descriptions

The alternative row-bit compiler gives

W_rec(m,q) <= 2mk+4k+2q+2
                  + min_{a=2^u<=m}[a+ceil(m/a)].          (17)

In particular, if q dominates m log m, this is O(q), matching the elementary Omega(q) stage lower bound in that regime. The interaction palette allowed by this construction then grows with q; this is not an extension of the fixed-K theorem to growing q.

If each scalar parameter is instead chosen from an at-most-2^b-element set, a separate direct counting bound is available:

m(q-1)log2 m <= N + [N(N-1)/2]log2(K+1)
                         + b(N+K+q+1).                  (18)

For unrestricted separately quantized edge weights, omit the palette assignments and replace the last parameter count by N(N+1)/2+q+1. This connects physical hardware with finite numerical descriptions. It is a resource-capacity bound, not a proof that minimum synthesis is computationally hard.

## 7. Exact minimum search: what actually improves

The compact size ceiling replaces the larger ceiling in the existing terminating search for the true minimum. Bias/edge/height fitting for a fixed candidate trace remains strict linear feasibility. The compiler supplies a polynomial-time working design and hence a better upper endpoint for exact minimization.

Neither the construction nor the counting lower bounds make the unrestricted exact optimizer polynomial-time. No NP-hardness claim is deduced from a restricted subproblem. The hardness or efficient-solvability classification of the unrestricted minimum problem remains open.

The distinction is deliberate: (16) resolves a broad worst-case minimal-resource law, while exact instance optimization remains a different question.
