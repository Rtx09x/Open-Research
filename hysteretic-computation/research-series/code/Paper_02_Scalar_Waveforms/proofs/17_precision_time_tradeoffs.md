# Precision--time tradeoffs

A 32-state machine on at most seven switches has no fastest realization under the prescribed worst-case clock. Its runtime infimum is \(6\) and is approached from above. The example uses two positive single-peaked commands, one shared hysteresis span, positive settling time per flip, and no restrictions on the encoding beyond injectivity and the switch cap.

## Machine and clock

Take 32 logical states with a distinguished state \(R\). The short command resets every state to \(R\), while the height-one command is the identity. Both start and end at drive zero. The short height \(H\) may be freely chosen with \(0<H<1\). Impose \(n\le7\) installed switches and set \(v=\tau=1\) in the chosen units. For each trace with command height \(H_s\) and total flip count \(F_{is}\), its time is \(2H_s+F_{is}\). The measured time \(T\) is the maximum over both commands and all initial states.

Two versions of precision are useful.

| Precision cap | Exact optimal worst time at the cap |
|---|---:|
| Command heights are multiples of \(2^{-b}\). Thresholds are unrestricted in precision. | \(6+2^{1-b}\) for \(b\ge1\) |
| Command heights and all event levels are multiples of \(2^{-b}\). | \(6+14\cdot 2^{-b}\) for \(b\ge4\) |

These are cap conventions for fractional dyadic precision. The second construction puts all thresholds, including unvisited thresholds, on that same grid. Numerical magnitudes stay bounded independently of \(b\). In each version the displayed points are nondominated in the pair \((b,T)\) among all encodings and devices under the switch cap.

## Lower bound over all encodings

Identify each physical configuration with its set of occupied switches. Strict stability of a fixed configuration holds on an interval in drive, because its threshold values are fixed whenever the configuration is fixed. In particular, if two copies of that configuration are stable at different drive values, they have the same final state on a common monotone suffix. This uses no restriction on the threshold table beyond determinism and strict stability. Strict waveform model

Suppose the height-one command has at most four flips from each source. For each nonroot baseline \(A\ne R\), the short command must add at least one switch. With no rising event, \(A\) remains stable through the whole round trip and cannot reset. The high command must add at least one further switch after the short peak. Otherwise the two peaks are the same stable configuration and their descending suffixes agree, despite their different target baselines. Since high is the identity, it has equally many rises and falls. The four-flip cap now forces exactly one short addition and exactly two high additions and deletions.

For each \(A\ne R\), let \(x\) be its first addition and \(y\) its second. Its short peak \(P=A\cup\{x\}\) contains \(R\), since the short fall only deletes. Its high peak is \(Q=A\cup\{x,y\}\). On the high fall, removing \(y\) first would land at \(P\) with strict post-event stability. The common descending suffix would then return to \(R\), so high must remove \(x\) first and pass through \(C=A\cup\{y\}\). Each nonroot source therefore determines a Boolean square with vertices \(A,P,Q,C\).

The 31 squares are pairwise disjoint and avoid the root baseline. Here are the required noncoincidences.

- The \(P\) vertices are distinct because equal configurations at the short peak have a common rising suffix to height one and thus the same high target. The \(Q\) vertices are distinct by their high targets. The \(C\) vertices are likewise distinct by their stable high-fall suffixes.
- No \(P\) equals a \(Q\). A configuration stable at both peaks stays fixed on the rise between them, contrary to the further high addition. No \(P\) equals a \(C\), since they descend to \(R\) and a nonroot source, respectively. If \(Q_A=C_B\), their descending suffixes give \(A=B\), after which their different sizes rule out equality.
- No \(P_A\) is a baseline \(B\). Stability at both baseline and short peak would put the rise from \(B\) at that same short-peak configuration and give the same high target \(A\). Then \(B=A\), which has smaller size than \(P_A\). If \(Q_A\) equals a baseline, the argument from stability at zero and one is the same. If \(C_A\) equals a baseline, it must descend to that baseline unchanged, again contradicting its size and high target.

There are at least \(4\cdot31+1\) configurations, so exactly seven switches are necessary under the hardware cap in this four-flip branch. The 62 distinct vertices of types \(P,Q\) and the root are supersets of \(R\). If \(|R|\ge2\), there are at most \(2^5\) such supersets. Thus \(|R|\le1\).

**If \(R=\{r\}\).** No nonroot \(A\) contains \(r\): then both \(A\) and \(C\) would use extra distinct vertices in the \(r=1\) slice, which has only one unaccounted slot after \(P,Q,R\). Thus the first addition of every nonroot square is \(r\). The 31 pairs \(A,C\) are disjoint matching edges on the six-bit slice \(r=0\), and their translates by \(r\) are the pairs \(P,Q\). The squares leave two vertices unmatched in each slice. Since \(R\) is unmatched, the empty vertex in the \(r=0\) slice is unmatched. Every matching edge occupies one even- and one odd-weight vertex, so the other unmatched vertex has odd weight. The six-bit all-ones vertex has even weight and is matched. As a maximum vertex it must be of type \(C\), for an \(A\) of weight five. That source has one short addition and five short deletions, so its short flip count is six.

**If \(R=\varnothing\).** The 31 squares leave four unmatched vertices. Their weight polynomial is divisible by \((1+z)^2\), since the full cube has weight polynomial \((1+z)^7\) and each square contributes \(z^{|A|}(1+z)^2\). The unmatched vertices consequently have two weights of each parity, and the sums of their even and odd weights coincide. The empty vertex is unmatched. If the weight-seven vertex were unmatched as well, the other even weight would have to be \(7\) plus the remaining positive odd weight, impossible in seven bits. The weight-seven vertex occurs as a square top \(Q\), so its source \(A\) has weight five. The short reset then has seven flips.

Thus every encoding in the four-flip high branch has a short trace of at least six flips. It follows that \(T\ge6+2H>6\). Outside that branch some high trace has at least six flips, because an identity trace has an even total. Thus \(T\ge8\). These bounds hold over all encodings, not only the construction below.

## A matching device

Use five data switches \(d_1,\ldots,d_5\), a reset flag \(r\), and a continuation flag \(y\). Encode \(R\) by \(r=1\) with all other bits zero. Encode the other 31 states by the nonempty data subsets with both flags zero. Every edge has common span \(\Delta=2\). For any \(0<H<1\) choose levels

\[
0<\ell_1<\ell_2<\cdots<\ell_5<u<\min(H,1/2),\qquad
0<\ell<u,\qquad \max(H,1/2)<h_y<1.
\]

The full lower-threshold rules are

| Switch | Other-bit environment | Lower threshold |
|---|---|---:|
| \(d_j\) | \(r=1,y=0\) | \(\ell_j\) |
| \(d_j\) | Otherwise | \(-1/2\) |
| \(r\) | \(y=0\) | \(u-2\) |
| \(r\) | \(y=1\) | \(1/2\) |
| \(y\) | \(r=0\) | \(\ell\) |
| \(y\) | \(r=1\), data nonempty | \(h_y-2\) |
| \(y\) | \(r=1\), data empty | \(-1/2\) |

Every upper threshold is the appropriate lower threshold plus two. Unoccupied data bits therefore have upper thresholds at least \(3/2\) and never rise on either command.

From a nonroot baseline, \(r\) rises at \(u\), with all data stable because \(\ell_j<u\). On the short command the continuation flag stays off. The falling drive clears exactly the occupied data bits at their pairwise distinct levels, with \(r\) staying on. This reaches \(R\). On the high command \(y\) rises at \(h_y\) after \(r\). The data thresholds now hold their values throughout the fall. The descending drive clears \(r\) at \(1/2\) and \(y\) at \(\ell\). At the last event, \(r\)'s upper threshold returns to \(u\), which is strictly above \(\ell\), so no opposite event is induced. From \(R\), both commands have zero flips. The stable baselines, stable peaks, pairwise distinct event levels within each leg, and inequalities above give strictly stable landings throughout.

The largest short count is \(1+5=6\), and the highest count is four. Thus the exact optimum at a fixed height \(0<H<1\) is \(T=6+2H<8\). Letting \(H\) decrease proves real-runtime infimum six without attainment.

## Exact dyadic values

For height-only precision set \(H=2^{-b}\), \(u=3H/4\), \(\ell_j=jH/8\), \(\ell=H/8\), and \(h_y=3/4\), with \(b\ge1\). Every device in the four-flip high branch has \(H\ge2^{-b}\), so the construction attains the optimal time. Its time is at most seven and improves strictly with each additional bit. The other devices have worst time at least eight.

For common precision on all event levels, put \(\delta=2^{-b}\). The lower-bound trace has one short rise and at least five short falls. The first falling threshold must be strictly below the lone rising threshold, because the rise leaves a strictly stable configuration and there are no further additions before the peak. The falls are strictly decreasing at positive levels, so there are at least six distinct positive grid values strictly below \(H\). Thus \(H\ge7\delta\).

Take \(H=7\delta,\ u=6\delta,\ \ell_j=j\delta,\ \ell=\delta,\ h_y=3/4\) for \(b\ge4\). This makes all thresholds dyadic on the stated grid, gives \(H\le7/16\), and achieves the lower bound \(6+14\delta<8\). A smaller bit cap cannot give an equal or faster time in the four-flip high branch, and the other branch remains at least eight. Each of the infinitely many displayed points is therefore nondominated. The claims use the seven-switch cap and the specified additive clock.

An independent rational event replay checked all 32 initial states and both commands for height-only \(b=1,\ldots,8\), common-grid \(b=4,\ldots,8\), and the fixed-height example \(H=7/8\). All 896 traces had the requested endpoint, unique winners, strictly stable landings, and maximum short and high flip counts of six and four.

## All-size capacity and hardware at the fastest time

The square argument also gives an exact capacity theorem for any number of logical states. Write \(S_e(d)=\sum_{j=1}^e\binom dj\) for \(d\ge0\), with binomial coefficients zero outside their range. For an even integer \(e\ge2\) and \(n\ge2\), the largest reset/identity machine realizable on at most \(n\) switches, with short flip count at most \(e+1\) and high flip count at most four, has

\[
m_{\max}=1+S_e(n-2).
\]

The value is one for \(n=0,1\). Indeed a nonroot source would require the disjoint square and the separate root baseline, at least five vertices. These cases allow the empty device.

**Independent lower-bound audit.** For any nonroot baseline \(A\) the preceding square proof gives a disjoint square \(A,P,Q,C\), exactly one short rise, and \(|P\setminus R|\le e\) short deletions. If \(R\ne\varnothing\), both \(P,Q\) strictly contain \(R\). The disjoint edges \(P\to Q\) each use one distinct even-relative-weight vertex at weight \(2,4,\ldots,e\) in the Boolean cube above \(R\). If there is a nonroot source, this cube has positive dimension \(d'=n-|R|\). Pascal's identity gives

\[
\sum_{j=1}^{e/2}\binom{d'}{2j}=S_e(d'-1)\le S_e(n-2).
\]

The right side counts at least all those vertices, so \(m-1\le S_e(n-2)\).

If \(R=\varnothing\), each nonroot square has bottom weight \(a\) with \(1\le a\le e-1\). When \(a\) is odd, its two middle vertices have even weight in \(2,\ldots,e\). When \(a\) is even, its bottom and top vertices have even weights in the same range. The disjoint squares thus use two distinct even-weight vertices of those levels per nonroot source. Again use Pascal and then

\[
\left\lfloor\frac12\sum_{j=1}^{e/2}\binom n{2j}\right\rfloor
=\left\lfloor\frac{S_e(n-1)}2\right\rfloor
\le S_e(n-2),\qquad
S_e(n-1)=2S_e(n-2)+1-\binom{n-2}{e}.
\]

This gives the same upper bound. Applying the argument at the installed switch count also covers devices with fewer switches, by monotonicity of \(S_e\).

**Attainment.** Use \(d=n-2\) data bits and the two flags of the preceding construction. Use the root with \(r\) alone occupied and any \(m-1\) distinct nonempty data subsets of size at most \(e\). The short and high counts at a nonroot source with data support \(A\) are \(1+|A|\) and four. Both counts at the root are zero. For example take \(H=1/2\), \(u=3/8\), \(h_y=3/4\), \(\ell_j=j/[4(d+1)]\), and \(\ell=1/[8(d+1)]\) in the same threshold table. The argument works for every permitted subset and supplies any capacity below the maximum as well. The construction and counting agree at the first hardware sizes and saturate the total square count when \(e\ge n-2\).

| Installed switch cap \(n\) | Capacity for \(e=2\) | Capacity for \(e=4\) | Capacity for \(e=6\) |
|---:|---:|---:|---:|
| 0, 1, or 2 | 1 | 1 | 1 |
| 3 | 2 | 2 | 2 |
| 4 | 4 | 4 | 4 |
| 5 | 7 | 8 | 8 |
| 6 | 11 | 16 | 16 |
| 7 | 16 | 31 | 32 |
| 8 | 22 | 57 | 64 |

An exact rational event replay of the saturated constructions at \(n=2,\ldots,8\) and \(e=2,4,6\) checked 618 traces, with unique winners, stable landings, the requested output, and the stated flip counts.

**Fastest time.** For every \(m\ge2\), any nonroot state must add at least once on short and once more on high. High returns that source to itself, so it costs at least four flips and time six. To attain time six, positivity of \(H\) forces every short trace to use at most five flips. Apply the capacity theorem with \(e=4\). Conversely \(H=1/2\) and that construction give worst time six. Hence the exact fewest switches at the fastest time is

\[
n_{\rm fast}(m)=2+\min\left\{d\ge0:\ \sum_{j=1}^4\binom dj\ge m-1\right\},
\qquad m\ge2 .
\]

For \(m=32\), this is eight, since \(S_4(5)=30\) and \(S_4(6)=56\). The seven-switch infimum remains unattained, while an eight-switch device reaches the same time. For \(m=1\), the empty device gives the fastest time two, from the height-one slew alone.
