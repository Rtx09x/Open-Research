# Reproducing the finite certificates

The numbered directories correspond to the manuscript collection. Begin with each directory's `EVIDENCE.md` and `certificates/README.md`. The `CHECKS.json` records describe specific finite computations, not proofs of every analytic statement in the corresponding manuscript.

Use Python 3.11 or later with assertions enabled. Install NumPy, SciPy, SymPy, mpmath and python-flint as required by the individual programs. The graph quotient enumerator also requires a C++17 compiler. Run programs from their own certificate directory so that their relative input paths resolve. Floating-point proposals to exact integer or rational checks are not certificates unless the indicated exact acceptance tests pass. For interval-dependent conclusions, require strict Arb enclosures and complete coverage of the indicated parameter ranges.

The scalar lower-bound certificates at three errors cover lengths 31 and 32. They do not supply the additional three-copy exclusions at lengths 33 and 34. The separate sparse-support enumeration has its own support hypotheses and does not exclude all codes of those lengths.

The accompanying SHA-256 manifest can be checked with `sha256sum -c SHA256SUMS.txt` from the extracted archive directory. This establishes byte integrity, not mathematical validity.
