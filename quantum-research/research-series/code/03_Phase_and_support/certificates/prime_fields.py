"""Replay the prime tags in the Dicke-ladder and alternating-grid theorems."""

from math import comb, isqrt, prod


def sieve(limit):
    prime = bytearray([1]) * (limit + 1)
    prime[:2] = bytes(2)
    for p in range(2, isqrt(limit) + 1):
        if prime[p]:
            prime[p*p::p] = bytes((limit - p*p) // p + 1)
    return prime


def odd_valuation(integer, p):
    parity = 0
    while integer % p == 0:
        parity ^= 1
        integer //= p
    return parity


def check_shifts():
    prime = sieve(90)
    count = 0
    for n in range(5, 91):
        for shift in range(1, min(9, n) + 1):
            weights = [prod(range(w + 1, w + shift + 1)) *
                       prod(range(n - w - shift + 1, n - w + 1))
                       for w in range(n - shift + 1)]
            for p in range((n + shift) // 2 + 1, n + 1):
                if not prime[p] or p == 2:
                    continue
                tagged = {w for w, weight in enumerate(weights) if odd_valuation(weight, p)}
                crossing = {w for w in range(len(weights))
                            if w < p <= w + shift or w < n - p + 1 <= w + shift}
                assert tagged == crossing and len(tagged) <= 2 * shift
                count += 1
    print(f'{count} prime and shift combinations agree with the two cuts.')


def block_result(t, g, verify_physical=False):
    m = 2 * t + 1
    n = m * g
    prime = sieve(n)
    tagged = {}
    for p in range(g * (t + 1) + 1, n + 1):
        if prime[p]:
            tagged.setdefault((p - 1) // g, p)
    if verify_physical:
        rows = [comb(m, i) for i in range(m + 1)]
        blocks = [prod(range(g * i + 1, g * (i + 1) + 1)) for i in range(m)]
        square_weights = [rows[i] * rows[i+1] * blocks[i] * blocks[2*t-i]
                          for i in range(m)]
        for i, p in tagged.items():
            active = {w for w, value in enumerate(square_weights) if odd_valuation(value, p)}
            assert active == {i, 2 * t - i}
    counts = [sum(i % 2 == parity for i in tagged) for parity in range(2)]
    k = (2 * t - g + 3) // 2
    exponent = sum(count - count // k for count in counts)
    return counts, k, exponent


if __name__ == '__main__':
    check_shifts()
    for t in range(2, 17):
        for g in range(t + 1, 2 * t):
            block_result(t, g, verify_physical=True)
    counts, k, exponent = block_result(1000, 1829)
    assert (counts, k, exponent) == ([500, 500], 87, 990)
    print(f'At 1,000 errors the tag counts are {counts}, k={k}, degree >= 2^{exponent}.')
