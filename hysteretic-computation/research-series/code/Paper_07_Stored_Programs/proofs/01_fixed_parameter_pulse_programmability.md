# Fixed-parameter pulse programmability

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
