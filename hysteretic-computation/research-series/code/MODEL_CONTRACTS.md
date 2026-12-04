# Physical model contracts

## State and computation

A logical machine has finitely many named states and command maps. A physical realization assigns each logical state a distinct stable configuration of counted binary switches. Auxiliary switches are included in the hardware count. A command must end in the prescribed encoded destination; valid intermediate dynamics alone do not establish correct computation.

Logical-state minimization and physical-hardware minimization are different tasks. The encoding may change when hardware is optimized, but named logical states remain distinct unless the problem explicitly permits quotienting them.

## Interaction classes

| Class | Threshold dependence | Necessary distinction |
|---|---|---|
| Unrestricted threshold functions | Each switch may have an arbitrary function of other switch states. | A compact switch count may conceal an exponentially large threshold table. |
| Directed pairwise | Each threshold is affine in the other switch states; opposite influence coefficients may differ. | A directed construction is not automatically reciprocal. |
| Reciprocal pairwise | The interaction matrix is symmetric with zero diagonal. | Both signs and dense connections are allowed unless explicitly restricted. |
| Higher-order interactions | Multilinear terms may involve several other switches. | Polynomial degree, number of monomials, and physical coupler count are distinct resources. |
| Independent switches | No mutual threshold shifts. | Signed waveform protocols differ from ordered positive-pulse protocols. |

A common hysteresis span means the upper and lower thresholds of every switch differ by the same positive quantity. Earlier branch-dependent models do not acquire this restriction retroactively. The held-output construction in Paper 8 deliberately uses a different span and isolation from the core drive.

## Switching classes

Strict aligned switching allows additions only on ascent and deletions only on descent. Every event is unique, interior, and followed by a stable landing. Each half-pulse therefore contains at most one event per switch. An avalanche-permitting model can include several events at one field value; a deterministic reversing-avalanche model may permit switches to reverse during a cascade. Those models require their own event rules and proofs.

The strict two-flip unary construction in Paper 1 has separated event levels. Results whose sources require a specified avalanche rule retain that rule explicitly. The general circuit compilers use strict aligned operation and cannot be assumed to describe arbitrary kinetic races.

## Driving contracts

| Driving contract | Meaning |
|---|---|
| One repeated pulse | Every logical step uses the same up-and-back scalar excursion. |
| Freely chosen command heights | Heights are chosen with the device; labels need not obey a prescribed ordering unless stated. |
| Ordered commands | A fixed order of labels corresponds to increasing pulse heights. |
| Prescribed numerical heights | The values are inputs to synthesis and cannot be redesigned. |
| General scalar waveforms | Finite signed piecewise-monotone trajectories with specified reversal levels. |
| Open input channels | External data contributes to thresholds independently of the control pulse and is held while sampled. |
| Modular local drives | Different physical modules have separately controlled fields and obey compatibility and scheduling rules. |

A proof for freely chosen heights does not solve synthesis at an arbitrary predetermined list. A construction fitting arbitrarily close above a span boundary may require finer numerical precision. The clocked time model in Paper 2 specifies slew and settling costs; it is not a measurement of a fabricated device's speed.

## Persistence, programming, and readout

Core compilers end each elementary pulse in a canonical encoding with physical helpers cleared. Stored program, parser, work, and input registers are counted persistent logical state. Logical program retention at pulse boundaries does not mean that every physical memory switch remains stationary during a pulse.

Known canonical initialization and correctly framed instructions are assumed for the stored-program devices. The finite-capacity family is universal over its stated capacity, not an infinite-memory machine of fixed finite size.

An internal output code can have temporary excursions during computation. Paper 8's held readout keeps each output bit stable until its new value is established, under a separate span/drive/load contract. Several output bits are not guaranteed to change atomically. Power delivery and plant stability are not inferred from a correct logical output.

## Error models

Static bounded errors, bounded time-varying parameter displacement, uncertain waveform levels, and input-symbol corruption are different models. A margin proof for one does not imply reliability for another. Loading an output or attaching a reader changes thresholds and must stay within a quantitative coupling budget. Nominally valid disconnected modules need not retain a common strictly ordered event schedule under arbitrary independent perturbations.

## Synthesis status

An explicit construction gives an upper bound. An exact lower certificate rules out precisely the encodings, traces, or parameter class it covers. A construction failure rules out that template, not every architecture. `No design found`, `proven impossible`, and `a design fits the budget` are distinct outcomes. Conditional complexity results retain their assumptions: one-way-function existence is not silently replaced by P unequal to NP.
