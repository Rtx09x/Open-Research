# The reciprocal toggle resource frontier

## Main statement

Consider the strict aligned common-span pairwise model in MODEL.md, with reciprocal interactions and repeated positive pulse 0->H->0. A toggle has two distinct encoded states A,B with A->B and B->A. Count all physical switches, including helpers. Let F denote the total number of individual flips over TWO pulses, A->B->A.

For every Delta>0:

| Drive/architecture | Exact minimum switches | Exact minimum F |
|---|---:|---:|
| H<=Delta | impossible at every size | impossible |
| H>Delta, maximum reciprocal degree <=1 | impossible at every size | impossible |
| H>Delta, maximum reciprocal degree <=2 | 5 | 10 |
| H>Delta, maximum reciprocal degree >=3 allowed | 4 | 8 |

The minima in each feasible row are achieved simultaneously for EVERY H>Delta, not just for a sampled pulse ratio. The event minima remain valid even if arbitrarily many additional switches are permitted. Coefficient magnitudes are not capped in this theorem. Common span, strict aligned events, and the specified pulse are essential scope conditions.

**Related work.** Period-two responses of small reciprocal hysteron systems have been studied by Keim and Paulsen (2021). The results here distinguish the common-span amplitude, maximum-degree, and switching-activity restrictions; a period-two example alone does not establish this joint frontier.

## P1. Potential obstruction, including almost reciprocal systems

Write S=(W+W^T)/2 and A=(W-W^T)/2, and set

alpha = max_i sum_j |A_ij|.

Let the entire drive lie in [h_min,h_max], of width R, with midpoint h_c. Define

V(x) = sum_i (a_i+Delta/2-h_c+sum_j A_ij/2)x_i
           + sum_(i<j) S_ij x_i x_j.

For an enabled flip of bit i in direction xi=+1 or -1 at field h, direct subtraction gives

change V = xi[l_i(x)+Delta/2-h_c
                  - sum_j A_ij(x_j-1/2)]
             <= (R-Delta+sum_j|A_ij|)/2.

For an upward enabled flip l_i+Delta<=h; for a downward enabled flip h<=l_i. These supply -Delta/2 in both directions; the centered antisymmetric term is bounded by sum|A_ij|/2. Therefore if R+alpha<Delta every flip decreases V. The same holds at equality when every actual flip occurs strictly inside the global drive interval (or when the instability provides a strict excess). A finite closed nontrivial trajectory is impossible.

This proof does not assume aligned flips: it also covers individual enabled reversing avalanche events with the stated strictness condition. For reciprocal W, alpha=0, and a strict positive pulse has R=H. Thus H<=Delta rules out the toggle at ANY hardware count.

This is a necessary condition for recurrence, not a sufficient universality theorem for nonreciprocal devices.

**Noise refinement.** In the strict aligned model, robustness to independent bias error epsilon implies every nominal event lies more than epsilon from both endpoints of its monotone leg (see R1-R2 in ROBUST_SYNTHESIS.md). Thus all nominal flip fields lie strictly inside [h_min+epsilon,h_max-epsilon]. Applying the same potential estimate gives the necessary condition

R+alpha > Delta+2epsilon

for robust recurrence. In particular, a robust reciprocal toggle must have H>Delta+2epsilon. This is not asserted to be sufficient for an arbitrary tolerance.

## P2. Four switches, eight events, every H>Delta

Use bits 0,1,2,3 and logical encodings A=0 and B=3 (bit masks). Let the parameter order be

(a0,a1,a2,a3,w01,w02,w03,w12,w13,w23,Delta,H).

Define the following three vectors:

P = (5/7,5/7,0,1/7,-6/7,0,8/7,1,-3/7,5/7,1,2),
    B = (0,0,0,0,0,0,0,0,0,0,1,1),
    C = (0,0,0,0,0,0,0,0,0,1,0,1).

For the requested positive Delta and H>Delta put

lambda=min(Delta,H-Delta),
    theta=lambda P+(Delta-lambda)B+(H-Delta-lambda)C.

Use symmetric coefficients w_ij=w_ji from theta. The final two coordinates are exactly the requested Delta,H.

The trajectories are:

A=0: rise [2,0,1], fall [2], finish B=3;
    B=3: rise [3],     fall [0,1,3], finish A=0.

Their event fields are, respectively:

rise Delta, Delta+5lambda/7, Delta+6lambda/7;
    fall lambda;
    rise Delta+6lambda/7;
    fall lambda, 2lambda/7, lambda/7.

All are strictly interior and ordered. It remains necessary to check OTHER switches as well, rather than only the listed winners. The included certificate reconstructs every winner, endpoint and post-event stability comparison. There are 62 distinct homogeneous strict comparisons g_r. For every one,

g_r(P)>=1/7, g_r(B)>=0, g_r(C)>=0.

Because all three coefficients in the displayed conic expression are nonnegative and lambda>0, every required comparison is at least lambda/7. This is an exact finite symbolic proof for the entire parameter family. It does not extrapolate from a finite sampling of H/Delta.

The support consists of five reciprocal edges and has maximum degree three. There are exactly eight events per closed two-pulse cycle. Independent bias errors of any radius epsilon<lambda/14 preserve the complete strict trace, because each comparison has bias sensitivity at most two. The explicit design's bias-error supremum is lambda/14; this is not a global optimum over designs.

## P3. Five switches, degree two, ten events, every H>Delta

Use encodings A=3,B=0. The reciprocal support is the cycle with edges

(0,1),(0,3),(1,2),(2,4),(3,4).

In the order (a0,...,a4,those five weights,Delta,H), take

P=(1/18,1/18,0,13/36,8/9,-1/9,19/18,17/18,1/6,-17/36,1,2),
    B=(0,0,0,0,0,0,0,0,0,0,1,1),
    C=(0,0,0,0,0,0,1,0,1,0,0,1).

Use the same lambda formula and nonnegative combination as P2. The paths are

A=3: rise [4,3],   fall [0,4,3,1], finish B=0;
    B=0: rise [2,0,1], fall [2],       finish A=3.

The separate exact checker reconstructs 81 distinct comparison rows. Every row is positive on P, nonnegative on B and C; the minimum reference slack is 1/18. Consequently the whole family is strict for every H>Delta, with slack at least lambda/18. There are ten events per two-pulse cycle, and maximum degree two. Independent bias errors epsilon<lambda/36 preserve its trace.

## P4. Why fewer components are impossible

### Three switches

Enumerate every ordered pair of distinct 3-bit encodings and every aligned rise/fall path connecting them in each direction. For a transition x->y the peak must be a superset of x union y. Once a peak is chosen, enumerate every ordering of the required upward and downward flips. This enumerates exactly 2,508 encoding/trace cases.

For each case build its homogeneous strict affine system A theta>0, with the three biases, three reciprocal coefficients, common span and pulse height all free. The file `reciprocal_three_switch_exclusions.json` gives nonnegative nonzero integer multipliers y with A^T y=0 for every case. Their positive weighted sum would say 0>0. Hence every case is impossible, at all positive spans/heights. Systems with fewer than three switches could be padded by isolated stable switches, so they are impossible too.

The independent checker regenerates BOTH all cases and all inequality rows, checks there are no missing/duplicate cases, and verifies the integer annihilation identities. It does not trust a numerical optimizer's infeasible flag. A deliberately modified certificate is rejected.

### Four switches of maximum degree two

A disconnected four-vertex reciprocal graph has components of at most three vertices. If the whole configuration toggles, at least one connected component must toggle under that same pulse, contradicting the preceding result.

A connected simple graph of maximum degree two is a path or cycle. Every four-vertex path is a subgraph of a four-cycle, so it suffices to allow all four-cycle edges, including zero weights. Reduce encoding pairs only by actual cycle automorphisms and swapping the two logical labels. There are 28 orbits. Enumerating all corresponding aligned paths produces 49,472 cases.

The file `reciprocal_degree_two_exclusions.json` supplies exact positive-combination contradictions for every case. Its separate checker independently regenerates the graph automorphisms, all encoding orbits, all traces and every affine row before checking the certificates. Thus four switches are impossible in this architecture, with no restrictions on coefficients or encodings beyond the stated model.

A maximum-degree-one reciprocal graph has connected components of size at most two. It cannot toggle at any size by the same projection argument.

## P5. Why the event counts are also optimal

On any closed two-pulse trajectory each active bit flips an even, positive number of times, hence at least twice. If F is the total number of events, there are at most F/2 active bits. All other bits are constant around the trajectory. Delete those frozen bits and absorb their constant-one contributions into the active biases. This preserves reciprocity, the common span, active degree and every event field. Bias bounds are NOT imposed in this argument.

If F<8, at most three active bits remain, contradicting P4. If maximum degree is two and F<10, at most four active bits remain, contradicting the degree-two exclusion. P2 and P3 attain the respective bounds; both minima are therefore exact independently of the total permitted hardware count.

For strict threshold events, an additional exact identity holds:

sum_events h_event * direction = Delta F/2.

Indeed the reciprocal potential at reference field zero changes by direction*h_event-Delta/2 at each event, and telescopes to zero around the closed orbit. This is an algebraic field-work identity in the ideal model, NOT a calibrated energy-consumption prediction in joules.

## Checked files and limits

`check_reciprocal_theorems.py` checks the 3-bit exclusions and the earlier 10-event four-bit family. `check_degree_two_toggle.py` checks the degree-two exclusions and five-bit family. `check_efficient_toggle.py` independently checks the new eight-event family. The family inequality coefficients, exact witnesses and full case certificates are included.

The eight-event construction disproves a universal ten-event lower bound. The ten-event bound at degree two therefore depends essentially on the connectivity restriction.

No theorem here classifies all reciprocal finite-state machines or all reciprocal driven periods. The complete claim is the toggle resource frontier and the stated general potential obstructions.
