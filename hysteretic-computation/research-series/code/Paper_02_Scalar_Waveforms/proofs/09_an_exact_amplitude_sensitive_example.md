# An exact amplitude-sensitive example

Use logical states $(A,B)\in\{0,1\}^2$. The four positive pulses implement identity, set $A$, set $A$, and set both. The four negative pulses implement identity, clear $B$, clear $B$, and clear both. Negative peak magnitudes are $K=(1,2,4,5)$ throughout. A positive pulse follows $0\to H_i\to0$, and a negative pulse follows $0\to-K_i\to0$. The model has strict aligned events, stable prescribed endpoints, and one common span $\Delta$.

The componentwise minimum resource vector $(n,\beta,d,h)$ is **$(2,2,0,0)$** for $H=(1,2,4,5)$ and **$(3,2,1,2)$** for $H=(1,2,9,10)$. Here $\beta$ counts the maximum events on a measured leg, $d$ is the highest threshold interaction degree, and $h$ counts nonconstant monomials. In the family $H=(1,2,6-\alpha,7)$, the first vector applies for every $0<\alpha\le1/4$, and the second applies at $\alpha=0$. All coordinates of each stated vector are attained in a single device. The term obstruction is stronger than a bound on degree or the number of installed switches. At the latter two amplitude choices at least two physical switches must have nonconstant lower thresholds, of arbitrary degree.

## Two-switch obstruction and amplitude boundary

Four distinct encoded states on two switches exhaust the Boolean cube. Every occupied lower is negative and every inactive upper is positive at every configuration, by zero stability. Thus positive pulses can only add on the outward leg and negative pulses can only delete on the outward leg. The return legs hold the peak configurations. Strong positive set-both identifies physical $11$ with logical $(1,1)$, and strong negative clear-both identifies physical $00$ with logical $(0,0)$. The two remaining logical states occupy the two singleton configurations. Permuting physical coordinates if needed identifies the physical and logical labels.

The edge $00\to10$ requires $U\in(H_1,H_2)$ and $-L\in(K_3,K_4)$. The edge $10\to11$ requires $U\in(H_3,H_4)$ and $-L\in(K_1,K_2)$. Both need the same $\Delta=U-L$, hence
$$
\Delta\in(5,7)\cap(H_3+1,H_4+2).
$$
The condition is also sufficient because additions and deletions can be set independently for each logical coordinate as autonomous switches once the two intervals overlap. With $H=(1,2,4,5)$, $A$ can use $(L_A,U_A)=(-4.5,1.5)$ and $B$ can use $(-1.5,4.5)$. With $H=(1,2,9,10)$ the intervals are disjoint. In the boundary family they intersect exactly when $\alpha>0$. For such $\alpha$ take
$$
\Delta=7-\alpha/2,\qquad
U_A=2-\alpha/4,\quad -L_A=5-\alpha/4,\qquad
U_B=6-3\alpha/4,\quad -L_B=1+\alpha/4.
$$

## Why a single interacting target cannot work

An autonomous switch has a fixed lower and upper threshold. If its encoded profile takes both values, its thresholds satisfy $L<0<U$. A positive pulse then either preserves its profile or sets it to one, and a negative pulse either preserves or clears it. The strongest commands force its profile to be zero at logical $(0,0)$ and one at $(1,1)$. The remaining two profile values leave only $A\wedge B$, $A\vee B$, $A$, and $B$. Under set-$A$, the AND profile would change to $B$, which is neither itself nor the constant one. Under clear-$B$, the OR profile would change to $A$, which is neither itself nor the constant zero. Thus every nonconstant autonomous profile must be $A$ or $B$. These two types have mutually exclusive span intervals at the separated amplitudes and at the boundary $\alpha=0$.

A switch with constant-zero encoded profile can temporarily activate on a positive pulse only if it can also deactivate before the final zero. Therefore $L>0$ and its outward trigger is $U>\Delta$. A constant-one switch can temporarily deactivate on a negative pulse only if it can reactivate before zero, requiring $U<0$ and outward magnitude $-L>\Delta$. Constant-one autonomous switches never move under positive pulses and constant-zero autonomous switches never move under negative pulses.

Now suppose the device has only one switch $x$ whose threshold depends on other switches. There must be at least one nonconstant autonomous profile. Otherwise $x$ alone distinguishes at most two baseline states. Since the spans for $A$ and $B$ cannot coexist, exactly one of the following cases applies.

**All nonconstant autonomous profiles are $B$.** Here $\Delta\in(H_3+1,H_4+2)$ exceeds even the largest absolute peak for the separated amplitudes or the boundary. All constant autonomous switches are therefore fixed throughout every commanded trace. Restrict to the two logical states with $B=0$, for which $x$ must distinguish the value of $A$. Their autonomous environment is fixed during the positive set-$A$ and all negative commands. In the fixed environment $x$ has $L_x<0<U_x$. The positive set-$A$ command forces its value to be $A$ on this fiber, and identity at $H_1$ together with set-$A$ at $H_2$ requires $U_x\in(1,2)$. The negative identity-through-$K_3$ tests and clear-both at $K_4$ require $-L_x\in(4,5)$. This forces $\Delta\in(5,7)$, a contradiction.

**All nonconstant autonomous profiles are $A$.** Here $\Delta\in(5,7)$ and no constant autonomous switch can move on a negative pulse, whose magnitude is at most five. Fix either value of $A$. The two logical states in that fiber have the same autonomous environment and must differ on $x$. The $K_2$ command clears $B$ while preserving $A$, and none of the autonomous thresholds move the encoded environment on that pulse. Since $x$ takes both baseline values in the fixed environment, $L_x<0<U_x$ there. A negative pulse can only clear its occupied value. Thus the assignment on each fiber is $x=B$, and the $K_1$ identity and $K_2$ toggle force $-L_x\in(1,2)$ separately for both fibers.

Compare the two rising legs at $H_3$ starting from $(1,0)$ and $(1,1)$. The $A$-type switches start on and stay on. All constant-zero switches remain off until at least $\Delta$, and constant-one switches stay on. In this common fixed environment $x$ therefore activates in the first run at $U_x=\Delta+L_x<\Delta-1<6$. This is below $H_3$ for both amplitude choices. The second run already has $x$ occupied. After the crossing the complete physical configurations agree at the same drive and phase. Their subsequent deterministic evolutions must agree. Yet $H_3$ preserves both of these distinct logical states. This contradicts the assumption of one interacting target.

For the special case of a single monomial into $x$, its active factors give the same conclusion. In the last comparison the autonomous factors all start either on or constant-zero. If the product includes constant-zero factors, it can first turn on only at the largest upward threshold among those factors, which exceeds $\Delta$. On descent, if all required factors were activated, it turns off at the largest corresponding lower threshold. Those events come too late to prevent the merger of the two $H_3$ prefixes. A term with only initially present factors is already constant throughout those prefixes. The collision argument also covers arbitrary functions of the autonomous environment.

It follows that every realization needs $d\ge1$ and $h\ge2$ in these cases. Separately, from logical $(0,0)$ the positive commands at $H_1,H_2,H_4$ have distinct outcomes. The shared ascending path must therefore have three distinct peaks. If two of those peaks were equal, the state would be stable in the whole intervening drive interval, and the longer descent would reach the shorter peak at the same configuration and drive. It would produce the same output. Three distinct ascending peaks force at least two rising events in one leg, giving $\beta\ge2$.

## Three switches attaining all bounds together

Use independent switch $b$ for logical $B$ and encode logical $A=0$ as $(r,s)=10$ and $A=1$ as $(r,s)=01$. Set
$$
U_r(0)=-2,\quad U_r(1)=\Delta+1,\qquad
U_s(0)=\Delta-4.5,\quad U_s(1)=1.5,\qquad
L_b=-1.5,\quad U_b=\Delta-1.5 .
$$
The arguments of $U_r,U_s$ are their partner bits. Use $\Delta=11$ for $H=(1,2,9,10)$ and $\Delta=8$ for $H=(1,2,6,7)$. Each of the thresholds for $r,s$ has one nonconstant affine interaction.

A positive set-$A$ pulse adds $s$ at $1.5$ and removes $r$ at $1$ on the return. A negative clear-$A$ pulse removes $s$ at $-4.5$ and adds $r$ at $-2$ on the return. The encodings already at the requested $A$ value stay unchanged. The independent switch implements exactly the required $B$ changes at $-\!1.5$ and $\Delta-1.5$. These are all distinct from the other event levels on the same leg. The post-event states are strictly stable under both branches. A leg makes at most two flips, even when both logical values change. This attains $(3,2,1,2)$, whereas the original $00,11$ doublet also works but uses three flips on some legs.

I ran exact rational dynamics for the matched autonomous case, both three-switch doublets at both nonoverlapping choices, and the positive deformations $\alpha=1/4,1/1024$. All 224 commanded traces passed. Each autonomous variant used 16 flips over its 32 traces. Each doublet variant used 24 flips, with maximum $\beta=3$ for the original encoding and $\beta=2$ for the complementary encoding.

## Consequence for Cauchy-name inputs

The signed designated drive levels, including zero, retain their strict order with every neighboring gap at least one for the entire deformation interval $0\le\alpha\le1/4$. Nevertheless the minimum switch count is two if $\alpha>0$ and three at $\alpha=0$.

Given a machine, define $\alpha=0$ if it never halts and $\alpha=2^{-(T+2)}$ if it halts after $T$ steps. This always lies in the permitted interval and is always rational. A uniform algorithm gives rational approximations within $2^{-p}$ by simulating for $p$ steps and returning zero if no halt has been found. Such approximation algorithms uniformly give Cauchy names of the prescribed levels. An algorithm which always returned the exact minimum switch count from those names would therefore decide halting. The obstruction holds under the stated promise of rational, separated levels and this fixed finite four-state, eight-command family. An explicit numerator-and-denominator representation provides stronger input and is the case covered by the exact rational oracle. Exact rational oracle
