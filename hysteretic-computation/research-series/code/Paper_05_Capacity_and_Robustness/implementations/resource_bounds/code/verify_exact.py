
from __future__ import annotations
from fractions import Fraction as Q
from math import lcm
import json
from pathlib import Path

class ExactDevice:
    def __init__(self,dev):
        if hasattr(dev,'names'):
            names=dev.names;a=dev.a;W=dev.W;delta=dev.delta;peaks=dev.peaks;codes=dev.codes;table=dev.table
        else:
            names=dev['names'];a=[Q(v) for v in dev['a']];W=[{int(j):Q(v) for j,v in row.items()} for row in dev['W']]
            delta=Q(dev['delta']);peaks=[Q(v) for v in dev['peaks']];codes=dev['codes'];table=dev['table']
        self.names=names;self.n=len(a);self.codes=codes;self.table=table
        for i,row in enumerate(W):
            if i in row:raise ValueError('Self interaction')
            for j,w in row.items():
                if W[j].get(i,0)!=w:raise ValueError('Nonreciprocal interaction')
        values=list(a)+[delta]+list(peaks)+[v for row in W for v in row.values()]
        scale=1
        for v in values:scale=lcm(scale,Q(v).denominator)
        self.scale=scale;self.a=[int(v*scale) for v in a]
        self.W=[{j:int(v*scale) for j,v in row.items()} for row in W]
        self.delta=int(delta*scale);self.peaks=[int(v*scale) for v in peaks]

    def pulse(self,mask,command,record=False):
        n=self.n;D=self.delta;h=0;events=[];steps=0;maxocc=mask.bit_count();gap=None
        lower=[self.a[i]+sum(w for j,w in row.items() if mask>>j&1) for i,row in enumerate(self.W)]
        def positive(x,where):
            nonlocal gap
            if x<=0:raise AssertionError((where,'gap',x,'field',h,'mask',mask,'last',events[-4:]))
            if gap is None or x<gap:gap=x
        def stable(where):
            for i,L in enumerate(lower):positive(h-L if mask>>i&1 else L+D-h,(where,self.names[i]))
        stable('baseline')
        for up,end in [(True,self.peaks[command]),(False,0)]:
            while True:
                eligible=[(lower[i]+(D if up else 0),i) for i in range(n) if bool(mask>>i&1)!=up]
                if not eligible:break
                field,i=(min(eligible) if up else max(eligible))
                if (field>end if up else field<end):break
                positive(field-h if up else h-field,('order',self.names[i]))
                positive(end-field if up else field-end,('interior',self.names[i]))
                for f,j in eligible:
                    if j!=i:positive(f-field if up else field-f,('winner',self.names[i],self.names[j]))
                mask^=1<<i;h=field;sign=1 if up else -1;steps+=1
                for j,w in self.W[i].items():lower[j]+=sign*w
                if record:events.append((i,sign,field))
                maxocc=max(maxocc,mask.bit_count())
                stable('landing')
                if steps>2*n:raise AssertionError('Too many flips for aligned strict model')
            h=end;stable('endpoint')
        return {'mask':mask,'events':steps,'trace':events,'gap':str(Q(gap,self.scale)) if gap is not None else None,'max_occupancy':maxocc}

    def check_all(self):
        count=events=0;gap=None;maxocc=0
        for i,x in enumerate(self.codes):
            for s,row in enumerate(self.table):
                r=self.pulse(x,s)
                if r['mask']!=self.codes[row[i]]:raise AssertionError(('wrong destination',i,s,r['mask'],self.codes[row[i]]))
                count+=1;events+=r['events'];maxocc=max(maxocc,r['max_occupancy'])
                if r['gap'] is not None:
                    g=Q(r['gap']);gap=g if gap is None else min(gap,g)
        return {'pulses':count,'events':events,'minimum_gap':str(gap),'max_occupancy':maxocc,'switches':self.n}

if __name__=='__main__':
    import sys
    d=json.loads(Path(sys.argv[1]).read_text());print(json.dumps(ExactDevice(d).check_all(),indent=2))
