# Paper 2: Programming Hysteretic Matter with Scalar Waveforms: Realizability and Resource Frontiers

Finite waveform compatibility, explicit scalar-drive synthesis, exact resource frontiers, independent relays, input uncertainty, and precision--time tradeoffs.

## Reading and reproduction

The manuscript and its typeset technical supplement are in the corresponding folder of the Research Papers archive. This directory supplies the same detailed proof units as editable Markdown, exact mathematical data, and executable implementations.

Start with [the proof index](PROOF_INDEX.md), then use [the file index](FILE_INDEX.md) to locate a particular constructor or certificate. The collection-wide [result index](../RESULT_INDEX.md) assigns each scientific result a primary paper.

From the Research Companion root, run:

```bash
python verify_all.py --papers 2
```

## Implementations

| Module | Purpose |
|---|---|
| [scalar_synthesis](implementations/scalar_synthesis/README.md) | Waveform quotient construction, exact inequalities, rational amplitude geometry, and timing/resource oracles. |
| [waveform_extensions](implementations/waveform_extensions/README.md) | Prescribed-height compilers, autonomous profiles, deterministic avalanche checks, and input-error controls. |

## Operating scope

The commands are finite quasistatic scalar waveforms. Exact rational inputs, uncertain intervals, and computable-real descriptions are different input models. The reversing-avalanche extension is separate from strict aligned switching.

## Reproduction coverage

- `2_digital_input_precision_checks.py`: `scalar_synthesis` — `python waveform/digital_input_precision_checks.py`.
- `2_amplitude_regions_check.py`: `scalar_synthesis` — `python waveform/amplitude_regions_check.py`.
- `2_check_clocked_audit.py`: `scalar_synthesis` — `python waveform/check_clocked_audit.py`.
- `2_fast_bounds_checks.py`: `scalar_synthesis` — `python waveform/fast_bounds_checks.py`.
- `2_robust_inputs_checks.py`: `scalar_synthesis` — `python waveform/robust_inputs_checks.py`.
- `2_autonomous_rule_checks.py`: `scalar_synthesis` — `python waveform/autonomous_rule_checks.py`.
- `2_clocked_checks.py`: `scalar_synthesis` — `python waveform/clocked_checks.py`.
- `2_replay_pair_clock.py`: `scalar_synthesis` — `python waveform/replay_pair_clock.py`.
- `2_check_waveform_witness_checks.py`: `scalar_synthesis` — `python waveform/check_waveform_witness_checks.py`.
- `P2_waveform_extensions`: `waveform_extensions` — `python code/run_all.py`.

The exact scope and counts of individual numerical sweeps are recorded in module `results/` files. Repeated use of a shared implementation across papers is not an additional experiment.
