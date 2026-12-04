# Two-register universality with unrestricted thresholds

Let \(W(m,q)\) denote the largest, over all \(q\)-command transition tables on \(m\ge2\) states, of the minimum number of switches needed with unrestricted fixed threshold tables. The stages are ordered by increasing height of the same scalar pulse. Put \(k=\lceil\log_2 m\rceil\). The construction below and the worst-case lower bounds give
\[
 \max\{q+1,\ \lceil\log_2(m(q+1))\rceil\}
 \;\le W(m,q)\le q+2k+1.
\]
Thus \(W(m,q)=\Theta(q+\log m)\), uniformly in both parameters. The upper bound uses one common span, strict single-bit events and fixed integer thresholds. The lower bounds also apply to deterministic aligned avalanches. This is a growth law for worst-case switch count; the minimum characterization treats individual machines. Unrestricted interaction order matters: a full threshold table can be expensive to implement.

## Construction

Use two \(k\)-bit registers \(D,T\), one separator bit \(A\), and stage bits \(M_1,\ldots,M_q\). At baseline only \(D\) is populated with the binary label \(i\) of the logical state.

On the rising leg, set \(M_1\), copy the one bits of \(i\) into the initially empty \(T\) register in increasing order, and set \(A\). Fill every remaining zero in \(D\) in increasing order. Command 1 ends its rise here. To advance to command \(s\), additionally set \(M_2,\ldots,M_s\) in order. Before \(A\) is set, \(D=i\) identifies the source, and after \(A\) is set \(T=i\) does. All rising paths therefore have a unique successor where a further rise is required. A shorter command stops at an earlier prefix of its source's longest path.

On descent, remove \(M_1\) first. Retaining \(T,A\), and \(M_2,\ldots,M_s\), delete every data bit absent from \(f_s(i)\). Now remove \(A\). Holding the final \(D\) fixed, remove the remaining tag and marker bits in a fixed global order. When \(M_1=0,A=1\), the saved source and retained marker prefix identify the target until trimming is complete. When \(M_1=A=0\), the data register already holds the final target, so any overlapping cleanups have the same subsequent path. Each used falling state has a unique required successor.

Every rise other than the initial \(M_1\) activation takes place with \(M_1=1\), while every fall other than its first removal takes place with \(M_1=0\). The two directions on the \(M_1\) edges have different \(A\) contexts. Thus no cube edge is prescribed in both directions. The rise takes \(k+s+1\) events, because copying takes \(|i|\) and filling takes \(k-|i|\). The descent takes \(k+s+1+|i|-|f_s(i)|\), by Hamming weight conservation.

## Strict timing

Number an upward event by its position \(p\) on its row's rising path. Give that edge upper threshold \(2(p+1)\) and use command height \(H_s=2(k+s+2)+1\). The final rising event occurs exactly one unit below its intended height, and the following stage's event lies one unit above. On a selected downward edge from \(Y\) set the lower threshold to \(1+|Y|/(n+1)\). These levels decrease strictly along descent. Take common span \(8(n+2)\) and give every unused edge lower threshold \(-1\). Rising-edge lower thresholds are negative. Both falling and unused upper thresholds exceed the highest command. These facts, unique winners and the disjoint edge property prove full post-event stability and correct endpoints. Multiplication by \(n+1\) gives integral parameters.

## Lower bounds

Use alternating swap and identity on a pair of states, adding inert states if necessary. Each of the two rows needs an addition at every stage. If both shortest pulses used only one addition, their peaks would have to contain both baselines. If the baselines are incomparable, a single addition forces both peaks to be their union. If one baseline contains the other, moving from the smaller to the larger with one addition makes the larger baseline itself a peak, although that baseline moves under its own short command. These contradictions give some row with at least \(q+1\) additions on its longest rise and hence at least \(q+1\) switches. Full activity argument

Separately, on all \(m\) states alternate an \(m\)-cycle and identity, starting with the cycle. Every row changes output at every sampled height. At the same height, the \(m\) peaks are distinct because their descent endpoints form a permutation. A peak at height \(s\) cannot equal a peak at height \(s'>s\). If it did, the common configuration would be strictly stable at both heights and would stay there on the first row through \(s+1\), contrary to its next output change. No peak is a baseline: stability at zero and at any peak would keep that baseline fixed under its own first command. Thus the \(m\) baselines and \(mq\) peaks are distinct configurations. This proves the logarithmic bound. Different tables can furnish the two lower bounds on a worst-case maximum.

## Reproduction

The constructive program builds the edge threshold table without optimization. Its independent integer event simulation checked all tables in five small shapes and additional random tables, including the zero data label, fixed outputs, 1,000 states, and 64-command alphabets. The 413 runs are supplementary checks; the construction proves the bound at all sizes. Replay receipt
