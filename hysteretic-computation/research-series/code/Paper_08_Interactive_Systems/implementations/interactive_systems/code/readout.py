


from copy import deepcopy
from fractions import Fraction as Q
from math import lcm
from open_ports import OpenDevice

class HeldReadout:
    def __init__(self,core:OpenDevice,bits):
        bits=tuple(bits)
        if len(set(bits))!=len(bits) or any(not 0<=b<core.circuit.state_bits for b in bits):raise ValueError('Distinct valid output state bits required.')
        self.core=core;self.bits=bits;self.nc=core.switches
        d=core.core
        vals=d.a+[d.delta]+d.peaks+[w for row in d.W for w in row.values()]+[w for row in core.B for w in row.values()]
        D=lcm(*(v.denominator for v in vals))
        
        
        self.gamma=Q(1,D);self.J=self.gamma/16
        self.a=list(d.a)+[-self.J/2]*len(bits)
        self.W=deepcopy(d.W)+[{} for _ in bits]
        self.deltas=[d.delta]*self.nc+[self.J]*len(bits)
        for j,b in enumerate(bits):
            out=self.nc+j
            for i,w in ((4*b,self.J),(4*b+2,-self.J)):
                assert out not in self.W[i]
                self.W[i][out]=w;self.W[out][i]=w
        self.n=len(self.a)
    def canonical(self,state):
        return self.core.canonical(state)+sum(((state>>b)&1)<<(self.nc+j) for j,b in enumerate(self.bits))
    def value(self,mask):return (mask>>self.nc)&((1<<len(self.bits))-1)
    def report(self):return {'core_switches':self.nc,'readout_switches':len(self.bits),'total_switches':self.n,
                              'new_reciprocal_edges':2*len(self.bits),'coupling':str(self.J),'output_span':str(self.J),
                              'nominal_core_guard_lower_bound':str(self.gamma),
                              'allowable_output_threshold_load_strictly_less_than':str(self.J/4),
                              'scope':'Held binary inputs; heterogeneous-span zero-drive output bank; output settling allowed.'}
    def pulse(self,mask,values,command=0,loads=None,record=False):
        vals=tuple(map(Q,values));self.core.input_word(vals)
        if any(v not in (0,1) for v in vals):raise ValueError('This certified readout bound is for held binary channels.')
        loads=[Q(0)]*len(self.bits) if loads is None else list(map(Q,loads))
        if len(loads)!=len(self.bits) or any(abs(v)>=self.J/4 for v in loads):raise ValueError('Readout load violates certified limit.')
        aa=[a+sum(w*vals[c] for c,w in row.items()) for a,row in zip(self.core.core.a,self.core.B)]
        aa += [a+load for a,load in zip(self.a[self.nc:],loads)]
        allv=aa+self.deltas+self.core.core.peaks+[w for row in self.W for w in row.values()]
        den=lcm(*(v.denominator for v in allv));bias=[int(v*den) for v in aa];delta=[int(v*den) for v in self.deltas]
        W=[[(j,int(w*den)) for j,w in row.items()] for row in self.W]
        peak=int(self.core.core.peaks[command]*den);on=[bool(mask>>i&1) for i in range(self.n)]
        lower=[a+sum(w for j,w in row if on[j]) for a,row in zip(bias,W)]
        h=0;events=0;readout_events=0;trace=[];history=[self.value(mask)];mingap=None
        def stable():
            nonlocal mingap
            for i,L in enumerate(lower):
                hi=h if i<self.nc else 0
                margin=hi-L if on[i] else L+delta[i]-hi
                if margin<=0:raise AssertionError(('readout stability',i,margin,h))
                mingap=margin if mingap is None else min(mingap,margin)
        def flip(i,kind):
            nonlocal mask,events,readout_events
            sign=-1 if on[i] else 1;on[i]=not on[i];mask^=1<<i
            for j,w in W[i]:lower[j]+=sign*w
            events+=1;readout_events+=int(i>=self.nc)
            if record:trace.append((i,sign,str(Q(h,den)),kind))
            if i>=self.nc:history.append(self.value(mask))
        stable()
        for up,end in ((True,peak),(False,0)):
            for _ in range(self.nc+1):
                candidates=[(lower[i]+(delta[i] if up else 0),i) for i in range(self.nc) if on[i]!=up]
                if not candidates:break
                f,i=min(candidates) if up else max(candidates)
                if f>end if up else f<end:break
                assert h<f<end if up else end<f<h
                assert sum(v==f for v,_ in candidates)==1
                h=f;flip(i,'core')
                
                
                
                unstable=[j for j in range(self.nc,self.n) if (lower[j]>=0 if on[j] else lower[j]+delta[j]<=0)]
                for j in unstable:flip(j,'output_settle')
                stable()
            else:raise AssertionError('Excess primary events')
            h=end;stable()
        return {'mask':mask,'events':events,'core_events':events-readout_events,'readout_events':readout_events,
                'output_history':history,'trace':trace,'gap':str(Q(mingap,den))}
