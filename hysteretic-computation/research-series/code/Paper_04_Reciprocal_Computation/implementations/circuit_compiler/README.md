# Circuit Compiler

Threshold-circuit-to-hysteron translation, composition, amplitude normalization, and exact simulation.

Run commands from this directory, using Python without `-O` because exact certificate tests use assertions.

```bash
python code/run_all.py
```

Mathematical witnesses and reproducible numerical results are supplied in `results/` or the module-specific certificate directories. Constructor parameters, output types, and assumptions are specified in the manuscript and proof units. Exact arithmetic checks do not require a GPU.
