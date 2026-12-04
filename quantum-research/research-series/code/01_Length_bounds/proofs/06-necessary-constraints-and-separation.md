## Necessary constraints and separation

For $N=n+1$ use the intrinsic enumerator $a\ge0$ with $a_0=1$ and $\sum_u a_u=N/2$. The intrinsic MacWilliams transform gives $b=2Ma$. Error correction through $t$ gives $b_r-a_r=0$ through rank $2t$. In particular rank zero is already automatic from the mass row, and the certificate has exactly $2t$ nontrivial detection rows. For $r>2t$, $b_r-a_r\ge0$ by compression Cauchy–Schwarz. Time reversal of the projector changes its Hermitian rank-$u$ component by $(-1)^u$. Applying the same rank-$r$ completely positive spin channel to the reversed projector gives the shadow rows $\sum_u M_{ru}(-1)^u a_u\ge0$. These are necessary for arbitrary complex codes.

Let $E a=y$ and $G a\ge0$ be these fixed constraints, excluding the separate $a\ge0$ condition. The submitted integer weights supply $c=\lambda^\mathsf{T} E+\gamma^\mathsf{T}G$, with $\gamma\ge0$. Necessity would imply
$$
\lambda^\mathsf{T}y\le c\cdot a\le \frac N2\max_u c_u .
$$
The checked gap has the opposite strict sign. The verifier checks every coefficient index, every weight sign, the row order, and the complete maximum over physical ranks $0,\ldots,n$.

## Independent exact calculation

The verifier does not use the discovery recurrence or its LP solver. It applies the terminating factorial Racah formula in the integer basis $B_k(r)=\binom r k\binom{r+k}k$,
$$
 M_{ru}=(2r+1)\sum_{k=0}^{\min(r,u)}
 \frac{(-1)^k B_k(r)B_k(u)}
 {(n+k+1)\binom{n+k}k\binom n k}.
$$
It first aggregates the nonzero weights separately for ordinary and shadow rows in this basis. The column parity factor is then applied only to the shadow aggregate. Clearing a common positive denominator gives the complete maximum using integer arithmetic. As an independent control on signs and normalization, the code recalculates every active term in the maximizing column and at several additional ranks from the Wigner $6j$ factorial sum. A total of 829 physical columns were examined.

| $t$ | $n$ | Rank of maximal column coefficient | Positive contradiction gap divided by $10^8$ |
|---:|---:|---:|---:|
| 4 | 50 | 0 | 0.073153300000 |
| 4 | 51 | 20 | 0.008369352668 |
| 5 | 73 | 24 | 0.042575671579 |
| 5 | 74 | 23 | 0.004795855351 |
| 6 | 101 | 25 | 0.019307526714 |
| 7 | 133 | 19 | 0.007280733213 |
| 8 | 169 | 96 | 0.014955515412 |
| 8 | 170 | 67 | 0.000238227753 |

The displayed decimals are convenience values. Each strict sign is checked before rounding, and the receipt records the full exact fractions.

The prior floor is $1+\lfloor 10^6(2t+1)(2t+2)/1813801\rfloor$. As a second check of the join, the optional prior calculation rebuilt both ordinary-spin polynomial signs at the five earlier critical lengths 49, 72, 100, 132 and 168 from the spin-Laguerre coefficients. Each logical and physical dual minimum is positive. Applying the established **ordinary** scalar transport from smaller lengths to those critical lengths gives the same prior floors. The new certificates use no shadow transport.

Run with Python 3 and no numerical dependencies.
