# A compact two-bank reciprocal construction

## 1. Scope and theorem

An explicitly supplied finite transition table has m states and q ordered commands, with f_s:[m]->[m]. A physical switch x_i is binary and has lower threshold

ell_i(x) = a_i + sum_{j!=i} W_ij x_j,
    upper_i(x) = ell_i(x) + Delta.

The diagonal is zero, W is symmetric, and Delta>0 is common. A command is 0 -> H_s -> 0, with freely designed 0<H_1<...<H_q. Baseline and peak stability are strict; each event is a unique strictly interior winner and lands strictly stably. Only additions occur on the rise and deletions on the fall. All helpers are counted and reset. Both signs and unrestricted degree are allowed.

Put k=ceil(log2 m), m>=2. For every integer u>=0 with a=2^u<=m, put b=ceil(m/a). There is a construction with

N <= 4k + a + b + 2 a q k + 2q + 2.                 (1)

Two companion constructions give

N = 4k + a + b + mq + 2q + 2,                     (2)
    N = 4k + a + b + 2mk + 2q + 2.                    (3)

All are polynomial-time rational constructors, not searches for numerical parameters. For every fixed q, (1) implies N=O_q(sqrt(m log m)). The theorem applies to every transition table, including noncommuting commands, cycles, resets, and transient states. It does not assert that these counts are exact instance minima.

The one-state case requires no switches when only logical state transitions are specified; it is treated separately in the implementation.

## 2. Binary memory and source addresses

Label logical states by integers 0,...,m-1 and write their k-bit binary expansions. For every bit position j and bit value v, use a pair D_{j,v,0},D_{j,v,1}. A baseline code occupies both members of exactly the k pairs corresponding to its binary expansion. Thus the installed data bank has 4k switches and a code has weight 2k.

Split each source i into the two addresses

A(i)=i mod a,  B(i)=floor(i/a).

There are a source switches F^A_t and b source switches F^B_t. On the rise exactly one in each bank is captured. Bank A reads the lowest u data bits; bank B reads the remaining k-u bits. An incomplete final address row causes no problem: only the original m logical states are required as baselines, and every requested destination is one of them.

## 3. Candidate rules: the three constructions

A candidate G has a rectangular source predicate S_A x S_B, a set of target data pairs, and a subset T of commands on which it is retained during the write phase.

A candidate is blocked by every source switch outside its allowed subset in either bank. Consequently it is active exactly when both source addresses are allowed. Its interactions with its target data pairs are +20 to the 0-member and -20 to the 1-member. A complete target pair therefore contributes zero to the candidate's own threshold.

The following three libraries have two crucial properties: each source activates a constant c candidates, and each command retains a constant l candidates at that source. Moreover, the retained candidates collectively protect precisely the k desired target pairs, and never a wrong pair.

### Column-bit library, proving (1)

For each address alpha in bank A, command s, output bit j, and value v, define

S_A={alpha},
    S_B={ beta : alpha+a*beta<m and bit_j(f_s(alpha+a*beta))=v },
    targets={(j,v)}, T={s}.

Omit empty S_B. There are R<=2aqk candidates. At every valid source, exactly one value v is selected for each (s,j), so c=qk. On command s, exactly k candidates are retained, so l=k.

This is a constructive decomposition of the specified table, not an assumption that the table has special structure.

### Entry library, proving (2)

For every (i,s), use the singleton address predicate of i, target all k pairs representing f_s(i), and set T={s}. There are R=mq candidates, c=q, l=1.

### Row-bit library, proving (3)

For every (i,j,v), use the singleton address predicate of i, target pair (j,v), and set T={s:bit_j(f_s(i))=v}. Retain both v choices even if one has empty T. There are R=2mk candidates, c=2k, and l=k.

## 4. Explicit parameters

Give the R candidates distinct rho_r=(r+1)/(4(R+1)), for r=0,...,R-1. Let

d=1/[4(2k+1)], eta_h=(2h+1)d, h=0,...,2k-1,
    LD=20c+50, LC=40k+60, LM=100c+10,
    B=1000(k+q+c+1), RC=B/4,
    p_s=B+4s, t_s=p_s+1,                  s=1,...,q,
    beta_s=(2s-1)/(4q+4), alpha_s=2s/(4q+4),
    T_1=55c-49l, T_s=0 for s>1,
    RP_s=p_s-beta_s-100c,
    RQ_s=t_s-alpha_s-T_s+100c,
    Lock=t_q+100+k.

Since 1<=l<=c, 6c<=T_1<=55c. RP_s and RQ_s are positive.

The +k in Lock is important: an inactive source can read k occupied data coordinates. Omitting that dependence would leave an all-size gap when k is large. The delivered implementation includes it.

There are also two controllers C_0,C_1 and q marker pairs P_s,Q_s.

### Biases

For h=2j+v:

a(D_{j,v,0}) = -10+eta_h,
    a(D_{j,v,1}) = LD-10+eta_h+d,
    a(F^A_t) = -20,
    a(F^B_t) = -20+1/4,
    a(G_r) = -5+rho_r,
    a(C_0)=2-40k, a(C_1)=LC+3,
    a(P_s)=beta_s, a(Q_s)=LM+alpha_s.

### All undirected edges

Every specified edge is symmetric; unlisted edges are zero.

* Each data pair has internal edge -LD.
* A source switch has edge -1 to the 0-member of every data pair matching its address bits. It reads only its own block of bits.
* Distinct source switches in the same bank have edge Lock; the two banks have no edges between them.
* Each candidate has edge Lock to each excluded source address, +20 to the 0-member of each target pair, and -20 to its 1-member.
* C_0 has edge +20 to every data switch and edge -LC to C_1.
* C_1 has edge RC to every source switch.
* P_s--Q_s has edge -LM.
* Each source switch has edge RP_s/2 to P_s and RQ_s/2 to Q_s.
* Every candidate G_r has edge +100 to P_s and edge w_{r,s}-100 to Q_s, where, writing z_{r,s}=1 if s belongs to that candidate's command set T and 0 otherwise,

w_{r,1}=55-49z_{r,1},
    w_{r,s}=49(z_{r,s-1}-z_{r,s}) for s>1.

Hence, for every candidate,

-5+rho_r + sum_{h<=s}w_{r,h}
       = 1+rho_r if z_{r,s}=1,
         50+rho_r otherwise.                         (4)

At each valid source, summing w across the c active candidates gives T_s, because exactly l are selected at every stage. This is the balancing identity needed for the shared markers. An arbitrary unbalanced rectangle cover cannot simply be substituted into this construction.

## 5. Choosing one common span

After defining a and W, let

L=max_i ( |a_i| + sum_j |W_ij| ),
    Delta=4L+4,   H_s=Delta+t_s+1/2.                  (5)

For every binary configuration, |ell_i|<=L. Every rising event lies at Delta+ell_i>=3L+4>L. Thus occupied lower-threshold stability on the rise is automatic. Every descending event lies at ell_i<=L, while any empty upper threshold is at least 3L+4. Thus empty upper-threshold stability after descending events is automatic.

This separates the two directions. The remaining work is to check rising winners and empty upper stability, descending winners and occupied lower stability, and strict endpoints. Those checks follow below.

## 6. Rising trajectory

### 6.1 Capture the source addresses

At the baseline code of i, the correct A source has lower -20-u and the correct B source has lower -20+1/4-(k-u). Each wrong source in the same bank has lower at least one greater, since at least one read bit disagrees. The 1/4 offset prevents ties between the two correct sources. Both correct sources activate before any absent data pair (whose first offset is greater than -10).

The first captured source inhibits all others in its own bank by Lock. When later data filling makes all address bits present, an inactive source still has lower at least Lock-20-k>t_q+1/2. Candidates incident to an occupied source are exactly the blocked ones; every active candidate has zero interaction with both captured source switches. This prevents candidate activation from feeding back onto the source memory.

No false source can win before the true source of its own bank. This argument does not require equal block sizes or any particular ordering between the two true sources.

### 6.2 Fill all absent data pairs

The k absent pairs fill in increasing pair index h. Their two event offsets are -10+eta_h and -10+eta_h+d. Source readers of an absent pair are all inactive, so they do not change these offsets. After the first member activates, the second's upper becomes exactly the later offset; there is no avalanche.

During a partial fill, a candidate receives an extra +20 from that pair if it targets it, never a negative contribution. Thus filling cannot cause premature candidate activation. Completed pairs cancel their contributions. All filling finishes below offset -9.5.

C_0's offset increases from 2 to 40k+2. C_1, markers, and blocked candidates remain later.

### 6.3 Activate candidates and controllers

Exactly the c candidates allowed by the captured addresses activate, in increasing rho, at offsets -5+rho. Their target data pairs are complete and their source-blocking edges all lead to inactive sources, so these are their actual thresholds. They do not interact with one another.

C_0 then activates at offset 40k+2. C_1, whose two source inputs contribute 2RC, activates next at 3+2RC=B/2+3. This exceeds 40k+2 and is below every marker preactivation threshold, since B is much larger than k and c. After C_1 activates, C_0's lower becomes -58.

### 6.4 Activate marker pairs through command s

With both sources occupied, their contributions to a marker sum to RP_h or RQ_h. Summing candidate contributions gives 100c at P_h and T_h-100c at Q_h. Therefore P_h activates at offset p_h and Q_h, after P_h, at offset t_h=p_h+1. Before P_h, Q_h's offset is LM+t_h.

The c active candidates shift according to (4). Blocked candidates have at least one Lock contribution and remain above the largest commanded offset, including at partially activated marker pairs. Source inputs receive only positive marker contributions. The peak H_s ends strictly halfway between t_s and the next marker event; when s=q there is no subsequent marker. No additional event occurs.

## 7. Descent, write, and complete reset

### 7.1 Both source switches fall first

The source in a bank reading k_g bits, with bias offset sigma_g in {0,1/4}, has lower

h_g(s)=-20+sigma_g-k_g+RC+ (1/2)sum_{r<=s}(RP_r+RQ_r).

The two source levels differ by an integer plus 1/4, so are distinct. They both exceed t_s. For s=1, subtracting t_1 gives

RC-20+sigma_g-k_g - [1+beta_1+alpha_1+T_1]/2 > 0,

because RC=250(k+q+c+1), k_g<=k, beta_1+alpha_1<1, and T_1<=55c. For later s the difference only increases by a positive amount: RP_s+RQ_s>2B and the next t level increases by 4 (using T_s=0 for s>1).

Before source removal Q_h has lower t_h and P_h has lower p_h-LM. C_1's lower is 3+2RC=B/2+3. These are below both source events; candidates are below 51, and data lowers below 20c+11, also below t_s. After removing one source, marker and C_1 lowers decrease, while the other source's lower is unchanged. Consequently the second source is indeed next among these high-level controls.

### 7.2 Remove unselected candidates

After both source switches are off, P_h has lower beta_h-LM+100c=beta_h-10, while Q_h has lower alpha_h+sum_active(w_{r,h}-100)<=alpha_h because every w_{r,h}<=55<100. Removing candidates only increases these marker lowers toward their small final values, never beyond them.

The unselected candidates now fall in decreasing rho at 50+rho. While they are removed, all data pairs remain intact. Their lowers are below 50: for a full pair, the 1-member is 10+eta+d-20z<=10.5 and the 0-member is 10+eta-LD+20z<-39, where z<=c counts still-occupied candidates targeting it. Thus no data event intervenes.

### 7.3 Write the binary destination

Only retained candidates remain. They protect precisely the k target pairs of f_s(i), with at least one candidate per pair and none targeting a wrong pair. For a target pair, both lowers remain strictly negative, since

ell_1=10+eta+d-20z<0,
    ell_0=10+eta-LD+20z<0, 1<=z<=c.

Every wrong pair has z=0. Its 1-member falls at 10+eta+d, then its 0-member falls at 10+eta. These events occur in decreasing pair index, strictly before the controllers.

No retained candidate targets a wrong pair, so a partial deletion does not disturb any retained candidate's lower. Its complete correct target pairs continue to cancel exactly. Thus all retained candidates stay at 1+rho through this phase.

### 7.4 Clear controllers, candidates, and markers

After source clearing, C_1 has lower 3 and falls there. Exactly k data pairs now remain, so removal of C_1 raises C_0's lower to 2, strictly below 3. C_0 falls at 2. All surviving data lowers only decrease at that event.

Retained candidates fall in decreasing rho at 1+rho. Their removal leaves complete data pairs stable. When every candidate is gone, Q_h has lower alpha_h while its P_h is on; P_h remains negative until Q_h falls, after which its lower is beta_h. Thus marker pairs clear in decreasing h, Q_h then P_h. Their event levels lie strictly between zero and 1/2.

The final configuration contains exactly the k target data pairs and no helper. It is the canonical code of f_s(i). Induction on arbitrary command words proves unlimited nominal reuse without external resets.

## 8. Quantitative resources and precision

There are 4k data switches, a+b source switches, R candidates, two controllers and 2q marker switches. This proves (1)-(3). On command s:

additions = deletions = 2k+c+2s+4,
    maximum occupied switches = 4k+c+2s+4.            (6)

For the column-bit construction c=qk. At fixed q the activity and maximum occupancy are O(log m), even though installed hardware is O(sqrt(m log m)).

There are at most **2q+14 distinct nonzero interaction strengths** across the whole device. The nine basic values are -LD, 20, -20, -1, Lock, RC, -LC, 100, -LM. Candidate-to-Q values belong to {-94,-45,-51,-149,-100}. Source-to-marker values add at most 2q more. Some values may coincide, reducing this number. Biases need not come from a fixed-size palette.

All coefficients are rational with polynomially bounded numerators and denominators in m,q. A common denominator divides 32(2k+1)(R+1)(q+1); clearing it also clears Delta and every peak. Magnitudes then remain polynomial in m,q, so every scalar has O(log(m+q)) description bits. Dense wiring and increasing numerical resolution are allowed and explicitly charged as separate resources; this is not a bounded-degree or fixed-resolution theorem.

## 9. Small margins, bounded errors, and amplitude normalization

Every strict guard is a rational number on the common denominator grid above. Thus a conservative all-size margin is

gamma = 1/[32(2k+1)(R+1)(q+1)].

Let M=4k+c+2q+4. Under static errors of magnitude at most epsilon on each bias, edge (including nominal zeros), common span, and peak, any threshold along a nominal trace moves by at most (M+2)epsilon. Consequently epsilon<=gamma/[4(M+2)] preserves every guard by at least gamma/2. The proof is induction on events and then commands. This is a sufficient, not optimal, static-error guarantee; it is not a theorem about thermal activation, finite-rate dynamics, or arbitrary time-dependent races.

The construction has peaks Delta+z_s with z_s=t_s+1/2>0. The reference span-lifting argument applies unchanged: increase Delta to Delta' while keeping a,W and z_s fixed, then positively rescale. Every fixed desired span and every positive headroom above it can accommodate the commands. Margins shrink under that rescaling. Arbitrarily prescribed individual command heights are not obtained.

## 10. What is and is not solved

This is a stronger universal reciprocal size ceiling and an explicit compiler, with much smaller activity and occupancy than the prior one-hot construction for growing state counts at fixed q. Together with the finite-palette counting theorem in the next note it gives a matching worst-case growth law for a broad specified class.

It does not compute the absolute minimum of each arbitrary table, prove efficient unrestricted optimal synthesis, resolve the directed one-parent or prescribed-height two-parent questions, or allow arbitrary avalanche/reversal rules. No optimality claim is made for the numerical constants or the literal counts in (1)-(3).
