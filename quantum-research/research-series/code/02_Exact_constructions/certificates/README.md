# Weighted Phase Interpolation for Short Permutation-Invariant Quantum Codes

Python 3.11 or later. The exact components use standard-library integers and fractions. The Arb/FLINT interval routines require `python-flint`; a rounded floating-point result is not a substitute for a strict enclosure. Run from this directory with assertions enabled, without `-O`.

```sh
python contour_constants.py
python finite_phases.py 10 202
python finite_interpolation.py 203 1399 --require-all
python finite_contour.py
python population_contour.py
```

The zero-slack polygon, intermediate finite interpolation range, 1,000-error contour, and asymptotic onset are separate checks. Require every finite radius in the theorem to pass, not just a successful sample.

Finite checks establish the specified identities or inequalities; the passage to the general statement is in the mathematical proof.

`python examples.py` checks the finite polygon onset and a separate distance-41 construction on 1,599 qubits with exact rational arithmetic; no FLINT dependency for this test.
