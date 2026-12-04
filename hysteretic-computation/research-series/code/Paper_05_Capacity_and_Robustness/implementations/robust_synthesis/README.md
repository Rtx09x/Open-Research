# Robust Synthesis

Robust affine guard checks, exact event capacity, bounded synthesis, and strict infeasibility certificates.

Run commands from this directory, using Python without `-O` because exact certificate tests use assertions.

```bash
python code/run_checks.py
```

Mathematical witnesses and reproducible numerical results are supplied in `results/` or the module-specific certificate directories. Constructor parameters, output types, and assumptions are specified in the manuscript and proof units. Exact arithmetic checks do not require a GPU.
