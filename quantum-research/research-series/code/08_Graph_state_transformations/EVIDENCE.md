# Claim-to-evidence guide

Phase Descent and Certificate-Preserving Synthesis for Graph-State Equivalence

**Scientific question.** Graph transformations.

**Result families.** All-level descent, lower bound 63, 83- and 293-vertex examples, fixed-wiring classification and exact quotient exclusions.

**Scope.** Neither 83 nor 293 is claimed to be globally optimal. The 79-vertex report is cited.

## Manuscript argument

See `proofs/article.tex` and the identically numbered manuscript PDF.

## Finite evidence

- [phase.py](certificates/phase.py)
- [descent.py](certificates/descent.py)
- [classify.py](certificates/classify.py)
- [quotients.cpp](certificates/quotients.cpp)
- [lift.py](certificates/lift.py)

## Supporting propositions

- [Two moment bounds strengthen the E24 lower estimate](proofs/01-two-moment-bounds-strengthen-the-e24-lower-estimate.md)
- [Exact block-removal obstruction for the 128-vertex witness](proofs/02-exact-block-removal-obstruction-for-the-128-vertex-witness.md)
