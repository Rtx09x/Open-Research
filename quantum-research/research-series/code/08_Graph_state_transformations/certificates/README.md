# Graph-state phase certificates

`graph.json` contains the labelled masks, coefficients, lower-level dual, canonical phases and basis change. `graphs.json` gives both edge lists. Multiplicity is a local phase coefficient, not an extra graph vertex.

From this directory run:

```sh
python phase.py
python descent.py
python cells.py
python classify.py
c++ -O3 -std=c++17 quotients.cpp -o quotients
./quotients 1
./quotients 2
```

Python uses the standard library, except that the classifier requires NumPy. The graph checker regenerates a constructive witness, verifies the common-standard-form margin and checks the modulo-four contradiction. The descent checker evaluates 85 identities on 14,592 inputs. `cells.py` checks restricted optimality; `classify.py` checks all-level fixed-wiring target dimensions and all 512 settings. The C++ program enumerates all 1,023 and 174,251 respective kernels, constructs lower implementations and substitutes each in the original equations. `one.bin` and `two.bin` contain the resulting assignments, packed four coefficients per byte, least significant pair first, in program-defined kernel order after sorted-mask rebasing. No weaker positive implementation requires a new standard-form exclusion proof. Do not run Python with `-O`.

`python lift.py` checks the 293-vertex level-four construction in `level_four.json`, including the high-level phase identity on all 16,384 inputs and the lower-level contradiction modulo eight. `lift_solution.txt` contains a sparse binary correction; `python lift.py build` regenerates the construction. To regenerate the decoder input use `python lift.py prepare`. The optional C++17 search (`lift_search.cpp`) is not required for proof verification.
