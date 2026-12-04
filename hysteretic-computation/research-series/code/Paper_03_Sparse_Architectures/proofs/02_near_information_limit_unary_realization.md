# Near-information-limit unary realization

The construction proves
$$
\lceil\log_2m\rceil\le W(m,1)\le \log_2m+O(\log\log m)
$$
for freely chosen, strictly separated one-bit events with a common positive hysteresis span and unrestricted lower threshold functions of the other switches. The proof applies to every unary function, including noninjective ones and functions with several components. The size improvement uses one exceptional high Gray bit. The earlier squared-logarithmic tag estimate is unnecessary.

## Address and tag bounds

Let $h=\lfloor\log_2m\rfloor$. Cut one cycle arc in each weak component of the functional graph. The remaining edges point toward the chosen root. Put the largest child last at every vertex in preorder. Each light child has size at most half its parent's subtree, including ties for the largest child.

Set $L_v$ to one plus the total size of the light-child subtrees at $v$. On any union $U$ of complete child subtrees, $\sum_{v\in U}L_v\le |U|(1+h)$ because a vertex is charged by itself and by at most $h$ light ancestors in $U$. This also applies to each entire component before changing its root's alignment. Each address increment is at most $2^{a_v}$, including the first address measured from zero. The root override in each component adds at most the component size to the charge. Consequently the maximum address is at most $m(h+2)$.

For a child $x$ of $v$, all intervening vertices between $v$ and $x$ are complete preceding child subtrees of $v$, each light. Their total alignment charge is at most $(L_v-1)(1+h)$. Adding $2^{a_x}$ bounds the address difference. With $A=\max(a_v,a_x)$ this is at most $(2h+3)2^A$ because $L_v<2^{a_v+1}$ even under the root override. For a restored cycle arc from root $r$ to $c$, both endpoints lie within the preorder interval for that component and the charge after the root is at most $s_r(1+h)$. The root's alignment guarantees $s_r<2^{a_r+1}$, so the same difference bound applies. A self-loop has zero difference.

Use $k=\lceil\log_2(m(h+2)+1)\rceil$ address bits. Put $\ell=\max(0,A-1)$ for an arc of maximum alignment $A$. An address divisible by $2^A$ has reflected Gray bits zero below position $\ell$, so at least one endpoint has all-zero low suffix. For integer addresses $x,y$, their Gray prefixes after dropping $\ell$ bits are exactly the Gray codes of the floor quotients $x/2^\ell,y/2^\ell$. These integer quotients differ by at most $B=4h+6$. Drop $b=\lceil\log_2(B+1)\rceil$ more quotient positions. What remains are the Gray codes of equal or adjacent integers, hence differs in at most one bit. Missing positions can be treated as zero.

A tag records the suffix length, which endpoint has the empty suffix, the ternary change pattern in the $b$-position quotient window, and at most one exceptional high position with a sign. There are at most $2(k+1)(1+2k)3^b$ possible tags. When both suffixes are empty choose the source-empty mode. Encoding the tags as fixed-width binary identifiers takes $O(\log\log m)$ extra switches. This count allows the all-zero tag, since marker $R$ or $A$ is present in every state where that tag must be decoded.

## Trace conflicts and merged paths

Use two markers $R,A$, the tag block, and data $D$. At a baseline both markers and the tag are zero. On rise add $R$, load the tag while retaining the source, add $A$, and add missing target data in a fixed coordinate order. During the data phase the source is recovered by clearing the tag's prescribed high additions and zeroing the low suffix in source-empty mode. In target-empty mode the low suffix still contains the original source. Thus two rise paths sharing a physical state in this phase have the same source and its uniquely determined requested continuation. The same holds in the tag-loading phase because the full source data are intact.

On descent first remove $R$. With $A$ and the tag present, remove the prescribed high removals and, in target-empty mode, all occupied low positions. The final data can be recovered at every point in this phase from the current data by exactly those erasures. Thus distinct sources with identical tags can merge at a falling state only if they carry the same target and use the same remaining deletion choices. After completing the erasures remove $A$ and clear the tag in a fixed coordinate order. In that phase the current tag may be a prefix or submask of several tags but no decoding is necessary. Zero markers and zero tag form the terminal baseline.

Every selected cube edge belongs to one direction. Rise uses $R=1$ for tag, $A$, and data changes. The corresponding falling edges have $R=0$. The $R$ rise edge has $A=0$ and zero tag, and the $R$ fall edge has $A=1$. Every peak has both markers set and no further selected rising edge because the source is recoverable there and its additions are finished. Every baseline has no selected falling edge. These checks cover self-loops and zero tags as well as branches that merge.

## One common span

For $N$ physical switches, assign the lower threshold of a selected rising edge from $S$ to $S+i$ as $-N-3+|S|$. Assign the lower threshold of a selected falling edge leaving $T$ as $|T|$. Every other edge gets lower threshold $-1$. The assignment is to an undirected cube edge, so the two switch branches depend on precisely the same environment of the other switches. Choose $\Delta=3N+10$ and $H=\Delta-2$.

Selected rise levels are positive, strictly increasing along ascent, and below $H$. At most one selected rising edge leaves any physical rise state, and all other outgoing upper thresholds exceed $H$. Every lower threshold is at most $N$, below every upper threshold. At the peak the selected falling edge has the unique positive occupied lower threshold. Along descent that threshold drops strictly with cardinality. After a deletion the drive is at most $N$, so every upper threshold remains above it. At the terminal code all occupied lowers are negative, so it survives down to zero. These comparisons establish endpoint and post-event strict stability as well as the order of events.

The proof is combinatorial and uses the freedom to populate unrestricted threshold tables. Each table can be expanded as a multilinear function on the other bits, with no asserted degree, fan-in, or coefficient bound. The information lower bound follows from the required injection of $m$ baseline states into $2^N$ configurations. No numerical search is needed.
