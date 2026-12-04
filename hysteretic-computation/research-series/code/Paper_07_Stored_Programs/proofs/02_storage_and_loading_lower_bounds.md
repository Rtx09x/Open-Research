# Storage and loading lower bounds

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
