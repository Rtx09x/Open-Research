# Local rigidity and optimal contraction distances of the 61-qubit code

The certified 61-qubit tetrahedral code is locally isolated among all complex distance-nine symmetric planes, up to collective rotation. Its full Knill–Laflamme derivative has rank 241 in frame coordinates and 237 on the Grassmannian. In addition, the maximum distance of a two-plane in the full span of its \(b\)-qubit contractions is exactly \(9-b\) for \(b=1,2,3,4\). This rules out 57- and 58-qubit four-error codes obtained from this parent by arbitrary subspace selection inside those contraction spans.

## A tighter interval for the parent

The parent contraction proof gives a root \(x_0+B y_*\) of its selected equations, with \(y_*=y_*-f(x_0+B y_*)\). If \(q\) bounds the contraction and \(\epsilon\) bounds the initial residual, then \(\|y_*\|_\infty\le\epsilon/(1-q)\). Multiplying by the existing bound on \(\|B\|_{\infty\to2}\) gives a real-coordinate displacement below \(1.600\times10^{-13}\). Both checkers calculation the original certificate and use the larger dyadic interval \(2^{-42}\) around each free coordinate. The fixed chart coordinate stays one. This enclosure translates to the two per-string physical arrays by the exact tetrahedral intertwiner basis and the dyadic change of basis.

## The full derivative has no transverse infinitesimal directions

Take two arbitrary complex normalized-Dicke vectors of length 62 as frame variables. The 243 real eight-qubit Gram equations are equality of the two diagonal logical blocks and vanishing of their complex cross block. Include the average norm equation, yielding 244 real quadratic rows in 248 real coordinates. The checker explicitly differentiates each reduced Gram entry and verifies a \(241\times241\) minor on the normalized parent enclosure. The inverse proposed by floating QR is interpreted dyadically. Exact interval arithmetic bounds its right-inverse defect below \(1.218\times10^{-7}\), so the minor is invertible.

Four independent frame-unitary directions lie in the kernel at a code, since the unnormalized Gram equations are homogeneous and the normalized frame obeys scalar compression. Three more directions come from collective rotations. Those three are independent modulo frame directions. In fact, a vanishing rotation direction on the Grassmannian would make a nonzero spin generator \(J_{\mathbf a}\) preserve the code plane. Its compression is scalar by one-site detection, and a nonzero \(J_{\mathbf a}\) has simple spectrum on the irreducible spin space, so it cannot have a two-dimensional scalar eigenspace. Thus the rank is at most \(248-7=241\), matching the minor. After fixing the four orthonormality constraints and quotienting by frame unitaries, the rank on the Grassmannian is \(241-4=237\).

The zero locus of the selected 241 equations in a neighborhood of the exact frame is a smooth seven-dimensional manifold by the implicit function theorem. The frame-unitary and physical rotation orbit is itself a seven-dimensional submanifold in that locus. Its tangent therefore fills the tangent space of the locus, and a neighborhood of the frame in the locus belongs to the orbit. Every nearby unrestricted KL zero belongs to that locus. This proves local rigidity at length 61, including directions that break the tetrahedral covariance.

## General contraction test with a full syndrome algebra

For a two-dimensional parent plane \(C\), let \(D_b C\) be the span of contractions against any vector on a fixed set of \(b\) sites. Write \(S_b=\operatorname{Sym}^b\mathbb C^2\). When the parent detects through weight \(2b\), the contraction map from \(\bar S_b\otimes C\) has Gram \(\rho_b^{\mathsf T}\otimes I_C\) in an orthonormal logical basis. Here \(\rho_b\) is the common parent marginal. An operator \(B\) on another \(b\) sites compresses on this domain as \(M_B\otimes I_C\), with \(M_B\) the associated contraction of the common \(\rho_{2b}\) against \(B\).

If the complex linear map \(B\mapsto M_B\) is onto the full matrix space on the syndrome, then \(\rho_b\) is positive definite. Otherwise positivity of the joint density would support its first subsystem on a proper subspace, so no \(M_B\) could act outside that subspace. Whitening by the nonsingular \(\rho_b^{\mathsf T}\) identifies the descendant span isometrically with \(\bar S_b\otimes C\), leaving the image of the syndrome algebra full.

Any two-dimensional descendant plane detecting all operators on \(b\) surviving sites must therefore detect the entire first-factor algebra. If its two codewords have common syndrome density \(\tau\), each word has \(\operatorname{rank}\tau\) orthogonal Schmidt vectors on \(C\), and the zero cross reduction implies the two sets are mutually orthogonal. Their total number is \(2\operatorname{rank}\tau\le\dim C=2\). Thus \(\tau\) is pure, and the descendant plane is exactly the contraction by one fixed pure syndrome vector. This argument allows arbitrary coherent mixing within the full contraction span.

## Exact descendant distances

For the 61-qubit parent and each \(b=1,2,3,4\), the first rank test realigns the common marginal on \(2b\) sites with one block of \(b\) sites on each side. In raw per-string coordinates its rows have labels \((a,a')\) and columns \((c,c')\), with entry \(\rho_{2b}[a+c,a'+c']\). The normalized block binomial factors multiply rows and columns by positive scalars, so omission of those factors does not change rank. This realignment has full rank \((b+1)^2\), hence the full syndrome-algebra condition holds.

The second rank test realigns the three traceless logical nine-site marginals in the same way, now on \(b\) versus \(9-b\) sites. It regards an operator \(A\) on the lost sites as a linear argument and the collection of non-scalar logical compressions of \(A\otimes B\), over all \(B\) on \(9-b\) surviving sites, as its value. All ranks below \(b\) in \(A\) lie in the kernel. Their product with a tensor of rank at most \(9-b\) has total spin rank at most eight and is detected by the parent. The computed matrix rank is at least \(2b+1\), exactly the dimension of the rank-\(b\) summand on \(S_b\). The map is therefore injective on that summand.

| \(b\) | Length | Syndrome rank | Leakage rank | Maximum descendant distance |
|---:|---:|---:|---:|---:|
| 1 | 60 | 4 | 3 | 8 |
| 2 | 59 | 9 | 5 | 7 |
| 3 | 58 | 16 | 7 | 6 |
| 4 | 57 | 25 | 9 | 5 |

For any nonzero pure syndrome \(\alpha\), its projector has nonzero rank-\(b\) component. One way to see this is to write its coherent symbol as \(H(z)\overline H(\bar z)/(1+z\bar z)^b\). A coherent symbol in ranks below \(b\) would make the numerator divisible by \(1+z\bar z\) after clearing denominators in the two independent variables. A nonzero product of separate one-variable polynomials cannot have that mixed factor. Thus the leakage map implies a failure after this projection at weight \(9-b\). Every pure contraction does detect through weight \(8-b\), since the product of its projection operator and any such surviving operator is supported on at most eight parent sites. So every pure projection has distance exactly \(9-b\). A 2-plane of larger distance would in particular detect all \(b\)-site surviving operators, and the full syndrome algebra argument would force it to equal a pure projection. This proves the maximal distances in the table.
