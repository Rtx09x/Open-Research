# Programmable interfaces and buffered streams

These are constructive extensions of the stored-program designs in Paper 7. Basic stored-program computing, buffering and handshaking are established concepts; this note does not claim them as new discoveries.

## 1. Fixed-table MIMO machine

Choose m >= 2 logical states, q >= 1 logical commands, r external input bits, and o >= 1 output bits. Write

k=ceil(log2 m), a=ceil(log2 q), R=m q 2^r,
    P=R(k+o), K=P+k+a+o.

The resident program stores, for every (command,input,state), a (next-state,output) word. Persistent registers are state X (k bits), output Y (o bits), command A (a bits) and program P. There is one fixed interpreter for this capacity, independent of table entries.

Use the reference eight instructions:

* LOAD0/LOAD1 shift the program and insert a bit.
* CMD0/CMD1 load A.
* STATE0/STATE1 load X.
* STEP computes (X,Y) from the resident table, A and the external input.
* RESET clears X,Y,A and leaves the program alone.

The generated circuit uses one equality test for each of R rows, one AND per row/output bit with its corresponding program bit, and one OR per destination/output bit, plus two constants:

G0=(k+o+1)R+k+o+2.

Invalid binary state/command indices produce zero on STEP; valid programs remain within the intended state set. Every bit pattern still defines a total Boolean circuit.

The reference fixed three-bit parser encodes the eight instructions using only two control-pulse heights. Add three parser bits and 11K+12 gates, with external ports mapped after the new parser bits. Apply Unit 1; the actual implementation adds one constant-zero gate for shadow cleanup. The exact count is

N = 56K + 12r + 4G0 + 97.

The two control-pulse heights, all biases, all internal interactions, all port coefficients, and the readout mapping depend only on capacity. Reprogramming changes persistent switch states, not hardware parameters.

Upload takes 3P elementary pulses. One STEP takes three pulses after command selection; setting a logical command adds 3a pulses. The relevant input sample is the vector held on the THIRD STEP pulse. Values need not be held across the other two parser pulses, provided each elementary pulse sees a held vector. Output Y changes logically only when instructed; raw rails still have the transient behavior described in Unit 1.

Correctness follows by: row uniqueness, program-bit selection, parser correctness, and the open-core theorem. Every physical helper resets after every elementary pulse. The logical program and parser are counted persistent state, not forgotten auxiliaries. Sources supply input values and program bits, never computed next-state answers.

### Implemented example

`Capacity(2,2,2,1)` has P=24 program bits and N=1781 core hysterons. One physical parameter fingerprint is retained while two programs are pulse-uploaded and tested on every logical state/input combination:

A: remember whether either sensor has ever been active; output the remembered condition and whether both are currently active.

B: output coincidence (both sensors active) and disagreement (exactly one active), without retaining the old condition.

The large count is a transparent existence construction, not lab efficiency or a lower bound. The dedicated, non-reprogrammable example in `examples/controller.json` compiles much smaller. Reusability and a dedicated layout have different costs.

### Capacity is not unlimited

With fixed parameters, fixed decoder, and a program-independent state-loading/query protocol, two distinct full tables must be represented by different post-upload physical configurations. Otherwise the same subsequent query would have to yield two different answers. There are (m*2^o)^R such tables, so at least ceil(R*(log2(m)+o)) binary configuration bits are necessary just to distinguish installed tables. The table construction above matches this order of growth, not the constant.

For m=2, r=2, o=2, q=1 this lower bound is 24 switches. Thus a 20-switch device cannot support EVERY one of those tables under this resident-program interface, although it may still perform a particular useful task. This is a simple capacity count, not a return to expensive exact minimization. It excludes hiding the installed program in an external task-dependent controller or decoder.

## 2. Compact stored programs with a real input snapshot

the NAND interpreter reads a program containing gate-source addresses and output addresses. We preserve that architecture rather than expanding every task into a large table.

Let s state bits, o output bits and r external input bits form a d=s+o+r-bit logical data interface. Instantiate the reference processor for d data bits, L NAND slots and q commands. On START, copy the old state and output bits into the work register, but place the r EXTERNAL INPUT FEATURES into the last r input work slots. The old input-shadow slots in X are not used for these operands. All other microinstructions are unchanged. Append the parser and use Unit 1.

After START, work operands are stored . The environment may change between subsequent elementary pulses: TICK does not read its external input arguments when evaluating the resident NAND instructions. Thus the computation uses one captured input vector, rather than mixing data from different moments.

The program output list supplies s next-state bits and o output bits; append r references to the constant-zero node for the unused X shadow slots. Program loading, state loading, command selection, START and TICK retain their old fixed framing. The hardware parameters are capacity-dependent, not program-dependent.

If G0 and K denote the reference fixed interpreter's gate/register counts with d in place of its data width, the new core count is

N = 56K + 12r + 4G0 + 97.

Execution has L+d+1 TICK instructions after START, plus command selection as before. The cost is proportional to the interpreter circuit and stored address description, not its potentially exponential truth table. No shortest-program finder is supplied.

`compact_io.py` implements this extension. The physical snapshot demonstration starts with a PRELOADED canonical NAND program, captures an input on START, reverses that external value during subsequent TICK pulses, and still produces the result of the captured value. The separate table-device test exercises complete pulse-driven uploads. These are distinct test coverages.

## 3. Source handshaking and simultaneous inputs

A one-word elastic slot stores full f, payload d and a registered acceptance bit ack. At a sample, let v denote source valid, t denote downstream take, and w the incoming payload. Define

ready = not f OR t
    accept = v AND ready
    consume = f AND t
    f' = accept OR (f AND NOT consume)
    d' = w if accept else d
    ack' = accept.

The outgoing item, if consumed, is the OLD stored d. There is no combinational bypass. Sources retain a presented item until the machine's registered ack output confirms acceptance after a pulse, then advance exactly once. The ack register and its physical encoding are counted; the source does not calculate the next machine state. A source may present a new item on a later sample, not overwrite an unaccepted one.

**Queue invariant.** The accepted sequence minus the consumed prefix is either empty or the single stored item. Proof: case split on accept and consume. When neither occurs, the stored item and occupancy are unchanged (the acceptance flag clears); accept only appends into an empty slot; consume only removes the existing item; both removes the old item and installs the new one. It follows that no accepted item is lost, duplicated or reordered.

For p independent ports, take the product of p slots. Every port's acceptance and consumption are computed from the same old-state sample. Several may accept simultaneously. A direct circuit and the open compiler implement that transition without a host calculating the answers. This gives concurrency at the sampling level, not simultaneous switching of all physical components.

A protocol's eventual delivery needs service fairness, e.g. each pending item is eventually offered a take. Correctness does not imply progress when a receiver refuses forever.

A finite buffer cannot absorb an unbounded adversarial burst while preserving every item and also refusing backpressure, loss, or storage growth. The sequence-information requirement grows with the number of outstanding unconstrained payloads. This is an ordinary information/storage constraint, not a novel hardness theorem.

## 4. Asynchrony boundary

Arrival times can be independent BETWEEN sampling pulses, with sources holding their accepted-interface values for the sampling contract. This is sampled asynchronous traffic, not a proof of deterministic finite-time resolution of arbitrarily timed analog transitions at a sampling edge.

Pulse loss, bit corruption, arbitrary mid-pulse signal changes and physical metastability are not solved. No theorem about a discrete ideal threshold model removes those issues from a real material. A real implementation needs settling bounds, capture electronics/mechanics, synchronizers or appropriate handshakes; their physical costs and remaining failure assumptions must be counted.

## 5. Input/output control as finite transducers

General finite sensing-control behavior is specified as (state,input)->(next_state,output). Queue state, arbitration policy, program state and registered outputs can be included in the finite state. A circuit can compile a fixed policy; a table interpreter can store a changeable policy. An analog plant is not automatically finite-state: its force, displacement, bandwidth, power and stability require an additional model. The provided feedback example is explicitly a finite-state toy environment, not a mechanical plant validation.
