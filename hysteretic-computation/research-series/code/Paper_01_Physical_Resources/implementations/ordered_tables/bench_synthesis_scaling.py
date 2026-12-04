#!/usr/bin/env python3


import argparse
import itertools
import json
import math
from pathlib import Path
import platform
import signal
import subprocess
import sys
import time
from types import SimpleNamespace

sys.path.insert(0, str(Path(__file__).resolve().parent / "arbitrary"))
import order_search


class Cutoff(Exception):
    pass


def interrupted(_signal, _frame):
    raise Cutoff()


def case(n, m, negative, bound):
    identity = list(range(m))
    advance = [(i + 1) % m for i in range(m)]
    rows = (advance, identity) if negative else (identity, advance)
    table = [list(pair) for pair in zip(*rows)]
    counts = dict(encodings=0, row_schedules=0, dag_fits=0)
    actual_rows = order_search.rows_for_source
    actual_ordinals = order_search.ordinals
    actual_iter = order_search.itertools

    def permutations(items, size=None):
        for result in itertools.permutations(items, size):
            if isinstance(items, range):
                counts["encodings"] += 1
            yield result

    def row_schedules(*args, **kwargs):
        for row in actual_rows(*args, **kwargs):
            counts["row_schedules"] += 1
            yield row

    def ordinals(*args, **kwargs):
        counts["dag_fits"] += 1
        return actual_ordinals(*args, **kwargs)

    order_search.itertools = SimpleNamespace(
        permutations=permutations,
        combinations_with_replacement=itertools.combinations_with_replacement,
        product=itertools.product,
    )
    order_search.rows_for_source = row_schedules
    order_search.ordinals = ordinals

    signal.signal(signal.SIGALRM, interrupted)
    signal.setitimer(signal.ITIMER_REAL, bound)
    start = time.perf_counter()
    try:
        witness = order_search.find(n, table, 1, 1, strict=True, common_span=True)
        if witness:
            assert order_search.simulate(witness)
            outcome = "feasible, integer replay"
        else:
            outcome = "infeasible, complete search"
        assert (witness is not None) != negative
    except Cutoff:
        outcome = "timeout, no oracle verdict"
    finally:
        signal.setitimer(signal.ITIMER_REAL, 0)
        order_search.itertools = actual_iter
        order_search.rows_for_source = actual_rows
        order_search.ordinals = actual_ordinals

    return dict(n=n, m=m, q=2, caps=[1, 1], arm="advance then hold" if negative else "hold then advance",
                outcome=outcome, seconds=round(time.perf_counter()-start, 5),
                raw_injections=math.perm(1 << n, m), **counts)


def waveform_case(m, negative, bound):
    here = Path(__file__).resolve().parent
    sys.path.insert(0, str(here / "waveform"))
    from waveform_oracle import solve
    from replay import replay

    filename = "counter_reset_5_n4.json" if m == 5 else f"hysteretic_counter_reset_{m}.json"
    archived = json.loads((here / "witnesses" / filename).read_text())
    replay(archived)
    n = archived["n"]
    limit = n-int(negative)
    h1,h2 = archived["parameters"][-2:]
    caps = [max(len(row[0][0])+len(row[1][0]), len(row[0][1]), len(row[1][1]))
            for row in archived["paths"]]
    signal.signal(signal.SIGALRM, interrupted)
    signal.setitimer(signal.ITIMER_REAL, bound)
    start = time.perf_counter()
    try:
        result = solve([[0,h1,0],[0,h2,0]], archived["table"], switches=limit,
                       flips=max(caps), degree=1, optimize=True)
        if negative:
            assert result["status"] == "infeasible within requested caps", result
        else:
            assert result["status"] == "feasible" and result["minimum_switches"] == n, result
    except Cutoff:
        result = {"status": "timeout, no oracle verdict"}
    finally:
        signal.setitimer(signal.ITIMER_REAL, 0)
    summary = {key: result[key] for key in ("status","minimum_switches","linear_systems",
              "exact_eliminations","trace_order_pruned","symmetry_pruned") if key in result}
    return dict(family="fixed-drive advance/reset", positive_control=filename, n_cap=limit,
                m=m, q=2, leg_cap=max(caps), peaks=[h1,h2],
                seconds=round(time.perf_counter()-start,5), **summary)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seconds", type=float, default=8)
    parser.add_argument("--child", nargs=3, type=int, metavar=("N", "M", "NEGATIVE"))
    parser.add_argument("--waveform-child", nargs=2, type=int, metavar=("M", "NEGATIVE"))
    parser.add_argument("--families", nargs="+", default=["cube", "states"],
                        choices=("cube", "states", "waveform"))
    args = parser.parse_args()
    if not (0 < args.seconds <= 14):
        parser.error("per-instance cutoff must be in (0,14]")
    if args.child:
        print(json.dumps(case(*args.child, args.seconds)))
        return
    if args.waveform_child:
        print(json.dumps(waveform_case(*args.waveform_child, args.seconds)))
        return
    print(json.dumps(dict(platform=platform.platform(), python=platform.python_version(),
                          serial=True, seconds_per_instance=args.seconds)), flush=True)
    families = {
        "cube": [(n, 3) for n in (3, 4, 5, 6)],
        "states": [(5, m) for m in (3, 4, 5, 6)],
    }
    seen = set()

    def run_child(child, info):
        try:
            result = subprocess.run(child, capture_output=True, text=True, check=True,
                                    timeout=args.seconds+0.75)
            print(result.stdout.strip(), flush=True)
        except subprocess.TimeoutExpired:
            print(json.dumps(dict(info, outcome="supervisor timeout, no oracle verdict")),
                  flush=True)

    for family in args.families:
        if family == "waveform":
            for m in (3,4,5,6):
                for negative in (0,1):
                    child = [sys.executable, str(Path(__file__).resolve()), "--waveform-child",
                             str(m), str(negative), "--seconds", str(args.seconds)]
                    run_child(child, dict(m=m, q=2, negative=bool(negative), family=family))
            continue
        for n,m in families[family]:
            for negative in (0, 1):
                key = (n,m,negative)
                if key in seen:
                    continue
                seen.add(key)
                child = [sys.executable, str(Path(__file__).resolve()), "--child",
                         str(n), str(m), str(negative), "--seconds", str(args.seconds)]
                run_child(child, dict(n=n, m=m, q=2, negative=bool(negative)))


if __name__ == "__main__":
    main()
