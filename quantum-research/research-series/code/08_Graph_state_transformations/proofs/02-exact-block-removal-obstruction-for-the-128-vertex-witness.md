# Exact block-removal obstruction for the 128-vertex witness

The original 128-vertex pair uses 15 core vertices and 113 distinct block neighbourhoods. **Removing any block vertex while keeping those core vertices destroys every separating single block-side move**, even if the surviving block multiplicities and the target edge pattern are chosen anew.

The statement concerns block-side moves on this particular neighbourhood library. It leaves other neighbourhoods, different core choices, and general pairs on fewer than 128 vertices available.

Write each level-3 multiplier as \(m_B=p_B+2q_B+4h_B\bmod8\) with binary coefficients. Let \(A\) be the binary incidence matrix with rows for pairs and triples, and \(C\) the quadruple-incidence matrix. Level-3 validity requires \(A m=0\bmod4\) and \(C m=0\bmod2\). Its odd part must satisfy \(p\in\ker A\cap\ker C\). A lift \(q\) exists precisely when
\[
\frac{A p}{2}\bmod2\ \in\ \operatorname{im}A ,
\]
where the numerator is first evaluated over the integers. This is a linear test on the binary nullspace after passing to the quotient by the column image. The identity \(p\oplus p'=p+p'-2(p\wedge p')\) gives the extra image term under addition. Binary elimination therefore computes the complete space of odd patterns that lift.

On the 113 columns, that space has dimension one and its nonzero vector has weight 63. For this vector the allowable \(q\)'s form an affine translate of an eight-dimensional kernel. The verifier checks all 256 of them. Every lift has all 50 remaining columns nonzero modulo four. The \(h_B\) higher bits cannot remove these columns. For the zero odd pattern all multipliers are even and halving immediately gives the same change at level 2. A proper subset therefore admits no separating move of the stated type, regardless of the requested edges.

The same calculation gives scoped block-support minima of 130, 155 and 175 vertices when independently restricting the neighbourhood library to the respective earlier 142-, 155- and 189-vertex witnesses and allowing a new nonzero odd pattern. These are minima for the incidence systems. A standard-form check would be needed to promote a reduced pattern to a separating graph pair.
