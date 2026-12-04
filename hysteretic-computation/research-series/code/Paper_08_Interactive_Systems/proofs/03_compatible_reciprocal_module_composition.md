# Compatible reciprocal module composition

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
