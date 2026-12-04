# Claim-to-evidence guide

Counterexamples and Length Bounds for Permutation-Invariant Quantum Codes

**Scientific question.** Length versus correction radius.

**Result families.** Finite counterexamples, regularity, volume inequality, unrestricted spin-polynomial floor.

**Scope.** The 59- and 207-qubit codes are constructions, not minima.

## Manuscript argument

See `proofs/article.tex` and the identically numbered manuscript PDF.

## Finite evidence

- [center_59_4.json](certificates/center_59_4.json)
- [center_207_8.json](certificates/center_207_8.json)
- [finite_bounds.py](certificates/finite_bounds.py)
- [bernstein.py](certificates/bernstein.py)

## Supporting propositions

- [Exact existence certificates from reduced Dicke Gram matrices](proofs/01-exact-existence-certificates-from-reduced-dicke-gram-matrices.md)
- [Unconditional intrinsic-spin volume bound](proofs/02-unconditional-intrinsic-spin-volume-bound.md)
- [Equality consequences of the intrinsic-spin volume bound](proofs/03-equality-consequences-of-the-intrinsic-spin-volume-bound.md)
- [No higher-radius perfect rank-two intrinsic-spin code](proofs/04-no-higher-radius-perfect-rank-two-intrinsic-spin-code.md)
- [A uniform minimum-length lower bound for symmetric qubit codes](proofs/05-a-uniform-minimum-length-lower-bound-for-symmetric-qubit-codes.md)
- [Necessary constraints and separation](proofs/06-necessary-constraints-and-separation.md)
- [Polynomial laws for the unrestricted symmetric-code minimum](proofs/07-polynomial-laws-for-the-unrestricted-symmetric-code-minimum.md)
- [Full loss-syndrome rank and an unconditional linear length bound](proofs/08-full-loss-syndrome-rank-and-an-unconditional-linear-length-bou.md)
- [A strict asymptotic lower bound for every symmetric qubit code](proofs/09-a-strict-asymptotic-lower-bound-for-every-symmetric-qubit-code.md)

The scalar exclusions at $t=3,n=31,32$ have explicit integer duals in `certificates/finite/n31_t3.json` and `n32_t3.json`. They imply the supplied lower bound 33. Excluding 33 and 34 additionally requires the finite three-copy dual arrays; the stronger lower bound does not follow from these scalar certificates.
