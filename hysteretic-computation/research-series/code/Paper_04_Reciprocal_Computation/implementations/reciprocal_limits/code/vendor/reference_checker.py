


from fractions import Fraction

class Rejected(ValueError):
    pass

def verify(problem, witness):
    n = witness['n']
    if type(n) is not int or n < 0:
        raise Rejected('invalid physical size')
    delta = Fraction(witness['span'])
    if delta <= 0:
        raise Rejected('nonpositive span')
    codes = witness['encoding']
    table = problem['table']
    waves = [[Fraction(h) for h in w] for w in problem['waveforms']]
    m, q = len(codes), len(waves)
    if not m or not q or len(table) != m:
        raise Rejected('inconsistent task dimensions')
    if len(set(codes)) != m or any(type(x) is not int or not 0 <= x < 1 << n for x in codes):
        raise Rejected('invalid or noninjective state encoding')
    if any(len(row) != q or any(type(v) is not int or not 0 <= v < m for v in row) for row in table):
        raise Rejected('invalid transition table')
    if any(len(w) < 1 or w[0] != w[-1] or w[0] != waves[0][0] for w in waves):
        raise Rejected('waveforms must return to a common baseline')
    biases = list(map(Fraction, witness['biases']))
    if len(biases) != n:
        raise Rejected('invalid bias vector')
    terms = [[] for _ in range(n)]
    for i, mask, value in witness.get('terms', []):
        if type(i) is not int or not 0 <= i < n or type(mask) is not int or not 0 < mask < 1 << n or mask & (1 << i):
            raise Rejected('invalid interaction monomial')
        terms[i].append((mask, Fraction(value)))
    margin = delta
    events = 0
    paths = []
    def positive(value, label):
        nonlocal margin
        if value <= 0:
            raise Rejected(label)
        margin = min(margin, value)
    def lower(word, i):
        return biases[i] + sum((v for mask,v in terms[i] if word & mask == mask), Fraction(0))
    def stability(word, field):
        for i in range(n):
            value = lower(word,i)
            positive(field - value if word & (1 << i) else value + delta - field, 'unstable or marginal configuration')
    for source, code in enumerate(codes):
        for command, wave in enumerate(waves):
            word = code
            trace = []
            stability(word,wave[0])
            for leg,(start,end) in enumerate(zip(wave,wave[1:])):
                field = start
                stability(word,field)
                if start == end:
                    continue
                up = start < end
                direction = 1 if up else -1
                for _ in range(n+1):
                    choices = [(lower(word,i) + (delta if up else 0), i) for i in range(n) if bool(word & (1 << i)) != up]
                    choices.sort(reverse=not up)
                    if not choices or direction * (choices[0][0] - end) >= 0:
                        stability(word,end)
                        break
                    at, bit = choices[0]
                    positive(direction * (at-field),'event does not advance field')
                    positive(direction * (end-at),'noninterior event')
                    for other,_ in choices[1:]:
                        positive(direction * (other-at),'nonunique next event')
                    before = word
                    word ^= 1 << bit
                    field = at
                    stability(word,field)
                    events += 1
                    trace.append([leg,bit,before,str(at),word])
                else:
                    raise Rejected('aligned event bound exceeded')
            if word != codes[table[source][command]]:
                raise Rejected('incorrect logical endpoint')
            paths.append({'source':source,'command':command,'events':trace})
    return {'status':'PASS','states':m,'commands':q,'pulses_replayed':m*q,
            'events_replayed':events,'minimum_strict_margin':str(margin)}
