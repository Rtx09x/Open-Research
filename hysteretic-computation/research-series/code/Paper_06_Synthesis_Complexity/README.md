# Paper 6: The Computational Complexity of Hysteretic State-Machine Synthesis

Exact synthesis, rational certificates, parameter-cell search, compact-input complexity, and conditional explicit-table approximation barriers.

## Reading and reproduction

The manuscript and its typeset technical supplement are in the corresponding folder of the Research Papers archive. This directory supplies the same detailed proof units as editable Markdown, exact mathematical data, and executable implementations.

Start with [the proof index](PROOF_INDEX.md), then use [the file index](FILE_INDEX.md) to locate a particular constructor or certificate. The collection-wide [result index](../RESULT_INDEX.md) assigns each scientific result a primary paper.

From the Research Companion root, run:

```bash
python verify_all.py --papers 6
```

## Implementations

| Module | Purpose |
|---|---|
| [constraint_synthesis](implementations/constraint_synthesis/README.md) | SMT-LIB formulation, optional Z3 integration, exact witnesses, and a second event engine. |
| [table_minimization](implementations/table_minimization/README.md) | Complete one- and two-switch parameter-cell catalogs, integer certificates, and logical embedding tests. |

## Operating scope

Compact descriptions and explicit tables are different input formats. One-way-function hardness is conditional. Solver timeout and UNKNOWN are not exclusions; only provided exact certificates certify infeasibility.

## Reproduction coverage

- `P6_minimization`: `table_minimization` — `python code/run_all.py`.

The exact scope and counts of individual numerical sweeps are recorded in module `results/` files. Repeated use of a shared implementation across papers is not an additional experiment.
