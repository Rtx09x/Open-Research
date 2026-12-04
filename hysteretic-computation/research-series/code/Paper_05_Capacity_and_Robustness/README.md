# Paper 5: Information Capacity, Precision and Robustness in Hysteretic Computing Networks

Behavioral information capacity, worst-case hardware bounds, finite-strength and precision tradeoffs, temporary configurations, and robust guard inequalities.

## Reading and reproduction

The manuscript and its typeset technical supplement are in the corresponding folder of the Research Papers archive. This directory supplies the same detailed proof units as editable Markdown, exact mathematical data, and executable implementations.

Start with [the proof index](PROOF_INDEX.md), then use [the file index](FILE_INDEX.md) to locate a particular constructor or certificate. The collection-wide [result index](../RESULT_INDEX.md) assigns each scientific result a primary paper.

From the Research Companion root, run:

```bash
python verify_all.py --papers 5
```

## Implementations

| Module | Purpose |
|---|---|
| [capacity](implementations/capacity/README.md) | Explicit recoverable threshold-array family, capacity tests, and precision calculations. |
| [dynamic_robustness](implementations/dynamic_robustness/README.md) | Reciprocal unary parameter margins and static corner controls supporting the trace-tube theorem. |
| [guard_duality](implementations/guard_duality/README.md) | Structural and exact two-switch certificates for the modular and guard formulations. |
| [resource_bounds](implementations/resource_bounds/README.md) | Finite-menu hardware bounds, constructive accounting, and compact examples. |
| [robust_synthesis](implementations/robust_synthesis/README.md) | Robust affine guard checks, exact event capacity, bounded synthesis, and strict infeasibility certificates. |

## Operating scope

Capacity counts describe distinct behaviors, not additional live memory bits. Numerical margins are measured in field units. Uncertainty sets, parameter budgets, and norm conventions are explicit.

## Reproduction coverage

- `P5_robust`: `robust_synthesis` — `python code/run_checks.py`.
- `P5_guard_geometry`: `guard_duality` — `python code/run_all.py`.

The exact scope and counts of individual numerical sweeps are recorded in module `results/` files. Repeated use of a shared implementation across papers is not an additional experiment.
