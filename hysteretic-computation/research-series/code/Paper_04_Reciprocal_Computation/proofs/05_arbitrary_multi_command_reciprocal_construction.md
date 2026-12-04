# Arbitrary multi-command reciprocal construction

## 1. Model and theorem

There are binary switches x_i in {0,1}, with affine lower and upper thresholds

\[
\ell_i(x)=a_i+\sum_{j\ne i}W_{ij}x_j,\qquad u_i(x)=\ell_i(x)+\Delta.
\]

The span Delta is positive and common to every switch. W has zero diagonal and is symmetric. A configuration is strictly stable at field h when occupied switches have ell_i(x)<h and empty switches have h<u_i(x).

A command is the quasistatic scalar excursion 0 -> H_s -> 0. At each event there is one strictly earliest eligible switch, its event lies strictly inside its leg, and its landing configuration is strictly stable at that event field. All rise events are additions; all descent events are deletions. Thus the construction does not require avalanches, reversing flips, tie breaking, different fields for different components, or external helper resets.

**Theorem 1 (arbitrary finite command tables).** For every m>=1, q>=1, and arbitrary functions f_1,...,f_q:[m]->[m], there is a reciprocal pairwise common-span device with

\[
N=mq+3m+2q+2
\]

switches and freely chosen distinct positive command peaks H_1<...<H_q. It has canonical baseline codes e(1),...,e(m), and command s maps e(i) to exactly e(f_s(i)). Consequently it implements every finite word in the commands. All coefficients and peaks are explicit rational numbers, obtainable in polynomial time in the explicit transition-table size. The graph need not have bounded degree. Both positive and negative interactions are used.

The following construction proves the theorem. The amount N is a sufficient count, not a lower bound or an optimality claim. Logical state and command indices below are **one-based**; the Python implementation uses zero-based indices.

## 2. Switches and numerical constants

Use data switches D_{j,0},D_{j,1}, source switches F_j, candidate switches G_{j,r}, two controllers C_0,C_1, and marker pairs P_k,Q_k. Here j=1,...,m and r,k=1,...,q.

The code e(j) occupies only D_{j,0},D_{j,1}. In particular, every helper is off at every canonical baseline state.

Define

\[
d=\frac1{4(m+1)},\quad \eta_j=(2j-1)d,\quad
\rho_r=\frac{r}{4(q+1)},\quad g_r=-5+\rho_r.
\]

Thus 0<eta_j<1/2, 0<eta_j+d<1/2, and 0<rho_r<1/4. Put

\[
L_D=20q+50,\quad L_C=40m+20,\quad L_M=100q+10,\quad R_C=40m+10,
\]
\[
B=1000(m+q+1),\quad p_k=B+4k,\quad t_k=p_k+1,
\]
\[
b_k=\frac{2k-1}{4q+4},\qquad \alpha_k=\frac{2k}{4q+4}.
\]

Define the q by q step matrix w by

\[
w_{r,1}=\begin{cases}6&r=1,\\55&r\ne1,\end{cases}
\]

and, for k>=2,

\[
w_{r,k}=\begin{cases}49&r=k-1,\\-49&r=k,\\0&\text{otherwise}.\end{cases}
\]

For every s>=1, the selector identity is

\[
g_r+\sum_{k=1}^{s}w_{r,k}=
\begin{cases}1+\rho_r&r=s,\\50+\rho_r&r\ne s.\end{cases}\tag{1}
\]

Write T_k=sum_r w_{r,k}; thus T_1=55q-49 and T_k=0 for k>=2. Set

\[
R^P_k=p_k-b_k-100q,
\qquad R^Q_k=t_k-\alpha_k-T_k+100q,
\]
\[
A=t_q+100,
\]
\[
S=R_C+\sum_{k=1}^{q}(R^P_k+R^Q_k),
\quad V=S+B+L_D+L_C+L_M+100,
\]
\[
\Delta=10V,\qquad H_s=\Delta+t_s+\tfrac12.\tag{2}
\]

All R^P_k and R^Q_k are positive. For R^P, use B>100q+1; for R^Q, T_1<55q and T_k=0 for k>=2. The deliberately large constants simplify separation proofs; optimizing them is not part of this theorem.

## 3. Biases and all interaction coefficients

The biases are

| Switch | Bias a |
|---|---:|
| D_{j,0} | -10+eta_j |
| D_{j,1} | L_D-10+eta_j+d |
| F_j | -20 |
| G_{j,r} | g_r |
| C_0 | -38 |
| C_1 | L_C+3 |
| P_k | b_k |
| Q_k | L_M+alpha_k |

Every entry in the following table denotes **one undirected edge**: its coefficient is assigned in both directions. All unlisted edges are zero, and there are no self-edges.

| Edge | Coefficient |
|---|---:|
| D_{j,0} -- D_{j,1} | -L_D |
| F_j -- D_{j,0} | -1 |
| F_i -- F_j, i<j | A |
| G_{j,r} -- D_{f_r(j),0} | +20 |
| G_{j,r} -- D_{f_r(j),1} | -20 |
| G_{j,r} -- F_i, i!=j | A |
| C_1 -- F_j | R_C |
| C_0 -- D_{j,v}, v=0,1 | +20 |
| C_0 -- C_1 | -L_C |
| P_k -- Q_k | -L_M |
| P_k -- F_j | R^P_k |
| Q_k -- F_j | R^Q_k |
| P_k -- G_{j,r} | +100 |
| Q_k -- G_{j,r} | w_{r,k}-100 |

No unordered switch pair receives two different entries from this table. Notice especially that there is **no** edge from G_{j,r} to its own F_j.

For fixed m,q, the numerical constants, biases, peaks, and canonical codes do not depend on the transition functions. Only the two target edges from G_{j,r} are routed according to f_r(j).

## 4. The trajectory to be proved

Starting at e(i), the rise of command s has this order:

1. F_i, at Delta-21.
2. Every absent data pair j!=i in increasing j: D_{j,0} at Delta-10+eta_j, then D_{j,1} at Delta-10+eta_j+d.
3. G_{i,r} in increasing r, at Delta+g_r.
4. C_0 at Delta+40m-38, then C_1 at Delta+40m+13.
5. P_k at Delta+p_k, then Q_k at Delta+t_k, for k=1,...,s.

No further event occurs before H_s.

Put j*=f_s(i) and

\[
h_F(s)=-21+R_C+\sum_{k=1}^{s}(R^P_k+R^Q_k).
\]

The descent has this order:

1. F_i at h_F(s).
2. G_{i,r} for r!=s in decreasing r, at 50+rho_r.
3. Every wrong data pair j!=j* in decreasing j: D_{j,1} at 10+eta_j+d, then D_{j,0} at 10+eta_j.
4. C_1 at 3, then C_0 at 2.
5. G_{i,s} at 1+rho_s.
6. Q_k at alpha_k, then P_k at b_k, for k=s,...,1.

The last occupied switches are exactly D_{j*,0},D_{j*,1}. The next sections establish that these are the actual dynamics, including all competing events and landing stability.

## 5. Baseline and rise proof

### 5.1 Baseline and source selection

At e(i), both occupied data lowers are negative. Every empty lower is at least -21, and Delta>21, so all empty uppers are positive. Hence e(i) is strictly stable at zero.

F_i has lower -21; every other F has lower -20. An absent D_{j,0} has lower -10+eta_j. Empty D_{j,1} has the much higher bias L_D-10+eta_j+d. Every G has lower g_r, because its target pair is either fully occupied or empty, and the contributions +20 and -20 cancel for a fully occupied pair. C_0 has lower 2. All remaining empty lowers are larger. Thus F_i is uniquely first at Delta-21.

Once F_i is on, all other F switches and all candidate rows j!=i receive the positive lock A. Their lower thresholds during the remaining rise are at least A-21 and A-5 respectively, even after other data are filled. These exceed t_q+1/2. They cannot turn on at any commanded peak. Additional source and candidate effects on these inactive switches are nonnegative.

### 5.2 Data filling, without disturbing target candidates

The still-empty data pair j activates in the order D_{j,0},D_{j,1}. The second threshold drops to Delta-10+eta_j+d after the first switch turns on, which is strictly later by d. Consecutive pairs are likewise separated by d. This also establishes a stable, non-avalanche landing after each first switch.

At intermediate filling states a candidate's target pair is empty, complete, or has only its 0-switch occupied. The target contributes respectively 0, 0, or +20 to that candidate's lower threshold. It never advances the candidate event. Since all data filling occurs below Delta-9.5 and every g_r>-5, no candidate activates prematurely.

C_0's lower rises from 2 to 40m-38 as data are filled, so its event is still later. P_k's lower is at least b_k+R^P_k=p_k-100q, far above 40m+13. Q_k's candidate couplings are all negative; even with all q selected-row candidates on, its lower before P_k turns on is L_M+t_k. Therefore markers cannot activate during filling or candidate activation.

### 5.3 Candidate activation and reset controllers

Once all data pairs are full, their contributions to each candidate cancel. The active row's candidates turn on at Delta+g_r in order. Candidates have no mutual edges and no edge to F_i. Their target effects do not endanger occupied data: a D_{j,0} with its partner on has lower at most

\[
-10+\eta_j-L_D+20q+20 < -39.5,
\]

where the final +20 allows the later C_0 activation. D_{j,1} has lower at most 10+eta_j+d<10.5, including that same controller effect.

Now C_0 activates at Delta+40m-38. It lowers C_1's next threshold to Delta+R_C+3=Delta+40m+13, a strictly later event. C_1 then activates. Their negative mutual coefficient cannot produce an immediate second event: the required field gap is 51. C_1 raises F_i's lower by R_C, but not enough to turn it off during the rise, as quantified below.

### 5.4 Command markers

With F_i and exactly the q candidates G_{i,r} on, an untouched P_k has lower

\[
b_k+R^P_k+100q=p_k.
\]

Its Q_k initially has lower L_M+t_k. After P_k turns on, Q_k's lower becomes t_k=p_k+1. Hence marker pair k activates in that order, without an avalanche. Different marker pairs do not directly couple.

An occupied P_k lowers its own lower to p_k-L_M when Q_k activates. The partial pair P_k first increases all candidate lowers by 100; Q_k then completes the increment w_{r,k}. By (1), at a completed prefix exactly one candidate has lower 1+rho_s and the rest have lower 50+rho_r. Half-completed prefixes keep candidate lowers below 151. They remain occupied throughout the rise.

Marker order is strict: p_k<t_k<p_{k+1}. H_s=Delta+t_s+1/2 lies after Q_s and before P_{s+1}; for s=q, all markers have fired. The positive locks exclude every inactive F and G row even at H_q.

### 5.5 Opposite-direction stability on the rise

To justify that no occupied switch drops out, use the following bounds along the proposed rise. Every  occupied switch has lower less than V, including immediately after its activation:

- Source F_i: lower at most -21+S.
- Data: bounds above; a temporary singleton D_{j,0} has lower below -9.5.
- Candidates: lower below 151 after their activation.
- C_0: lower at most 40m-38; after C_1 it is -58.
- C_1: lower R_C+3 after activation.
- P_k,Q_k: lower at most t_q.

V exceeds all these quantities, whereas the first event is at Delta-21=10V-21>V. The initially occupied data were stable throughout the approach to the first event. Thus every occupied switch stays strictly stable after every rise event. The winner comparisons in sections 5.1–5.4 show every remaining empty switch is also stable. This completes the entire ascent, including the peak.

## 6. Descent proof

### 6.1 Source removal is first

At the peak the source lower is h_F(s). It is less than S<V, and so strictly below the peak. It exceeds all other occupied lowers. One useful explicit comparison is

\[
h_F(1)=R_C+2B+37-55q-\frac{3}{4(q+1)}.
\]

This exceeds t_q, R_C+3, 51, and 10.5. Every additional marker pair increases h_F. Those four quantities bound the other occupied lowers, so F_i is uniquely first to drop.

Removing F_i releases locks on inactive rows, but cannot trigger a rise event: after the removal, every empty upper is at least Delta-21, while h_F(s)<V<Delta-21. Section 6.5 checks this bound throughout the remainder of descent.

### 6.2 Marker retention and deletion of false candidates

After F_i drops, and while a_k denotes the number of candidates still on, each occupied P_k has lower

\[
b_k-L_M+100a_k\le b_k-10<0.
\]

Each occupied Q_k has lower

\[
\alpha_k+\sum_{r:G_{i,r}\text{ on}}(w_{r,k}-100)<0
\]

as long as at least one candidate remains. The strict negativity uses w_{r,k}-100<=-45. Therefore all selected marker pairs survive until every candidate has been processed.

The false candidates have lower 50+rho_r by (1) and no mutual interactions. They turn off in decreasing r. The selected candidate has lower 1+rho_s and remains on. Data lowers are at most 10.5; C_1 has lower 3; C_0 is -58. Thus no other downward event intervenes.

### 6.3 Clearing all data except the target

With just G_{i,s} remaining, every wrong D_{j,1} has lower 10+eta_j+d, and every wrong D_{j,0} with its partner present has lower 10+eta_j-L_D<0. Hence a wrong pair first loses its 1-switch. The resulting lower of its 0-switch is 10+eta_j, a strictly smaller field by d. This gives a stable landing and then its second deletion. Different pairs are processed in decreasing j with the same d-sized gaps.

The target pair is retained. Its 1-switch has lower -10+eta_{j*}+d<0. Its 0-switch has lower 30+eta_{j*}-L_D<0. The selected candidate sees zero net target contribution while the pair is intact, so its own lower stays 1+rho_s.

Every removed data switch lowers C_0 by 20. With only the target pair left, C_0's lower is 2-L_C, while C_1's remains 3. Thus no controller event precedes the data clearing.

### 6.4 Controllers, selected candidate, and markers reset

C_1 drops at 3. This raises C_0's lower to 2, which remains strictly below 3; it is the next event. C_0 drops at 2 and lowers both target data thresholds by 20. The selected G drops next at 1+rho_s. Its removal leaves the target pair at its baseline thresholds, both negative.

All G are now off. Each occupied Q_k has lower alpha_k, whereas each occupied P_k still has lower b_k-L_M. The largest alpha is processed first. Removing Q_k raises P_k's lower to b_k, strictly below alpha_k; removing P_k then leaves the next smaller marker pair. Since

\[
\alpha_k>b_k>\alpha_{k-1}
\]

with gaps 1/(4q+4), the cleanup order is exactly Q_s,P_s,...,Q_1,P_1. All events are strictly above zero. Every helper is now off and the target code is stable at zero.

### 6.5 No empty switch can reactivate on descent

After the first descent event, the field is below Delta-21. It suffices to bound every empty lower by -21 along the trace:

- F switches: their only negative contribution is -1 from their own D_{j,0}; every other incident coefficient is positive. Hence ell_F>=-21.
- G switches: the marker contribution at completed prefixes gives either g_r, 1+rho_r, or 50+rho_r. During cleanup Q_k is removed before P_k; removing the negative Q coefficient first raises a candidate lower, and deleting P_k then returns it to the preceding completed prefix. A target pair is full, empty, or contains only its 0-switch, so its contribution is nonnegative. Source-lock contributions are nonnegative. Thus ell_G>=g_r>-5.
- Empty D_{j,0}: once removed it has no partner, source, or selected target candidate on, so its lower is at least -10+eta_j. Empty D_{j,1}: just after its removal the partner contribution can still cancel L_D, but the bound is -10+eta_j+d; subsequently it only increases until controllers clear. No selected target edge is present for an emptied wrong pair.
- An unselected empty P_k has lower at least b_k. An unselected Q_k has no occupied partner and has lower at least L_M+alpha_k+T_k-100q=10+alpha_k+T_k>0. Once a selected marker is deleted, all G and F are already off; its empty lower is b_k, alpha_k, or L_M+alpha_k as applicable.
- After C_1 is deleted, its lower is 3 or L_C+3. After C_0 is deleted, its lower is 2 because the target pair remains.

This proves the claimed uniform empty-upper bound and rules out reverse events and avalanches. Together with the explicit decreasing event order, it completes the descent proof.

## 7. Arbitrary words and all-size validity

Every command ends at precisely the same canonical encoding used for the next command's hypothesis. Induction on word length therefore proves correct execution of all finite command sequences. No commutation, invertibility, idempotence, acyclicity, or compatibility condition has been imposed on the f_s. State merges, resets, permutations, fixed points, and combinations of them are included.

The proof uses only m>=1 and q>=1. In cases where a listed block is empty (for example m=1, q=1, or a transition is a self-loop), omit that block. All separating inequalities above remain strict. The finite tests are checks of the implementation; they are not a replacement for this argument.

## 8. Quantitative strict margin

Set

\[
\gamma=\frac1{4(\max(m,q)+1)}.
\]

Each event's strict comparisons have slack at least gamma: chronology, unique winner against every other eligible switch, post-event stability of every switch, baseline stability, peak stability, and separation from leg endpoints. To check the tight cases, the within/between-data gaps are d; candidate gaps and marker-cleanup gaps are 1/(4q+4); within-rise-marker gaps are 1, and peak clearance is 1/2. All inter-block gaps and the global occupied/empty stability bounds proved above exceed 1/2. Thus gamma bounds every guard from below.

This margin is used for the bounded-error corollary. It is a sufficient global bound, not a claim of optimal robustness.
