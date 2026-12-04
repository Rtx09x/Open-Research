# Mathematical dependencies

The arrows below indicate use of a theorem or construction, not duplication of a main contribution.

## Core chains

**Paper 1:** switching geometry → realizability and period capacity → exact counter/reset/merge laws → interaction-order separations and event-budget bounds.

**Paper 2:** waveform prefix compatibility → realizability → pairwise synthesis → finite resource frontiers, amplitude regions, and robust/clocked refinements. Independent-switch waveform formulas form a separate solvable subclass.

**Paper 3:** logical transition structure → sparse constructions and architectural obstructions. Classical Boolean circuit synthesis supplies a component of the bounded-degree upper bound. Arbitrary threshold-function results are distinct from pairwise results.

**Paper 4:** reciprocal pulse dynamics and potential obstruction → unary and multi-command constructions → threshold-circuit compiler. Its canonical read/evaluate/write/cleanup contract is used by Papers 5–8. The reverse compiler translates a strict physical pulse into a circuit with polynomial overhead; it does not establish equality of optimum sizes.

**Paper 5:** parameter-space sign counting + cycle-anchored encodings → hardware lower bounds. The forward circuit compiler and classical threshold-circuit synthesis supply upper bounds. Explicit array families establish behavioral capacity and precision separations. Guard inequalities provide robustness certificates.

**Paper 6:** workspace obstruction → compact-input hardness. Physical counting + forward compilation + classical pseudorandomness → conditional full-table hardness. Strict rational witnesses give explicit-table NP membership. Exact search uses parameter cells and encoding propagation.

**Paper 7:** a fixed logical interpreter + the forward physical compiler → fixed-parameter resident-program devices. Elementary information counting establishes storage and loading lower bounds under fixed decoding and program-retention contracts.

**Paper 8:** open-input extension of the forward compiler → multiport computation and stored input/output programs. Quantitative guard budgets → compatible reciprocal module links. A separate held-output construction provides controlled readout. Buffered protocols and budget compilation use those explicit interfaces.

## Principal external mathematical ingredients

Hamiltonicity and adjacent-layer cycle results are credited in Paper 1. Coding-theoretic covering arguments enter the near-full reset law. Classical circuit synthesis enters Papers 3–5. Convex feasibility and robust duality enter Papers 2, 5, and 6. The pseudorandomness and minimization arguments in Paper 6 cite their cryptographic and complexity-theoretic sources. Universal Boolean logic and stored-program organization in Paper 7 are established concepts; the theorem concerns their specific hysteretic realization.

## Use of supporting material

Each main theorem refers to detailed units in its technical supplement where the longer construction is needed. Proof units have local numbering. The same units are available in editable form under each paper's `proofs/` directory. Code libraries accompanying dependent papers may include a self-contained copy of a shared constructor. This does not change the location of its theorem in the publication series.
