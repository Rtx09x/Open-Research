# A strict pairwise compiler at prescribed reversal levels

The construction works for a finite ordered list of prescribed drive levels with a nonempty finite set of logical states at each level. A sweep to an adjacent level applies the specified deterministic map, with a separate arbitrary map for each direction. For $V$ total logical vertices and $L$ adjacent level bands it uses $V+10L$ hysterons, directed signed pairwise lower thresholds, and one common positive span. Every event and landing state is strict. The proof permits arbitrary merges and unrelated up/down maps. Concatenated sweeps and reversals at the prescribed level endpoints follow because the encodings are canonical there.

## Clock endpoint correction

For one clock $(r,s)$, write rising crossing levels $u_1,u_2$ for $00\to10\to11$, and descending crossing levels $d_1,d_2$ for $11\to01\to00$. The four edge thresholds can be assigned with the shared span $\Delta$ by taking
$$
U_r(s)=u_1+(d_1+\Delta-u_1)s,\qquad
U_s(r)=d_2+\Delta+(u_2-d_2-\Delta)r.
$$
This requires $d_1<u_2$ for stability immediately after reaching $11$, since the occupied $r$ then has lower threshold $d_1$. It also requires $d_2<u_1$ for stability immediately after reaching $00$, since the inactive $r$ then has upper threshold $u_1$. A large span separates opposite-branch instabilities and the other needed clock comparisons. It does not fix these two endpoint inequalities. Thus a dummy down window wholly above the same clock's actual up window in the original draft fails, regardless of span.

The revised clocks separate their own up and down windows. In coordinates from zero to one across each band, the verified schedule is

| Clock | Rising window | Falling window | Actual data threshold and operation |
|---|---:|---:|---|
| Pilot | $.50\to.96$ | $.49\to.04$ | Records the band and its midpoint |
| High data write | $.74\to.78$ | $.46\to.45$ | Rising upper near $.78$ |
| Low data fill | $.86\to.90$ | $.42\to.41$ | Rising upper near $.88$ |
| Low data prune | $.53\to.54$ | $.35\to.32$ | Falling lower near $.32$ |
| High data clear | $.56\to.57$ | $.20\to.16$ | Falling lower near $.18$ |

Each pilot is in its one-bit intermediate state throughout every operation of that band. The lower-band completed pilots and higher-band zero pilots remain unchanged throughout. After closing, a band's operation clocks have equal bits and contribute no data gating.

## Data thresholds and the two directional passes

At each logical baseline the data groups below it are all on, the current group is one-hot, and the higher groups are off. Each data upper threshold includes the common idle term
$$
\Delta/2+B,\qquad B=\lambda_0+\sum_i w_i(r_i+s_i)/2,
$$
where these pairs are the pilots, $\lambda_0$ is the lowest drive, and $w_i$ is the width of band $i$. Thus $B$ is the band midpoint whenever an operation runs. Choose $\Delta$ larger than twice the global drive range plus the small fixed data bias budget. Idle data thresholds then retain either bit value throughout the available drive range.

A data bit has upper correction $\epsilon(\eta-\text{number of occupied adjacent predecessors})$ plus the operation-gate terms. The predecessor relations encode both adjacent maps. The distinct $\eta\in(0,1/4)$ within each data group isolate every actual crossing, since each count is an integer. Take $\epsilon(V+2)\le w_{\min}/1000$. A gate of the form $A(r-s)$ centers a rising upper at a fraction $c$ of the band and centers its falling lower at $1-c$. Equivalently, a specified falling center fixes its reflected rising center. The dummy down windows lie above the mirrored lowers $.22,.12$, and the dummy up windows lie below the mirrored uppers $.68,.82$. The small data corrections fit inside each gap. A gate's opposite threshold remains safe by the large common span.

On rise the low group contains exactly the input and the group above the high group is empty. During the high write, only the mapped high bit gets the $-\epsilon$ predecessor term. Its upper lies just below $.78$, while every other upper lies strictly above $.78$. Hence exactly the desired high bit is on when writing ends. The later low fill window turns on every remaining low bit. Its neighbor counts are fixed during that window, and its widths absorb the full possible count.

On fall the high group initially contains exactly the input, and the group below the low group is full. For a low output bit $z$, let $C_z$ be its incoming up indegree from that full group. Shifting its prune coefficient on $(r-s)$ by $-\epsilon C_z$ adds $+\epsilon C_z$ to its falling lower, canceling the full group's contribution. Thus the requested low bit has lower just below $.32$ and every other low bit has lower just above $.32$. The prune window ends at $.32$ and retains precisely the requested bit. The later high clear removes the old high bit. During neither operation do the predecessor groups move, and the idle thresholds keep ungated groups stable. The endpoint consequently has the prescribed canonical encoding.

All clock thresholds depend on just the other clock bit. The data rows depend only on distinct bits in adjacent groups, pilots, and their gate pairs. The construction uses general directed pairwise wiring and unrestricted coefficient sizes. A prescribed reversal in the interior of a band would require a separate specification.

## Exact replay

The independent compiler assigns rational coefficient rows and rescales by a common denominator. The verifier determines rises and falls from both threshold branches at each visited configuration. It checks strict baseline and landing stability, unique forward winners, transition chronology, the common span, and the endpoint for every encoded source. It ran all 900 pairs of deterministic adjacent maps with one to three states per level, 40 nonuniform multilevel tables, and four targeted controls with negative fields, a roughly $10^{19}$ width ratio, singleton groups and level sets, full predecessor indegree, merges, and independent bidirectional maps.

All 6,077 directed transitions and 78,878 one-bit crossings passed. The smallest scaled integer slack was one. Run with assertions enabled and compare the output to the receipt. Independent compiler and verifier · Replay receipt
