# Weighted reciprocity and recurrence obstructions

## Reference-field potentials and weighted extensions

The reference-field potential gives a reference-field potential obstruction for symmetric W, and a sufficient obstruction for W=S+A using the unweighted row sums of its antisymmetric part. It already treats whole sequences of commands and enabled reversing flips. The weighted formulation below generalizes that obstruction.

This note makes the positive row weighting explicit. It identifies a larger potential-bearing class, gives an exact test for it, and improves the certificate when apparent nonreciprocity can be removed or reduced by weighting. This is a mathematical threshold-model result, not a claim that every mechanically reciprocal system has symmetric or symmetrizable effective thresholds.

## 1. Positive diagonal symmetrization

Suppose d_i>0 and

d_i W_ij = d_j W_ji  for every i,j.

Define D=diag(d), so DW is symmetric. At a reference field h_c set

V(x) = sum_i d_i(a_i+Delta/2-h_c)x_i
           + sum_{i<j} d_i W_ij x_i x_j.

For a flip of bit i in direction xi=+1 (up) or -1 (down), direct subtraction gives

change V = d_i xi (l_i(x)+Delta/2-h_c).

The no-self-coupling condition makes l_i the same before and after its own flip.

Let every applied field lie in an interval of width R centered at h_c. For an enabled up flip, l_i+Delta<=h; for an enabled down flip, l_i>=h. In either case

change V <= d_i (R-Delta)/2.

Thus R<Delta forbids every nonempty closed flip trajectory. At R=Delta the same conclusion holds when every event field lies strictly inside the interval, as in the principal strict model. This includes cycles induced by a whole word of different commands, not merely one-command cycles.

A numerical W!=W^T therefore does **not** by itself remove the potential obstruction.

### Exact graph criterion

A real zero-diagonal W is positively diagonally symmetrizable exactly when:

1. its nonzero support is paired: W_ij=0 iff W_ji=0;
2. every paired edge has matching signs;
3. the product of W_ij/W_ji around every support cycle is one.

Choose d=1 at one root of each support component. Propagate d_j=d_i W_ij/W_ji along a spanning tree and check each remaining edge. The three conditions are precisely positivity and consistency. With rational W, the calculation and a verifying witness d are rational.

Example: W_01=2, W_10=1 is not symmetric, but d=(1,2) makes DW symmetric. Conversely a one-way nonzero edge cannot be symmetrized this way. The supplied checker implements this test exactly.

## 2. A weighted residual criterion beyond exact symmetrization

For any chosen positive d, let

B=DW, S=(B+B^T)/2, A=(B-B^T)/2.

Use the centered potential

V_d(x)=sum_i [d_i(a_i+Delta/2-h_c)+(1/2)sum_j A_ij]x_i
            +sum_{i<j} S_ij x_i x_j.

Its exact flip increment is

change V_d = xi [d_i(l_i+Delta/2-h_c)
                     -sum_j A_ij(x_j-1/2)].

Since |x_j-1/2|=1/2,

change V_d <= (d_i(R-Delta)+sum_j |A_ij|)/2.

Define

alpha_d = max_i (sum_j |A_ij|)/d_i.

Therefore **R+alpha_d<Delta** excludes every nonempty closed enabled-flip trajectory. Equality also excludes cycles under strict interior event fields. Choosing d_i=1 recovers the reference unweighted criterion. Exact symmetrization makes alpha_d=0 even if W is visibly nonsymmetric.

This is a sufficient no-cycle certificate. Failure to find it does not prove realizability of any desired computation.

## 3. Finding a certificate is a linear feasibility problem

For fixed rational W, R, Delta introduce positive d_i and nonnegative t_ij with

2t_ij >=  d_i W_ij-d_j W_ji,
    2t_ij >= -d_i W_ij+d_j W_ji,
    sum_j t_ij <= d_i(Delta-R),
    sum_i d_i=1.

Maximize eta subject to d_i>=eta. A feasible point with eta>0 supplies the weighted nonrecurrence certificate at the nonstrict boundary, with strict-interior operation as above. Replacing Delta-R by Delta-R-epsilon gives a strict version. A rational candidate d can be verified simply by exact row-sum arithmetic; the proof does not depend on trusting a solver's verdict.

There is no claim here that this linear test completely characterizes recurrent expressiveness. It systematically strengthens one class of encoding-independent impossibility bounds.

## 4. Static-error consequence

Under a connected independent static-bias box +/-epsilon, strict robustness forces each event away from the leg endpoints by epsilon. Applying the weighted potential to the nominal trace within the reduced interval gives the necessary condition for recurrence

R+alpha_d > Delta+2epsilon

whenever a positive d supplies the stated residual bound and the strict-trace assumptions of that supplied packing argument hold. With R<=2epsilon, no nonempty strict robust pulse fits in the interval in the first place.

This is not an exact tolerance optimum, and does not substitute static error for arbitrary time-varying forcing. The latest supplied dynamic trace-tube theorem remains a separate sufficient guarantee.

## 5. Physical interpretation and limits

Symmetric interactions in an energy description, equal entries in a normalized switching-threshold matrix, and equal influence in an experimental displacement coordinate are different assertions. A physical-to-threshold mapping must be derived before assigning a material to any theorem's model class. Positive diagonal symmetrization is one concrete way this distinction can matter; it is not asserted to cover all mappings.

The exact identities were checked for 6,192 flips in the symmetrizable class and 10,320 flips in the arbitrary weighted-residual class. Enabled-flip inequalities were separately checked. These finite checks support the implementation; the identities above give the all-size argument.
