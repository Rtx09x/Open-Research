# Sparse synthesis at prescribed pulse heights

The two-neighbor decoder is extended to prescribed numerical pulse heights. Its coefficients provide two-input realization in the stated amplitude regime and three-input realization for any finite strictly ordered list of positive peaks.

All statements use the strict directed affine common-span model in `MODEL_AND_CLAIM_SCOPE.md`. The peaks are strictly ordered positive rational numbers. Equal peaks can only name identical actions; otherwise determinism alone rejects the specification. No efficiency or exact hardware minimality is inferred from a sufficient construction.

## 1. Decoder and hardware count

Let the table be f_s(i), with m>=1 and q>=1. Encode logical state i by the single occupied data bit D_i. All auxiliaries start and end at zero. Use controllers B,C,J, source tags F_i and row rails I_i, marker rails M_s, and complements N_s for s=2,...,q.

At the readout time, the intended values are I_i=1 for the original source i only, M_r=1 exactly for r<=s, and N_r=1-M_r. Form

\[
V_r=M_r\wedge N_{r+1}\quad(r<q),\qquad V_q=M_q,
\]

\[
Y_{ir}=I_i\wedge V_r,\qquad
R_j=\bigvee_{f_r(i)=j}Y_{ir}.
\]

Use binary OR trees, an empty OR gate for an empty list, and the term itself for a singleton. The G gates are indexed topologically. At settled evaluation exactly one term Y is true. Consequently every true OR has exactly one active operand. This exclusivity is used in cleanup; an arbitrary overlapping Boolean OR network cannot be substituted without a new proof.

Let z be the number of destinations with no terms. There are q-1 stage ANDs, mq term ANDs, and mq-m+2z OR gates. Thus

\[
G=2mq+q-m+2z-1,
\]

and including all controllers and rails,

\[
N=3m+2q+2+G
 =2m+2mq+3q+2z+1
 \le4m+2mq+3q+1.
\]

Write eta_i=i/(m+1), zeta_s=s/(q+1), and use a positive unit u. Define

\[
b_g=(10+g/(G+1))u.
\]

For a stage AND take E=400u; for a term AND E=150u. Its evaluation lower threshold is

\[
L_g^{\rm eval}=2E+b_g-E(x+y).
\]

For an OR let A_g=(101-g/(G+1))u and use

\[
L_g^{\rm eval}=A_g-(A_g-b_g)\sum x.
\]

Write these expressions uniformly as A_g plus a sum of one or two input terms, with the evident empty-input OR case.

False stage ANDs clear in bands (410,411)u or (810,811)u; false term ANDs in (160,161)u or (310,311)u; false ORs in (100,101)u. These bands order logical dependencies correctly. False ORs in a tree clear in topological order because A_g decreases with g. A true gate has lower threshold b_g after settling. True gates therefore clear in reverse topological order in (10,11)u, before their still-true inputs clear. The one-active-operand property makes that assertion valid for ORs as well as ANDs.

## 2. Two incoming connections: arbitrary prescribed peaks below a factor-two spread

### Theorem

For every table and prescribed

\[
0<H_1<\cdots<H_q<2H_1,
\]

there is a strict realization with at most N as above and at most two incoming threshold connections per switch. Adjacent peak gaps can be arbitrarily unequal or arbitrarily small. The physical peaks are not rescaled or replaced.

### Coefficients

Put L=H_1, H=H_q and

\[
\delta=L-H/2>0,\quad u=\delta/10000,\quad
\Delta=(L+H/2)/2,
\]

\[
c_C=H/2,\qquad T=H-\Delta+\delta/4.
\]

Equivalently Delta=L-delta/2, c_C=Delta-delta/2, and T=c_C-delta/4. Set the following **lower** thresholds:

\[
\begin{aligned}
\ell_B&=u,\\
\ell_C&=-90u+(c_C+90u)B,\\
\ell_J&=-80u+100uB,\\
\ell_{D_i}&=(-1+\eta_i)u+50uJ-60uR_i,\\
\ell_{F_i}&=(5+\eta_i)u-50uD_i+(T+45u)B,\\
\ell_{I_i}&=(3+\eta_i)u+TC-(T-1300u)F_i.
\end{aligned}
\]

Select marker event levels

\[
a_1=(\Delta+1400u+L)/2,\qquad
a_s=(H_{s-1}+H_s)/2\quad(s\ge2).
\]

Use

\[
\ell_{M_s}=(5+\zeta_s)u+
[a_s-\Delta-(5+\zeta_s)u]C,
\]

\[
\ell_{N_s}=(7+\zeta_s)u+1305uC+2600uM_s
\quad(s\ge2).
\]

Each decoder gate uses its evaluation lower threshold L_g^eval directly. Upper thresholds add the same Delta.

### Rising trajectory

All baselines are strictly stable. Only the original source tag F_i activates. The ordered preparation events occur at

- C: Delta-90u;
- J: Delta-80u;
- F_i: Delta+(-45+eta_i)u;
- B: Delta+u;
- the missing data bits: Delta+(49+eta_j)u;
- decoder charging, in reverse dependency order: ORs near Delta+100u, term ANDs near Delta+310u, stage ANDs near Delta+810u;
- I_i: Delta+(1303+eta_i)u;
- all N_s: Delta+(1312+zeta_s)u;
- marker prefix M_1,...,M_s at a_1,...,a_s for command s.

When B rises, an inactive F_j is locked. After all data bits fill, its upper threshold is Delta+T+eta_j u > H. The other I_j have upper threshold Delta+T+(3+eta_j)u > H. They therefore remain off at every commanded peak, not merely the smallest one.

Before their charging events, a gate's internal predecessors and external inputs are zero. Charging descendants before predecessors is valid because all input coefficients in the decoder are negative: subsequent input rises can only lower the threshold of an already occupied descendant. All decoder lower values remain in bands well below the rising field.

We have Delta+1400u=L-0.36delta and a_1=L-0.18delta. Thus all preparation is below a_1, and a_1<H_1. For s>=2, a_s is strictly between H_{s-1} and H_s. Exactly the requested prefix is charged. Large shifts in tag and control thresholds are safe because their resulting occupied lower thresholds stay below the event field. In particular T<c_C<Delta and all gate/complement bands are small compared with Delta.

### Descending trajectory

The controller C first clears at c_C. Indeed every active marker has lower a_s-Delta < H-Delta < c_C, the active tag is at T+eta_i u<c_C, and complement and decoder levels are much lower. C clearing moves the marker lower thresholds to (5+zeta_s)u and moves the complements to their evaluation levels. It also lowers the selected I_i threshold; inactive I_j remain stable because their post-C upper thresholds exceed c_C.

F_i clears next at T+eta_i u. This places I_i at lower (3+eta_i)u without losing its row signal. The identity of the original source remains available through evaluation.

The false N_s clear at (2607+zeta_s)u. The remaining N_s equal 1-M_s. The decoder then deletes false gates in the bands from Section 1. Consequently only R_{f_s(i)} is true at data readout. Every wrong data bit clears at (49+eta_j)u; the desired one has negative lower threshold and stays on.

J clears at 20u. This makes the selected data bit stable even after its output rail clears. True decoder gates clear in reverse topological order at their b_g values, then the remaining N_s near 7u, markers near 5u, I_i near 3u, and B at u. This returns every auxiliary to zero. When B clears, all reopened inactive upper thresholds remain far above u. No removed bit reactivates.

All same-band values have distinct rational offsets. At every event the opposite thresholds are safely separated in the stated bands. The strict endpoint, winner, and post-event inequalities therefore hold. The ending state is exactly the one-hot target. Induction proves correctness for every input sequence.

## 3. Why this architecture cannot simply be retuned past factor two

### Proposition: a template obstruction, not a global degree-two obstruction

Suppose m>=2 and a design retains the following features of the direct architecture:

1. B is autonomous, zero at every baseline, and turns on and off under the smallest pulse.
2. Every data bit D_j and B are one at each commanded peak.
3. The tag F_j reads only D_j and B and is one exactly when j was the source.

The coefficients and event times may otherwise be retuned arbitrarily. Such a strict device necessarily satisfies

\[
H_q<2H_1.
\]

**Proof.** Since B is autonomous and clears strictly before baseline zero, its fixed lower threshold is positive. Its upper threshold is below H_1, so Delta<H_1.

Fix a tag F_j and let lambda_j be its lower threshold in environment (D_j,B)=(1,1). From source j it is on at peak H_1, hence lambda_j<H_1. From another source it is off at peak H_q in the same parent environment, hence lambda_j+Delta>H_q. Combining gives H_q<lambda_j+Delta<2H_1. QED.

Section 2 achieves every strict ratio below two with this architecture. The boundary is thus exact for that design pattern. It rules out the idea that a harmless rescaling of its constants settles the full prescribed-height question. It does **not** rule out a different two-neighbor device, a different encoding, additional auxiliaries, or a different capture/readout scheme.

## 4. Three incoming connections suffice at every prescribed positive height

### Theorem

For every table and arbitrary prescribed rational 0<H_1<...<H_q, a strict common-span realization exists with the same direct bound N<=4m+2mq+3q+1 and maximum incoming degree three. Only decoder gates need the third input. Every height is used in its original units.

### Coefficients

Put

\[
u=H_1/10000,\qquad \Delta=10H_q,\qquad K=2H_q.
\]

The symbol u here is the small physical unit, not an upper threshold. Define

\[
\begin{aligned}
\ell_B&=80u-\Delta+(\Delta-50u)C,\\
\ell_C&=8u+(992u-\Delta)B,\\
\ell_J&=20u+(80u-\Delta)B,\\
\ell_{D_i}&=(90+\eta_i)u-\Delta+(\Delta-40u)J-60uR_i,\\
\ell_{F_i}&=(140+\eta_i)u-\Delta-100uD_i+(\Delta+20u)B,\\
\ell_{I_i}&=(3+\eta_i)u+(1097u-\Delta+K)C-KF_i.
\end{aligned}
\]

With H_0=0, set a_s=(H_{s-1}+H_s)/2 and

\[
\ell_{M_s}=(5+\zeta_s)u+
[a_s-\Delta-(5+\zeta_s)u]C,
\]

\[
\ell_{N_s}=(7+\zeta_s)u+(1193u-\Delta)C+(\Delta+800u)M_s.
\]

For decoder gate g let v_g=(901-g/(G+1))u. If its evaluation lower threshold from Section 1 is A_g+sum_x w_gx x, assign

\[
\ell_g=v_g-\Delta+(A_g+\Delta-v_g)C+\sum_x w_{gx}x.
\]

Thus each decoder gate has its at most two operands plus C. Every other switch still has at most two incoming connections. No many-body coefficient is introduced.

### Rising trajectory

The only source tag F_i charges at (40+eta_i)u. B charges at 80u, locking other tags and enabling the following clock. All missing data bits fill at (90+eta_j)u; J then charges at 100u. The decoder gates charge at their distinct v_g in (900,901)u in reverse topological order, while their external inputs are still zero. This is possible because their charge lower thresholds are shifted down by Delta when C=0.

C charges at 1000u. It replaces each already occupied gate's charge threshold with its evaluation threshold, which is at most 811u. It therefore causes no reverse event. The selected row input charges near 1100u, all complements near 1200u, and markers at a_s. Since a_1=H_1/2=5000u, all preparation has completed before any marker or commanded peak.

An unselected source rail has upper threshold K+(1100+eta_j)u>H_q. An unselected tag has upper at least Delta+(60+eta_j)u>H_q after the data fill. The source is therefore retained for arbitrarily large peak ratios. When a marker turns on it raises its already occupied complement's lower threshold only to (2000+zeta_s)u, below the marker field >=5000u.

The controller pair follows 00 -> 10 -> 11 on ascent, using B at 80u and C at 1000u. Its occupied lower thresholds are safe after each event.

### Descending evaluation and reset

1. False complements clear near 2000u. Active markers themselves have negative lower thresholds a_s-Delta and do not erase this input information prematurely.
2. False stage ANDs, term ANDs and ORs clear in the bands of Section 1. The target output becomes one-hot.
3. The active source tag clears at (60+eta_i)u. I_i stays occupied: even after this change its lower threshold is (1100+eta_i)u-Delta+K<0.
4. Wrong data bits clear at (50+eta_j)u, while the true output holds the desired data bit.
5. B clears at 30u. This raises the lower thresholds of J and C to 20u and 8u respectively, both below the current field. Tag upper thresholds reopen only above 40u, so all cleared tags stay off.
6. J clears at 20u, protecting the target data bit against loss of its output rail.
7. True decoder gates clear at b_g in reverse topological order, using the one-active-input OR property.
8. C clears at 8u. All gates are already off. Their new upper thresholds are v_g plus input terms; even with two active stage-AND operands this exceeds 100u, so none can reactivate. I_i's lower becomes (3+eta_i)u. True N_s lower to (7+zeta_s)u, and active M_s lower to (5+zeta_s)u.
9. The remaining N_s, markers and I_i clear in that order. Only the correct data bit survives.

Every event band is strictly separated. The row, gate and marker offsets separate all events within a band. Input loss after false or true gate removal raises rather than lowers that gate's upper threshold, except at C reset; the explicit 100u bound handles that exception. The selected data lower threshold remains negative after J and after its target rail clear. Thus all post-event and final stability requirements hold.

The independent controller is now a two-switch clock instead of an autonomous lock. Accordingly the architecture no longer forces Delta<H_1. The third connection on each gate supplies its charge/evaluate phase change. These are exactly the changes that bypass Section 3's obstruction.

## 5. One fixed device for uncertain amplitudes

Let command s have a closed allowed interval [L_s,U_s] with

\[
0<L_1\le U_1<L_2\le U_2<\cdots<L_q\le U_q.
\]

For the two-neighbor theorem additionally require U_q<2L_1. In its formulas use L=L_1 and H=U_q. Keep a_1 as before, and for s>=2 use a_s=(U_{s-1}+L_s)/2.

For the three-neighbor theorem no spread restriction is required. Use u=L_1/10000, Delta=10U_q, K=2U_q, a_1=L_1/2 and a_s=(U_{s-1}+L_s)/2 for s>=2.

All coefficients are chosen once, independent of the actual heights. Every allowed peak for command s lies after marker s and before marker s+1. No preparation or cleanup event moves with the chosen height. All earlier inequalities used only the extreme L_1,U_q bounds, so the same strict trace and target hold throughout the box. Different occurrences of a command may use different heights in its interval: canonical return makes the proof compositional.

This is an amplitude-uncertainty result. It does not cover arbitrary within-leg drive jitter, finite switching delay, or unlimited coefficient errors. For a fixed design, its minimum strict comparison slack gamma also supplies an absolute coefficient-noise margin: with incoming cap k, perturbing each existing coefficient, bias, common span and commanded endpoint by less than gamma/(2k+6) preserves the trace. This conservative bound follows by comparing at most two perturbed thresholds, each involving at most k parent coefficients and the common span. Absent links must remain absent. No size-independent optimal manufacturing tolerance is claimed.

## 6. Tests and remaining boundary

`code/compilers.py` contains the rational formulas and an exact integer event simulator. `code/run_tests.py` checks the reference construction and both prescribed-height compilers; `code/robust_controls.py` checks uncertain-height designs at corners and interior points. The retained witness for the three-neighbor theorem uses commanded heights 10^-12, 1 and 10^12, demonstrating that the implementation is not silently replacing a wide-range input by closely spaced surrogate pulses.

The finite replays exercise the formulas; the all-size and whole-interval statements follow from the inequalities above. Full two-neighbor universality at arbitrary prescribed peaks remains open in this extension. The three-neighbor theorem is not a disguised answer to that two-neighbor question.
