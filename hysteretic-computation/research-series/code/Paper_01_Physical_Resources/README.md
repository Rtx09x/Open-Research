# Paper 1: Physical Resource Complexity of Hysteretic State Machines

Storage geometry, exact counter and reset resources, interaction-order separations, arbitrary switching budgets, and universal activity bounds.

## Reading and reproduction

The manuscript and its typeset technical supplement are in the corresponding folder of the Research Papers archive. This directory supplies the same detailed proof units as editable Markdown, exact mathematical data, and executable implementations.

Start with [the proof index](PROOF_INDEX.md), then use [the file index](FILE_INDEX.md) to locate a particular constructor or certificate. The collection-wide [result index](../RESULT_INDEX.md) assigns each scientific result a primary paper.

From the Research Companion root, run:

```bash
python verify_all.py --papers 1
```

## Implementations

| Module | Purpose |
|---|---|
| [command_activity](implementations/command_activity/README.md) | Source-tag and pivot constructions for the ordered-alphabet activity theorem. |
| [memory](implementations/memory/README.md) | Finite counter/reset witnesses, exact interaction-order certificates, state-encoding enumeration, and independent parameter validation. |
| [ordered_tables](implementations/ordered_tables/README.md) | Directed table compilers, strict pulse simulation, activity frontiers, and finite exact designs. |
| [reset_kernels](implementations/reset_kernels/README.md) | Descending-kernel construction, exhaustive small capacities, and connected asymmetric covers. |
| [strict_unary](implementations/strict_unary/README.md) | Strict two-event-per-leg unary compiler with integer parameter replay. |

## Operating scope

The general threshold-table model and the directed polynomial interaction classes are distinguished. Common-span realizations and strict-event variants are identified individually. Interaction terms are not physical wire-length or energy costs.

## Reproduction coverage

- `P1_strict`: `strict_unary` — `python strict_budget_two.py`.
- `1_verify.py`: `memory` — `python interaction_separations/src/verify.py`.
- `1_test_verifier.py`: `memory` — `python interaction_separations/src/test_verifier.py`.
- `1_verify_reset.py`: `memory` — `python interaction_separations/src/verify_reset.py`.
- `1_test_memory.py`: `memory` — `python memory_capacity/src/test_memory.py`.
- `1_adversarial_raw.py`: `memory` — `python memory_capacity/src/adversarial_raw.py`.
- `1_check_run.py`: `memory` — `python memory_capacity/src/check_run.py`.
- `P1_geometry_complete`: `memory` — `python exact_geometry/src/run_all.py`.
- `1_check_reset.py`: `reset_kernels` — `python code/check_reset.py`.
- `1_check_connected_cover.py`: `reset_kernels` — `python code/check_connected_cover.py`.
- `1_replay.py`: `ordered_tables` — `python replay.py`.
- `1_reset_capacity.py`: `ordered_tables` — `python reset_capacity.py`.
- `1_ordered_alphabet.py`: `ordered_tables` — `python ordered_alphabet.py`.
- `1_activity_frontier.py`: `ordered_tables` — `python activity_frontier.py`.

The exact scope and counts of individual numerical sweeps are recorded in module `results/` files. Repeated use of a shared implementation across papers is not an additional experiment.
