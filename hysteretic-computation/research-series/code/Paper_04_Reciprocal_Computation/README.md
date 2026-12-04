# Paper 4: Universal Reciprocal Hysteretic Computation

Reciprocal unary and multi-command constructions, amplitude and activity boundaries, compact table designs, and two-way circuit translations.

## Reading and reproduction

The manuscript and its typeset technical supplement are in the corresponding folder of the Research Papers archive. This directory supplies the same detailed proof units as editable Markdown, exact mathematical data, and executable implementations.

Start with [the proof index](PROOF_INDEX.md), then use [the file index](FILE_INDEX.md) to locate a particular constructor or certificate. The collection-wide [result index](../RESULT_INDEX.md) assigns each scientific result a primary paper.

From the Research Companion root, run:

```bash
python verify_all.py --papers 4
```

## Implementations

| Module | Purpose |
|---|---|
| [circuit_compiler](implementations/circuit_compiler/README.md) | Threshold-circuit-to-hysteron translation, composition, amplitude normalization, and exact simulation. |
| [compact_tables](implementations/compact_tables/README.md) | Two-bank binary-address compiler, exact mode selection, and compact-table witnesses. |
| [reciprocal_limits](implementations/reciprocal_limits/README.md) | Reciprocal toggle degree/activity certificates and quantitative potential obstructions. |
| [reciprocal_tables](implementations/reciprocal_tables/README.md) | Arbitrary reciprocal command-table construction, normalization, and exact cross-engine replay. |
| [reverse_compiler](implementations/reverse_compiler/README.md) | Reverse circuit translation, capacity-family constructors, workspace checks, and synthesis witnesses. |
| [unary_reciprocal](implementations/unary_reciprocal/README.md) | General reciprocal unary and settling-only constructors; exact activity exclusion certificates. |

## Operating scope

The core model uses symmetric pairwise interactions, common positive span, strict aligned events, and designed positive pulse heights. High connectivity and fine rational parameters are allowed.

## Reproduction coverage

- `P4_unary`: `unary_reciprocal` — `python code/run_all.py`.
- `P4_tables`: `reciprocal_tables` — `python code/run_all.py`.
- `P4_reverse`: `reverse_compiler` — `python code/run_all.py`.
- `P4_circuits`: `circuit_compiler` — `python code/run_all.py`.
- `P4_compact`: `compact_tables` — `python code/run_all.py --extended`.

The exact scope and counts of individual numerical sweeps are recorded in module `results/` files. Repeated use of a shared implementation across papers is not an additional experiment.
