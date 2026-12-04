# Even-length codes impose a definite Pfaffian on the compressed odd errors

Take any two-dimensional complex symmetric code that corrects $t$ arbitrary qubit errors at an **even** length $n$. Use the real structure defined by physical time reversal, $\Theta^2=I$. Let $Q=C+\Theta C$ and give its real form the inherited Euclidean metric. Its real dimension $h$ equals the complex dimension of $Q$, which is 2, 3 or 4. Each detectable even-rank Hermitian operator compresses to a real symmetric matrix on the real form. Each detectable odd-rank Hermitian operator compresses to $iH$ for a real skew-symmetric matrix $H$.

* If $h=2$ or 3, every detectable odd operator compresses to **zero on the entire hull**.
* If $h=4$, every nonzero element of the real span of these $H$ is invertible. Their Pfaffians have a common strict sign in any one oriented basis. Their span has dimension at most three.
* If that span has dimension three, split its two-forms on the real hull into self-dual and anti-self-dual parts, with the appropriate orientation. It is the graph of a strict contraction between two real three-spaces. If the singular values are $A\ge B\ge C$, then **$C=AB$**. In the oriented coordinates below the determinant is nonnegative. The full odd-error test for a three-dimensional span has this explicit criterion. The even errors require the additional three equations below.

These conditions hold for arbitrary complex encodings and every detection cutoff. They restrict the physical hull itself and can be checked from compressed operators alone.

## Four real directions

For an isometry $V$ onto the code, the symmetric matrix $V^T V$ admits a unitary Takagi congruence to $\operatorname{diag}(c_0,c_1)$, $0\le c_i\le1$. In the transformed orthonormal basis of the code, all four real and imaginary parts of its two vectors are pairwise orthogonal. The squared norm of each real part is $(1+c_i)/2$ and that of the imaginary part is $(1-c_i)/2$. In a hull of real dimension four choose the orthonormal frame of these four parts. Its ordered columns represent the codewords
\[
 f=u_0 e_1+i v_0 e_2,\qquad g=u_1e_3+i v_1 e_4,
 \quad u_j^2+v_j^2=1,\quad 0<v_j\le u_j.
\]
Conversely each such frame and pair of ratios specify a plane with four-dimensional hull.

For odd $iH$, equality of the two diagonal compressions and the complex vanishing of their cross term are
\[
 u_0v_0 H_{12}=u_1v_1 H_{34},\qquad
 u_0u_1 H_{13}+v_0v_1 H_{24}=0,\qquad
 u_0v_1 H_{14}-v_0u_1 H_{23}=0.
\]
Set $r=v_0/u_0$, $s=v_1/u_1$ and use the self-dual and anti-self-dual triples in this orientation
\[
 a=(H_{12}+H_{34},H_{13}-H_{24},H_{14}+H_{23}),\qquad
 b=(H_{12}-H_{34},H_{13}+H_{24},H_{14}-H_{23}).
\]
Both triples have the same metric normalization. Substituting yields
\[
 b_i=k_i a_i,\qquad k_2=-\frac{1-rs}{1+rs},\qquad
 k_3=\frac{r-s}{r+s},\qquad k_1=k_2 k_3 .
\]
All three have magnitude strictly below one. The identity
\[
 4\,\mathrm{Pf}(H)=\|a\|^2-\|b\|^2
\]
therefore gives strict positivity whenever $H\ne0$. Projection onto the self-dual triple is injective, proving the dimension bound. Changing the orientation negates all Pfaffians together.

The larger of $|k_2|$ and $|k_3|$ is $|k_2|$. For $r\ge s$, cross multiplication gives the difference numerator $2s(1-r^2)\ge0$, and interchanging $r,s$ covers the other case. Conversely let $0\le B\le A<1$ be given. Set $p=(1-A)/(1+A)$ and $q=(1+B)/(1-B)$. Then $r=\sqrt{pq}$, $s=\sqrt{p/q}$ lie in $(0,1]$, $|k_2|=A$ and $|k_3|=B$. Rotations of an oriented orthonormal four-frame induce independent $SO(3)$ rotations of the self-dual and anti-self-dual triples. This is the usual left and right unit quaternion action on $\mathbb R^4$, giving the double cover onto $SO(4)$ and independent adjoint rotations. The oriented singular value decomposition thus puts any graph map with singular values $(A,B,AB)$ and nonnegative determinant into the required diagonal form, including zero singular values. With the four-frame and ratios so obtained, the code satisfies all odd equations. If the nonzero singular values are distinct, there are finitely many singular frame choices up to signs and the kernel of the action. Equal singular values can leave continuous choices.

For a projected even operator $S$, test in that same four-frame
\[
\begin{aligned}
 u_0^2 S_{11}+v_0^2 S_{22}&=u_1^2 S_{33}+v_1^2 S_{44},\\
 u_0u_1 S_{13}+v_0v_1 S_{24}&=0,\\
 u_0v_1 S_{14}-v_0u_1 S_{23}&=0 .
\end{aligned}
\]
Together the even and odd equations are necessary and sufficient for the plane defined by the frame. In particular a full three-dimensional odd span with distinct, positive singular values reduces the code test on that prescribed hull to finitely many frame choices and linear comparisons of measured even compressions. For a smaller odd span one has the same frame equations on its occupied directions, without a unique graph on all three dimensions.

## Lower-dimensional hulls

For $h=3$ choose $f=e_1$ real and $g=u e_2+i v e_3$ with $u,v>0$. The odd cross equations force $H_{12}=H_{13}=0$. The diagonal on the real word is zero, so equality forces $H_{23}=0$. The even equations are $S_{12}=S_{13}=0$ and $S_{11}=u^2 S_{22}+v^2 S_{33}$. For $h=2$, the entire hull is the complexification of a real logical plane. The restriction of an odd Hermitian to it is imaginary skew, whose only scalar member is zero. The even restrictions must be scalar there.

The odd-length hull rule uses the other possible sign of physical time reversal. Neither rule fixes the unknown hull in the full spin space. In particular the full-rank conclusion about odd compressions at even length is a potential exclusion test for 36 qubits, and does not assert that no such hull exists.

## A quantitative angle constraint and the 36-qubit case

Let $\Pi_{\rm odd}$ be the orthogonal projection in the complex exterior square of the physical spin space onto all detected odd tensor ranks. For the unit bivector $w=f\wedge g$ and the Takagi values $c_0,c_1$ above, a code obeys
\[
 \|\Pi_{\rm odd}w\|^2
 \ \le\ \frac{(1-c_0^2)(1-c_1^2)}{1-c_0^2c_1^2}
 \ \le\ \min(1-c_0^2,1-c_1^2).
\]
At $c_0=c_1=1$ take the right side to be zero. The real spin representation identifies real skew matrices and real bivectors equivariantly. Their odd-spin decomposition, and hence their orthogonal projections, agree under the isometric normalization sending each unit $e_i\wedge e_j$ to the corresponding skew generator divided by $\sqrt2$ in Hilbert–Schmidt norm.

Put $A=u_0u_1,B=v_0v_1,C'=u_0v_1,D=v_0u_1$ and write $e_{ij}=e_i\wedge e_j$. The true bivector is $w=Ae_{13}-Be_{24}+i(C'e_{14}+De_{23})$. The two real bivectors $Ae_{13}+Be_{24}$ and $C'e_{14}-De_{23}$ are each perpendicular to the entire detected odd space by the off-diagonal compression equations. Projecting away these orthogonal directions bounds the remaining squared norm by
\[
  \frac{4A^2B^2}{A^2+B^2}+\frac{4(C')^2D^2}{(C')^2+D^2}.
\]
Terms with vanishing denominator contribute zero. Here $AB=C'D$ and $A^2+B^2=(1+c_0c_1)/2$, $(C')^2+D^2=(1-c_0c_1)/2$. Substitution gives the claim. It holds at degenerate hulls too, by the lower-dimensional compression equations or by the same real expansion.

At 36 qubits and three errors, an independent, exact rational certificate in the ordinary and shadow enumerator equations gives $s_1+s_3+s_5\ge4011/50000$. The squared norm on the left is $4(s_1+s_3+s_5)/37$. Hence **every candidate at length 36 has full four-dimensional time-reversal hull**, with each $1-c_j^2\ge16044/1850000$. A collective rotation or choice of logical basis cannot remove this gap. The argument excludes every time-reversal-invariant code and every code sharing a single complex direction with its time reverse. The four-dimensional possibilities remain open.
