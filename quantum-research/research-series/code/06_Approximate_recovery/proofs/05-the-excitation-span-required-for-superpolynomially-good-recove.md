# The excitation span required for superpolynomially good recovery

For an encoding \(V:\mathbb C^2\longrightarrow \mathrm{Sym}^n\mathbb C^2\), choose any collective axis. Let \(e_h(V)\) be the operator norm of the frame left after projecting away Dicke weights \(0,\ldots,h-1\). Its square is the maximum, over logical inputs, of the probability of measuring at least \(h\) excitations on this axis. Let \(\delta\) be the optimal common-recovery diamond error for coherent weight-\(t\) physical noise as in the operational theorem. All constants below are independent of the axis and the encoding.

**Necessary excitation tails.** Fix \(s>0\). For \(2t\ge s\sqrt n\) there exist positive constants \(b,c_s,K_s\) such that for all sufficiently large \(n\) and \(2\le h\le b\sqrt n\),
\[
 e_h(V)+n^{5/8}\sqrt\delta \ \ge\ c_s\exp(-K_s\sqrt h).
 \tag{1}
\]
Thus every **exact** code at this error scale has an explicit type of mandatory tail along every axis, including for cutoffs growing with \(n\). If the support is entirely in the first \(h\) levels, the worst-case recovery error is at least \(c_s^2 n^{-5/4}\exp(-2K_s\sqrt h)\). In particular accuracy better than every inverse power requires
\[
                 h/(\log n)^2\longrightarrow\infty .
\]
The converse construction applies at every fixed \(C>C_{\rm ap}\) with \(n/t^2\to C\). Any allowed span \(h(n)\) satisfying this growth condition suffices for superpolynomial accuracy. This is a sharp threshold for **occupied span measured from a pole**, in the indicated accuracy regime. The construction uses an oscillator doublet, averages of small displacements, and a finite spin embedding. At exact recovery, the elementary interpolation obstruction requires at least \(2t+2\) distinct occupied levels, even if their positions can be freely chosen. Here and throughout, this is about encoding one logical qubit. A Dicke level is a symmetric many-qubit state of fixed excitation count.

## A bounded displacement measures one of three logical components

Start with any oscillator doublet supported in \(0,\ldots,h-1\). Write \(P\) for its projector and \(X_i=V\sigma_iV^\dagger\) for the three logical Pauli operators in this oscillator. Let \(W(\alpha)=\exp(\alpha b^\dagger-\bar\alpha b)\), \(x=|\alpha|^2\). Define \(A=|\operatorname{Tr}(P W)|^2\), \(B=\operatorname{Tr}(P W P W^\dagger)\). Summing squared logical Pauli coordinates gives \(\sum_i|\operatorname{Tr}(X_i W)|^2=2B-A\). With the Gaussian weight \(e^{-x}d^2\alpha/\pi\), the measures with densities \(A\) and \(2B-A\) have equal mass. After normalization call their radial distributions \(\mu,\nu\). The degree-one Weyl–MacWilliams identity gives \(\mathbb E_\nu x=2-3\mathbb E_\mu x\le2\), since the Laguerre transform takes \(x\) to \(1-x\). The common mass is at least \(c/h\): \(\operatorname{Tr}P=2\), and on this subspace every unit-direction displacement generator has norm at most \(2\sqrt h\) on input vectors. Hence \(|\operatorname{Tr}(P W(\alpha))|\ge1\) throughout \(|\alpha|\le1/(4\sqrt h)\) by the fundamental theorem of calculus. Markov's inequality puts at least half the \(\nu\)-mass in \(x\le4\). Consequently for some logical \(i\), angle \(\phi\) and \(0\le u\le 2\),
\[
 |\operatorname{Tr}(X_i W(ue^{i\phi}))|\ge c_1/\sqrt h .
 \tag{2}
\]
The constants here are absolute. The underlying continuous-variable enumerator transform is also derived by Burchards.

## Transfer the observation to finite spins

Identify the oscillator vectors \(0,\ldots,n\) with Dicke weights. Write \(G=e^{i\phi}b^\dagger-e^{-i\phi}b\), \(G_n=(e^{i\phi}J_+-e^{-i\phi}J_-)/\sqrt n\), extended by zero beyond the finite spin block. For a frame \(W_0\) supported below \(h\), write \(Y_i=W_0\sigma_iW_0^\dagger\) and \(F(z)=\operatorname{Tr}(Y_i e^{zG_n})\). Along the real line segment \([-2,2]\), the spin and oscillator matrix coefficients differ by at most \(C(h+1)^{3/2}/n\). Indeed \(\|(G_n-G)f\|\le C\|(N+1)^{3/2}f\|/n\), directly from the ladder entries and \(1-\sqrt{1-v}\le v\) on \([0,1]\), with the same majorant beyond the upper boundary. Real displacement conjugates \(b,b^\dagger\) to themselves plus constants. Thus the expectation of the conjugated \((N+1)^3\) on any unit vector below \(h\) is at most \(C(h+1)^3\) uniformly for \(|u|\le 2\), by expanding its degree-six polynomial. Duhamel's integral gives the comparison. Choose a fixed \(b>0\) small enough that (2) yields
\[
                    \sup_{[-2,2]} |F|\ge c_1/(2\sqrt h)
                    \quad(h\le b\sqrt n).
\]

For every fixed complex radius \(R'\), \(\sup_{|z|\le R'}|F(z)|\le C_{R'}e^{C_{R'}\sqrt h}\). To prove this, each action of \(G_n\) on an input supported below \(h+j\) has norm at most \(2\sqrt{h+j+1}\) and increases the upper weight by at most one. Bound the \(m\)-th Taylor term by \(2(2R'\sqrt{h+m})^m/m!\). For \(m\le h\) the exponential series gives the claimed bound. For \(m>h\) the sum is bounded by a constant depending only on \(R'\), by \(m!\ge(m/e)^m\).

For a fixed \(0<a<1\), analytic continuation now gives the quantitative observation
\[
                 \sup_{[-a,a]}|F|\ge c_a e^{-K_a\sqrt h}.
 \tag{3}
\]
For details, degree-\(m\) polynomial extrapolation from \([-a,a]\) to \([-2,2]\) amplifies the sup norm by at most \(K^m\) with \(K=e(2+a)/a\). This follows by Lagrange interpolation at \(m+1\) equally spaced nodes and the factorial lower bound. Take \(R'>4K\max(2,1)\). Cauchy bounds the Taylor remainder on the larger real segment by \(2C_{R'}e^{C_{R'}\sqrt h}(2/R')^{m+1}\). The error after multiplying by \(K^m\) is below \(c_1/(8\sqrt h)\) by choosing \(m=\lceil L\sqrt h\rceil\) with sufficiently large fixed \(L\). Apply the extrapolation to this Taylor polynomial, then the lower bound on \([-2,2]\) proves (3).

## Physical errors control the small rotations

Consider now any encoding \(V\). Use \(k=2\lfloor s\sqrt n/2\rfloor\le 2t\) and choose a fixed \(a>0\) so small that \(ea\sqrt n/(k+1)<1/2\) eventually. Since \(\|G_n\|=\sqrt n\) on the spin space, the Taylor polynomial of \(e^{uG_n}\) through degree \(k\) has real-interval error at most \((a\sqrt n)^{k+1}/(k+1)!\) for \(|u|\le a\). This estimate uses the unitary integral remainder. The polynomial has spin rank at most \(k\) and operator norm at most two. Hence the small-interval logical coefficient for the actual frame is bounded by \(2\sqrt{n+1}\epsilon+O(e^{-c_s\sqrt n})\), where \(\epsilon\) is its Hilbert–Schmidt residual through \(k\). The physical converse bounds this by \(O_s(n^{5/8}\sqrt\delta)+O(e^{-c_s\sqrt n})\); lowering the noise order to \(k/2\) can only reduce the optimal error.

If \(e_h(V)\le1/2\), project \(V\) into the first \(h\) rows and polar orthonormalize it. Its resulting isometry \(W_0\) differs in operator norm by at most \(2 e_h(V)\), since the projected Gram is within \(e_h^2\) of identity. On the real line the rotation is unitary, so replacing \(V\) by \(W_0\) changes a logical coefficient by at most \(8 e_h(V)\). Apply (3) to this \(W_0\) at its own angle and logical direction. Since \(h\le b\sqrt n\), the exponentially small Taylor remainder is absorbed in the right side of (1) for large \(n\). The case \(e_h(V)>1/2\) follows by reducing \(c_s\). This completes the lower bound.

The result controls changes of axis at every length. It gives a general necessity for exact codes, and a sharp resource threshold for approximate encodings above the operational length threshold. The minimum *total physical qubit count for exact correction* remains a separate open quantity.
