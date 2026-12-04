# A directed fan-in-three compiler

Let $f_1,\ldots,f_q$ be arbitrary maps on $m$ logical states, with $m,q\ge1$. Command $s$ is a single quasistatic pulse $0\to H_s\to0$ on one shared scalar drive, with $H_1<\cdots<H_q$. Each switch has a lower threshold affine in other switches and an upper threshold equal to that lower threshold plus the same positive span. Fan-in counts the other switches with nonzero coefficients in one threshold. Encode logical state $i$ by the single occupied data switch $D_i$.

**Theorem.** Every such table has a directed pairwise realization of maximum fan-in three with at most $6m+2mq+3q$ switches. All commanded rises and descents have aligned single-bit events, strict winners, strict post-event stability, and stable returns to the one-hot encoding. The common span and the magnitudes of the directed coefficients can be bounded independently of $m,q$. The rational separation between events may shrink with size.

## A Boolean decoder on the descending leg

Use one source signal $I_i$ for each input row and markers $M_1,\ldots,M_q$. During command $s$, exactly $I_i$ and the marker prefix $M_1,\ldots,M_s$ will be set among these signals. Use complement signals $N_t$ for stages $2\le t\le q$. They will evaluate to $1-M_t$ before the circuit evaluates. The Boolean circuit has stage selectors

$$
V_t=M_t\wedge N_{t+1}\quad(t<q),\qquad V_q=M_q,
$$

terms $Y_{it}=I_i\wedge V_t$, and outputs

$$
R_j=\bigvee_{(i,t):\,f_t(i)=j}Y_{it}.
$$

Implement the disjunctions by two-input OR trees. Use the single term itself when there is one, and an empty OR gate with value zero when there are no terms. All AND gates are either stage selectors or row-stage terms. List the resulting $G$ gates in topological order. On the evaluated inputs exactly one $R_j$ is true, for $j=f_s(i)$.

All gate bits charge to one on the rise, in reverse topological order while their external inputs are still off. Once the inputs are available, the descending leg deletes the gates whose Boolean values are zero. After the data state is written, a controller returns the gates to their charge thresholds. Once their inputs clear, the gates remaining on also clear in topological order.

## Threshold parameters

In the formulas a switch symbol denotes its current zero or one value, and every displayed threshold is a **lower** threshold $\ell$. Add the common span $\Delta=21000$ to each for its upper threshold. Set $K=1000$ and use heights

$$
H_s=\Delta+50+\frac{s+1/2}{q+1}\qquad(1\le s\le q).
$$

Use two shared control bits $B,C$, and four source-selection bits $F_i,P_i,Q_i,I_i$ per state. For $d_j=-1+j/(m+1)$, assign

$$
\begin{aligned}
\ell_B&=-5+85C,&\ell_C&=70-30B,\\
\ell_{D_j}&=d_j+98C-110R_j,&\ell_{F_i}&=-2-8D_i+(K+100)B,\\
\ell_{P_i}&=12+100B-20F_i-120Q_i,&\ell_{Q_i}&=120-100P_i,\\
\ell_{I_i}&=120-94P_i,&\ell_{M_s}&=50+s/(q+1),\\
\ell_{N_t}&=30+t/(q+1)+K M_t&&(2\le t\le q).
\end{aligned}
$$

For gate $g$ let $\epsilon_g=1-g/(G+1)$ and $b_g=5+\epsilon_g$. Let $E$ be 300 for a stage-selector AND, 120 for a row-stage AND, and 100 for an OR. Put $A_g=2E+1+\epsilon_g$ for an AND and $A_g=E+\epsilon_g$ for an OR. With $\mathcal I_g$ the zero, one or two input switches of gate $g$, assign

$$
\ell_g=b_g+(A_g-b_g)C-(E+1)\sum_{x\in\mathcal I_g}x.
$$

All these lower functions depend on at most three other bits. The absolute values of the coefficients are at most 1100. In every configuration every lower threshold lies between $-700$ and $1200$, so all upper thresholds exceed $20300$. Consequently any upward event is far above every possible lower threshold. Any downward event is far below every possible upper threshold. Only same-direction event comparisons remain to be checked.

## Rise and stable peaks

At baseline $D_i$ is the only occupied bit, with strictly negative lower threshold. All inactive upper thresholds are positive. In the following lists for the rise, the actual event field is $\Delta$ plus the listed value.

- Only $F_i$ has the earliest value $-10$. Other $F$ bits have value $-2$. After $F_i$ turns on, $P_i$ has value $-8$. Then $B$ turns on at $-5$. With $B$ occupied, all other $F$ and $P$ bits are blocked above the largest command height. Even after all data bits are on, an inactive $F$ has lower value at least $K+90$, an inactive $P$ has value 112, and inactive $Q,I$ have value 120.
- Every missing data bit now turns on at its distinct $d_j\in(-1,0)$. The armed source remains $i$, because no other source can activate through the lock. Every decoder gate then charges at its $b_g\in(5,6)$. At the charging event for gate $g$, every predecessor gate is still off by reverse topological order. The external inputs $I,M,N$ are off throughout gate charging. An already charged gate can change its threshold when a predecessor charges later, and the all-configuration bound keeps it stable.
- From $P_i=1$, the only available $Q$ and $I$ are $Q_i$ at 20 and $I_i$ at 26. The complement rails $N_t$ charge at their distinct values $30+t/(q+1)$. After these events all gates have been charged and only the desired row input is on. The controller $C$ turns on at 40 because $B=1$. All markers are still off. The upward changes in occupied lower thresholds caused by $C$ remain below this rising field.
- The markers then turn on at their strictly increasing levels $50+s/(q+1)$. At $H_s$, exactly the first $s$ markers are on. Any corresponding changes in complement and decoder thresholds affect already charged switches. The next marker is beyond the chosen height, and all inactive nonselected row switches are blocked. Thus the peak is strictly stable.

In particular, the preparatory rise and the stage markers form a common rising prefix across all command heights. The three controller bands separate source capture, decoder charging and command selection without a second externally actuated signal.

## Descent, readout and strict cleanup

At the peak the unique armed $F_i$ has lower threshold $K+90$. It deletes first. The occupied $P_i$ remains, because $B=Q_i=1$ leave its post-event threshold at $-8$. The source input $I_i$ thus continues to identify row $i$. For $t$ with $M_t=1$, the complement $N_t$ now deletes at its distinct threshold $K+30+t/(q+1)$. The other $N$ bits have lower thresholds between 30 and 31 and stay on. These complement deletions all occur above the decoder bands.

During decoder evaluation $C=1$. An AND gate whose inputs are both one has lower threshold $-1+\epsilon_g<0$. Otherwise its positive threshold is $E+\epsilon_g$ or $2E+1+\epsilon_g$. An OR gate with any true input has negative lower threshold, while an all-false OR has positive threshold $100+\epsilon_g$. Stage-selector ANDs therefore evaluate before row-stage ANDs. The row-stage ANDs evaluate before the OR trees. False ORs are ordered topologically by decreasing $\epsilon_g$ within their common band. In each AND layer the gates have no dependencies within the layer, and all possible positive levels are distinct.

To verify that this computes the Boolean circuit, each gate begins at one. During evaluation its inputs only decrease toward their final Boolean values. If its final value is one, monotonicity means its perceived output never becomes false. If its final value is zero, its predecessors have settled by its evaluation band or topological position, so it deletes at its unique positive threshold. After deleting any gate, a  enabled downstream deletion is strictly below the current event. This gives strict post-event stability through the entire decoder. In particular $R_{f_s(i)}=1$ and all other $R_j=0$ before the data switches can delete.

Each nontarget data bit now deletes at its distinct value $98+d_j\in(97,98)$. The target has negative lower threshold and stays. No deleting data bit alters the decoder or source latch. The only affected row-selector threshold is for an already inactive $F$ bit. Above this data band, $B,C$, all marker bits and all retained row and decoder bits are still stable.

After the data readout, $B$ deletes at 80. This raises $C$'s lower threshold from 40 to 70, still strictly below the current field, so $C$ deletes next at 70. Dropping $C$ returns every decoder lower threshold to at most its $b_g<6$, and leaves the target data bit held even if $R_{f_s(i)}$ clears. The remaining cleanup consists of the following strictly separated phases.

- Clear the occupied $M$ bits at their distinct levels between 50 and 51. This can only decrease the lower thresholds of their already inactive corresponding $N$ bits. Any change in the decoder from a cleared positive input leaves its lower threshold at most $b_g<6$.
- Clear the remaining $N$ bits between 30 and 31, then $I_i$ at 26 and $Q_i$ at 20. Clearing $Q_i$ leaves $B=F_i=Q_i=0$, giving $P_i$ threshold 12, below 20. Then $P_i$ deletes at 12. The $Q_i,I_i$ thresholds increase only after those switches are already off. The external decoder inputs are now all zero.
- All still-occupied decoder gates clear in topological order at their distinct bases $b_g$. In fact the first remaining bit has all predecessors off and reaches its full base, while all other still-occupied gates have thresholds at most their smaller bases. A deletion can only raise a downstream gate to its own smaller base. All gates are ultimately off because their Boolean operations preserve zero, including the empty OR.

Throughout this descent no upward threshold is reachable, by the global separation of the two branches. At the final singleton the remaining data bit has lower threshold $d_j<0$, and every inactive upper threshold is positive. The device can therefore accept any next command from this canonical state.

## Resource bound and actuation comparison

There are $5m$ data and row-control bits, two global control bits, $q$ markers, $q-1$ complement bits, $q-1$ stage gates, $mq$ row-stage gates, and at most $mq+m$ OR gates. This sum is at most $6m+2mq+3q$. Every pulse uses at most that many individual flips per leg by monotonicity. The fixed span and rational coefficients can be scaled to integers with factor $\operatorname{lcm}(m+1,2(q+1),G+1)$. The number of switches and coefficient bound do not imply a uniform positive event margin across all table sizes. Fan-out is unrestricted.

The retained dense pairwise compiler already handles the identical single-scalar quasistatic protocol. Its lower thresholds sum over row and stage markers, so its fan-in is unbounded as the table grows. The earlier [public preprint](https://github.com/Rtx09x/Open-Research/tree/5b1144efe553072e6e999f85fd45a16d153b1b71/applied-physics/hysteretic-state-machines) covers multiple aligned heights under the one-addition/one-deletion budget and gives sparse unary pairwise constructions. The supplied sharp ordered-alphabet activity result uses unrestricted threshold tables. The result here changes the incoming interaction bound for arbitrary ordered tables under the same actuation. Experimental scalar-pulse machines and general quasistatic transition graphs provide the related model context. [Liu et al.](https://doi.org/10.1073/pnas.2308414121) · [Teunisse and van Hecke](https://doi.org/10.1098/rsos.250753)

Exact integer compiler and replay checks initial and final stability, both branches at every event, uniqueness of every winner, closure on the specified transition table, and the maximum fan-in. Run it with Python 3.9 or later and assertions enabled.

## Lift of an arbitrary acyclic logic decoder

The hardware controller also lifts any finite acyclic circuit of binary AND and OR gates on the rail set $I_i,M_s,N_t$, provided its outputs on these valid rails indicate the selected data bit. The argument no longer requires the direct table's two AND layers. Give each gate its topological index $g$ and depth $d$ from the external inputs. If the maximum depth is $D$, replace $E$ in the gate formula by $E_d=100\cdot3^{D-d}$. Keep the same $\epsilon_g$ and $b_g$. All positive lower thresholds at depth $d$ lie in $[E_d,2E_d+2)$, and every gate with a true evaluated input condition has negative lower threshold. The bands for adjacent depths are disjoint because $E_d=3E_{d+1}$. Inside a depth, distinct fractional parts $\epsilon_g$ make all positive thresholds distinct, and there are no gate dependencies within that depth. Thus the same proof processes gates in increasing depth during evaluation and in topological order during cleanup. The charging proof is unchanged.

For this lift use $K=3E_1+100$ and $\Delta=20K+1000$. The false complement rails delete above every gate band even at more than two AND depths, and the source tag deletes above all the complements. The all-configuration magnitudes of lower thresholds remain below $K+120$, so the common span still separates the two event directions. The count is exactly $5m+2q+1+G$ switches when the outputs are wired to existing rails or gates. An empty OR gate supplies an additional false constant when needed. The executable function `compile_circuit` exposes this construction.

A binary dual-rail interface costs only $O(m+q)$ additional gates. First generate the one-hot stage rails $V_s$ with $q-1$ AND gates as above. For either the row or stage list, pad to the next power of two with a shared false rail and form the complete OR tree. At each tree depth, the OR of all left children and the OR of all right children give the two rails for that binary digit. The total size of all such collections is bounded by a constant times the number of leaves. The OR of all source signals supplies a true rail on the valid inputs. Binary AND becomes AND on its true rails and OR on its false rails. Binary OR exchanges those roles, and NOT exchanges its two wires, so every Boolean logic circuit has a monotone dual-rail realization with constant-factor overhead. To restore one-hot data outputs from binary target rails, compute prefixes along the binary tree of target labels, extending each prefix via one AND with the next literal. This adds $O(m)$ gates. The generic compile and replay in `fanin3_compiler.py` exercise these three binary interfaces through an independent lookup circuit.
