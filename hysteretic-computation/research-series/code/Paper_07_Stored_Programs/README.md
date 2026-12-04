# Paper 7: Stored-Program Computing with Interacting Hysterons

Fixed-parameter pulse programming, table interpreters, resident NAND programs, program-storage and loading bounds, and uniform static-error guarantees.

## Reading and reproduction

The manuscript and its typeset technical supplement are in the corresponding folder of the Research Papers archive. This directory supplies the same detailed proof units as editable Markdown, exact mathematical data, and executable implementations.

Start with [the proof index](PROOF_INDEX.md), then use [the file index](FILE_INDEX.md) to locate a particular constructor or certificate. The collection-wide [result index](../RESULT_INDEX.md) assigns each scientific result a primary paper.

From the Research Companion root, run:

```bash
python verify_all.py --papers 7
```

## Implementations

| Module | Purpose |
|---|---|
| [stored_programs](implementations/stored_programs/README.md) | Fixed table and NAND interpreters, serial two-height loading, and frozen-parameter program replay. |

## Operating scope

Capacity is finite and chosen before fabrication. Initial canonical preparation and correct pulse framing are assumed. Program-dependent analog tuning and external next-state calculation are excluded.

## Reproduction coverage

- `P7_programs`: `stored_programs` — `python code/run_all.py`.

The exact scope and counts of individual numerical sweeps are recorded in module `results/` files. Repeated use of a shared implementation across papers is not an additional experiment.
