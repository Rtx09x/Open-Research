# Technical Supplement

## A General Compiler for Interactive and Composable Hysteretic Systems

Rudra Tiwari

University of Delhi, New Delhi, India

This supplement supplies the detailed mathematical constructions, proofs, and resource calculations for the manuscript. Units retain their own local equation and proposition labels. Switching budgets, allowed interactions, and driving contracts are stated before use; results are transferred between models only when the required hypotheses are preserved. The Scientific Companion contains the executable implementations and exact certificates.

# Unit 1. Multi-input and multi-output compilation

## 1. Three models, not one silently expanding model

**Core model.** Core hysteron i has binary state z_i, lower threshold

ell_i(z,u) = a_i + sum_{j != i} W_ij z_j + sum_c B_ic u_c,

and upper threshold ell_i + Delta. W is symmetric, has zero diagonal, and may have either sign. Delta > 0 is common within the core. A control command is h:0 -> H_s -> 0. Upper-threshold crossings add switches on ascent; lower-threshold crossings remove switches on descent. Unique interior events, strict stability after each event and at endpoints are required. The external vector u is held throughout a complete elementary pulse. Channels are bounded in [0,1].

B is a fixed input-transduction matrix, NOT programmable couplings. Changing u is giving input to an open system. Internal reciprocity does not mean an ideal external source has no energetic or loading cost. Physical sensors, waveform drivers and units are boundary specifications, not secretly synthesized devices. Four B entries per Boolean feature are counted.

**Network extension.** Unit 3 assigns separate local fields to separate cores, replaces selected input sources by reciprocal internal connections, and specifies which local pulses may overlap. This is not the old one-global-wire model.

**Readout extension.** Unit 4 adds lower-span, zero-drive hysterons that settle after core events. The resulting full device is not globally common-span or globally aligned; its cores remain so.

## 2. Specification and theorem

Let x contain n >= 1 persistent Boolean bits. Let r features be comparisons

v_j = 1 iff u_{c(j)} > tau_j,     0 < tau_j < 1.

Exclude equality. A specified command s computes F_s(x,v) using G feedforward integer threshold gates. Its n output bits include any retained state, program memory, queues and registered logical outputs. There are Q >= 1 commands. A fixed output decoder selects designated persistent bits; it does not change between programs.

**Theorem 1.** There is an explicit reciprocal core implementing every F_s on all persistent bit patterns and all allowed held channel vectors. At the end of every elementary pulse it restores a canonical encoding of F_s(x,v) with no physical helpers occupied. Its switch count is

N = (8+2Q)(n+r) + 4G + 2Q + 9.

This implementation deliberately appends one constant-zero gate. All r input shadow registers and their hardware are counted. Input-channel count is d = 1 + max_j c(j), potentially smaller than r. Added input transduction has exactly 4r nonzero entries before merging duplicate physical sources. Each half of command h, indexed 1..Q, makes

A_h = (4+Q)(n+r) + 2(G+1) + 5 + 2h

core flips. These are constructive costs, not optimality claims.

An arbitrary finite-state multi-input/multi-output specification has such a finite Boolean circuit, for example by an explicit truth-table expansion. Nonbinary finite input/output alphabets may be encoded in bits. This is bounded-capacity universality; large tables can have large cost. One-state specifications can be padded with an unused state bit.

## 3. Construction

Set k=n+r. Start with the reference compiler on k apparent state bits. The first n are persistent; the last r are counted shadow registers. Extend every output vector with r zeros. Canonical states have shadows zero.

In that compiler, raw input node t has alternative helper pairs H[t,v,0], H[t,v,1], v in {0,1}, with centers C_t=-25-4t. Their baseline bias shifts are epsilon/2. Each member has an edge -epsilon to D[t,v,0]. Recall that epsilon > 0 is the reference weak-logic scale.

For external feature j, t=n+j:

1. Remove both directions of the -epsilon edge from each raw helper member to D[t,v,0]. Four removed undirected edges total.
2. Choose any rational 0 < eta_j <= epsilon.
3. Replace the first-member bias by C_t-eta_j*tau_j for v=0 and C_t+eta_j*tau_j for v=1. The second-member bias has the same shift and its unchanged L_H+1/8 offset.
4. Add fixed input coefficient +eta_j from channel c(j) to both v=0 members, and -eta_j to both v=1 members.
5. Retain every other reference interaction.

Thus the two initial first-member upper offsets are

C_t + eta_j (u_c-tau_j),
    C_t - eta_j (u_c-tau_j).

Every modified internal W entry is changed symmetrically. The programmer never changes W, B, biases or thresholds.

Recompute

L_ext = max_i (|a_i| + sum_j |W_ij| + sum_c |B_ic|).

Increase Delta to max(Delta_old,4L_ext+4), and increase each peak by the same amount. This preserves all ascent offsets h-Delta and all descent thresholds while strengthening opposite-direction stability.

## 4. Proof of correct input capture and reuse of the core proof

Before a raw input node is evaluated, its later logical successors, candidates and cleanup clock are off. The two offsets above therefore have a strict gap 2 eta_j |u_c-tau_j|. The lower one corresponds exactly to v_j. Its activation inhibits the other value through the reference large positive lock. Its paired second switch follows 1/8 later. Its added input term has magnitude at most epsilon, so it cannot cross the neighboring source centers, which are separated by four. There is exactly one completed value-pair per feature.

These raw helpers replace, rather than supplement, the shadow data read. Removing the four reciprocal edges is essential: otherwise the old shadow bit and the external input would compete, and reverse effects on the data could invalidate the reference filling schedule.

After capture, the feedforward circuit reads the correct helper values, just as it reads persistent-state helpers. The weak signal now has magnitude at most epsilon instead of the original epsilon/2 input shift. The reference global weak-perturbation estimate remains below 1/100: its allowance included the removed data edges and slack exceeding this change. Pair completion (1/8), cleanup pair separation (3/8), and source/gate center separation (4) retain positive margins. Later gate centers have no unexamined reverse influence at their decision time because those later components are still off.

All source-copy, candidate, timer and marker bookkeeping depends on the NUMBER of active value-pairs, not their Boolean values. That number is unchanged. In particular the source-to-first-marker sum remains 2kK and every state/output bit has precisely one active candidate per logical command.

Shadow data filling now lacks weak input-read edges. Those edges never drove filling of the absent pair in the reference proof. Their removal does not change the filling order or the strong data-clearing inequalities. The appended zero outputs ensure the shadows return to zero, independent of captured values.

On descent, channel values are still held. Raw helpers clear with the same center-separated schedule. Gate cleanup, command selection, data writing, timers, marker cleanup and endpoint stability follow the reference proof. The extended L bound guarantees opposite-direction stability. Hence every pulse returns to the canonical persistent output with all shadows zero and helpers off. Induction gives correctness for every finite sequence of held-input/control-pulse pairs.

The result does NOT authorize inputs to move arbitrarily during the capture pulse. Arbitrarily brief events between pulses need a capture/buffering contract, not optimism.

## 5. Multiple outputs and analog sensing

Outputs are designated persistent data bits. All are correct at pulse boundaries. Their raw data rails are not guaranteed meaningful during a pulse. Unit 4 supplies a bitwise held readout with an explicit extra physical assumption.

Several features may share an analog channel with different thresholds. For example thresholds 1/3 and 2/3 on one normalized channel produce 00,01,11 in the three separated regions. Values on a threshold are excluded; regions with a guard band have positive tolerance. This is a finite-alphabet sensing model, not unlimited-resolution analog computing or a physical transducer fabrication method.

For a fixed starting state and command, certify a closed input box avoiding every feature threshold by checking its vertices. If every vertex follows the same event sequence and ends in the same canonical state, each event threshold and guard along that fixed sequence is affine in u. Strict vertex inequalities therefore hold everywhere in the box. The smallest vertex guard is a valid whole-box guard. This is an exact certificate, not random interior testing. It applies to held inputs, not time-varying paths through the box.

## 6. Single-channel communication is a different interface

Independent physical input values can be serialized as source-addressed messages, using a finite parser and input registers compiled by the same theorem. That requires arbitration/time slots, framing and storage. No theorem here recovers arbitrarily colliding source signals on one wire. If two source histories produce the same observable waveform but require different responses, determinism makes their simultaneous decoding impossible. The supplied implementation provides parallel channels and the reference two-symbol programming path; it does not fabricate a shared-bus arbiter.

## Mathematical scope and reproducibility status

`open_ports.py` implements the exact construction. `ports_verification.json` records varied circuits, multiple physical ports, three-engine comparisons, affine input-box certificates and a failed sampler negative control. Tests support the implementation; the all-size result depends on this proof and the reference compiler proof.


# Unit 2. Programmable interfaces and buffered streams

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


# Unit 3. Compatible reciprocal module composition

## 1. Physical network model

Each core has its own local control field h_m. Its internal W is reciprocal. All core spans may be made equal by taking Delta=max_m Delta_m and adding Delta-Delta_m to that core's peaks. This preserves ascent offsets and descent thresholds. One optional final common rescaling can set the common span to one. Separate local clocks are an EXPLICIT resource, not a free operation under the old single-global-field model.

A link (A,b)->(B,c) takes the Boolean value of persistent bit b in core A to input channel c of core B. It has ONE source; several readers may share that source. Self-feedback is represented in local state logic, not a self-link. Link topology is fixed between programs.

At a canonical boundary, source bit b is exactly the state of D_A[b,1,0]. Replace every external port term B_ic u_c for the receiver by an internal coupling of strength B_ic to that source rail, and add the reverse coupling to preserve symmetry. Four nonzero cross edges per comparison feature suffice. No intermediary processor reads A and rewrites B. The resulting interaction matrix is explicitly assembled and simulated as one coupled physical network.

## 2. Choose a loading budget before wiring

For source first rail i=D_A[b,1,0], the canonical lower threshold is a_i+W_{i,mate} when on and a_i when off. All physical helpers are off at a boundary, and there are no other data-data contributions to this row in the core construction. Therefore its uniform canonical stability margin is

beta_(A,b) = min( -(a_i+W_{i,mate}), a_i+Delta_A ) > 0.

Let L_(A,b) be the number of comparison features reading this rail. For every such reader choose its sampling coefficient

eta <= min(epsilon_receiver, beta_(A,b)/(16 L_(A,b))).

The open compiler allows arbitrarily smaller positive eta. Each feature contributes four cross edges of magnitude eta, so their TOTAL absolute back-load on the source is at most beta/4, even allowing every reader helper to take an arbitrary binary value. This conservative bound does not depend on which programs are installed. All new coefficients are explicit rational numbers.

### Compatibility is specified before fabrication

The implementation chooses attenuation and a shared span when compiling the network. This does not mean arbitrary already-fabricated modules can be plugged together without checking their interface limits. Prebuilt modules are reusable when their fixed sampling strengths, loading budgets, spans/local drives and output conventions already satisfy the contract. Programming changes do not alter these parameters. Choosing compatible interface parameters at design time is not a runtime tuning operation or an unrestricted plug-and-play theorem.

## 3. Scheduling theorem

Make an undirected conflict graph whose vertices are modules and whose edges join modules connected by any data link, in either direction.

**Theorem 3.1.** Start with all modules canonical. Hold external channel values for each elementary pulse. Any independent set of the conflict graph may execute local pulses concurrently, while all other local fields remain zero. Every active core performs its specified transition from the old inactive-source values; every inactive core retains its canonical state. At completion the full network is canonical again.

### Proof

An active core has no active linked neighbor. Every input read from another module therefore comes from an inactive source. Inactive physical source rails cannot flip: their possible reader back-load is at most beta/4, leaving a positive canonical stability margin. Their values are consequently held throughout the active pulse.

Every outgoing link from an active source terminates in an INACTIVE receiver's raw helper. In a canonical inactive core, all those helpers are off, so the reverse load on the active source from those links is exactly zero.

Inactive receivers' input helpers remain off even while active-source rails change. The extended L bound gives positive off-switch upper thresholds at zero for all channel values in [0,1]. Their only possible changing port source is a binary rail, still in this range. The other inactive data bits are untouched except for the source-row loads already bounded. Thus no inactive component changes, establishing the assumed stability without circularity.

Each active core now sees precisely the held-input open-core model: fixed source levels, and no extra load from inactive readers. The local compiler theorem applies. Active cores have no direct edges to each other, so their internal events do not perturb one another. Ties in event time across such cores commute. Local event uniqueness is preserved; global simultaneous independent events are allowed in this network model. All endpoints are canonical. Induction permits any finite legal schedule and, under the ideal assumptions, indefinite repeated operation.

The proof permits active modules to share an inactive source: the total loading budget was summed over ALL readers. It also permits cycles in the data-link graph, provided linked modules take separate turns.

A greedy graph coloring gives at most maximum-degree-plus-one phases. That is a sufficient scheduling construction, not an optimal scheduler. Serializing every module is always a legal fallback. Physical clock-generation resources and finite speed are outside the discrete model.

## 4. What concurrency has and has not been established

**Established:** multiple held input channels in one core; simultaneous accepted words in a compiled finite transition; genuinely overlapping pulses in cores with no active link between them; arbitrary legal interleavings of interacting cores; cyclic feedback with explicit delays/scheduling.

**Not established:** arbitrary overlapping pulses in directly linked cores; deterministic bounded-time arbitration of near-simultaneous analog events; operation under unlimited input-rate/buffer demand; zero-delay logical feedback of arbitrary maps. The implementation rejects adjacent active modules rather than pretending they are certified.

## 5. One-core alternative

When one global control field is required, compose the logical transitions first and compile once. Store each module's state and register each inter-module connection, so every next state depends on the old vector. This introduces an explicit one-step delay rather than a circular equation. The product's logical state counts multiply but its state BIT counts and circuit-description costs add, apart from required interface logic.

`product_registered` implements a two-module form, including shared inputs and old-state wiring. More general finite registered networks are handled by repeating the same substitution. Acyclic combinational connections may also be inlined topologically. Cyclic zero-delay specifications require their own semantics and are not accepted by claiming that an arbitrary fixed point will be found physically.

## Mathematical scope and reproducibility

The network engine constructs the entire symmetric matrix and updates all local fields after every physical event. It checks inactive stability as well as active trajectories. Its concurrent sweep gives each active core its own peak and a shared normalized progress variable; this is a quasi-static path parameter, not a wall-clock speed guarantee.

Tests cover a source with two simultaneous readers, exact tied independent event groups, and a two-module feedback cycle. A forbidden connected overlap is rejected. The logical `next_states` calculation is only an expected-result checker; it does not set source values during the physical simulation. See `network_verification.json`.


# Unit 4. Held outputs and load bounds

## Transient excursions at an internal output

The reference data encoding uses two switch pairs per logical bit. Canonically exactly the selected value-pair is occupied. During a computational pulse the absent pair is also filled; later the unwanted pair clears. Consequently reading a single value-one rail can produce 0->1->0 even when the logical output should stay zero. This is directly reproduced by the supplied negative demonstration.

A correct pulse-boundary state is not by itself a safe continuous output signal.

## 2. Model extension, stated before the theorem

The computational core retains its reciprocal, common-span, strictly aligned switching model. For each selected output bit we ADD one binary hysteron with:

* local control field permanently zero;
* a smaller individual hysteresis span delta_out;
* two reciprocal connections to the core's first value rails;
* local settling after the core event that changes its input.

The full augmented device is therefore **heterogeneous-span** and permits output settling events that are not aligned with the direction of the core's driving pulse. In particular an output may switch on while the core field is descending. This note does not claim to have achieved continuous held output within the old globally aligned/common-span restriction.

No external digital processor or conditional host reset is used. Physical implementation of the smaller-span element and output loading still needs engineering.

## 3. Construction and theorem

For selected logical bit b let

z0 = D[b,0,0],  z1 = D[b,1,0],  r = z1-z0.

Initially r is -1 or +1. During the data-filling phase it becomes zero. During data clearing it becomes the new sign. Thus r follows the pattern

old sign -> 0 -> new sign,

with no opposite extra sign and with some stages possibly retaining a state.

Attach output hysteron y with span delta_out=J, lower threshold

ell_y = -J/2 + J*z0 - J*z1 = -J/2 - J*r,

and upper ell_y+J. Both edges are reciprocal: core row z0 receives +J*y and core row z1 receives -J*y.

At zero local field:

* r=+1: ell_y+J=-J/2<0, so the stable output is ON.
* r=-1: ell_y=+J/2>0, so the stable output is OFF.
* r=0: lower=-J/2<0<upper=J/2, so either state is stable and the old output is retained.

These three conditions remain valid under any additive output-threshold load e with |e|<J/4. The load may be state dependent provided this pointwise bound holds; the implementation tests fixed load samples. The load bound is not a force or power specification in physical units.

### Bound the reciprocal disturbance of the core

For held binary channels, let D be a common denominator of every core bias, coupling, port coefficient, common span and pulse height. Nominal event fields and strict guards are integer multiples of 1/D. By the open-core theorem all operational guards are strictly positive, so

gamma=1/D

is a uniform conservative lower bound over all canonical states, programs and binary input vectors.

Choose J=gamma/16. Distinct selected output bits use disjoint core rail pairs. Every touched core row therefore has an added offset of magnitude at most J. The offset can change as the output latch changes, but this does not invalidate a uniform bound.

Compare a perturbed event with its nominal counterpart. The chosen event field shifts by at most J, another switch threshold shifts by at most J, and a post-event output change still leaves each row's offset in [-J,J]. Event-order, winner, landing and endpoint guards therefore decrease by at most 2J. They remain strictly positive because 2J<gamma. Induction shows that the computational core follows the SAME sequence of switch identities, with slightly shifted event fields. In particular the assumed differential rail pattern remains true; there is no circular use of a corrupted core path.

Output settling cannot force an extra core event because the post-settling guard is also at least gamma-2J. There is no output-to-output interaction. Each output changes exactly when its new sign differs from its old sign, and never otherwise.

**Theorem 4.1.** Under the stated model extension, o distinct output bits receive a continuously held bitwise readout using o additional hysterons and 2o reciprocal edges. Each output bit changes at most once during a core pulse, to its intended final value. It remains unchanged when the logical output is unchanged. The core's computation and helper cleanup are preserved.

## 4. Two important limits

**Not atomic as a whole word.** Different output bits may commit at different times. A transition 00->11 may pass through 01 or 10. Applications requiring an atomic multibit action must use a valid/commit interval, an interlock, or another suitable interface. The theorem is bitwise glitch freedom, not simultaneous word updates.

**Not a power actuator.** A binary command output is not proof of enough force, displacement, current, torque or energy to operate a real load. A strong actuator may need amplification, power supply, isolation and feedback. Its reflected threshold loading must obey the bound or be separately modeled. With J extremely small, the certified direct-load allowance can be impractically conservative. No energy or speed advantage is asserted.

For analog input regions the rational-denominator gamma is not automatically a uniform bound over a continuum. One can instead use a valid whole-box guard from Unit 1, or derive another uniform guard. The supplied held-output implementation restricts its automatic certificate to binary channel values.

## 5. Evidence

`readout.py` builds and simulates the augmented reciprocal interaction matrix with separate local fields and spans. It finds each next core event from actual thresholds, settles unstable output hysterons, and checks both core and output stability including the reflected load. Its code does not prescribe the desired output flip.

The test suite checks every initial/final pair for a two-bit copy controller under zero and positive/negative bounded loads, and directly demonstrates the false-high failure of unbuffered rails. The example compiler also verifies its dedicated controller and held output bank on every encoded state/input combination. These are finite checks supporting the proof, not fabricated-device measurements.


# Unit 5. Resource-budget compilation

## 1. A useful compiler is not a universal optimum oracle

The input is either a finite transducer table or an explicitly supplied threshold circuit. Resources include a hysteron budget, optional internal-edge and degree budgets, input channels, output contract and local clock domains. A table entry is (next state, output word). The JSON front end uses command-major, input-major, state-major tables.

The implementation constructs direct and structurally shared/pruned circuit candidates, translates them using Unit 1, adds a certified output bank when requested, and reports their actual counts. Dead gates are removed by reverse reachability from output nodes. Identical threshold expressions after reference remapping are shared. These transformations preserve each Boolean output by induction on gate order; they do not promise globally minimal circuits.

Three statuses are deliberately distinct:

* **FEASIBLE_CONSTRUCTION:** a supplied construction meets the modeled resource limits and has the compiler's mathematical guarantees.
* **NO_CERTIFIED_DESIGN_FOUND:** these candidate architectures do not fit. This is NOT an impossibility result.
* **PROVEN_INFEASIBLE:** a supplied distinct-state requirement exceeds the binary configuration count. If m states need distinct encodings, N >= ceil(log2 m). The implementation uses this simple lower bound only; it does not conjure a proof from a failed heuristic.

The executable planner checks switches, internal edges and maximum internal degree. Its resource report also lists port couplings, control-pulse types, numerical denominator, flip count and output limitations. It does NOT yet optimize against real energy, delay, geometric placement, material choice or measured manufacturing noise. Calling this budget-aware is not calling it a complete engineering optimizer.

## 2. Example budget result

The included JSON specification has two logical states, two binary inputs and two output bits. It is a fixed-policy example, not the much larger resident-program platform. It latches the occurrence of either input and separately indicates coincidence. It is not safety-qualified control logic.

With a 250-switch limit, the current shared/pruned candidate uses 97 core hysterons plus two held-output latches: 99 total. It has 396 internal edges including the output bank and maximum internal degree 62. These numbers are algorithm outputs, not proven minima. The device requires the open-input and heterogeneous-span readout extensions described in Units 1 and 4.

For a smaller copy-controller example a 100-switch budget admits a 53-switch held-output design. A 20-switch budget receives NO_CERTIFIED_DESIGN_FOUND, not a claim that twenty can never suffice. A one-switch budget for four distinctly encoded states is genuinely infeasible by counting.

## 3. Sensing, action and feedback

A useful open-system specification includes:

1. What normalized external signals mean and how long they are held.
2. Which logical values or threshold bands are decoded.
3. What output values mean and when they may be used.
4. How much reflected load can be tolerated.
5. Clock/scheduling, buffering and recovery contracts.

The supplied results cover binary channels, finite threshold-based sensing, registered and bitwise held outputs, sampled ready/valid queues, and scheduled reciprocal module feedback. A finite-state plant/controller loop is covered by composition. A continuous mechanical or electrical plant needs a separate dynamical model and stability analysis. Arbitrary real-world action is not obtained from a state-transition proof alone.

Readout is bitwise, not atomic-word safe; multiple control outputs that must never pass through an intermediate combination need an interlock or explicit validity protocol. Physical reset from an arbitrary metastable state is not proved. Initial canonical preparation, framing and proper drive remain assumptions.

## 4. Advantages actually established

* Stored programs change behavior without changing any core coefficient.
* Independent held channels avoid replacing r simultaneous input bits by 2^r different pulse heights.
* Compact stored programs can capture input once and use it through a multistep computation.
* Module links have a quantified reciprocal back-loading budget; global recompilation is not always necessary.
* Nonadjacent modules can execute concurrently without assuming unlimited asynchronous arbiters.
* A dedicated controller can cost much less than a universally reprogrammable table engine.

No wall-clock, energy, bandwidth, manufacturing or economic advantage over conventional computing is established. Dense wiring and precision may be severe. The extra requirements—input transduction, local clock distribution, smaller-span readout latches—must be physically implemented, not rhetorically erased.

## 5. Remaining principal challenges

Sparse/geometrically fabricable versions, measured delay/settling models, noise outside bounded static/held-input contracts, robust event capture without long setup holds, practical load amplification, atomic action interfaces, power-on recovery, and genuinely useful performance comparisons remain open engineering/theoretical targets. The present compiler specifies finite-state behavior and interface contracts; continuous-plant dynamics require additional models.
