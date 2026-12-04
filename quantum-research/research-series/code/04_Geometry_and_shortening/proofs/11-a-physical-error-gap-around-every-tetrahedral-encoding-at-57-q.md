# A physical error gap around every tetrahedral encoding at 57 qubits

For an orthonormal symmetric encoding frame \(V\) define \(E(V)^2=\sum_{i=x,y,z}\|\operatorname{Tr}_{49}(V\sigma_iV^*)\|_{\rm HS}^2\). A four-error code has \(E=0\). The norm is invariant under collective rotations and logical frame changes. The integer tetrahedral witnesses quantitatively imply
\[
 E(V)>2^{-12}\quad\hbox{in the defining sector},\qquad
 E(V)>2^{-16}\quad\hbox{in either twisted sector}.
\]
These are guaranteed lower bounds on the specified eight-site leakage. They concern the eight-site partial trace and do not directly measure a four-error decoder's probability of failure.

## Certificate in physical units

Write \(c\) for the complex intertwiner coefficients in a frozen integer basis. The positive matrix \(G\) gives the norm of one codeword, with \(c^*Gc=1\). This includes the squared factors of three on the imaginary rows of the twisted basis. Let \(H_i,M_i\) denote the twenty constraint forms and the integer multiplier matrices, using the Hermitian convention that a real skew matrix is multiplied by \(i\). Put \(v_i=c^*H_ic, b_i=c^*M_ic\), real numbers. The positive polynomial already certified is \(v^{\mathsf T}b\).

The calculation reconstructs a rational positive definite matrix \(W\) such that \(E(V)^2=v^{\mathsf T}Wv\), using exact identities across all its coefficient rows. Each retained pair of Dicke weights \(a,b\) contributes a factor \(\binom8a\binom8b\) on the squared per-string amplitude. Sum the squared difference of the two logical diagonal blocks and four times the squared cross block. For each real raw matrix \(F\), include the symmetric and skew pieces \(F\pm F^\mathsf{T}\) with weight divided by four; a raw imaginary factor \(i\sqrt3\) contributes a further factor of three. This directly yields \(W\) in the twenty independent Hermitian coordinates.

Put \(B_i=G^{-1/2}M_iG^{-1/2}\), and let \(T_{ij}=\operatorname{Tr}(B_iB_j)\). For a normalized logical coefficient vector, \(b\) consists of the contractions of these Hermitian matrices with a rank-one density of Hilbert–Schmidt norm one. Cauchy–Schwarz applied after taking linear combinations with \(W^{-1/2}\) gives \(b^\mathsf{T}W^{-1}b\le\operatorname{Tr}(W^{-1}T)\). Hence
\[
 v^\mathsf{T} b\le E(V)\sqrt{\operatorname{Tr}(W^{-1}T)}.
\]
The trace uses only rational matrix products and solves. Round its square root up to a dyadic rational \(U\). On each symmetry block of the symmetric tensor square, the calculation proves strict positivity of the original integer witness minus \(rU\) times the physical Gram \(G\otimes G\), restricted in the same unnormalized monomial basis. This gives \(v^\mathsf{T}b>rU(c^*Gc)^2=rU\) and proves the displayed lower bounds. All acceptance tests use exact principal minors.

## A consequence for unrestricted encodings

Let \(P=VV^*\) and average it over any spatial orientation of the tetrahedral group to obtain \(\bar P\). Write \(e=\|P-\bar P\|_{\rm op}\). For every 57-qubit symmetric two-plane,
\[
                       E(V)+8\sqrt6\,e>2^{-16}.
\]
Indeed for \(e<1/4\) the two eigenvalues of \(\bar P\) nearest one exceed \(1-e\) or equal that endpoint. All other eigenvalues are at most \(e\). Its high spectral projector \(P'\) is tetrahedrally invariant and \(\|P-P'\|\le 2e\). In principal-angle frames, the two isometries can be aligned within \(\sqrt2\|P-P'\|\) in operator norm, using \(2\sin(\theta/2)\le\sqrt2\sin\theta\) on \([0,\pi/2]\). Each encoded Pauli then moves by trace norm at most four times the frame distance. Partial trace contracts the trace norm on Hermitian operators and the Hilbert–Schmidt norm is smaller. The Euclidean aggregation gives the stated factor. For \(e\ge1/4\) the inequality is immediate. Thus any exact four-error code would break tetrahedral invariance by a quantitative amount along every orientation. The unrestricted existence question remains open.
