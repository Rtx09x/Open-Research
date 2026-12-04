


from __future__ import annotations
from dataclasses import dataclass, replace
from collections import Counter
from copy import deepcopy
from fractions import Fraction as Q
from math import lcm
from open_ports import OpenCircuit, OpenDevice, compile_open, Feature

@dataclass(frozen=True)
class Link:
    source:int
    source_bit:int
    target:int
    target_channel:int

class Network:
    def __init__(self, modules:list[OpenDevice], links:list[Link]):
        if not modules:raise ValueError('At least one module required.')
        M=len(modules);incoming={};outfeatures=Counter()
        for a in links:
            if not (0<=a.source<M and 0<=a.target<M) or a.source==a.target:raise ValueError('Distinct valid modules required; self feedback belongs in state logic.')
            if not 0<=a.source_bit<modules[a.source].circuit.state_bits or not 0<=a.target_channel<modules[a.target].channels:
                raise ValueError('Invalid linked state bit or channel.')
            key=(a.target,a.target_channel)
            if key in incoming:raise ValueError('A physical input channel must have one designated source.')
            incoming[key]=a
            count=sum(f.channel==a.target_channel for f in modules[a.target].features)
            outfeatures[(a.source,a.source_bit)]+=count
        
        
        margins={}
        for (src,bit),degree in outfeatures.items():
            dev=modules[src].core;i=4*bit+2;mate=i+1
            margins[src,bit]=min(-(dev.a[i]+dev.W[i][mate]),dev.a[i]+dev.delta)
            if margins[src,bit]<=0:raise ValueError('Invalid source baseline margin.')
        rebuilt=[]
        for dst,d in enumerate(modules):
            scales=[]
            for f,e in zip(d.features,d.scales):
                a=incoming.get((dst,f.channel))
                if a:
                    e=min(e,margins[a.source,a.source_bit]/(16*outfeatures[a.source,a.source_bit]))
                scales.append(e)
            rebuilt.append(compile_open(d.circuit,d.features,scales))
        self.modules=rebuilt;self.links=links;self.incoming=incoming;self.margins=margins
        
        
        self.delta=max(d.core.delta for d in rebuilt)
        for d in rebuilt:
            shift=self.delta-d.core.delta
            d.core.delta=self.delta;d.core.peaks=[v+shift for v in d.core.peaks]
        self.offsets=[];N=0
        for d in rebuilt:self.offsets.append(N);N+=d.switches
        self.n=N;self.names=[];self.a=[];self.W=[];self.owner=[]
        self.external=[]
        for m,d in enumerate(rebuilt):
            off=self.offsets[m]
            self.names += [f'{m}:{s}' for s in d.core.names]
            self.a += d.core.a
            self.W += [{off+j:w for j,w in row.items()} for row in d.core.W]
            self.owner += [m]*d.switches
            self.external += [dict() for _ in d.core.names]
        for m,d in enumerate(rebuilt):
            off=self.offsets[m]
            for i,row in enumerate(d.B):
                for c,w in row.items():
                    link=incoming.get((m,c));ii=off+i
                    if link:
                        jj=self.offsets[link.source]+4*link.source_bit+2
                        self.W[ii][jj]=self.W[ii].get(jj,Q(0))+w
                        self.W[jj][ii]=self.W[jj].get(ii,Q(0))+w
                    else:self.external[ii][(m,c)]=w
        self.graph=[set() for _ in rebuilt]
        for a in links:self.graph[a.source].add(a.target);self.graph[a.target].add(a.source)
        self.certificate=[]
        for (src,bit),margin in margins.items():
            ii=self.offsets[src]+4*bit+2
            load=sum(abs(w) for j,w in self.W[ii].items() if self.owner[j]!=src)
            assert load<=margin/4
            self.certificate.append({'source':src,'bit':bit,'baseline_margin':str(margin),'absolute_link_load':str(load),'bound':str(margin/4)})
        for i,row in enumerate(self.W):
            assert all(self.W[j].get(i)==w for j,w in row.items())
    def canonical(self,states):
        if len(states)!=len(self.modules):raise ValueError('One state per module.')
        return sum(d.canonical(x)<<off for d,x,off in zip(self.modules,states,self.offsets))
    def split(self,mask):
        return [(mask>>off)&((1<<d.switches)-1) for off,d in zip(self.offsets,self.modules)]
    def feature_values(self,module,states,external):
        d=self.modules[module];vals=[]
        for c in range(d.channels):
            a=self.incoming.get((module,c))
            vals.append(Q((states[a.source]>>a.source_bit)&1) if a else Q(external.get((module,c),0)))
        return vals
    def next_states(self,states,active,external):
        out=list(states)
        for m,cmd in active.items():out[m]=self.modules[m].expected(states[m],self.feature_values(m,states,external),cmd)
        return out
    def schedule(self):
        colors=[]
        for m,ns in enumerate(self.graph):
            forbidden={colors[j] for j in ns if j<m};c=0
            while c in forbidden:c+=1
            colors.append(c)
        return [[i for i,c in enumerate(colors) if c==v] for v in range(max(colors)+1)]
    def report(self):
        return {'switches':self.n,'modules':len(self.modules),'local_clock_zones':len(self.modules),
                'all_internal_and_cross_couplings_reciprocal':True,'common_span':str(self.delta),
                'links':len(self.links),'cross_edges':sum(1 for i,row in enumerate(self.W) for j in row if i<j and self.owner[i]!=self.owner[j]),
                'greedy_schedule':self.schedule(),'load_certificates':self.certificate,
                'scope':'Independent linked modules may overlap; connected active modules are not certified.'}

class NetworkEngine:
    def __init__(self,net:Network):self.net=net
    def batch(self,mask,active:dict[int,int],external=None,record=False):


        net=self.net;external={} if external is None else external
        if not active:raise ValueError('At least one active clock.')
        for i,c in active.items():
            if not 0<=i<len(net.modules) or not 0<=c<len(net.modules[i].core.peaks):raise ValueError('Invalid local command.')
            if net.graph[i]&active.keys():raise ValueError('Active modules are linked: schedule outside the proved contract.')
        if any(not 0<=Q(v)<=1 for v in external.values()):raise ValueError('Inputs must be normalized to [0,1].')
        aa=[a+sum(w*Q(external.get(key,0)) for key,w in row.items()) for a,row in zip(net.a,net.external)]
        
        on=[bool(mask>>i&1) for i in range(net.n)]
        lower=[a+sum(w for j,w in row.items() if on[j]) for a,row in zip(aa,net.W)]
        peak={m:net.modules[m].core.peaks[c] for m,c in active.items()}
        phase=Q(0);events=0;ties=0;tr=[];gap=None
        def stable():
            nonlocal gap
            for i,L in enumerate(lower):
                h=peak.get(net.owner[i],0)*phase
                g=h-L if on[i] else L+net.delta-h
                if g<=0:raise AssertionError(('network stability',net.names[i],g,phase))
                gap=g if gap is None else min(gap,g)
        stable()
        for up,end in ((True,Q(1)),(False,Q(0))):
            for _ in range(2*net.n+1):
                candidates=[]
                for i,L in enumerate(lower):
                    m=net.owner[i]
                    if m in active and on[i]!=up:candidates.append(((L+(net.delta if up else 0))/peak[m],i))
                if not candidates:break
                f=min(x for x,_ in candidates) if up else max(x for x,_ in candidates)
                if f>end if up else f<end:break
                assert phase<f<end if up else end<f<phase
                winners=[i for x,i in candidates if x==f]
                if len({net.owner[i] for i in winners})!=len(winners):raise AssertionError('Same-module simultaneous events.')
                assert all(net.W[i].get(j,0)==0 for i in winners for j in winners)
                ties+=int(len(winners)>1);phase=f;sgn=1 if up else -1
                for i in winners:
                    on[i]=up;mask^=1<<i
                    for j,w in net.W[i].items():lower[j]+=sgn*w
                    events+=1
                    if record:tr.append((i,sgn,str(f)))
                stable()
            else:raise AssertionError('Excess events')
            phase=end;stable()
        return {'mask':mask,'events':events,'simultaneous_independent_event_groups':ties,'gap':str(gap),'trace':tr}
