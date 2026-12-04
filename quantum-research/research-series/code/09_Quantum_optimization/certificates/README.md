# Boundary Influence and Certified Fixed-Angle QAOA on Cubic Graphs

Python 3.11 or later. The exact components use standard-library integers and fractions. The Arb/FLINT interval routines require `python-flint`; a rounded floating-point result is not a substitute for a strict enclosure. Run from this directory with assertions enabled, without `-O`.

```sh
python ladders.py
python boundary.py
python cycle.py
```

Finite checks establish the specified identities or inequalities; the passage to the general statement is in the mathematical proof.

`python box.py` uses NumPy and exact dyadic enclosures to compare all six-angle perturbations within radius 1/400. A bound throughout the box is distinct from a claim at finitely many sampled angles.
