# Hysteretic Computation — Research Companion

**Rudra Tiwari · University of Delhi, New Delhi, India**  
[ORCID](https://orcid.org/0009-0004-8521-7627) · [Code and Proofs](https://github.com/Rtx09x/Open-Research)

This companion contains detailed proofs, explicit constructors, exact event simulators, rational certificates, numerical examples, and reproduction commands for the eight manuscripts in the Research Papers archive.

## Navigation

- [Scientific result index](RESULT_INDEX.md): 95 named results and subresults, each assigned one primary manuscript. This is a coverage index, not a claim of 95 independent novelty statements.
- [Physical model contracts](MODEL_CONTRACTS.md): assumptions that must be preserved when using a theorem or connecting constructions.
- [Notation](NOTATION.md): common symbols and distinctions.
- [Mathematical dependencies](DEPENDENCIES.md): how the principal results support one another.
- [Reproduction record](certificates/reproduction.json): outcomes of the packaged finite checks.

Every `Paper_XX_*` directory contains a proof index, a file index, detailed proof units, and implementations. Implementation directories have their own descriptions and entry points. Shared computational engines are included where needed to make a paper's reproduction self-contained. Replaying the same engine in several contexts is not an independent experimental replication.

## Run the checks

Use Python 3.10 or later. A virtual environment is recommended.

```bash
python -m venv .venv
# Activate the environment using the command appropriate to your operating system.
python -m pip install -r requirements.txt
python verify_all.py --jobs 4
```

Run a subset with:

```bash
python verify_all.py --papers 1 4 7
```

The 41 registered suites execute exact certificate checks, finite exhaustive enumerations, constructor checks, or comparisons against reference calculations. Their detailed scopes are specified by the individual manuscripts and module results. Finite sweeps are not substitutes for the all-size proofs. Discovery solvers may use numerical arithmetic, but positive rational designs and the supplied exact exclusion certificates are checked separately.

The complete suite includes symbolic-synthesis controls and therefore needs Z3; `z3-solver` is included in `requirements.txt`. The wrapper can also use a compatible system `libz3`, or an explicit `Z3_LIBRARY` path. Numerical certificate-regeneration tools use SciPy and SymPy. Many individual rational replay and certificate checkers use only the Python standard library. No GPU is required for the supplied replay suites.

Do not run with Python's `-O` option: some exact checks use assertions. The runner reports `PASS`, `FAIL`, `TIMEOUT`, or `ERROR`. A timeout is not mathematical evidence of infeasibility. Suites sharing a working directory are serialized; independent modules can run in parallel. Generated logs and results are placed under `verification_output/` and the relevant module's `results/` directory. The supplied `certificates/reproduction.json` is a record, not a replacement for rerunning the code.

## Numerical and physical interpretation

A physical trajectory is accepted only when the required winner, event order, landing stability, endpoint, and logical destination satisfy the appropriate contract. Counts of logical table tests are distinguished from counts of physical switching trajectories. Floating-point searches and solver timeouts are not presented as exact exclusion proofs. Scalar pulse counts do not establish wall-clock speed or energy consumption.

These files describe mathematical devices and exact simulations. Mechanical geometry, material dynamics, thermal activation, fabrication tolerances beyond the explicit bounds, and powered actuation are outside the claims unless a particular theorem explicitly models them.

## Use and attribution

The common `references.bib` contains cited external sources and bibliographic entries for the companion manuscripts. Cite the relevant paper and result rather than treating the entire archive as a single undifferentiated theorem. Existing mathematics used in constructions is attributed in the manuscripts.
