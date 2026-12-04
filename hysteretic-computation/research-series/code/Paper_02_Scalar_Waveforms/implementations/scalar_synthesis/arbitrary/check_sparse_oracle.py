
import itertools
import json
import random
from pathlib import Path

from order_search import find, simulate
from sparse_oracle import find_with_budgets, frontier, homogeneous_witness, solve


def check_coefficients(w):
    n = w["n"]
    for state, bit, low, high in w["thresholds"]:
        level = w["biases"][bit]
        for target, mask, a in w["interactions"]:
            assert mask and not (mask & (1 << target))
            if target == bit and (state & mask) == mask:
                level += a
        assert (level, level + w["span"]) == (low, high)
    return simulate(w)


def run():
    randomizer = random.Random(410725)
    linear_cases = 0
    for dimension in range(4):
        grid = list(itertools.product(range(-6, 7), repeat=dimension))
        for _ in range(48):
            rows = [tuple(randomizer.choice((-1, 0, 1)) for _ in range(dimension))
                    for _ in range(randomizer.randrange(9))]
            w = homogeneous_witness(rows, dimension)
            
            
            
            expected = any(all(sum(a*b for a,b in zip(row, point)) > 0
                               for row in rows) for point in grid)
            assert (w is not None) == expected
            linear_cases += 1
    tables = 0
    for q in (1, 2):
        for digits in itertools.product(range(2), repeat=2*q):
            table = [digits[:q], digits[q:]]
            for n in (1, 2):
                for strict in (True, False):
                    expected = find(n, table, n, n, strict)
                    result = find_with_budgets(n, table, n, n-1, None, strict)
                    assert (expected is None) == (result is None)
                    if result is not None:
                        assert check_coefficients(result)
                    tables += 1
    swap = [[1], [0]]
    for strict in (True, False):
        assert solve(swap, switches=2, strict=strict)["status"].startswith("infeasible")
        positive = solve(swap, switches=3, flips=2, degree=1, term_cap=3, strict=strict)
        assert positive["minimum_switches"] == 3
        assert check_coefficients(positive["witness"])
        assert solve(swap, switches=3, flips=2, degree=1, term_cap=2,
                     strict=strict)["status"].startswith("infeasible")
    assert solve(swap, parents=0)["status"].startswith("infeasible")
    for wiring in (1, 2, 3):
        w = solve(swap, switches=3, flips=2, term_cap=3, parents=wiring)["witness"]
        assert check_coefficients(w)
        for bit in range(w["n"]):
            used = 0
            for target, mask, coefficient in w["interactions"]:
                if target == bit and coefficient:
                    used |= mask
            assert used.bit_count() <= wiring
    assert frontier([[1],[1]], parents=0)["resources"] == [[1,1,0,0]]
    tradeoffs = frontier(swap, switches=3)
    assert tradeoffs["resources"] == [[3, 2, 1, 3]] and not tradeoffs["complete"]
    assert all(check_coefficients(w) for w in tradeoffs["witnesses"])
    empty = frontier([[0, 0]])
    assert empty["complete"] and empty["resources"] == [[0, 0, 0, 0]]
    assert solve([[0],[1]], flips=0, degree=0, term_cap=0)["minimum_switches"] == 1
    assert solve([[1],[1]], flips=0, degree=0, term_cap=0)["status"].startswith("infeasible")
    report = dict(exact_linear_controls=linear_cases, full_table_equivalence_controls=tables,
                  swap_frontier_through_three=tradeoffs["resources"], bounded_input_tests=5, passed=True)
    Path(__file__).with_name("sparse_oracle_checks.json").write_text(json.dumps(report, indent=2)+"\n")
    print(json.dumps(report))


if __name__ == "__main__":
    run()
