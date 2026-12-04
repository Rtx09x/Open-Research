



def bits(mask):
    while mask:
        bit = mask & -mask
        yield bit
        mask ^= bit

def trace_constraints(start, legs, paths, n):
    full = (1 << n)-1
    rows = []
    winners = []
    state = start

    def threshold(state, bit, upper):
        return state & ~bit, bit.bit_length()-1, upper

    def stable(state, point):
        for bit in bits(state):
            rows.append((threshold(state, bit, False), point))
        for bit in bits(full ^ state):
            rows.append((point, threshold(state, bit, True)))

    for (first, last), path in zip(legs, paths):
        rising = first < last
        previous = first
        stable(state, first)
        for bit in path:
            level = threshold(state, bit, rising)
            chosen = (state, rising)
            winners.append((chosen, bit))
            if rising:
                rows.extend(((previous, level), (level, last)))
                for competitor in bits((full ^ state) ^ bit):
                    rows.append((level, threshold(state, competitor, True)))
            else:
                rows.extend(((level, previous), (last, level)))
                for competitor in bits(state ^ bit):
                    rows.append((threshold(state, competitor, False), level))
            state ^= bit
            stable(state, level)
            previous = level
        stable(state, last)
    return rows, winners
