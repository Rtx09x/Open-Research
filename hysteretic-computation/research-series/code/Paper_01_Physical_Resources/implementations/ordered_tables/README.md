# Ordered Tables

Directed table compilers, strict pulse simulation, activity frontiers, and finite exact designs.

Run commands from this directory, using Python without `-O` because exact certificate tests use assertions.

```bash
python replay.py
python reset_capacity.py
python ordered_alphabet.py
python activity_frontier.py
```

Mathematical witnesses and reproducible numerical results are supplied in `results/` or the module-specific certificate directories. Constructor parameters, output types, and assumptions are specified in the manuscript and proof units. Exact arithmetic checks do not require a GPU.
