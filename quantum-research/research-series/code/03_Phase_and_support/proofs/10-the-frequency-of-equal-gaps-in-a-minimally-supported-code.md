# The frequency of equal gaps in a minimally supported code

A candidate for a short physical code can add occupied rows or repeat specific gaps. The following bound quantifies the repeated-gap requirement without assuming a regular lattice. Let \(w_0<\cdots<w_{2t+1}\) be the occupied Dicke weights on any axis attaining the smallest possible support size, \(2t+2\). For \(e=0,1\) let \(m_{e,s}\) count the gaps of length \(s\) whose left index has parity \(e\). Then every physical code on these rows satisfies
\[
 n\ge (2t+1)(2t+2)-\sum_{e,s}m_{e,s}^{\,2}.
\]
This includes irregular support, arbitrary complex phases, and unused rows beyond either end. It is a necessary condition for this support class.

The zero-shift error equations force the two logical columns to alternate on these rows in one common logical basis, with strictly positive magnitudes on every occupied row. This follows from the one-dimensional moment nullspace at minimal support. At a shift \(s\le2t\), each directed logical cross band annihilates all polynomials of degree at most \(2t-s\) in its starting weight. A nonempty band of distinct starts therefore needs at least \(2t-s+2\) terms, by Vandermonde independence. The smallest gap has only adjacent contributing pairs. There are at most \(t+1\) adjacent starts of a fixed parity, so this smallest gap is at least \(t+1\). Hence all shifts \(s\le 2t\) now admit only adjacent pairs as well.

For every occupied gap class we obtain \(s\ge 2t+2-m_{e,s}\). For \(s>2t\) the same inequality follows just from \(m_{e,s}\ge1\). Multiply by \(m_{e,s}\) and sum over the \(2t+1\) gaps to prove the bound. At one error the seven-qubit support \(0,2,5,7\) is sharp: its squared counts sum to five.

For example, the only remaining candidate for a polynomial valid at all positive radii is \(P(t)=(5t^2+9t)/2\). At or below that length the squared counts must sum to at least \((3t^2+3t+4)/2\). If \(M_e\) is the frequency of the most common gap in parity \(e\), then the sum of squares is at most \((t+1)M_0+tM_1\). Consequently at least a fraction \(3/4-o(1)\) of all gaps must agree with the designated most common value for their respective parity. More generally if no gap in either parity repeats a positive fraction of the time, the asymptotic length is at least \((4-o(1))t^2\). The existing upper coefficient below four then rules out such a minimally supported sequence of optima. The two modal gaps can differ, and repeated values need not occur consecutively.
