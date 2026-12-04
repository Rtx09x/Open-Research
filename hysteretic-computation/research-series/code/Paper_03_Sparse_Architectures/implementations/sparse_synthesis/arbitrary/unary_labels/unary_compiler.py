


from collections import deque


def layout(f):
    m = len(f)
    if not m or any(not isinstance(v, int) or not 0 <= v < m for v in f):
        raise ValueError("expected a nonempty list of target indices in 0..m-1")

    
    indegree = [0] * m
    for v in f:
        indegree[v] += 1
    leaves = deque(u for u in range(m) if indegree[u] == 0)
    while leaves:
        v = f[leaves.popleft()]
        indegree[v] -= 1
        if indegree[v] == 0:
            leaves.append(v)

    cycle_seen = set()
    roots = []
    for v in range(m):
        if indegree[v] == 0 or v in cycle_seen:
            continue
        roots.append(v)
        u = v
        while u not in cycle_seen:
            cycle_seen.add(u)
            u = f[u]

    roots_set = set(roots)
    children = [[] for _ in f]
    for u, v in enumerate(f):
        if u not in roots_set:
            children[v].append(u)

    order = []
    stack = list(roots)
    while stack:
        v = stack.pop()
        order.append(v)
        stack.extend(children[v])
    assert len(order) == m

    size = [1] * m
    heavy = [-1] * m
    exponent = [0] * m
    for v in reversed(order):
        size[v] += sum(size[u] for u in children[v])
        if children[v]:
            heavy[v] = max(children[v], key=size.__getitem__)
        light_mass = size[v] - (size[heavy[v]] if heavy[v] >= 0 else 0)
        align_weight = size[v] if v in roots_set else light_mass
        exponent[v] = align_weight.bit_length() - 1

    address = [0] * m
    last = -1
    stack = list(reversed(roots))
    while stack:
        v = stack.pop()
        unit = 1 << exponent[v]
        last = (last // unit + 1) * unit
        address[v] = last
        if heavy[v] >= 0:
            stack.append(heavy[v])
        stack.extend(u for u in reversed(children[v]) if u != heavy[v])
    return address, exponent


def compile_device(f):
    address, exponent = layout(f)
    k = max(1, max(address).bit_length())
    codes = [a ^ (a >> 1) for a in address]

    
    
    tags = []
    for u, v in enumerate(f):
        a = max(exponent[u], exponent[v])
        suffix = max(0, a-1)
        low = (1 << suffix)-1
        source = codes[u]
        target = codes[v]
        source_empty = (source & low) == 0
        assert source_empty or (target & low) == 0
        added = (target & ~source) & ~low
        removed = (source & ~target) & ~low
        tags.append((suffix, source_empty, added, removed))

    tag_ids = {values: i for i, values in enumerate(sorted(set(tags)))}
    tag_bits = (len(tag_ids)-1).bit_length()
    rising = 1 << (k + tag_bits)
    armed = rising << 1
    n = k + tag_bits + 2

    lower = {}
    rise_paths = []
    fall_paths = []
    rising_next = {}
    falling_next = {}

    def record(paths, successor, path, going_up):
        paths.append(path)
        for s, dest in zip(path, path[1:]+[None]):
            if s in successor and successor[s] != dest:
                raise AssertionError("a merged path has conflicting next states")
            successor[s] = dest
            if dest is None:
                continue
            bit = (s ^ dest).bit_length()-1
            edge = (min(s, dest), bit)
            level = -n-3+s.bit_count() if going_up else s.bit_count()
            if edge in lower and lower[edge] != level:
                raise AssertionError("a physical edge has inconsistent thresholds")
            lower[edge] = level

    def flip_mask(path, mask):
        while mask:
            single = mask & -mask
            path.append(path[-1] ^ single)
            mask ^= single

    for u, v in enumerate(f):
        source = codes[u]
        target = codes[v]
        tag = tag_ids[tags[u]] << k
        up = [source, source | rising]
        flip_mask(up, tag)
        up.append(up[-1] | armed)
        flip_mask(up, target & ~source)
        record(rise_paths, rising_next, up, True)

        down = [up[-1], up[-1] ^ rising]
        flip_mask(down, source & ~target)
        down.append(down[-1] ^ armed)
        flip_mask(down, tag)
        assert down[-1] == target
        record(fall_paths, falling_next, down, False)

    delta = 3*n+10
    return {"data_bits": k, "n": n, "delta": delta, "height": delta-2, "codes": codes,
            "lower": lower, "default_lower": -1, "rise": rise_paths, "fall": fall_paths,
            "tag_count": len(tag_ids)}
