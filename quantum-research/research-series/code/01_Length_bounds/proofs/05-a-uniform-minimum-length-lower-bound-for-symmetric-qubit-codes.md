# A uniform minimum-length lower bound for symmetric qubit codes

Let \(n_{\min}(t)\) be the least number of physical qubits whose fully symmetric subspace contains a complex two-dimensional code correcting arbitrary errors on up to \(t\) sites. For every integer \(t\ge1\),
\[
\boxed{\displaystyle n_{\min}(t)\ \ge\
1+\left\lfloor\frac{200(2t+1)(2t+2)}{363}\right\rfloor.}
\]
In particular \(\liminf n_{\min}(t)/t^2\ge800/363=2.2038567\ldots\). At \(t=200\), the bound requires at least 88,817 physical qubits. It exceeds the earlier bound \(2(t+1)^2\) at every \(t\ge5\). Finite-radius results and constructions can give stronger bounds at individual radii. The exact minimum at three errors remains between 35 and 37.

## Two distributions seen by the same spin

Use the ordinary spin enumerators \(a_\ell,b_\ell\) in the convention \(a_0=1,\ b=2Ma\). A distance-\(d\) code has \(a_\ell\ge0,\ b_\ell-a_\ell\ge0\), with \(b_\ell-a_\ell=0\) for \(\ell<d\). A rank \(\ell\) labels the angular variation of a collective operator on the \(n\) symmetric qubits. Arbitrary \(t\)-error correction imposes these detection conditions through rank \(2t\), hence we can use \(d=2t+1\).

Put
\[
 f_\ell=\frac{(n!)^2}{(n-\ell)!(n+\ell+1)!},\qquad
 x_\ell=\frac{\ell(\ell+1)}n,\qquad
 U_h(\ell)=\frac{\binom{\ell}{h}\binom{\ell+h}{h}}{\binom nh}.
\]
For \(0\le j\le n\) define \(E_j(\ell)=\sum_{h=0}^j(-2)^h\binom jh U_h(\ell)\). The finite spin transform has the exact identity
\[
 M^\mathsf{T}(fE_j)=(-1)^j fE_j. \tag{1}
\]
At \(j=0\) this says the two nonnegative arrays \(fa\) and \(f(b-a)\) have equal strictly positive sum. Normalize them to probabilities \(\mu,\nu\) on the values \(x_\ell\). For a polynomial expressed as \(p=\sum c_jE_j\), define \(T_np=\sum(-1)^j c_jE_j\). Equation (1) gives
\[
  \mathbb E_\nu p=\mathbb E_\mu(2T_n-I)p,\qquad
  \operatorname{supp}\nu\subseteq[d(d+1)/n,\infty). \tag{2}
\]
The utility of (2) is a sign contradiction. A test polynomial positive throughout the allowed logical ranks and with \((2T_n-I)p\) strictly negative on the physical ranks excludes the proposed length.

## Why the transform has these eigenpolynomials

Take two normalized one-qubit vectors \(u,v\) with \(s=|\langle u,v\rangle|^2>0\). Average the tensor product of the coherent projectors onto \(u^{\otimes n}\) and \(v^{\otimes n}\) over joint rotations. Its coefficient in the invariant tensor of rank \(\ell\) is \(f_\ell P_\ell(2s-1)\), where \(P_\ell\) is the Legendre polynomial. At coincident directions the coefficient is \(f_\ell\) by the coherent-symbol norm. The ratio for other directions follows from the spherical harmonic addition formula. Right multiplication by the swap transforms the coefficients by \(M^\mathsf T\).

After the swap the factors become \(|u^{\otimes n}\rangle\langle v^{\otimes n}|\) and its adjoint. The trace-one spinor matrix \(C=|u\rangle\langle v|/\langle v,u\rangle\) satisfies \(C^2=C,\ \operatorname{Tr}(CC^*)=1/s\). Writing \(C=(I+\mathbf z\cdot\boldsymbol\sigma)/2\) gives \(\mathbf z\cdot\mathbf z=1\) and \(\mathbf z\cdot\overline{\mathbf z}=2/s-1\). The same addition identity extends to complex unit vectors by polynomial continuation on the product of unit quadrics. Restoring the norm yields the coefficients \(s^n f_\ell P_\ell(2/s-1)\).

Expand both sides at \(s=1\) using
\[
 P_\ell(1+2z)=\sum_{h=0}^\ell\binom{\ell}{h}\binom{\ell+h}{h}z^h.
\]
Equating the \(j\)-th coefficients and dividing by \(\binom nj\) gives
\[
 M^\mathsf T(fU_j)=f\sum_{h=0}^j(-1)^h\binom jh U_h.
\]
A second binomial sum gives (1). In the scale \(x=\ell(\ell+1)/n\) the polynomials \(U_h\) tend coefficientwise to \(x^h/h!\), and \(E_j\) tend to \(L_j(2x)\) with \(L_j\) the Laguerre polynomial. This suggested the certificate. Its use at finite length rests on the exact identity.

## A degree-seven sign certificate for all \(n\ge5000\)

Let \(D=363/200\). In increasing \(E_j\) order take
\[
 c=(-1000000,-355947,-26123,25549,8140,-9380,-7494,-2034).
\]
For this same coefficient vector and every \(n\ge5000\), \(p_n(x)>0\) on \(x\ge D\) and \(q_n(x)=-(2T_n-I)p_n(x)>0\) on \(x\ge0\). Here \(U_h\) is evaluated at arbitrary real \(x\) as
\[
 U_h^{(n)}(x)=
 \frac{\prod_{r=0}^{h-1}(x-r(r+1)/n)}
 {h!\prod_{r=0}^{h-1}(1-r/n)} .
\]

The rational rectangle checker proves both signs on continuous intervals. Write \(y=5000/n\) and \(x=a+v/(1-v)\), taking \(a=D\) for \(p_n\) and \(a=0\) for \(q_n\). Multiply by \(7!(1-v)^7\prod_{r=0}^6(1-r/n)\). Each expression is a polynomial of degree at most seven in each variable on \(0\le y,v\le1\). Its values at the eight-by-eight rational grid determine its Bernstein coefficients exactly. De Casteljau subdivision at dyadic \(v\) gives ten rectangles with strictly positive coefficients for each sign. Bernstein basis functions are nonnegative and sum to one, so this verifies positivity everywhere. Running the checker also independently compares (1) to the finite factorial transform on six lengths.

## The finite portion

At an error radius \(t\) the largest length that would violate the theorem is \(N_t=\lfloor200(2t+1)(2t+2)/363\rfloor\). The finite table contains rational integer polynomials for the first 48 critical lengths. The finite verifier checks every sign at every physical rank, using the integer basis \(\prod_{r<h}(\ell(\ell+1)-r(r+1))\) after multiplying by \(m!(n)_m\), with \(m\) the chosen polynomial degree. The 48 polynomials have degree five or seven. A separate exact binomial implementation recorded 85,365 positive tests on logical ranks and 87,765 positive tests on all physical ranks.

Feasibility of the ordinary spin constraints at fixed detection radius transports upward by one length. Critical-length exclusion thus excludes all smaller lengths. For \(t\ge48\), \(N_t\ge5000\) and the uniform rectangle proof already excludes it. The short cases with detection covering the full matrix algebra cannot encode two dimensions. The transport concerns the necessary constraints and makes no assumption about physically padding a code.

There is also a direct proof without length transport. With \(\verb|--direct|\), the same verifier tests every \(3\le n<5000\) at the smallest positive integer \(t\) for which \(363n\le200(2t+1)(2t+2)\). The rank gap increases with \(t\) at fixed \(n\), so this also excludes every larger error radius at that length. The critical coefficients suffice except at 121 lengths with additional integer witnesses in the same table. The 4,997 direct cases all pass. At lengths one and two detection through rank two already covers the entire spin matrix algebra.

## The limiting model

The corresponding continuous two-measure problem admits a triangular lattice and its half-spacing lattice as an exact moment solution, with a logical gap of \(\pi/\sqrt3\). This places \(4\sqrt3/\pi\approx2.2053\) as a ceiling on the lower coefficient obtainable from bounded-degree sign contradictions of this form. The finite-spin lower coefficient above is within 0.002 of that ceiling. A code has additional consistency conditions before the large-spin limit. The lattice construction gives no finite quantum encoding. Related displacement-channel bounds were developed for continuous-variable codes.
