# Memory

Finite counter/reset witnesses, exact interaction-order certificates, state-encoding enumeration, and independent parameter validation.

Run commands from this directory, using Python without `-O` because exact certificate tests use assertions.

```bash
python interaction_separations/src/verify.py
python interaction_separations/src/test_verifier.py
python interaction_separations/src/verify_reset.py
python memory_capacity/src/test_memory.py
python memory_capacity/src/adversarial_raw.py
python memory_capacity/src/check_run.py
python exact_geometry/src/run_all.py
```

Mathematical witnesses and reproducible numerical results are supplied in `results/` or the module-specific certificate directories. Constructor parameters, output types, and assumptions are specified in the manuscript and proof units. Exact arithmetic checks do not require a GPU.
