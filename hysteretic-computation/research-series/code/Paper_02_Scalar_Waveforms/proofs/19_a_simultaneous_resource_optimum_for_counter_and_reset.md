# A simultaneous resource optimum for counter and reset

The short positive pulse advances a three-state counter, \(0\to1\to2\to0\), and the long pulse resets every state to zero. Both start and end at zero. With a unit slew and one time unit of held-drive settling per event, and with the longest peak fixed at one, the simultaneous resource minimum is

| Resource | Minimum |
|---|---:|
| Installed switches | 3 |
| Maximum events on a measured leg | 2 |
| Maximum interaction degree | 1 |
| Nonconstant threshold terms | 3 |
| Dyadic grid bits | 1 |
| Worst completion time | 6 |

A hand construction attains all six coordinates. The lower bounds allow arbitrary switch counts, arbitrary multilinear degree, any positive common span, and any permitted dyadic short peak. They use strict baseline and peak stability, deterministic crossings, and monotone occupation on each commanded leg. No threshold feasibility solver enters the proof or replay. Original table and hand witness · Exact verification receipt

## Cycle and ordered-height pruning rules

Write \(E_i\) for baseline \(i\) and \(P_i(H)\) for the stable peak reached by a pulse of height \(H\). For any permutation cycle of length \(m>1\) in one command, its \(m\) peaks are distinct since they descend to distinct destinations. No such peak equals any baseline \(E_j\). If it did, strict stability of \(E_j\) at both zero and \(H\) would make that configuration stable at every intermediate drive. The peak would descend to \(j\), and the command would fix \(j\), contrary to its belonging to the nontrivial cycle. The \(2m\) distinct configurations force at least \(\lceil\log_2(2m)\rceil\) installed switches. For this counter that means at least three.

For increasing heights \(H_s\), each source follows one rising prefix, so its peak masks are nested. If two consecutive outputs differ, their peak masks must differ. A common peak configuration would be stable between the two heights, and descent from the larger height would then reproduce the smaller-height output. Include the initial baseline as a zero-height sample with identity output. For each source and prefix of command heights, the number of output changes is a lower bound on the additions in the full rising excursion. If the last output is the source, every addition must also be undone on descent. These are direct per-row event and timing bounds, independent of the number of switches.

Here source zero has outputs \(0,1,0\) over the zero, short, and long heights. Its long trace must therefore add at least two switches and delete at least two. This gives the two-event leg lower bound and a worst time of at least \(2+4=6\) under the unit clock. Two distinct positive grid points ending at one require at least one bit.

## Why two interaction terms cannot count to three

An autonomous switch occupied at a stable zero baseline cannot turn off in a positive pulse, since its fixed lower threshold is negative. Thus its baseline value is nondecreasing around the counter cycle and must be constant on the three states. Starting at that common value, its entire history under the counter command is the same across all three sources. This allows autonomous switches to move. Only equality of their profiles across the sources at a fixed sample is used.

If there are at most two nonconstant terms, distinguishing the three baselines now requires exactly two dependent switches \(A,B\), each with one term. Both of their baseline bits vary. If either switch's term omitted the other dependent switch, that switch would see a fixed history of autonomous inputs under the counter. Given that history its binary trajectory depends only on its own initial bit. Iterating the command on its bit is then a deterministic map of a two-element set, which cannot carry a nonconstant period-three sequence. Thus each of the two terms contains the other dependent switch as a factor. This holds even if terms also have autonomous factors of arbitrary degree.

Project the baselines and the short peaks to \(A,B\). There are three distinct projected baselines and three distinct projected peaks because the autonomous profiles agree across the respective source samples. Each peak contains both endpoint baseline masks. A baseline of \(11\) would force both its incident peaks to be \(11\), so the three baselines must be \(00,10,01\). Name the two switches so the cycle is \(00\to10\to01\to00\). The middle peak must be \(11\). The other two peaks must be \(10\) and \(01\), respectively. In the trace \(01\to00\), switch \(A\) is off throughout by alignment. Switch \(B\)'s only term thus vanishes throughout, and its lower threshold is just its fixed bias. This bias is negative at the occupied zero baseline, so it cannot trigger a deletion at positive drive. This contradicts the counter and proves the three-term bound. It also rules out degree zero.

The replay independently enumerates the 576 assignments of distinct baseline masks and peak masks on two hypothetical dependent switches. Exactly six satisfy the inclusion conditions, and each has the constant-bias deletion obstruction. This enumeration checks the final small geometry without using the waveform solver. Independent replay

## Attainment and time replay

Use one-hot baselines \(a,b,c\), with successor order \(a\to b\to c\to a\), and common span \(1/2\). Write \(U_j\) for the upper threshold of target \(j\). For each target, \(U_j=3/8\) if its successor is off and \(U_j=1/2+\ell_j\) if the successor is on, with \((\ell_a,\ell_b,\ell_c)=(1/8,1/4,3/16)\). These are precisely three affine directed terms. The lower thresholds are \(U_j-1/2\).

On the rise to \(1/2\), add the successor at \(3/8\). On short descent remove the original bit at its positive \(\ell_j\). If the rise continues to one, the missing bit turns on at its upper threshold \(1/2+\ell_j\). The long descent then removes \(b\) at \(1/4\) and \(c\) at \(3/16\), leaving \(a\) from every source. The exact replay finds 18 events over the six traces with minimum strict margin \(1/16\). Each short trace takes \(1+2=3\) time units, and each long trace takes \(2+4=6\).

The same hardware and event counts work at any prescribed positive heights \(0<H<K\). Choose common span \(H\), select \(0<\ell_a<\ell_c<\ell_b<\min(H,K-H)\), and use any \(u\in(\ell_b,H)\) as the upper threshold when the target's successor is off. When its successor is on set its upper threshold to \(H+\ell_j\). The same event ordering holds. The independent row bound then gives exact worst time \(2K/v+4\tau\) for slew \(v>0\) and settling \(\tau>0\).

Replay from the research root with `python3 -B hysteretic/waveform/optimality_certificates/check_counter_reset.py`. The checker uses Python's standard library and the scientific companion's standalone exact event verifier. Event verifier
