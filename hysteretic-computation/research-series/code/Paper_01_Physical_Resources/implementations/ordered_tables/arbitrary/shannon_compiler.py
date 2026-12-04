
from itertools import product
from random import Random

from fanin3_compiler import compile_circuit, verify


def lookup(table):
    m, q = len(table), len(table[0])
    if m < 2 or q < 2 or any(len(row) != q or any(not 0 <= y < m for y in row)
                             for row in table):
        raise ValueError("requires at least two states and two commands, with valid outputs")
    gates = []
    seen = {}
    def make(kind, parents):
        parents = tuple(sorted(set(parents)))
        if len(parents) == 1:
            return parents[0]
        key = (kind, parents)
        if key not in seen:
            name = ('gate', len(gates))
            gates.append((name, kind, parents))
            seen[key] = name
        return seen[key]

    zero = make('or', ())
    def either(x, y):
        if x == zero:
            return y
        if y == zero:
            return x
        return make('or', (x, y))

    def both(x, y):
        return zero if x == zero or y == zero else make('and', (x, y))

    def union(items):
        level = list(items)
        if not level:
            return zero
        while len(level) > 1:
            paired = [either(x, y) for x, y in zip(level[::2], level[1::2])]
            level = paired + (level[-1:] if len(level) % 2 else [])
        return level[0]

    source = [('I', i) for i in range(m)]
    stages = [both(('M',s), ('N',s+1)) for s in range(q-1)] + [('M',q-1)]
    true = union(source)

    def dual_binary(onehot):
        depth = (len(onehot)-1).bit_length()
        layer = onehot + [zero] * ((1 << depth)-len(onehot))
        rails = []
        while len(layer) > 1:
            rails.append((union(layer[::2]), union(layer[1::2])))
            layer = [either(x, y) for x, y in zip(layer[::2], layer[1::2])]
        return rails

    def minterms(rails):
        previous = [true]
        for low, high in rails:
            previous = ([both(p, low) for p in previous] +
                        [both(p, high) for p in previous])
        return previous

    source_bits = dual_binary(source)
    inputs = source_bits + dual_binary(stages)
    width = len(inputs)
    u = (width//2).bit_length()-1
    low_terms, high_terms = minterms(inputs[:u]), minterms(inputs[u:])
    
    subsets = [zero]
    for term in low_terms:
        subsets += [either(f, term) for f in subsets]

    output_bits = len(source_bits)
    low_count = len(low_terms)
    accumulator = [[[], []] for _ in range(output_bits)]
    source_mask = (1 << output_bits)-1
    for h, high in enumerate(high_terms):
        truth = [0] * output_bits
        for low in range(low_count):
            address = h * low_count + low
            row, stage = address & source_mask, address >> output_bits
            value = table[row][stage] if row < m and stage < q else 0
            for bit in range(output_bits):
                if value & (1 << bit):
                    truth[bit] |= 1 << low
        all_low = (1 << low_count)-1
        for bit, mask in enumerate(truth):
            for value, wanted in enumerate((all_low ^ mask, mask)):
                accumulator[bit][value].append(both(high, subsets[wanted]))
    outputs = minterms([(union(low), union(high)) for low, high in accumulator])[:m]
    return gates, outputs


def check_logic(table, gates, outputs):
    for i, row in enumerate(table):
        for s, target in enumerate(row):
            state = {('I', j):i == j for j in range(len(table))}
            state.update({('M',j): j <= s for j in range(len(row))})
            state.update({('N',j): j > s for j in range(1, len(row))})
            for name, kind, parents in gates:
                assert len(parents) <= 2
                state[name] = (all(state[x] for x in parents) if kind == 'and' else
                               any(state[x] for x in parents))
            assert [j for j,g in enumerate(outputs) if state[g]] == [target]


def controls():
    tables = [[list(flat[:2]), list(flat[2:])] for flat in product(range(2), repeat=4)]
    rng = Random(271126)
    for m, q in ((2,7),(3,3),(3,9),(4,4),(7,2),(3,19),(8,5),(4,32)):
        tables.append([[rng.randrange(m) for _ in range(q)] for _ in range(m)])
    logical = events = 0
    for table in tables:
        m, q = len(table), len(table[0])
        gates, outputs = lookup(table)
        check_logic(table, gates, outputs)
        logical += m*q
        if m*q <= 28:
            device = compile_circuit(m, q, gates, outputs)
            assert all(len(couplings) <= 3 for _,couplings in device[3])
            events += verify(table, lambda _:device)
    print(f"{len(tables)} tables, {logical} decoder checks, {events} exact physical pulse replays")


if __name__ == '__main__':
    controls()
