
from fractions import Fraction as Q
from math import lcm

class ExactDevice:
    def __init__(self,dev):
        self.dev=dev;self.n=len(dev.a);self.scale=1
        for v in dev.a+[dev.delta]+dev.peaks+[w for row in dev.W for w in row.values()]:self.scale=lcm(self.scale,Q(v).denominator)
        self.a=[int(Q(v)*self.scale) for v in dev.a];self.delta=int(Q(dev.delta)*self.scale)
        self.peaks=[int(Q(v)*self.scale) for v in dev.peaks]
        assert self.delta>0 and all(H>0 for H in self.peaks)
        self.columns=[[] for _ in range(self.n)]
        for i,row in enumerate(dev.W):
            for j,v in row.items():
                assert i!=j and 0<=j<self.n
                self.columns[j].append((i,int(Q(v)*self.scale)))
    def pulse(self,mask,command,record=False):
        n=self.n;assert 0<=mask<(1<<n);H=self.peaks[command];d=self.delta
        ell=self.a[:]
        for j in range(n):
            if (mask>>j)&1:
                for i,w in self.columns[j]:ell[i]+=w
        gap=None;trace=[];events=0;occupancy=mask.bit_count()
        def positive(v):
            nonlocal gap
            assert v>0,'Non-strict or unstable guard'
            gap=v if gap is None else min(gap,v)
        def stable(field,ignore=None):
            for i in range(n):
                if i!=ignore:positive(field-ell[i] if (mask>>i)&1 else ell[i]+d-field)
        stable(0)
        for direction,endpoint,start in [(1,H,0),(-1,0,H)]:
            current=start;count=0
            while True:
                candidates=[(ell[i]+(d if direction==1 else 0),i) for i in range(n) if ((mask>>i)&1)==(direction==-1)]
                if not candidates:break
                value=(min if direction==1 else max)(v for v,i in candidates)
                if direction*(endpoint-value)<=0:break
                choices=[i for v,i in candidates if v==value];assert len(choices)==1,'Simultaneous event'
                i=choices[0];positive(direction*(value-current));positive(direction*(endpoint-value));stable(value,i)
                mask=mask|(1<<i) if direction==1 else mask&~(1<<i)
                for j,w in self.columns[i]:ell[j]+=direction*w
                stable(value);current=value;events+=1;count+=1;assert count<=n
                occupancy=max(occupancy,mask.bit_count())
                if record:trace.append((i,direction,value))
            stable(endpoint)
        return {'mask':mask,'events':events,'trace':trace,'gap':str(Q(gap,self.scale)),'max_occupancy':occupancy}
