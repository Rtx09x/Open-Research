# A fixed-alphabet entropy obstruction

Use the ordered common-span pulse model. Write $W(m,q)$ for the worst minimum switch count over ordered $q$-command tables on $m$ states. Let $h$ denote binary entropy in bits and let $H(a,w)$ denote the entropy of the three probabilities $(a,w,1-a-w)$. For $a,w\ge0$ and $a+w\le1$, define

$$
S(a,w)=h(a)+h(w),\qquad I(a,w)=S(a,w)-H(a,w),\qquad
\Psi_q(a,w)=(q+1)H(a,w)-qS(a,w).
$$

For every fixed $q\ge2$, define the finite-dimensional quantity

$$
F_q=\max\{S(a,w):a,w\ge0,\ a+w\le1,\ \Psi_q(a,w)\ge0\}.
$$

Then

$$
\liminf_{m\to\infty}\frac{W(m,q)}{\log_2m}\ge\frac2{F_q}>1.
$$

For two commands this implies a lower factor strictly greater than $220/219\approx1.004566$. The entropy bound tends to 2 at the rate

$$
\frac2{F_q}=2-\frac{2(\log_2q+\log_2e)}{q}+o(1/q)
\qquad(q\to\infty).
$$

This last statement describes the variational lower bound as the fixed alphabet size changes. It also bounds the worst-case fixed-$q$ coefficient within $O(\log q/q)$ of 2 from below. The two-register upper bound gives $\limsup_{m\to\infty}W(m,q)/\log_2m\le2$ for each fixed $q$. Exact fixed-$q$ coefficients remain undetermined.

## The forbidden density region

Choose $q$ independent uniform permutations $f_s$ of $[m]$. For disjoint sets $A,B\subseteq[m]$ of fixed sizes $am,wm$, the probability that every $f_s$ maps $B$ into the complement of $A$ is

$$
\left(\frac{\binom{(1-a)m}{wm}}{\binom{m}{wm}}\right)^q.
$$

This probability follows because each image $f_s(B)$ is a uniformly chosen $wm$-subset. The number of disjoint ordered pairs with these sizes is at most $2^{mH(a,w)}$ by the multinomial entropy bound. The binomial entropy bounds give

$$
\frac{\binom{(1-a)m}{wm}}{\binom{m}{wm}}
\le (m+1)2^{m[(1-a)h(w/(1-a))-h(w)]}=(m+1)2^{-m I(a,w)}.
$$

Boundary cases follow by continuity or by evaluating the binomial coefficients directly. Hence at these sizes the probability of even one avoiding pair is at most $(m+1)^q2^{m\Psi_q(a,w)}$. There are at most $(m+1)^2$ possible pairs of sizes. It follows that some $q$ permutations have no avoiding pair with

$$
\Psi_q(a,w)<-\varepsilon_m,\qquad \varepsilon_m=\frac{(q+3)\log_2(m+1)}{m}.
$$

Now take any realization of those permutations. For a given physical bit, let $A$ be the set of rows whose baseline has the bit on, and $B$ the set of rows whose highest peak has the bit off. The sets are disjoint because rise only adds. Also $f_s(B)\cap A=\varnothing$ at every height. If the bit is on at the earlier output $f_s(i)$, it must already be on at the earlier peak and therefore at the highest peak. So every physical bit produces a pair $(a,w)$ satisfying the above entropy constraint.

The $m$ baselines are distinct. The $m$ highest peaks are also distinct, because the last map is a permutation and descent from the same peak gives the same output. Each of the two uniform configuration distributions therefore has entropy $\log_2m$. Subadditivity of entropy gives

$$
2\log_2m\le \sum_{j=1}^{n}S(a_j,w_j)\le n\max_{\Psi_q(a,w)\ge-\varepsilon_m}S(a,w).
$$

For fixed $q$, $\varepsilon_m\to0$. The domain of the last maximum is in the closed probability simplex. By compactness and continuity, any accumulation point of maximizing pairs is feasible for $F_q$, so the relaxed maximum converges to $F_q$. The only candidate for $S=2$ is $(a,w)=(1/2,1/2)$, where $\Psi_q=1-q<0$. Therefore $F_q<2$ for $q\ge2$. The point $(a,w)=(0,1/2)$ is feasible with $S=1$, and nearby points with $a>0$ have $S>1$ and are still feasible.

The variational definition has a one-dimensional version. For each $0<w<1$, $\Psi_q(0,w)=h(w)>0$ and $\Psi_q(1-w,w)=(1-q)h(w)<0$. Holding $w$ fixed, its second derivative in $a$, multiplied by $\ln2$, is

$$
-\frac1a-\frac{q+1}{1-a-w}+\frac q{1-a}<0.
$$

Thus there is a unique root $a_q(w)\in(0,1-w)$, and the feasible $a$ are exactly the interval from zero through that root. Maximizing $h(a)$ on it reduces the formula to

$$
F_q=\max_{0\le w\le1}\bigl[h(w)+h(\min(1/2,a_q(w)))\bigr],
$$

with axis limits $a_q(0)=1$, $a_q(1)=0$. The formula can be evaluated by one-dimensional root bracketing and maximization.

## Explicit constants

For the two-command case, write $z=1-a-w$. The entropy curvature inequality $1-h(x)\ge2(x-1/2)^2/\ln2$ gives $2-S\ge z^2/\ln2$ by Cauchy–Schwarz. If $S\ge219/110$, then $z^2\le\ln2/110<(2/25)^2$, using $\ln2<7/10$. By conditioning on the third of the three categories, $H\le1+h(z)-z$. The function $h(z)-z$ is increasing below $1/3$. Thus

$$
H<1+h(2/25)-2/25<53/40<\tfrac23\cdot219/110.
$$

Here $h(2/25)<81/200$ is equivalent to the integer inequality $25^{200}<2^{97}23^{184}$. The displayed bound contradicts $\Psi_2\ge0$, which would require $H\ge2S/3$. This proves $F_2<219/110$. Larger values of $q$ only shrink the feasible region because $I\ge0$.

For a simple estimate uniform in $m$, take $q\ge120$ and $\delta=12/q$. Random permutations can be chosen so there is no avoiding disjoint pair with $aw\ge\delta/10$. There are at most $3^m$ ordered disjoint pairs, and the probability of avoiding any particular such pair is at most $e^{-qawm}\le e^{-6m/5}$. The union bound is below one. Therefore every bit whose $a\ge\delta$ has $w<1/10$, and every bit whose $a\ge1/10$ has $w<\delta$. If $a<\delta$ or $a\ge1/10$, at least one of its two marginal entropies is at most $h(\delta)$. In the remaining range, both densities are below $1/10$, so $S\le2h(1/10)<1$. The same entropy argument gives the finite bound

$$
W(m,q)\ge\frac{2\log_2m}{1+h(12/q)}\qquad(q\ge120).
$$

## Sharp asymptotics of the entropy bound

By symmetry consider a maximizing pair with $a\le w$. Its entropy sum is at least one, forcing $w\ge1/10$ because $2h(1/10)<1$. The feasible inequality is $qI\le H$. Since

$$
I=h(w)-(1-a)h\!\left(\frac{w}{1-a}\right)
\ge a\log_2\!\left(\frac1{1-w}\right)
\ge \frac{aw}{\ln2},
$$

where the first inequality is the tangent bound for concave $h$ at $w$, and $H\le\log_23$, it follows that $a=O(1/q)$. In turn, $h(a)=O(\log q/q)$ and $h(w)\ge1-O(\log q/q)$. Entropy curvature yields $w=1/2+O(\sqrt{\log q/q})$. Using these estimates again in $qI\le H\le S$ gives

$$
a\le \frac{1+O(\sqrt{\log q/q})}{q}.
$$

Concavity of $h$ at $1/q$ bounds the excess of $h(a)$ over $h(1/q)$ by $O((\log q)^{3/2}/q^{3/2})=o(1/q)$. Hence $F_q\le1+h(1/q)+o(1/q)$.

For the matching entropy-envelope lower estimate, take $w=1/2$, $a=1/q$. At this fixed $w$, the smooth expansion at $a=0$ gives $I=a+O(a^2)$. Thus $qI=1+O(1/q)$, whereas

$$
H=1+\tfrac12h(2/q)=1+\frac{\log_2q+O(1)}q.
$$

So $qI\le H$ eventually and $F_q\ge1+h(1/q)$. The two estimates prove the claimed expansion. They do not assert that an optimal encoding achieves this entropy-envelope bound for fixed $q$.
