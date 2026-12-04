


from __future__ import annotations
from dataclasses import dataclass
from itertools import combinations


def submasks_within(mask: int, radius: int):
    bits = [j for j in range(mask.bit_length()) if mask >> j & 1]
    for h in range(min(radius,len(bits))+1):
        for cc in combinations(bits,h):
            yield mask ^ sum(1<<j for j in cc)


def shadow(kernel: set[int], a: int) -> set[int]:
    return {s for c in kernel for s in submasks_within(c,a)}


def validate_kernel(n: int, target: int, kernel: set[int], b: int) -> None:
    assert 0 <= target < (1<<n) and target in kernel
    assert b >= 0
    for c in kernel:
        assert 0 <= c < (1<<n) and c & target == target
        assert (c ^ target).bit_count() <= b
        if c != target:
            assert any(c ^ (1<<j) in kernel for j in range(n)
                       if c>>j&1 and not(target>>j&1))


@dataclass
class Device:
    n: int
    target: int
    a: int
    b: int
    kernel: set[int]
    encoded: set[int]
    
    levels: dict[tuple[int,int],int]
    span: int = 8
    peak: int = 6
    default: int = 7

    def upper(self, bit: int, state: int) -> int:
        return self.levels.get((bit,state & ~(1<<bit)),self.default)


def compile_reset(n: int, target: int, kernel: set[int], a: int, b: int) -> Device:
    assert a >= 0
    validate_kernel(n,target,kernel,b)
    distances: dict[int,int] = {}
    for c in sorted(kernel):
        for s in submasks_within(c,a):
            dist=(c^s).bit_count()
            distances[s]=min(distances.get(s,n+1),dist)
    levels: dict[tuple[int,int],int]={}
    def assign(bit,context,value):
        key=(bit,context)
        assert key not in levels or levels[key]==value
        levels[key]=value
    for s,dist in sorted(distances.items()):
        if s in kernel:
            continue
        choices=[j for j in range(n) if not(s>>j&1)
                 and distances.get(s | (1<<j))==dist-1]
        assert choices
        assign(choices[0],s,4)
    for c in sorted(kernel):
        if c==target:
            continue
        j=next(j for j in range(n) if c>>j&1 and not(target>>j&1)
               and c^(1<<j) in kernel)
        assign(j,c^(1<<j),10)
    return Device(n,target,a,b,set(kernel),set(distances)-kernel|{target},levels)


def simulate(d: Device, source: int) -> tuple[int,int,int]:
    x=source
    assert all((0>d.upper(j,x)-d.span) if x>>j&1 else (0<d.upper(j,x))
               for j in range(d.n))
    counts=[0,0]
    for leg in (0,1):
        h=0 if leg==0 else d.peak
        limit=d.peak if leg==0 else 0
        transitions=0
        while True:
            unstable=[]
            for j in range(d.n):
                up=d.upper(j,x)
                if x>>j&1:
                    if h<=up-d.span: unstable.append((j,1))
                elif h>=up:
                    unstable.append((j,0))
            if unstable:
                j,direction=min(unstable)
                assert direction==leg, ('reverse event',source,x,h,leg,j)
                x^=1<<j; counts[leg]+=1; transitions+=1
                assert transitions<=2*d.n+2
                continue
            candidates=[]
            for j in range(d.n):
                up=d.upper(j,x)
                if leg==0 and not(x>>j&1) and h<up<=limit:
                    candidates.append(up)
                if leg==1 and x>>j&1 and limit<=up-d.span<h:
                    candidates.append(up-d.span)
            if not candidates:
                break
            h=min(candidates) if leg==0 else max(candidates)
    assert counts[0]<=d.a and counts[1]<=d.b
    return x,*counts


def verify_device(d: Device) -> dict:
    max_up=max_down=0
    for s in sorted(d.encoded):
        end,up,down=simulate(d,s)
        assert end==d.target,(s,end,d.target)
        max_up=max(max_up,up);max_down=max(max_down,down)
    return dict(n=d.n,a=d.a,b=d.b,target=d.target,kernel_size=len(d.kernel),
                capacity=len(d.encoded),tested_states=len(d.encoded),
                max_up=max_up,max_down=max_down,status='PASS')
