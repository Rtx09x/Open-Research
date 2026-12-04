# The reverse physical-to-circuit compiler

## 1. Physical model and exact scope

An N-switch configuration is x in {0,1}^N. Its thresholds are

ell_i(x) = a_i + sum_{j != i} W_ij x_j,
    u_i(x) = ell_i(x) + Delta,       Delta > 0.

Command s is 0 -> H_s -> 0, H_s > 0. We require baseline, peak, endpoint, and post-event landing stability; unique strictly interior events; additions only on ascent and deletions only on descent. In particular, each half has at most N events. A tie, event at an endpoint, reverse-direction event, or an unstable landing invalidates the strict pulse. This note does not cover general avalanche dynamics or finite-rate switching.

The reverse construction accepts rational parameters and does NOT require W to be reciprocal. The forward bridge used in Section 5 does require reciprocal interactions. Numerical bit cost, gate count, and wire count are distinguished.

## 2. Statement

**Theorem 1.** An N-switch q-command rational device can be translated to a feedforward Boolean threshold circuit with N input bits, q N-bit output vectors, and q validity bits, using at most

G_rev <= q (7 N^3 + 8 N^2 + 22 N + 4)

threshold gates. For any input mask and command, the validity bit is true exactly when the physical pulse is valid in the strict model above; on valid inputs its output vector is exactly the physical endpoint. There is no oracle for switching events and no real-valued circuit node. Dense wire count is O(q N^4). Construction and coefficient-description costs are polynomial in the rational device description and q.

This is a cubic-overhead translation, not a constant-overhead equivalence.

## 3. Construction and proof

Multiply all physical parameters by one common positive denominator. All subsequent threshold quantities and endpoint heights are integer-valued affine functions of Boolean nodes. For an integer affine expression f, strict positivity is the threshold test f >= 1.

Unroll N rounds on ascent and N on descent, separately for each command. A round maintains Boolean state nodes x_i. Let p_i be u_i(x) on ascent and ell_i(x) on descent. Eligible switches are off on ascent, on on descent.

For ascent, define w_i to be the conjunction of:

1. i is off;
2. p_i < H_s;
3. for every j != i, either j is on or p_i < p_j.

For descent, use i on, p_i > 0, and, for every other j, either j off or p_i > p_j. Each pair comparison is a single threshold gate. The w_i are automatically one-hot or all zero. An eligible minimum/maximum tie yields no winner.

If w_i is true, the next state is x_i OR w_i on ascent or x_i AND NOT w_i on descent. Both updates are threshold gates. Let active be OR_i w_i.

The selected field is represented as the following affine EXPRESSION in Boolean circuit nodes:

F = sum_i (a_i + Delta 1_up) w_i
        + sum_{i,j} W_ij (w_i AND x_j).

Each product is an ordinary Boolean AND gate. F is not an analog-valued output gate; every later comparison expands this expression inside a threshold gate. When a winner exists, it equals that winner's physical threshold exactly. When none exists, it equals zero.

The circuit additionally checks, whenever active is true:

- F is strictly beyond the previous event field in the current direction;
- the updated configuration is strictly stable at F.

At the start, peak, and final endpoint it checks strict stability. A configuration y is stable at field h exactly when every occupied i satisfies ell_i(y) < h and every unoccupied i satisfies h < ell_i(y)+Delta. These checks are threshold comparisons with Boolean implications.

Each half starts its chronological comparison at 0 or H_s, respectively. If a round has no winner, the state does not change. The next round on that same half has exactly the same winner tests, so it cannot become active later. The fictitious zero expression for a padded round is therefore harmless. If the absence of a winner was caused by an interior tie rather than a genuinely completed half, endpoint stability fails: on ascent an off threshold is at or below the endpoint; on descent an on threshold is at or above zero. Endpoint ties fail for the same reason.

Induction on actual events now proves both directions. A valid physical pulse selects its unique next event, satisfies all guards, and has the same updated state. Conversely, a true validity bit gives valid initial/landing/endpoint states, unique next events, strict progress, and no missing event before an endpoint. Thus it describes exactly a valid physical pulse.

A direct gate count gives at most 3N^2+5N+5 per ascending round and 4N^2+3N+5 per descending round. Three endpoint checks and the final conjunction give the stated bound. The implementation asserts this bound on every compiled instance.

## 4. Numerical description

For rational input coefficients of finite total description length, a common denominator has polynomial bit length (its logarithm is at most the sum of input denominator logarithms). The affine event expression uses at most N^2 products and original coefficients. Expanding comparisons only adds/subtracts polynomially many integers. Consequently the reverse circuit's coefficient lengths are polynomially bounded. No unbounded-precision oracle is used by the algorithm.

For an existence-only theorem starting with real parameters, a strict finite implementation has a rational representative preserving its finitely many required strict linear inequalities. Alternatively, each real threshold gate on a finite Boolean domain can be replaced by an integer representation of the same Boolean classification. Neither observation guarantees small numerical precision for every physical design.

## 5. An encoding-aware two-way relation

Let H(M) be minimum physical switches for the strict reciprocal free-height model. Define R(M) as the minimum k+G over threshold-circuit recurrent realizations of M in a k-bit register, with arbitrary injective invariant encodings of the required logical states. Gates may be shared among commands. Encoders are NOT supplied for free in one direction while charged in the other: both minima allow an arbitrary embedded invariant subset, without claiming an efficient interface to externally imposed labels.

The reference forward theorem gives

H(M) <= (13+4q) R(M).

The reverse theorem gives

R(M) <= (41q+1) H(M)^3.

Indeed, apply the reverse circuit to the physical state bits, and keep the physical encoding as the circuit register encoding. No decoder is necessary. A real strict witness can be rationalized for existence as above.

These inequalities show a polynomial relationship. They do NOT show linear equivalence, exact correspondence of optimum sizes, or hardness transfer from arbitrary fixed-encoding circuit minimization. For example, importing a circuit lower bound that assumes a compact register would silently discard the extra encodings allowed by H(M).

## 6. What this does not resolve

The reference fixed-q unrestricted bound remains

Omega((m log m)^(1/3)) <= worst-case H(M) <= O(sqrt(m)).

This reverse theorem does not close it. Nor does it prove that its own cubic gate overhead is necessary. The behavior-capacity theorem in Paper 5, Technical Supplement, Unit 3 limits one counting strategy, not all possible reverse compilers.

Implementation: `code/reverse_bridge.py`. Exact comparisons: `code/run_tests.py`, `code/new_simulator.py`, and the reference exact simulator when invoked. Actual execution outcomes are recorded under `certificates/`, not assumed from this proof.
