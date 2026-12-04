# Counterexamples and Length Bounds for Permutation-Invariant Quantum Codes

Python 3.11 or later. The exact components use standard-library integers and fractions. NumPy/SciPy or SymPy are required by the corresponding numerical linear algebra or symbolic rank routines. The Arb/FLINT interval routines require `python-flint`; a rounded floating-point result is not a substitute for a strict enclosure. Run from this directory with assertions enabled, without `-O`.

```sh
python bernstein.py
python finite_bounds.py --check-prior
python certify.py center_59_4.npz
```

Repeat `certify.py` for each included center to test all nine lengths. The numerical right inverse is a proposal; acceptance is a strict integer inequality. The `.npz` files are inputs and their JSON tables hold the bounds. The finite dual window input files live in `finite/`.

Finite checks establish the specified identities or inequalities; the passage to the general statement is in the mathematical proof.

The numerical seeds are fixed inputs. Run `python certify.py <center-file>` for each `.npz`; set `OPENBLAS_NUM_THREADS=1` for predictable resource use. An output JSON is not a substitute for running its corresponding program.
