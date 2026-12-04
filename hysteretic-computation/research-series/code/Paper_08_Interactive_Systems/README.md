# Paper 8: A General Compiler for Interactive and Composable Hysteretic Systems

Held-input computation, programmable interfaces, controlled readout, reciprocal communication, scheduled concurrency, buffered streams, and resource-budget compilation.

## Reading and reproduction

The manuscript and its typeset technical supplement are in the corresponding folder of the Research Papers archive. This directory supplies the same detailed proof units as editable Markdown, exact mathematical data, and executable implementations.

Start with [the proof index](PROOF_INDEX.md), then use [the file index](FILE_INDEX.md) to locate a particular constructor or certificate. The collection-wide [result index](../RESULT_INDEX.md) assigns each scientific result a primary paper.

From the Research Companion root, run:

```bash
python verify_all.py --papers 8
```

## Implementations

| Module | Purpose |
|---|---|
| [interactive_systems](implementations/interactive_systems/README.md) | Multiport compiler, stored input/output programs, module network simulator, held readout, and budget planner. |

## Operating scope

External inputs are held during sampling. Modular concurrency uses local drives and an independent-set schedule. Held output switches have a different span and are isolated from the core drive. No atomic multi-output commit or power actuation is asserted.

## Reproduction coverage

- `P8_interactive`: `interactive_systems` — `python code/run_all.py`.

The exact scope and counts of individual numerical sweeps are recorded in module `results/` files. Repeated use of a shared implementation across papers is not an additional experiment.
