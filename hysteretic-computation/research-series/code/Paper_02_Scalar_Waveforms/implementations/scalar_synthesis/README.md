# Scalar Synthesis

Waveform quotient construction, exact inequalities, rational amplitude geometry, and timing/resource oracles.

Run commands from this directory, using Python without `-O` because exact certificate tests use assertions.

```bash
python waveform/digital_input_precision_checks.py
python waveform/amplitude_regions_check.py
python waveform/check_clocked_audit.py
python waveform/fast_bounds_checks.py
python waveform/robust_inputs_checks.py
python waveform/autonomous_rule_checks.py
python waveform/clocked_checks.py
python waveform/replay_pair_clock.py
python waveform/check_waveform_witness_checks.py
```

Mathematical witnesses and reproducible numerical results are supplied in `results/` or the module-specific certificate directories. Constructor parameters, output types, and assumptions are specified in the manuscript and proof units. Exact arithmetic checks do not require a GPU.
