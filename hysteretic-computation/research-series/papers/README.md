# Mathematical Foundations of Hysteretic Computation

## Research manuscripts

**Rudra Tiwari**  
University of Delhi, New Delhi, India  
[ORCID: 0009-0004-8521-7627](https://orcid.org/0009-0004-8521-7627) · [Code and Proofs](https://github.com/Rtx09x/Open-Research)

Eight connected manuscripts study physical memory, waveform synthesis, sparse and reciprocal computation, numerical resources, synthesis complexity, stored programs, and interactive interfaces. Each manuscript states its own physical model. Results for different interaction or switching classes are not interchangeable.

| Paper | Manuscript | Detailed mathematics |
|---|---|---|
| 1 | [Physical Resource Complexity of Hysteretic State Machines](Paper_01_Physical_Resources/main.pdf) | [Technical supplement](Paper_01_Physical_Resources/supplement.pdf) |
| 2 | [Programming Hysteretic Matter with Scalar Waveforms: Realizability and Resource Frontiers](Paper_02_Scalar_Waveforms/main.pdf) | [Technical supplement](Paper_02_Scalar_Waveforms/supplement.pdf) |
| 3 | [Sparse Hysteretic Computation: Universality, Feedback and Architectural Resource Laws](Paper_03_Sparse_Architectures/main.pdf) | [Technical supplement](Paper_03_Sparse_Architectures/supplement.pdf) |
| 4 | [Universal Reciprocal Hysteretic Computation](Paper_04_Reciprocal_Computation/main.pdf) | [Technical supplement](Paper_04_Reciprocal_Computation/supplement.pdf) |
| 5 | [Information Capacity, Precision and Robustness in Hysteretic Computing Networks](Paper_05_Capacity_and_Robustness/main.pdf) | [Technical supplement](Paper_05_Capacity_and_Robustness/supplement.pdf) |
| 6 | [The Computational Complexity of Hysteretic State-Machine Synthesis](Paper_06_Synthesis_Complexity/main.pdf) | [Technical supplement](Paper_06_Synthesis_Complexity/supplement.pdf) |
| 7 | [Stored-Program Computing with Interacting Hysterons](Paper_07_Stored_Programs/main.pdf) | [Technical supplement](Paper_07_Stored_Programs/supplement.pdf) |
| 8 | [A General Compiler for Interactive and Composable Hysteretic Systems](Paper_08_Interactive_Systems/main.pdf) | [Technical supplement](Paper_08_Interactive_Systems/supplement.pdf) |

Every manuscript folder contains the PDF, editable LaTeX, vector figure sources, bibliography, and a full technical supplement in PDF, LaTeX, and Markdown. Supporting executable constructions and exact mathematical certificates are in the separately packaged **Research Companion**. Supplement unit numbers are local to their paper.

## Building the documents

The supplied PDFs can be read without installing anything. To rebuild all documents, use Python 3.10 or later, a TeX distribution providing `pdflatex`, `bibtex`, and `lualatex`, and the fonts **FreeSerif**, **FreeSans**, **DejaVu Sans Mono**, and **Latin Modern Math**. Main manuscripts use the TeX `newtxtext` and `newtxmath` packages. Other required packages are declared in `publication_style.sty` and each supplement preamble.

```bash
python build_all.py
```

To build only selected papers or only the main manuscripts:

```bash
python build_all.py --papers 1 4
python build_all.py --main-only
```

The build runs LaTeX and BibTeX in the required order. A failed build returns a nonzero status. The sources are self-contained; Pandoc is not required to compile the supplied supplement LaTeX. `supplement.md` is an editable mathematical source, while `supplement.tex` is the supplied typesetting source.

## Scientific reading order

Paper 1 develops switching geometry and exact resource examples. Papers 2 and 3 treat signal and architecture constraints. Paper 4 supplies the reciprocal and circuit constructions used by Papers 5–8. Paper 5 establishes capacity and numerical-resource laws; Paper 6 addresses the computational difficulty of synthesis. Papers 7 and 8 build stored-program and interactive systems from those constructions.

The statement of a theorem, rather than the title of its paper, determines whether it concerns directed or reciprocal interactions, free or prescribed waveforms, strict or avalanche-permitting switching, and closed or externally driven interfaces. The companion's `MODEL_CONTRACTS.md` and `RESULT_INDEX.md` provide cross-paper navigation.

## References and declarations

Each paper has a numerical bibliography and the approved author declarations. References to other manuscripts identify them as companion manuscripts, not as journal publications. Computational-resource usage is stated for the programme in Paper 1; it is not counted separately for each paper. The materials in these archives are the accompanying scientific record; the repository link is the intended distribution location, not evidence that this archive has already been uploaded.
