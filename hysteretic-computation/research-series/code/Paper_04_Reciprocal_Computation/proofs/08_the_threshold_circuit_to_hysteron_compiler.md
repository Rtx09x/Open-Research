# The threshold-circuit-to-hysteron compiler

## 1. Model, inputs, and theorem

There are N binary switches. At configuration x, switch i has lower threshold

ell_i(x) = a_i + sum_{j != i} W_ij x_j

and upper threshold ell_i(x)+Delta. The matrix W is symmetric with zero diagonal, both coupling signs are allowed, and Delta>0 is common to all switches. Command s is one quasistatic scalar pulse 0 -> H_s -> 0. We require strict baseline/peak/landing stability, unique strictly interior switching events, additions only on ascent and deletions only on descent. No simultaneous switching, reversing avalanche, external cleanup, hidden processor, or uncounted helper is used. Heights are designed, not prescribed in advance. Connections need not be sparse.

A Boolean threshold circuit has k>=1 input bits and G feedforward gates. Gate r computes

z_r = 1 iff sum_{u<r} w_ru z_u >= t_r,

where inputs precede gates, all weights and thresholds are integers, and absent inputs have weight zero. Each of q>=1 commands names k circuit/input nodes as its output bits. Gates may be shared across commands. Every finite real-weight threshold circuit can be represented with rational and then integer weights: its finite Boolean classification has a strict separating realization after shifting the threshold between the largest negative and smallest positive sums. Thus the integer-input convention does not restrict the finite circuit functions.

**Theorem 1.** Such a circuit has an explicit reciprocal hysteretic implementation with

N = 8k + 4G + 2qk + 2q + 5.

A canonical state contains exactly 2k occupied data switches and no occupied helpers. Every command takes it to the canonical encoding of the circuit's corresponding output and resets every helper. This holds for every input bit string and therefore for every invariant subset of logical states. Arbitrary command sequences follow by induction.

Each half of command h (1-indexed) changes exactly

A_h = 4k + 2G + qk + 5 + 2h

switches. Maximum trajectory occupancy is 2k+A_h. The constructor runs in polynomial time in the circuit description and output size; it need not enumerate the logical state space. The theorem is a sufficient-size statement, not an exact global minimum.

## 2. Components and canonical encoding

- Data D[b,v,z], b=0,...,k-1 and v,z in {0,1}: 4k switches.
- Logical helper H[r,v,z], r=0,...,k+G-1 and v,z in {0,1}: 4(k+G) switches. The first k nodes copy the input; the others evaluate the gates. Exactly one value-pair is occupied per logical node.
- Candidate G[s,b,v], s=0,...,q-1: 2qk switches.
- Two source timers F0,F1; two data controllers C0,C1; one helper-cleanup clock Z: five switches.
- Marker pairs P_s,Q_s: 2q switches.

In the canonical encoding of bit string x, only D[b,x_b,0] and D[b,x_b,1] are on. This is injective. No helper stores additional logical information between commands.

## 3. Exact parameters

All unspecified couplings vanish; every listed edge is undirected. Let c=qk, R=2c, and

d = 1/[4(2k+1)]
    L_D = 20c+50, L_C = 40k+60, L_H = 10
    A = L_H+1/4
    a_R = 4G+120, z_R = a_R+1
    K = 4(k+G)+200, F = 1000, J = 2kK
    C_P = F(c+1)+J
    T = 50c-49k-a_R c+4-z_R+J
    B = 1000[|T|+C_P+z_R+K+40k+q+2000]
    R_C = B/4
    p_s = B+4(s+1), t_s = p_s+1
    beta_s = (2s+1)/(4q+4), alpha_s = (2s+2)/(4q+4)
    L_M = C_P+10
    R_Ps = p_s-beta_s-F(c+1)-J*1_{s=0}
    R_Qs = t_s-alpha_s-T*1_{s=0}+F(c+1)+J*1_{s=0}
    Lambda = 10B+10(N+K+100).

Let

S = k+1 + sum_g [ |t_g-1/2| + sum_u |w_gu| ]
    epsilon = 1/[1000(k+1)S].

This epsilon is a deliberate logical-coupling scale, not a manufacturing-error bound. It makes all return effects along logic edges small while preserving a strict decision gap. Let eta_{b,v}=[2(2b+v)+1]d.

### Data

a(D[b,v,0]) = -10+eta_{b,v}
    a(D[b,v,1]) = L_D-10+eta_{b,v}+d
    W(D0,D1) = -L_D
    W(C0,D[b,v,z]) = 20.

### Logical helper pairs

Use centers c_r=-25-4r for input-copy nodes r<k and c_{k+g}=100+4g for gates.

For raw-input pair (r,v), set its bias shift to epsilon/2 and connect BOTH members to D[r,v,0] with weight -epsilon. Also connect both members to P_0 with +K.

For gate g and value v, set shift

s_gv = epsilon (t_g-1/2) * (1 if v=1 else -1).

For each gate input u of weight w_gu, connect H[u,1,0] to BOTH members H[k+g,v,z] with weight -epsilon*w_gu if v=1 and +epsilon*w_gu if v=0.

For either type of node and its shift s:

a(H[r,v,0]) = c_r+s
    a(H[r,v,1]) = L_H+c_r+1/8+s
    W(H[r,v,0],H[r,v,1]) = -L_H
    W(Z,H[r,v,0]) = +A
    W(Z,H[r,v,1]) = -A.

All four edges between the two alternative value-pairs at a node have weight +Lambda. This locks out the losing value after the first winning switch activates.

### Candidate/output switches

Enumerate the 2qk triples (s,b,v) in the code's lexicographic order, with index i=0,...,R-1. Put rho_i=(i+1)/[4(R+1)]. Let u be command s's circuit output node for bit b.

a(G[s,b,v]) = a_R+rho_i
    W(G[s,b,v],H[u,1-v,0]) = Lambda
    W(G[s,b,v],D[b,v,0]) = +20
    W(G[s,b,v],D[b,v,1]) = -20.

The destination pair's return influence therefore cancels when complete.

Define desired lower offsets v_h=1 if h=s and 50 otherwise. Let w_0=v_0-a_R and w_h=v_h-v_{h-1} for h>0. For each marker h:

W(G,P_h)=F, W(G,Q_h)=w_h-F.

Every w_h-F is negative. After marker pair h has completed, an active candidate's offset is 1+rho or 50+rho, depending on whether it belongs to that command.

### Clock, timers, controllers, and markers

a(Z)=z_R
    W(Z,P_s)=F
    W(Z,Q_s)=(4-z_R)*1_{s=0}-F

a(F_j)=-40k-1000+j   (j=0,1)
    W(F_j,C1)=R_C
    W(F_j,P_s)=R_Ps/2
    W(F_j,Q_s)=R_Qs/2

a(C0)=2-40k, a(C1)=L_C+3, W(C0,C1)=-L_C
    a(P_s)=beta_s, a(Q_s)=L_M+alpha_s
    W(P_s,Q_s)=-L_M.

Finally set

L = max_i (|a_i|+sum_j |W_ij|)
    Delta=4L+4, H_s=Delta+t_s+1/2.

All coefficients are explicit rational numbers. The implementation is the threshold-circuit compiler implementation.

## 4. Uniform guard bounds

For every configuration, |ell_i|<=L. Hence every lower threshold is <=L and every upper threshold is >=3L+4. This ensures opposite-direction stability at every aligned switching event. During ascent only upper-threshold order needs checking; once descent reaches a first lower event, all off switches are automatically upper-stable.

The magnitude of a helper's total weak logical perturbation, including its shifted bias and all possible return effects along logic edges, is <1/100. Indeed the sum of all circuit absolute weights and shifted thresholds is at most S; even counting four possible incident copies gives <5 epsilon S + 2 epsilon <1/100. We use a deliberately loose bound. The logical decision at a gate before later gates activate is sharper: it is exactly epsilon times a half-integer, so its magnitude is at least epsilon/2.

Center separation is four, the pair-completion gap is 1/8, and descent first/second separation is 3/8. Thus the weak perturbation cannot reverse cleanup order. Controller C0's upper offset after data filling is 40k+2: modulo four this is two, separated from gate offsets near zero, candidate offsets in (0,1/4), and Z's offset one.

B is at least 1000 times each of C_P, |T|, z_R, K, 40k, and q, with extra slack. In particular R_Ps,R_Qs>0, the timers suppress early marker/controller activation, and every locked alternative remains above t_{q-1}+1/2. Lambda dominates B+4q+1 even after all negative adjustments specified above. These bounds concern offsets after subtracting Delta on ascent.

## 5. Ascent proof

### 5.1 Source capture

F0 and F1 activate first at offsets -40k-1000 and -40k-999. Both precede every raw-helper center and every data-filling event. Their additions increase, rather than decrease, all marker and C1 thresholds.

At raw-copy node r, the pair matching the input bit has first threshold c_r-epsilon/2; the other first threshold is c_r+epsilon/2. The correct first member therefore activates and locks the other value. Its second member then activates at c_r+1/8-epsilon/2. These pairs complete in descending r order, four units apart. All precede offset -10. Neither a later gate nor a candidate is yet occupied, so no future return influence can corrupt capture.

### 5.2 Fill both data rails

The absent data pair for each bit activates at -10+eta and -10+eta+d. The already-copied helper only reads the originally occupied rail; it does not perturb the absent rail. All gaps are positive and globally ordered by eta. Both data rails are now occupied. The helper's losing alternative remains locked, so filling the input does not erase the captured bit.

C0 is still off: its offset starts at two and rises by twenty at each data addition, reaching 40k+2 after filling. No controller can preempt the negative-offset filling stage.

### 5.3 Evaluate arbitrary gates

Suppose all earlier nodes have been evaluated, and let u=sum w_gu z_u. The first thresholds of gate g's value-one and value-zero pairs are respectively

c_{k+g}+epsilon(t_g-1/2-u)
    c_{k+g}-epsilon(t_g-1/2-u).

Their winner is exactly the gate's Boolean output because u and t_g are integers. The gap is nonzero. The winner inhibits the other value, and its second switch follows 1/8 later. Later gate centers are at least four higher. Before a gate is evaluated, its outgoing logic, output-inhibition, and Z edges all lead to inactive switches; there is no missing forward-simulation assumption. After evaluation, return perturbations from later logic remain bounded and the opposite value remains locked.

C0 may interleave this stage, but it is separated from all helper events and touches only already-occupied data switches. It cannot change a Boolean decision.

### 5.4 Output candidates and cleanup clock

All gates finish by an offset <4G+97. Exactly one candidate for every (s,b) is unlocked by the computed output, giving exactly c=qk active candidates. Their complete destination pairs cancel the +20/-20 feedback, so they activate at a_R+rho_i, with distinct rho_i in (0,1/4).

Before all helper pairs are complete, a partial helper pair can only RAISE Z's offset by A. Completed pairs contribute zero. Thus Z cannot activate prematurely; after all helpers and candidates are complete, it activates at z_R=a_R+1. Its change does not disturb stored Boolean choices.

C0 has by now activated or will activate before C1. C1 activates at B/2+3 after C0: its two timer edges contribute B/2 and its C0 edge cancels L_C.

### 5.5 Select the command height

With both timers present, the exact sums give P_s's upper offset p_s and Q_s's offset t_s immediately after its P_s partner activates. For the first marker the source-copy contribution is J, the candidate contribution to Q is 50c-49k-a_R c-Fc, and Z contributes 4-z_R-F. These are the terms in T and the timer constants. For subsequent markers the total desired-candidate sum is always 50c-49k, so its difference is zero. This verifies the later cancellation too.

Before P_s activates, Q_s has the additional positive L_M. Earlier partial stages cannot preempt these markers: positive P contributions are at most C_P, negative Q contributions are no larger in magnitude than their fully active values, and B exceeds these scales by over two orders of magnitude.

The order is P_0,Q_0,P_1,Q_1,..., with gaps one and three. Command h stops after Q_{h-1} at t_{h-1}+1/2, strictly before P_h. Locked candidates and false helper values cannot activate. All occupied switches are lower-stable by the uniform Delta separation. This proves peak stability.

## 6. Descent and cleanup proof

### 6.1 Timers depart before everything else

For command h, the lower threshold of timer F_j is

a(F_j)+B/4 + (1/2) sum_{s<h}(p_s+t_s-beta_s-alpha_s) - T/2.

For h=1 its excess over t_0 is

a(F_j)+B/4 - (1+beta_0+alpha_0+T)/2 > 0.

The inequality follows directly from B's definition. Adding another marker pair increases this excess. Therefore F1 then F0 depart first, one unit apart. Their removal lowers C1 and marker thresholds; it cannot trigger an avalanche.

After both timers depart, occupied P markers satisfy

ell(P_s) <= beta_s-L_M+F(c+1)+J = beta_s-10 < 0.

Every occupied Q marker has lower threshold <=alpha_s because its remaining edges to candidates and Z are negative. These statements continue to hold until their intended final cleanup. C1 now has lower threshold three.

### 6.2 Release all logical helpers, not the output decisions

P_0 raises each occupied raw-copy helper member by K. Its effective center is c_r+K, exceeding every gate center by more than seventy. Thus raw helpers clear first, followed by gates in reverse topological-center order.

While Z is occupied, a selected pair with effective center C has first-member lower threshold

C + 1/4 + weak perturbation,

and, before that first member departs, second-member lower threshold

C + 1/8 - A + weak perturbation.

After the first member departs, the second has lower threshold

C - 1/8 + weak perturbation.

Therefore the first drops, then the second, strictly 3/8 apart up to <2/100 error. Different centers remain ordered. All helper deletions occur above fifty. Changes in weak source/logic signals during cleanup cannot close these margins. The blocked value-pairs remain off by upper stability.

An active output candidate is connected to the OPPOSITE, inactive output-value pair, not the occupied one. Thus deleting the evaluated logical helpers does not change the active candidates' thresholds. This is why the computation survives helper reset.

When a helper's first member leaves, Z temporarily loses its positive A contribution while retaining -A: its lower threshold falls from four to 4-A. After the second member leaves it returns to four. Consequently Z cannot leave during this stage. Removing source-helper contributions only lowers P_0 further.

### 6.3 Filter candidate commands

All unselected-command candidates now have lower threshold 50+rho and leave in distinct descending rho order. The selected command's k candidates remain at 1+rho.

At this time data-pair second-member thresholds are at most 10+eta+d<11; first-member thresholds while their partner is present are at most

-L_D+10+eta+20q < -39.

So neither data erasure nor a controller can preempt candidate filtering.

### 6.4 Write the destination

Exactly one surviving candidate protects the destination value for each bit. In an unprotected data pair, the second switch drops at 10+eta+d, then the first at 10+eta. These events are distinct across all pairs. In a protected pair, the second-member lower threshold is -10+eta+d<0, and the first remains negative too. Hence precisely the desired data rails survive.

### 6.5 Restore canonical operation

Z drops at four, C1 at three, and C0 at two. The latter's threshold becomes exactly two when C1 departs because exactly 2k data switches remain. These removals leave the desired data stable.

The k selected candidates leave at 1+rho. Removing one raises its data-pair second threshold by twenty, but after C0 has departed the resulting value is still -10+eta+d<0. Its first data switch becomes more stable.

Every remaining Q_s now has threshold alpha_s. It leaves, releasing its P_s partner to beta_s. The sequence is Q_{h-1},P_{h-1},...,Q_0,P_0 since alpha_s>beta_s>alpha_{s-1}>0. No other occupied helper remains. At zero the desired data pair thresholds equal their original negative baseline values. Off-switch upper thresholds are positive by Delta separation.

This proves complete cleanup, strict landing stability throughout, and the reusable canonical transition. There is no hidden command-history state.

## 7. Resource, numerical-description, and perturbation consequences

Counting the components gives Theorem 1. Counting additions in Sections 5.1–5.5 gives A_h; the final canonical occupancy equals the initial occupancy, so deletions also total A_h.

If circuit integer coefficients have at most b bits, the compiler's rational parameters have O(b+log(k+G+q)) bits. This follows because all logical edges use a single normalization S; the other denominators divide products of 8, 4(2k+1), 4(R+1), 4(q+1), and the denominator of epsilon. Magnitudes are bounded by polynomials in k,G,q, but fine resolution can be required. This statement does NOT say that all size-optimal Boolean threshold circuits have small fixed-bit coefficients.

Let D_* be the least common multiple of the denominators of ALL compiled biases, couplings, Delta, and peaks. Every strict event-order, landing, endpoint, and baseline gap is an integer multiple of 1/D_*. Let M=6k+2G+qk+5+2q. Static perturbations of every bias, every symmetric coupling (including originally absent ones), Delta, and peak by at most

epsilon_phys = 1/[4 D_* (M+2)]

preserve every compiled trajectory. Along the nominal path each threshold changes by at most (M+2)epsilon_phys; a comparison of two thresholds changes by at most twice this. Thus every strict guard retains at least half its original positive gap, and induction reproduces the same next switch and canonical output. This is a conservative sufficient bound, not optimal noise tolerance, and says nothing about thermal activation, time delay, or arbitrary time-dependent forcing.

## 8. Implementation and limitations

`compile_circuit` exactly implements the parameters above. `enumerate_states=False` constructs the full binary-state machine without building its exponentially large table. `table_circuit` is a simple DNF front end for testing, NOT a Lupanov-optimal truth-table compiler. The asymptotic unrestricted upper bound in the next note relies separately on the published threshold-circuit size theorem.

The compiler guarantees correct state transitions, not a practical material design, sparse connections, fixed manufacturing precision, prescribed peaks, a fixed strength palette, or global hardware optimality. Those restrictions cannot be silently imported into Theorem 1.

## 9. Optional prescribed span and amplitude cap

The span need not remain at the constructor's large numerical value. Increasing Delta while adding exactly the same amount to every H_s leaves every ascent offset and all descent thresholds unchanged and strengthens opposite-direction stability. Let h_max=max_s(H_s-Delta)>0. Given any target span delta>0 and cap A_cap>delta, choose

Delta' = max(Delta, 2 delta h_max/(A_cap-delta)),
    lambda = delta/Delta'.

First enlarge the span to Delta', then multiply all biases, couplings, span, and peaks by lambda. The final span is delta and the final heights are delta+lambda(H_s-Delta), strictly between delta and A_cap, with maximum at most delta+(A_cap-delta)/2. The strict transition paths and switch counts are unchanged. Thus the compiler and its size upper bounds also hold under any fixed amplitude cap strictly above a prescribed common span, with the heights freely located inside the window. Very narrow windows demand finer numerical resolution. This does not realize an arbitrary independently prescribed list of peak heights.

`code/amplitude_window.py` implements this transformation. Six exact full-table checks include a cap only 10^-6 above unit span.

After this normalization the stronger row-wise bound |a_i|+sum_j|W_ij| < delta/4 holds for every switch, because Delta' >= 4L+4. Thus the bridge does not require unbounded total interaction magnitude relative to the span. Its small numerical gaps, rather than large absolute magnitudes, remain the potentially severe precision cost.
