# A directed fan-in-two compiler

Every finite ordered table of maps $f_1,\ldots,f_q$ on $m$ logical states has a strict realization by positive scalar pulses with one common positive hysteresis span and directed pairwise fan-in **two**. A direct one-hot construction uses at most
$$
4m+2mq+3q+1
$$
switches. Each baseline has just its labeled data switch occupied. The construction also lifts the Shannon–Lupanov decoder, so the bounded-wiring order extends to every fixed fan-in $k\ge2$.

## A decoder with disjoint OR inputs

On command $s$ the evaluated external rails are the one-hot input $I_i$, the occupied marker prefix $M_1,\ldots,M_s$, and the complements $N_t=1-M_t$ for $2\le t\le q$. Take
$$
V_t=M_t\wedge N_{t+1}\quad(t<q),\qquad V_q=M_q,
\qquad Y_{it}=I_i\wedge V_t .
$$
Exactly one $Y_{it}$ is true on any valid input. Each output $R_j$ is the OR of the terms assigned to $j=f_t(i)$. Use binary OR trees, direct wiring for a single term, and an empty OR for an unused output. Every settled OR therefore has at most one true operand. The proof also allows unary ORs and outputs wired directly to a valid input rail.

The same property holds in the Shannon–Lupanov construction. The categorical encoders OR disjoint one-hot signals, the low-block subset table ORs distinct low minterms, and output rail accumulators OR terms guarded by distinct high minterms. The final categorical decoder uses AND. Hash-consing may merge identical functions. If two inputs intended to be disjoint coincide under this merging, they vanish on valid inputs, or a repeated operand is removed before constructing an OR. The resulting circuit has no overlapping pair of true OR inputs.

## A two-input gate evaluates and clears at different fields

Order the $G$ physical gates topologically, and give gate $g$ the unique positive hold level
$$
b_g=10+\frac{g}{G+1}.
$$
At depth $d$ from the external inputs set $E_d=100\cdot3^{D-d}$, where $D$ is the maximum depth, at least one. For an AND and an OR respectively use lower thresholds
$$
\ell_{\rm AND}=2E_d+b_g-E_d(x+y),\qquad
\ell_{\rm OR}=E_d+b_g-E_d\sum_{x\ {\rm input}}x .
$$
The gates depend only on their inputs. In an all-off input environment their thresholds are their positive charge bases. They charge on ascent in reverse depth, while all external rails are off. A  charged gate can change thresholds only at deeper gates, which have already charged. During descent they start charged and evaluate in forward depth. A false gate has lower threshold between $E_d+10$ and $2E_d+11$. A gate whose final Boolean value is true never has lower threshold above $b_g$ during evaluation, because the operands decrease monotonically toward their final values. The depth bands are disjoint, so every false gate deletes after its operands have settled and before deeper false gates. The distinct fractions in $b_g$ separate every event within a band.

After evaluation all occupied ORs have exactly one occupied input. A retained AND has two. Thus every occupied gate has lower threshold exactly $b_g$. Keeping the external inputs fixed through this cleanup band makes the remaining gates delete in **reverse topological** order. A deletion changes only downstream thresholds, and every occupied downstream gate has already deleted at its strictly larger hold level. This avoids any cleanup cascade without a third control input. An OR allowed to keep both inputs on would instead have lower threshold $b_g-E_d$, so disjointness matters at this step.

## Source capture, rail scheduling, and readout

Let $K=3E_1+100$ and use common span $\Delta=20K$. Write $\eta_i=i/(m+1)$ and $\zeta_s=s/(q+1)$ with indices starting at one. Choose pulse peaks
$$
H_s=\Delta+K+25+\frac{s+1/2}{q+1}.
$$
Use three shared controller bits $B,C,J$, two auxiliary bits $F_i,I_i$ per data bit $D_i$, and the external marker and complement rails. Their lower thresholds are
$$
\begin{aligned}
\ell_B&=1,&
\ell_C&=-90+(6K+90)B,&
\ell_J&=-80+100B,\\
\ell_{D_i}&=-1+\eta_i+50J-60R_i,&
\ell_{F_i}&=5+\eta_i-50D_i+4KB,&
\ell_{I_i}&=3+\eta_i+3KC-2KF_i,\\
\ell_{M_s}&=5+\zeta_s+(K+20)C,&
\ell_{N_t}&=7+\zeta_t+(K+5)C+2KM_t .
\end{aligned}
$$
Every function uses at most two other bits. Every lower threshold at any configuration lies strictly above $-2K$ and at most $6K$, so every upper is above $18K$. All rising events occur at fields at least $\Delta-90>6K$. The first falling event is $6K$, after which no upper threshold is reachable. This leaves only same-direction comparisons to check.

**Rise.** Measured in offsets from $\Delta$, $C$ and $J$ turn on at $-90,-80$. This raises the inactive data thresholds into $(49,50)$ before any data filling. From a singleton $D_i$ the only early source tag is $F_i$ in $(-45,-44)$. Then $B$ turns on at one, pushing all other tag thresholds above the highest peak offset. All remaining data bits fill in $(49,50)$.

The decoder gates charge next, below $K$, in the reverse-depth order described above. Their external inputs are still zero. The only eligible source rail is $I_i$ at $K+3+\eta_i$. Then every complementary rail charges at $K+12+\zeta_t$, with its marker still off. The prefix of markers turns on at offsets $K+25+\zeta_s$. At $H_s$ it is exactly the desired prefix. Other source rails, tags and the next marker cannot rise. All occupied thresholds are below the field.

**Fall and readout.** $C$ falls at $6K$, which reduces every marker threshold to $(5,6)$ and every false complement threshold to $2K+7+\zeta_t$. The selected tag $F_i$ then falls at $4K-45+\eta_i$. Its source rail stays on because its new lower threshold is $3+\eta_i$. The false complement rails fall in $(2K+7,2K+8)$. Other complement rails remain on. These events all occur above the decoder bands.

The decoder evaluates in forward depth. All nontarget data bits then delete in $(49,50)$, and the unique target holds its negative lower threshold. $J$ falls at 20, so the target remains stable even after its output rail clears. Every true gate deletes in reverse topological order at its $b_g$. Clear true complements in $(7,8)$, markers in $(5,6)$, the selected source input in $(3,4)$, and finally $B$ at one. Each marked $M_t$ already has its matching false $N_t$ off before it clears, so the corresponding threshold change cannot cause a new deletion. The final data singleton is strictly stable at zero.

## Uniform coefficients for the direct decoder

The direct decoder has two AND layers followed by OR trees. Give stage-selector ANDs $E=400$ and row-term ANDs $E=150$. For each OR use
$$
F_g=101-\frac{g}{G+1},\qquad
\ell_g=F_g-(F_g-b_g)\sum_{x\ {\rm input}}x.
$$
False OR levels decrease with topological index, while true levels increase. On ascent all ORs thus charge in reverse topological order before the row-term ANDs, which charge before the selectors. On descent the selector false thresholds are at least $410$, the row-term false thresholds lie between $160$ and $311$, and the false OR thresholds lie between $100$ and $101$. This processes the AND layers in order, then the false ORs topologically. A  exposed false OR in a downstream part of the tree has its own strictly lower $F_g$. Every true OR still has exactly one occupied input after evaluation, so the same reverse-topological cleanup applies.

Use $K=1300$ and $\Delta=26000$ for this direct compiler. All false decoder thresholds remain below $K$. The remaining controller inequalities stay valid. Every interaction coefficient has magnitude at most $7890$, and slopes and offsets have a common denominator dividing $\operatorname{lcm}(m+1,2(q+1),G+1)$. Every strict gap is therefore at least the reciprocal of this integer and is bounded below by an inverse polynomial in the table size.

## Counts and checked scope

The controller, data and external rails use $3m+2q+2$ switches. There are $q-1$ stage gates, $mq$ row-stage terms, and at most $mq+m$ OR gates. This proves the displayed direct bound. In the generic depth-band version the maximum coefficient can grow with circuit depth. Neither version requires a fan-out bound or reciprocal wiring.

Replacing the direct decoder with the disjoint Shannon–Lupanov circuit retains the common pulse protocol, pairwise fan-in two and $O(m+q+G)$ hardware. The earlier counting lower bound therefore gives
$$
W_k(m,q)=\Theta_k\!\left(q+\frac{mq\log_2m}{\log_2(mq)}\right)
\quad(m,q\ge2,\ k\ge2).
$$
The argument does not cover fan-in one.

The compiler scales the rational thresholds to integers. Its replay checks both instability branches, strict chronology, unique winners, stable landings, return states and fan-in. The separate logic check evaluates every stated OR on every valid fixture input before physical replay. It includes all small direct tables, seeded larger direct and binary lookup tables, and an empty and unary OR chain with the final output wired to an external true rail. Compiler · Exact replay
