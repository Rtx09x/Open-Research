# Exact level representations and decision boundaries

The finite waveform quotient decides realization given the ordered reversal levels, and exact switch minimization is decidable for rational reversal levels supplied as rational numbers. This changes if the input gives only computable Cauchy names. The distinction already appears with a fixed piecewise-linear template and a single unknown height. The model throughout is strict aligned quasistatic switching with a freely selectable common positive span.

## One pulse suffices for undecidable feasibility

Given a program $e$, define a nonnegative computable real $a_e$ to be zero if $e$ never halts and $2^{-(T+1)}$ if it halts after $T$ steps. Its Cauchy name is uniform in $e$. To approximate it within $2^{-k}$, simulate $e$ for $k$ steps and return the known value if it halts, or zero otherwise. A future halting time makes the error less than $2^{-k}$. Connecting the three vertices $(0,0),(1/2,a_e),(1,0)$ gives a continuous waveform with a computable uniform Cauchy name. Even though every amplitude here is rational, its name does not necessarily reveal the numerator and denominator.

Prescribe a two-state reset with distinct baselines. If $a_e=0$, the drive is constant and strict baseline stability prevents every flip. The reset is impossible. If $a_e>0$, a single bit with upper threshold $a_e/2$ and any negative lower threshold resets both states to its occupied code. Thus a total exact realizability algorithm on these names decides halting. This applies when the input names may be inspected as program text as well as when they are accessed by an approximation oracle.

This argument uses collapse of the height to zero. For a single pulse with promised positive height, scaling all thresholds and the common span by the same positive factor makes the exact switch count independent of the height. A positive lower bound on this single amplitude therefore precludes this particular obstruction.

## Promised-realizable tables with exact minima of one or three

There is also undecidability of **exact switch count when every instance is realizable**. Use two states $X,Y$ and two prescribed commands. The first waveform is

$$
P=(0,1,0),
$$

and must act as the identity. The second is

$$
Q_a=(0,1+a,0,1/2,0),
$$

and must reset both states to $Y$. The two commands stay nonnegative and have only positive excursions of size at least $1/2$. Assign rational fixed times to their displayed vertices. Varying $a$ changes the uniform waveform by at most the change in $a$, so the halting-name construction remains computable. The terminal excursion of $Q_a$ is denoted $R=(0,1/2,0)$.

**If $a>0$, the minimum is one.** Encode $X$ as off and $Y$ as on. Use the upper threshold $1+a/2$ and a negative lower threshold. The first command leaves both values unchanged. The first excursion of $Q_a$ sets the bit on, and its terminal excursion retains that value. No zero-bit device can encode two distinct states.

**If $a=0$, the minimum is three.** As $Q_0$ is $P$ followed by $R$ and $P$ is the identity, $R$ itself must reset both baselines to $Y$. Write $S$ for the short peak of $R$ from $X$. It contains both encoded supports. It cannot equal the baseline of $X$, since a stable zero baseline cannot start deleting on the descending part of a nonnegative pulse. If it equaled the baseline of $Y$, that configuration would be stable at both zero and $1/2$. Rising from $Y$ to $1/2$ would then leave it unchanged. The two short peaks would coincide. Their longer rises would also coincide, contradicting the two different outputs of $P$. Hence $S$ strictly contains both baselines and has at least two occupied bits. The longer rise from $X$ must strictly extend $S$. If the two sampled peaks coincided, the two falls would have the same endpoint. So at least three bits are required.

For a matching three-bit device, use $X=\varnothing$, $Y=\{u\}$ and two more bits $v,w$. From $X$ the short rise adds $v$ then $u$, and the short fall removes $v$. The long rise adds $w$ after those two additions, and the long fall removes $u,v,w$ in that order. From $Y$, both excursions hold. Use common span 2. Set the upper thresholds of the three selected ascending edges to $1/10,1/5,3/4$. Give the short selected deletion lower threshold $3/20$. Give the three long selected deletions lower thresholds $3/5,3/10,1/20$. These chosen ascending and descending cube edges are disjoint. On every unused edge use upper threshold $5/4$. All comparisons are strict. In particular the last long deletion at $1/20$ leaves the empty code at a field below its earliest upper threshold $1/10$. This device realizes $P$ and $PR=Q_0$ as required. Exact replay checks 15 events with minimum field margin $1/20$.

Thus the exact minimum on the promised-realizable family is 3 when the two positive peaks are equal and 1 when they differ. Feeding $a=a_e$ to any total exact-minimum algorithm would decide halting. The obstruction is present with known template times and exact fixed nonzero excursions. It still uses a parameter-dependent equality of two reversal levels, so it does not establish undecidability under a known positive separation between all distinct reversal levels.

## What a finite skeleton still decides

A supplied finite list of monotone legs with the complete **weak order** of their endpoints determines the normalized crossing words. The quotient then decides unbounded realizability without needing magnitudes. If the endpoints are computable reals and a known $\rho>0$ separates each pair that is distinct, approximations of error less than $\rho/8$ determine that order, including which entries coincide. This restores the unbounded decision for that promise. It does not by itself provide the exact comparisons of linear combinations of levels used in fixed-hardware threshold optimization.

For exact rational levels those linear comparisons already give the finite minimum-switch search. With computable level names and strictly interior chosen events, feasibility at a fixed switch count is semidecidable. Enumerate discrete traces and rational threshold assignments and certify all their strict comparisons using increasing precision. Rational assignments suffice whenever the strict real feasibility region is nonempty. Such a search confirms realizations with a positive margin, while the example above explains why it cannot always certify the absence of smaller realizations. Unrestricted black-box continuous waveforms need not supply any finite skeleton at all. The two reductions here already apply within fixed finite templates, so no assumption about detecting turns in a more general input is needed.
