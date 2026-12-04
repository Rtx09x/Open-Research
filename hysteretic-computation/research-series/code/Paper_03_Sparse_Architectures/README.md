# Paper 3: Sparse Hysteretic Computation: Universality, Feedback and Architectural Resource Laws

Sparse universal compilers, prescribed amplitudes, feedback and causal depth, bounded-degree hardware laws, and state-separating physical modules.

## Reading and reproduction

The manuscript and its typeset technical supplement are in the corresponding folder of the Research Papers archive. This directory supplies the same detailed proof units as editable Markdown, exact mathematical data, and executable implementations.

Start with [the proof index](PROOF_INDEX.md), then use [the file index](FILE_INDEX.md) to locate a particular constructor or certificate. The collection-wide [result index](../RESULT_INDEX.md) assigns each scientific result a primary paper.

From the Research Companion root, run:

```bash
python verify_all.py --papers 3
```

## Implementations

| Module | Purpose |
|---|---|
| [architectural_limits](implementations/architectural_limits/README.md) | Feedback, component, and restricted-pair constructions and exact certificates. |
| [prescribed_inputs](implementations/prescribed_inputs/README.md) | Fixed-height sparse constructions and the one-predecessor unary compiler. |
| [sparse_synthesis](implementations/sparse_synthesis/README.md) | Fan-in-two and fan-in-three compilers, independent-switch characterizations, and factor compression. |

## Operating scope

Directed incoming degree is not reciprocal degree. Unrestricted threshold functions may have large descriptions. The two-input prescribed-height theorem applies only in its stated amplitude regime.

## Reproduction coverage

- `3_autonomous_checks.py`: `sparse_synthesis` — `python arbitrary/autonomous_checks.py`.
- `3_check_order_search.py`: `sparse_synthesis` — `python arbitrary/check_order_search.py`.
- `3_factor_compression.py`: `sparse_synthesis` — `python arbitrary/factor_compression.py`.
- `3_fanin2_compiler.py`: `sparse_synthesis` — `python arbitrary/fanin2_compiler.py`.
- `3_fanin3_compiler.py`: `sparse_synthesis` — `python arbitrary/fanin3_compiler.py`.
- `3_compact_compiler.py`: `sparse_synthesis` — `python arbitrary/compact_compiler.py`.
- `P3_architectural_limits`: `architectural_limits` — `python code/run_all.py`.

The exact scope and counts of individual numerical sweeps are recorded in module `results/` files. Repeated use of a shared implementation across papers is not an additional experiment.
