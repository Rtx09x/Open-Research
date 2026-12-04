# Sparse Synthesis

Fan-in-two and fan-in-three compilers, independent-switch characterizations, and factor compression.

Run commands from this directory, using Python without `-O` because exact certificate tests use assertions.

```bash
python arbitrary/autonomous_checks.py
python arbitrary/check_order_search.py
python arbitrary/factor_compression.py
python arbitrary/fanin2_compiler.py
python arbitrary/fanin3_compiler.py
python arbitrary/compact_compiler.py
```

Mathematical witnesses and reproducible numerical results are supplied in `results/` or the module-specific certificate directories. Constructor parameters, output types, and assumptions are specified in the manuscript and proof units. Exact arithmetic checks do not require a GPU.
