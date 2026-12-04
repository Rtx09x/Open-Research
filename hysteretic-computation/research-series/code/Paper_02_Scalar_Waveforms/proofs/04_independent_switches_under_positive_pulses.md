# Independent switches under positive pulses

Let \(X\) be a finite set of \(m\) logical states and \(f_s:X\to X\) the actions of \(q\) ordered pulse heights. Write \(f_0=\mathrm{id}\). Assume independent hysteretic bits with a common positive span, freely chosen thresholds, stable zero baselines and ordered positive peaks. A switch can remember a bit or change at a threshold on a pulse.

**Which machines can run without interactions?** Exactly those satisfying
\[
                 f_s\circ f_t=f_{\max(s,t)}
                 \quad(0\le s,t\le q).
\]
In particular each command is idempotent, and a larger command absorbs each smaller one in either order. For such a table let \(X_s=f_s(X)\). Put \(M_s=\max_{y\in X_s}|X_{s-1}\cap f_s^{-1}(y)|\). The exact minimum switch count is
\[
 n_{\rm independent}(F)
 =\left\lceil\log_2|X_q|\right\rceil+
   \sum_{s=1}^{q}\left\lceil\log_2 M_s\right\rceil. \tag{1}
\]
An impossible table has infinite cost under independent switching. With as many independent switches as needed, the exact minimum worst flip count on a leg is
\[
 B_{\rm independent}(F)=
      \max_{i\in X}\#\{s: f_s(i)\ne f_{s-1}(i)\}. \tag{2}
\]

**Physical derivation.** Any switch that varies across zero-field encodings must have lower threshold strictly negative and upper strictly positive. Otherwise one of its two baseline values fails stability. When a high enough positive pulse reaches its upper threshold, every initially absent such bit turns on and stays on after return to zero. Every sufficiently low pulse leaves it unchanged. It has an activation stage \(a\in\{1,\ldots,q\}\), or it remembers indefinitely (\(a=q+1\)). A bit constant in every encoding can be discarded, since its behavior cannot affect any other switch. Thus the command acts on an encoding \(C(i)\) by union with a fixed set, nested with increasing stage. Applying two commands gives the effect of the larger, proving necessity of the composition identity.

**Counting bits.** Under that identity the images are nested, \(X_s\subseteq X_{s-1}\), and \(f_s\) fixes \(X_s\) pointwise. The elements of \(X_{s-1}\) that merge at a particular \(y\in X_s\) are its children at stage \(s\), including the self child \(y\). On this fiber every earlier-stage coordinate is already one and every later-stage coordinate is preserved under \(f_s\), hence constant across its children. An injection must distinguish these children using coordinates of stage \(s\) alone, proving the \(s\)th contribution in (1). The terminal states in \(X_q\) must similarly differ on indefinite-memory coordinates.

To achieve (1), assign distinct terminal binary labels with \(\lceil\log_2|X_q|\rceil\) bits. For every \(s\) reuse the same block of \(\lceil\log_2 M_s\rceil\) bits to label the children separately within each fiber. Give its self child the all-ones label. Encode a state \(i\) by its terminal label and, at stage \(s\), the label of \(f_{s-1}(i)\) as a child of \(f_s(i)\). Reading the blocks backwards from the terminal state uniquely recovers \(i\). Applying pulse \(t\) fills exactly those blocks with \(s\le t\), which gives precisely the encoding of \(f_t(i)\). Choose distinct positive uppers in the prescribed height intervals and above the final peak for indefinite memory, then take one common span greater than every upper. Lower thresholds are negative and all rising events are strictly separated. Every falling leg has zero events.

Each nonself child must be assigned at least one zero in its own block, which is flipped by the highest command. Giving each nonself sibling a distinct label with just one zero makes the number of flips exactly the number of nonself steps on that state's chain. This proves (2). As an example, a reset of four states to one is realizable with two switches and two worst-case flips, or three switches and one flip.

**The complete switch–flip tradeoff.** For a proposed width \(w_s\) of each activation block, it suffices to consider
\[
       \lceil\log_2 M_s\rceil\le w_s\le M_s-1.
\]
Larger widths never improve the per-child cost below one. Start with cost \(D_0(i)=0\). For each parent \(y\in X_s\), keep \(D_{s-1}(y)\) as the cost of its self child. Sort the other children's subtree costs \(D_{s-1}(a)\) in decreasing order. Assign them, in that order, the shortest distinct nonempty zero masks on \(w_s\) bits. A mask of weight \(j\) is available with multiplicity \(\binom{w_s}{j}\). Set \(D_s(y)\) equal to the largest of the self cost and all sums of a child cost and its assigned mask weight. Children in different fibers may reuse the same masks.

For fixed widths this recursion minimizes the maximum number of flips. The self label must be all ones. For the other children, exchanging two assignments that pair a larger accumulated cost with a longer mask cannot increase the worst sum. Distinct local assignments have no effect on a different subtree's labels. Induction gives the optimum \(B=\max_{y\in X_q}D_q(y)\). The highest pulse suffices to attain the maximum because shorter pulses fill subsets of its blocks. Enumerate the displayed finite ranges of widths, add the terminal bits to their sums, and retain nondominated pairs \((n,B)\). This gives the entire zero-interaction face of the general resource frontier. The formulas depend only on the actual transition maps and their fibers.

Independent enumeration and checks · Replay summary
