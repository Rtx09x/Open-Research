# Phase Variation, Support, and Physical Length in Symmetric Quantum Codes

Python 3.11 or later. The exact components use standard-library integers and fractions. The Arb/FLINT interval routines require `python-flint`; a rounded floating-point result is not a substitute for a strict enclosure. Run from this directory with assertions enabled, without `-O`.

```sh
python one_turn.py
python ten_levels.py
python prime_fields.py
python fixed_budget.py
```

Finite checks establish the specified identities or inequalities; the passage to the general statement is in the mathematical proof.

Run `python sparse_support.py` to enumerate every translated minimally supported pattern at the specified lengths. The exact arithmetic uses only the standard library.
