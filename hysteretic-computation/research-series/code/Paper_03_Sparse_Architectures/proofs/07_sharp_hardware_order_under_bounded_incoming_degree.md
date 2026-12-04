# Sharp hardware order under bounded incoming degree

Let \(W_k(m,q)\) be the largest, over all tables on \(m\) logical states with \(q\) ordered scalar pulse commands, of the least number of installed switches. Lower thresholds are affine functions of at most \(k\) *distinct other switches*, directed with either sign. Upper thresholds add one common positive span. Each pulse starts and ends at the same baseline drive. The heights, thresholds and injective logical encoding are free. We require unique operating winners, strict separate events, and the correct stable endpoint for every start and command. There is no flip cap, numerical precision cap, or bound on outgoing connections.

**Theorem.** For every fixed \(k\ge3\), uniformly over \(m,q\ge2\),
\[
 \boxed{W_k(m,q)=\Theta_k\!\left(q+
                  \frac{mq\log_2 m}{\log_2(mq)}\right).}
\]
The constants can depend on \(k\). In particular for two commands, bounded incoming wiring forces linear worst-case hardware in the number of states. Full threshold tables permit logarithmic worst-case hardware at the same two commands. For \(2\le q\le m^C\) with fixed \(C>0\), bounded wiring gives \(\Theta_{k,C}(mq)\). When \(q\) is very large, storing every output as a separately wired case can cost more than the actual optimal order. The lower bound also applies to deterministic aligned avalanches. The strict upper construction is admissible in that model. Unrestricted hardware bound · Pairwise fan-in-three controller

## Lower bound respecting free encodings

First, \(W_k(m,q)\ge q\) by any row whose output changes at all \(q\) stages relative to its starting state. Each change requires that its common monotone rising path add a new switch before that peak. Alternating a cycle and the identity gives such a row.

Fix command 1 to be the labeled cycle \(0\to1\to\cdots\to m-1\to0\). All other \(q-1\) maps are arbitrary. This produces \(m^{m(q-1)}\) tables. Put \(N=W_k(m,q)\), which is finite by the upper construction. Pad any smaller witness to \(N\) switches using isolated, never-triggered coordinates. Once the physical device and the baseline code for state zero are chosen, all the other *labeled* encodings are forced by repeatedly running command 1. A single device with a chosen starting code therefore realizes at most one table in this family. This step accounts for arbitrary choices of embedding, which a bare count of threshold parameters would miss.

There are at most \((N+1)^{kN}\) choices of directed input lists (pad unused slots). At most \(2^k\) lower values are ever queried per switch, over all possible occupancies of its chosen inputs. Name both threshold branches at every such environment, all pulse heights, and the baseline. The total number of names is at most \(S=2^{k+1}N+q+1\). Their weak order, including equality, determines every comparison during the deterministic pulse evolution. The order can be encoded by an integer rank between 1 and \(S\) for each name. Giving every order a chance overcounts self-consistent affine designs, which is valid for this upper count. Finally there are at most \(2^N\) possible initial codes. Hence
\[
 m^{m(q-1)}\le 2^N(N+1)^{kN}S^S.
\]
Since \(q\le N\), this implies \(N\log_2(2N)\ge c_k m(q-1)\log_2m\). The simple strict fan-in-three compiler has \(N=O(mq)\) and \(q-1\ge q/2\). Combining with \(N\ge q\) proves the lower order. The argument explicitly needs \(q\ge2\).

## Matching compiler

The controller latches the source, identifies a command from one pulse height, precharges a binary monotone circuit, evaluates it during descent, writes a single target data bit, and clears its circuit before the next pulse. The controller plus a circuit of \(G\) gates takes \(5m+2q+1+G\) switches. Every gate uses at most two data inputs plus the evaluation control. A free common span and depth-dependent evaluation bands realize any such acyclic circuit. Monotone here refers to AND/OR gates over both bit-value rails. Complementary values are supplied as explicit wires.

To convert an exact one-hot choice among \(h\) labels to binary with both values of each bit available, pad to the next power of two and form a balanced OR tree. At each level OR together its left-child outputs and similarly its right-child outputs. These two signals identify the value of that binary digit. The total number of nodes summed across all levels is \(O(h)\). The one-hot stage labels themselves take \(q-1\) gates on prefix and complement markers. Thus we have positive and negative binary rails for \(a=\lceil\log_2m\rceil\) source bits and \(b=\lceil\log_2q\rceil\) command bits at cost \(O(m+q)\).

Write \(L=a+b\). The truth table for the target has \(a\) output bits and \(P=2^L<4mq\) addresses, including irrelevant padded addresses assigned an arbitrary target. For \(L\ge2\) choose a low block of \(u=\lfloor\log_2(L/2)\rfloor\) bits, so \(L/4<2^u\le L/2\). Form every low minterm (both input values available) and all high-block minterms by binary prefix trees. There are \(2^{L-u}=O(P/L)\) high minterms. Precompute the OR corresponding to *every subset* of the low minterms. Reusing the subset with one term removed costs at most one additional gate per subset, or \(2^{2^u}\le2^{L/2}=O(P/L)\) gates total. The case \(u=0\) has a single logically true low minterm, available as the OR of source rails during evaluation. The empty disjunction is a false gate. Both clear with the controller.

For each target bit and value and each high minterm, look up the low subset containing precisely the addresses yielding that value. AND its precomputed signal with the high minterm, then OR these terms across the high minterms. This uses \(O(aP/L)\) gates including both rails. Recover categorical target labels with a binary prefix tree of \(O(m)\) AND gates. All gates use at most two operands. The asymptotic saving is the usual Shannon–Lupanov truth-table sharing argument, spelled out here for this pulse model. [Lupanov's circuit synthesis paper](https://www.mathnet.ru/php/archive.phtml?jrnid=tm&option_lang=eng&paperid=1277&wshow=paper)

The total switch count is \(O(m+q+mq\log m/\log(mq))\). For \(m,q\ge2\), \(mq\log m/\log(mq)\) already absorbs \(m\) since \(\log(mq)\le q\log m\). This proves the upper bound. Threshold precision, maximum activity and outgoing degree are unconstrained in this order theorem. The word *exact* for the per-table frontier refers to a terminating resource calculation. The present result gives a sharp growth order over tables, with numerical constants still free.

## Replay and examples

The lookup compiler builds all rail and subset gates and feeds them to the same strict integer physical controller as the direct table decoder. It checked 369 input–output entries on 24 tables, including non-powers of two, and ran 144 exact physical pulses. The simpler direct controller has a separate independent verification on 1,044 tables. Independent physical verification · Independent counting and circuit audit

~~~sh
python shannon_compiler.py
python fanin3_compiler.py
~~~
