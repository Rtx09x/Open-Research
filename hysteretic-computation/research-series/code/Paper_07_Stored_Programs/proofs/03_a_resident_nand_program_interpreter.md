# A resident NAND-program interpreter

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
