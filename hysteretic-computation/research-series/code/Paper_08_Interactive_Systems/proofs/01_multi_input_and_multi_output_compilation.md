# Multi-input and multi-output compilation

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
