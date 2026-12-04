# Claim-to-evidence guide

Optimal Particle-Loss Recovery and Its Separation from Coherent Error Correction

**Scientific question.** Known losses and coherent errors.

**Result families.** Optimal recovery overlap, coherent address channel and a branch-labelled counterexample.

**Scope.** The quantitative distinction is for the same encoder, not an optimization over every encoder.

## Manuscript argument

See `proofs/article.tex` and the identically numbered manuscript PDF.

## Finite evidence

- [recovery.py](certificates/recovery.py)
- [mixed35.py](certificates/mixed35.py)
- [error_bounds.json](certificates/error_bounds.json)

## Supporting propositions

- [Known erasure and coherent errors have different approximate thresholds](proofs/01-known-erasure-and-coherent-errors-have-different-approximate-t.md)
- [A large separation between almost-perfect and exact recovery on the same encodings](proofs/02-a-large-separation-between-almost-perfect-and-exact-recovery-o.md)
- [A rank-two convexification obstruction at 35 qubits](proofs/03-a-rank-two-convexification-obstruction-at-35-qubits.md)
