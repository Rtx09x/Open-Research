# Common notation

| Symbol | Usual meaning |
|---|---|
| `m` | Number of logical states. |
| `q` or `Q` | Number of commands; `Q` is often the elementary physical command alphabet. |
| `N` or `n` | Number of physical switches, unless a local circuit definition explicitly uses `n` for persistent logical bits. |
| `x`, `z` | Binary physical configurations or logical register vectors, as locally defined. |
| `e`, `phi` | Injective encoding of logical states into stable physical configurations. |
| `f_s`, `T_s` | Logical transition map for command `s`. |
| `W_ij` | Pairwise influence of switch `j` on switch `i`; reciprocity is `W_ij=W_ji`. |
| `a_i` | Bias in a lower-threshold formula. |
| `ell_i`, `u_i` | Lower and upper switching thresholds. |
| `Delta` | Common positive hysteresis span where imposed. |
| `H_s` | Peak height of command `s`. |
| `a,b` | Rising and falling event budgets in combinatorial resource formulas; these are not the biases `a_i`. |
| `k` | Number of bits needed for a binary logical encoding or number of circuit input bits. |
| `G` | Number of feedforward threshold gates. |
| `L` | Context-specific: number of gate slots, numerical choices, or field-interval length; defined where used. |
| `K` | Context-specific: palette size or persistent register size; defined where used. |
| `epsilon`, `eta`, `gamma` | Error bound, coupling scale, or guard margin, explicitly defined locally. |
| `N_min`, `mu` | Minimum physical switch count under the stated admissible class. |

All logarithms in bit-capacity formulas are base two unless stated otherwise. Big-O, Omega, and Theta denote growth rates, not exact finite device counts. Subscripts indicate fixed parameters on which constants may depend. A theorem for fixed `q` is not automatically uniform when `q` grows with `m`.

## Resources that must not be conflated

- A binary switch contributes one bit of live configuration memory. Numerical choices in installed connections contribute to the description of possible behavior, not additional live bits.
- Interaction degree, incoming wiring degree, total edge count, distinct numerical strengths, and parameter bit precision are different constraints.
- A finite menu may be chosen separately for each design; it is not necessarily a universal manufacturing grid.
- A pulse is an external instruction primitive, not one elementary physical flip and not a fixed amount of real time or energy.
- A computed size ceiling is not an exact minimum. An asymptotically matching worst-case bound is not the exact answer for every individual table.
