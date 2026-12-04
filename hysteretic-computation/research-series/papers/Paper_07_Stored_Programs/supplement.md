# Technical Supplement

## Stored-Program Computing with Interacting Hysterons

Rudra Tiwari

University of Delhi, New Delhi, India

This supplement supplies the detailed mathematical constructions, proofs, and resource calculations for the manuscript. Units retain their own local equation and proposition labels. Switching budgets, allowed interactions, and driving contracts are stated before use; results are transferred between models only when the required hypotheses are preserved. The Scientific Companion contains the executable implementations and exact certificates.

# Unit 1. Fixed-parameter pulse programmability

## 1. Physical contract and what stays fixed

Use N binary hysterons with lower thresholds

ell_i(z) = a_i + sum_{j != i} W_ij z_j,

upper thresholds ell_i(z)+Delta, common Delta>0, symmetric zero-diagonal W, and either sign of interaction. Each elementary input is exactly 0 -> H_b -> 0, b in {0,1}. H_0,H_1, all biases, all couplings, topology, and Delta are chosen ONCE for a capacity and never changed between programs. Events are strictly ordered; additions occur only on ascent, deletions only on descent; all landings and endpoints are stable. This is the strict quasistatic idealized model, not a claim about arbitrary physical kinetics.

The device is initially in a known canonical register configuration with an empty command parser. No arbitrary-state power-on/reset theorem is assumed. After that, reprogramming, initialization of a logical state, command selection, execution, and helper cleanup are achieved by the same two pulses. The driver sends program bits and command codes, not calculated next states; it need not read the current logical state.

Logical output is read through the SAME data-pair decoder for every program. Program retention means correct logical program bits at pulse boundaries, not that their individual physical switches never move during a pulse.

## reference theorem used

The threshold-circuit compiler of Paper 4 has the following resource guarantee. Given n logical bits, G integer threshold gates, and Q command maps, that theorem constructs

N = 8n + 4G + 2Qn + 2Q + 5

reciprocal hysterons. Each command maps a canonical input to its canonical output and clears all physical helpers. It acts on ALL 2^n bit strings. The proof supports arbitrary sequences by induction and exact rational parameters. The construction permits dense wiring and fine numerical precision; it is not a hardware-minimal or fabrication-specific realization.

## 3. Fixed table interpreter

Choose capacity m>=2 states and q>=1 logical commands. Define

k = ceil(log_2 m),  r = ceil(log_2 q),
    P = m q k,          K = P+k+r.

There are K persistent logical bits: k current-state bits X, r command-selector bits A (zero bits when q=1), and P program bits T. The program is the command-major table of k-bit destinations. For non-powers of two, valid programs contain only destinations in [0,m); unused binary state/command labels have deterministic default behavior zero.

Eight virtual instructions are fixed independently of program:

| Opcode | Instruction | Effect |
|---|---|---|
| 000 | LOAD0 | Shift program right; insert 0 at its high end. |
| 001 | LOAD1 | Same with 1. |
| 010 | CMD0 | Shift command register and insert 0. |
| 011 | CMD1 | Same with 1. |
| 100 | STATE0 | Shift current-state register and insert 0. |
| 101 | STATE1 | Same with 1. |
| 110 | STEP | X <- T[A,X], preserving program and A. |
| 111 | RESET | X,A <- 0, preserving program. |

A shift of a zero-width command register is the identity. All other registers are held by each instruction.

### Exact circuit size

Use two constant gates. For each (s,i), one threshold gate checks X=i AND A=s using signed +/-1 literal weights; its cutoff is popcount(i)+popcount(s). For each output bit b and each table row, one AND combines that match with the corresponding PROGRAM BIT. One OR per output bit gathers the selected row. Thus

G_0 = (k+1)mq + k + 2.

All shifts, register holds, and resets use wires or constant outputs. Crucially, gates and connections depend on m,q, NOT on the table entries. Table entries are circuit inputs representing persistent memory.

For any valid (X,A), exactly one row matches, hence the output equals the stored destination. For an invalid index no row matches and output zero is well-defined. This proves interpreter correctness on every bit string, including malformed programs as total Boolean maps; correctness as an m-state machine additionally requires a valid table and valid queried indices.

## 4. Three pulses per instruction, two pulse heights total

Add three logical parser bits encoding:

0 empty; 1 prefix '0'; 2 prefix '1';
    3 prefix '00'; 4 prefix '01'; 5 prefix '10'; 6 prefix '11'.

At prefix 0,1,2 a symbol b holds the K data bits and updates the prefix to 2*prefix+1+b. At prefix p in {3,4,5,6}, symbol b performs virtual opcode 2(p-3)+b and resets the prefix to zero. Invalid prefix 7 resets the prefix and holds data. Therefore every three symbols execute exactly one instruction starting and ending empty. The two physical pulses never directly encode an unbounded opcode alphabet.

For any eight-map circuit on K bits beginning with a constant-zero gate, the supplied generic wrapper needs exactly 11K+12 additional threshold gates:

* Seven prefix-equality tests; one final-prefix OR and its complement: 9 gates.
* K held-data terms.
* For each of two symbols, four selected instruction terms and one OR for each data bit: 10K gates.
* Three parser-output OR gates: 3 gates.

Shared gates remain shared. New input count is n=K+3 and command count Q=2. Applying the reference compiler gives

N = 56K + 4G_0 + 93
      = 60P + 4mq + 60k + 56r + 101.

Every one of these switches is counted, including the parser, program storage, input selectors, state memory, logic, and cleanup machinery. This deliberately transparent construction is not optimized for its constant factors.

## 5. Reprogramming and execution proof

Transmit the P program bits from least significant to most significant. Each bit is the corresponding LOAD instruction, encoded in three pulses. After exactly P shifts every old program bit has been overwritten, independently of its old value. Other logical registers are unchanged. All framing ends empty. Therefore reprogramming takes 3P elementary pulses and requires no coupling adjustment or external reset.

Similarly, k STATE instructions load any x in [0,m), and r CMD instructions load any s in [0,q). STEP then outputs T_s(x). The driver sends only s, never T_s(x), and the required command sequence is independent of T and x.

Consequently:

program upload:       3mqk pulses;
    logical state load:   3k pulses;
    run one command:      3(r+1) pulses;
    logical state reset:  3 pulses, program preserved.

The physical compiler returns to a canonical register state after EVERY elementary pulse, including intermediate parser states. It resets its physical helpers, not the persistent logical parser/program bits. At instruction boundaries the parser also resets. Induction therefore proves correctness for arbitrary finite sequences of uploads, logical inputs, and commands. Infinite repetition is well-defined in the idealized deterministic model, with no accumulating analog integration error assumed.

## 6. What this proves, and what it does not

For every capacity (m,q), there is ONE fixed reciprocal pairwise device and ONE fixed pair of scalar pulse heights that can be reprogrammed to implement every labeled m-state/q-command transition table. Hardware grows as O(mq log m). This is bounded-capacity universality, not an infinite-capacity finite object or a claim that a fixed machine has unbounded memory.

No task-dependent physical parameter, task-dependent output decoder, hidden external next-state calculation, or reset outside the two-pulse protocol is required after canonical initialization. However, loading still transmits the full table, readout hardware is idealized as in the source model, physical driving and initial preparation require an environment, and dense wiring/fine precision remain allowed. Dropped or misclassified symbols are not corrected by the three-bit framing.


# Unit 2. Storage and loading lower bounds

## 1. Contract necessary for a meaningful count

A fixed device must represent every labeled table T:[q]x[m]->[m], with:

* fixed physical parameters, fixed pulse symbols, and a fixed state decoder;
* program retention while commands execute;
* a program-independent protocol INIT(y) that sets any named state y without changing which table is installed;
* a program-independent RUN(s) protocol for every command s.

No external controller retaining T is allowed to compute and supply the destination during RUN. No program-dependent decoder may smuggle the table into readout. Information in analog parameters that change between programs would also violate the fixed-device premise.

The table interpreter in Unit 1 meets this contract. The lower bound does not assert universality of the contract for every conceivable weak emulation notion.

## 2. Distinguishability theorem

There are m^(mq) tables. For each pair (T,x), choose one reachable canonical/ready physical configuration representing table T with current decoded state x.

If two pairs have different x, their physical configurations differ because decoding is fixed. If they have the same x but distinct tables T,U, choose y,s with T_s(y)!=U_s(y). Starting from identical physical configurations and applying the SAME INIT(y) followed by RUN(s) cannot produce different decoded outputs in a deterministic device. Therefore those configurations also differ.

Thus at least

C = m^(mq+1)

physical configurations are needed. N binary switches have only 2^N configurations, giving N>=ceil((mq+1)log_2 m).

### Strict positive-pulse strengthening

In the present model, a baseline-stable all-ones physical configuration cannot change under any positive 0->H->0 pulse: there is no off switch to add, and every occupied switch's lower threshold is negative throughout the unchanged configuration. It cannot therefore represent ANY of the selected ready configurations, since INIT(y) must change the output for some y!=x. If all-ones is not baseline stable, it is unavailable anyway.

Hence

2^N - 1 >= m^(mq+1),
    N >= ceil(log_2(1 + m^(mq+1))).

For m=2^k this is exactly N>=mqk+k+1. This is a lower bound, not an exact minimum theorem. A configuration may have auxiliary program-history bits; that can only increase storage use and does not defeat distinguishability.

## 3. Matching order with a construction

Unit 1 gives

N <= 60mq ceil(log_2 m) + 4mq
         +60 ceil(log_2 m)+56 ceil(log_2 q)+101.

Together, for m>=2,q>=1, the optimal universal fixed-device hardware requirement under this contract is

Theta(mq log m).

This matches the dependence on task capacity, not the exact constants or counts. The proof is unconditional within the binary operational model and does not use one-way functions, P versus NP, or any prior hardness result.

## 4. Programming-channel cost

Let a common known starting configuration be programmable into each of the m^(mq) tables by a fixed-length binary-symbol upload of L pulses. There are only 2^L such words, so

L >= ceil(mq log_2 m).

For a variable-length code with maximum length L, the number of words is 2^(L+1)-1, yielding L >= log_2(m^(mq)+1)-1 before integer rounding. A prefix-free variable-length protocol regains the fixed-length worst-case information bound. The stated theorem is about a two-symbol channel, not unrestricted real-valued pulse amplitudes.

Our upload uses 3mq ceil(log_2 m) pulses: within a constant factor of this unavoidable information cost (exactly a factor three in the bit budget when m is a power of two). This does NOT make it switching-work optimal. The compiled architecture can toggle O(N) switches during each scalar pulse, so a whole upload can take O(PN) individual flips despite only O(P) pulses.

## 5. Relationship to previous hardwired constructions

Earlier hardwired circuits could put the particular transition table into architecture and analog parameter choices. Those choices differed between tasks. Here they do not: all task identity must reside in runtime configurations. This explains why a universal stored-table platform has a much larger required memory footprint than the per-task O(sqrt m) hardware upper bound at fixed q.

There is no contradiction and no claim that ordinary hardware suddenly loses compression. Structured subsets can have short programs. Unit 3 exploits that. Most arbitrary tables cannot all be compressed into short binary resident programs, by exactly the count above.

Changing parameters, supplying task-specific pulse computation on every step, restricting to behavior from one start without state-query access, changing readout per program, or adding uncounted memory changes the contract. The proof must not be silently applied to those other models.


# Unit 3. A resident NAND-program interpreter

## 1. Why a second architecture?

The first architecture stores arbitrary transition tables. That is appropriate for unstructured behavior, but expands a short rule unnecessarily. This second architecture stores a feedforward Boolean circuit as an address list and evaluates it . It retains the same two-pulse external alphabet and fixed reciprocal physical parameters.

Choose capacity: k>=1 data bits, L>=1 NAND gate slots, q>=1 command output maps. Every command's output is a k-bit vector of circuit-node references. Gates may be shared across commands. A circuit using fewer slots can pad with unused NAND gates. Constants zero and one are explicit  initialized nodes. This is a family indexed by capacity; no finite device holds unlimited programs.

Define

V = k+L+2,                    # work nodes: inputs, two constants, gates
    a = ceil(log_2 V),           # address bits
    r = ceil(log_2 q),
    t = ceil(log_2(L+k+1)),
    P = (2L+qk)a.                # resident program bits

Program words contain two input-node addresses for each NAND gate, followed by qk output-node addresses. Gate j must reference only addresses below k+2+j. This topological condition is checked by the program encoder; arbitrary malformed bit patterns still define total hardware behavior, but are not promised to represent a valid feedforward circuit.

## 2. Persistent registers and fixed instructions

Registers are X (k state bits), A (r command bits), program (P bits), W (V work bits), Y (k output-buffer bits), PC (t counter bits), and BUSY (one bit). Their total is

K = P+3k+L+r+t+3.

LOAD0/1, CMD0/1, and STATE0/1 have the same serial-register meanings as Unit 1. The last two opcodes are START and TICK rather than STEP and RESET.

START copies X to W[0:k], installs constants W[k]=0,W[k+1]=1, zeroes all gate nodes, Y and PC, and sets BUSY=1. It leaves program, command, and X unchanged. It can restart an unfinished computation; no external clearing is needed.

TICK does nothing if BUSY=0. Otherwise:

* For PC=j<L, read gate j's two addresses FROM PROGRAM MEMORY, read their W values, and write NAND of those values to W[k+2+j].
* For PC=L+b with 0<=b<k, read the selected command's output address FROM PROGRAM MEMORY and write that work bit to Y[b].
* For PC=L+k, commit Y to X, clear BUSY, and reset PC.
* Advance PC on each nonfinal active tick. Unused counter codes have a defined total behavior and are not entered by START followed by the promised number of ticks.

The program register never changes during START or TICK. Work registers may retain old values after completion, but START explicitly refreshes them; those registers are counted persistent state, not forgotten physical helper switches. The reference physical helpers clear after every elementary pulse.

## 3. Correctness, with no external computation

After START, W holds the current input and constants. Induct on j. Before gate tick j, every earlier gate's work bit equals the NAND circuit's evaluation. Its stored addresses refer only to inputs/constants/earlier gates. Thus its lookup values are correct and its new work bit is correct. No later gate is needed, establishing induction for all L gates.

Next, each of k output ticks reads the prescribed selected-command output address, whose work value has already been established. Therefore Y equals that command's output vector. The final commit copies the full new vector to X only after all bits have been gathered, so it cannot overwrite inputs prematurely. Program memory is unchanged throughout. The driver performs only a fixed count of TICK instructions: it does not inspect partial results, supply intermediate gate values, or decide data-dependent branches.

Exactly L+k+1 TICK instructions follow START. With the same three-bit opcode wrapper:

upload:               3P elementary pulses;
    set initial state:    3k pulses;
    execute command s:    3(r+L+k+2) pulses.

The count includes command-address loading, START, evaluation, output collection, and commit. It is a pulse count, not a wall-clock speed guarantee; each pulse may involve O(N) sequential physical flips.

## 4. Circuit realization and size

The supplied `processor_circuit` is independent of program contents. It builds a fixed microinstruction next-state circuit.

Equality comparators decode PC and A. Multiplexers select program address bits. Work reads use address-equality gates and an OR over the selected bit. Selected writes use Boolean multiplexers. PC increment uses carry gates. All of these are explicit threshold gates with integer weights of magnitude at most two; no unbounded table oracle is used.

The implementation's exact gate count is

G_0 = P + 6V + 5L + 8k + q(k+1) + 7t + 3a + 9.

For transparency, the contributions are: L+k+1 busy/PC matches; 2La+2a gates for two program-address selections; 4V+2 gates for their work reads; two gates for NAND; 4L gate-destination multiplexing gates; q command matches and qk output-position matches; qka+a output-address gates; 2V+1 output work-read gates; 4k output-buffer and 3k+1 commit gates; 7t counter/update gates plus the final busy gate; and two constants. Sharing the complemented commit signal is included. The code checks the resulting exact expression.

Applying the three-bit wrapper gives n=K+3 and G=G_0+11K+12. The reference physical compiler gives

N = 56K+4G_0+93
      = 60P+224k+100L+56r+84t+12a+4q(k+1)+345.

Thus

N = O((L+qk) log(k+L)).

All wires, numerical parameters, and two elementary pulse heights depend only on (k,L,q), not on the programmed circuit's topology, addresses, or outputs.

## 5. Meaning and scope

A task with a short NAND description can be reprogrammed without storing its exponentially larger state-transition table. For example, fixed-q circuit families with L=O(k) receive O(k log k) stored-program hardware and O(k) elementary-pulse execution per transition, rather than table-sized storage. This is a constructive upper bound, not a proof of optimal overhead or superiority to electronic processors.

Every finite Boolean map has a finite NAND circuit (e.g. by Boolean expansion), so increasing the capacity sufficiently covers arbitrary finite-state computations. That observation and universal NAND logic are standard; the contribution claimed within this framework is their explicit fixed-parameter, reciprocal, strict scalar-pulse realization with loader, interpreter, readout protocol, and resource accounting.


# Unit 4. Program-independent static-error guarantees

## 1. Program-independent static-error guarantee

Both new devices are generated by the reference circuit compiler for an n-bit, G-gate Boolean next-state map with two elementary commands. That reference theorem applies to every input register pattern, not just one chosen program.

Let D be the least common multiple of the denominators of all compiled biases, couplings, common span, and two pulse heights. All switching comparisons are rational with denominators dividing D. Every positive strict gap is therefore at least 1/D. The construction's maximum occupied-switch bound is

M = 8n+2G+9.

Perturb each bias, each symmetric coupling (including nominal zeros), the common span, and each of the two pulse heights independently by absolute value at most

eta = 1 / [4D(M+2)].

At an intended configuration with at most M occupied switches, a threshold moves by at most (M+2)eta, including span error. The difference of two thresholds moves by at most twice that, and comparison to an endpoint by no more than this same bound. Therefore all strict baseline, event-order, landing, and endpoint inequalities retain positive margin. Induction recovers the same sequence and canonical output. Iterating across pulses covers arbitrary finite programming and execution histories without an error accumulation term.

The guard argument applies uniformly to these circuits. It assumes STATIC bounded parameter errors preserving reciprocity. Symbol corruption, pulse loss, finite response times, simultaneous avalanche physics, thermal activation, fatigue, and continuous noisy forcing are not covered. Repeating a digital operation does not imply zero energy dissipation.

## 2. No program-specific analog tuning

Every allowable program on a fixed-capacity device uses the same physical parameters and the same eta. No program changes an analog coefficient or requires the pulse generator to know its individual switching thresholds.

Across increasing capacities, tolerances do shrink. The logical gates used here have polynomial fan-in/cutoffs and weights bounded by two. The compiler's normalization S and guard parameters have polynomial magnitude. Its coefficients use a constant number of common denominator families: logical epsilon, state ordering, candidate ordering, marker ordering, and fixed factors such as 2,4,8. Their common denominator is polynomial in n+G. Optional uniform rescaling to unit hysteresis span adds only another polynomial-sized denominator. Consequently a common inverse-polynomial static-error tolerance suffices asymptotically for these architectures, with O(log(n+G)) parameter bits. This is not a fixed accuracy guarantee, and the explicit sufficient constant can be very conservative.

## Reproduction tests

See `certificates/verification.json` and `certificates/processor_verification.json` for the actual executed counts. The first suite exhausts all two-state/two-command programs on a single frozen physical design, with pulses carrying the entire uploads and all state/command queries. It separately checks all three-state/two-command tables at the logical interpreter level; these are NOT described as exhaustive physical tests.

The second suite checks valid stored NAND programs against their direct logical evaluation and physically reprograms one processor between NOT and identity, then executes both from both input states. A shared parameter fingerprint is checked. The reference event simulator chooses the next event from actual parameters rather than a prescribed script. A separate direct-recomputation simulator compares exact event fields for two sample pulses.

Dense static perturbation samples are finite demonstrations only. The uniform error claim rests on the guard argument and reference compiler proof, not on a few random perturbations.

## 5. Limits retained explicitly

* Initial canonical preparation and correct frame alignment are assumed. There is no general recovery proof from arbitrary metastable states or lost pulse symbols.
* A fixed device has a specified finite program/state capacity. Arbitrary-size computations require a larger member of the device family.
* Program storage, work registers, parser, selectors, and physical helpers are all counted. External waveform production and physical readout are idealized boundary services, as in the reference model.
* The designs may have dense wiring and fine numerical tolerances; switch count does not determine energy, wall-clock latency, or fabrication cost.
* No actual material sample is fabricated, and no performance advantage over electronics is established.
* The smallest compiled examples have large constants. The point is a constructive existence and scaling theorem, not a competitive chip layout.
