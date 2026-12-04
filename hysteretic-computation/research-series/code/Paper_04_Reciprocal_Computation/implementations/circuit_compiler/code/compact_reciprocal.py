


from __future__ import annotations
from dataclasses import dataclass
from fractions import Fraction as Q
from typing import Sequence
import json
from pathlib import Path

@dataclass
class Device:
    table: tuple[tuple[int, ...], ...]
    names: list[str]
    a: list[Q]
    W: list[dict[int, Q]]
    delta: Q
    peaks: list[Q]
    codes: list[int]
    meta: dict


def validate(table: Sequence[Sequence[int]]) -> tuple[tuple[int, ...], ...]:
    t=tuple(tuple(r) for r in table)
    if not t or not t[0]:
        raise ValueError('A nonempty command-major table is required.')
    m=len(t[0])
    if any(len(r)!=m or any(type(v) is not int or not 0<=v<m for v in r) for r in t):
        raise ValueError('Each row must have m integer destinations in range(m).')
    return t


def candidates(table: tuple[tuple[int,...],...], u: int, mode: str):
    m=len(table[0]); q=len(table); k=(m-1).bit_length(); aa=1<<u; bb=(m+aa-1)//aa
    if mode=='column_bits':
        out=[]
        
        for a in range(aa):
            for s in range(q):
                for bit in range(k):
                    for value in (0,1):
                        bs=tuple(b for b in range(bb) if a+aa*b<m and (table[s][a+aa*b]>>bit)&1==value)
                        if bs:
                            out.append(((a,),bs,((bit,value),),(s,)))
        return out,q*k,k
    if mode=='row_bits':
        out=[]
        
        for i in range(m):
            for bit in range(k):
                for value in (0,1):
                    commands=tuple(s for s in range(q) if (table[s][i]>>bit)&1==value)
                    out.append(((i%aa,),(i//aa,),((bit,value),),commands))
        return out,2*k,k
    if mode=='entries':
        out=[]
        for i in range(m):
            for s in range(q):
                targets=tuple((bit,(table[s][i]>>bit)&1) for bit in range(k))
                out.append(((i%aa,),(i//aa,),targets,(s,)))
        return out,q,1
    raise ValueError('mode must be column_bits, row_bits, or entries')


def layouts(table):
    table=validate(table); m=len(table[0]); q=len(table)
    if m==1:
        return [{'u':0,'mode':'trivial','switches':0,'candidates':0}]
    k=(m-1).bit_length(); ans=[]
    for u in range(m.bit_length()):
        aa=1<<u
        if aa>m: continue
        bb=(m+aa-1)//aa
        for mode in ('column_bits','row_bits','entries'):
            gs,c,l=candidates(table,u,mode)
            ans.append({'u':u,'mode':mode,'switches':4*k+aa+bb+len(gs)+2*q+2,
                        'candidates':len(gs),'active_candidates':c,'retained_candidates':l,
                        'source_a':aa,'source_b':bb})
    return sorted(ans,key=lambda x:(x['switches'],x['u'],x['mode']))


def compile_machine(table, u: int|None=None, mode: str|None=None) -> Device:
    table=validate(table); m=len(table[0]); q=len(table)
    if m==1:
        return Device(table,[],[],[],Q(1),[Q(s+2) for s in range(q)],[0],{'m':1,'q':q,'k':0,'mode':'trivial'})
    k=(m-1).bit_length()
    if u is None or mode is None:
        choices=[x for x in layouts(table) if (u is None or x['u']==u) and (mode is None or x['mode']==mode)]
        if not choices: raise ValueError('No valid layout for the supplied choices.')
        selected=choices[0];u=selected['u'];mode=selected['mode']
    if not isinstance(u,int) or u<0 or (1<<u)>m:raise ValueError('Invalid source split.')
    aa=1<<u;bb=(m+aa-1)//aa
    gs,c,l=candidates(table,u,mode);R=len(gs)
    names=[f'D{b}.{v}.{z}' for b in range(k) for v in (0,1) for z in (0,1)]
    FA=[len(names)+a for a in range(aa)];names +=[f'FA{a}' for a in range(aa)]
    FB=[len(names)+b for b in range(bb)];names +=[f'FB{b}' for b in range(bb)]
    GI=list(range(len(names),len(names)+R));names +=[f'G{r}' for r in range(R)]
    C0=len(names);C1=C0+1;names+=['C0','C1']
    PP=[];QQ=[]
    for s in range(q):PP.append(len(names));QQ.append(len(names)+1);names +=[f'P{s}',f'Q{s}']
    n=len(names);a=[Q(0)]*n;W=[{} for _ in range(n)]
    def edge(i,j,value):
        if i==j:raise ValueError('Self edge')
        value=Q(value)
        if value:
            if j in W[i]: raise AssertionError(('duplicate edge',names[i],names[j]))
            W[i][j]=value;W[j][i]=value
    D=lambda b,v,z:4*b+2*v+z
    d=Q(1,4*(2*k+1));rho=[Q(r+1,4*(R+1)) for r in range(R)]
    LD=20*c+50;LC=40*k+60;LM=100*c+10
    B=1000*(k+q+c+1);RC=Q(B,4)
    p=[Q(B+4*(s+1)) for s in range(q)];t=[z+1 for z in p]
    beta=[Q(2*s+1,4*q+4) for s in range(q)];alpha=[Q(2*s+2,4*q+4) for s in range(q)]
    T=[55*c-49*l]+[0]*(q-1)
    RP=[p[s]-beta[s]-100*c for s in range(q)]
    RQ=[t[s]-alpha[s]-T[s]+100*c for s in range(q)]
    lock=t[-1]+100+k
    for b in range(k):
        for v in (0,1):
            j=2*b+v;eta=(2*j+1)*d
            a[D(b,v,0)]=-10+eta;a[D(b,v,1)]=LD-10+eta+d
            edge(D(b,v,0),D(b,v,1),-LD)
            for z in (0,1):edge(C0,D(b,v,z),20)
    for group,inds,nbits,offset,shift in [(0,FA,u,0,Q(0)),(1,FB,k-u,u,Q(1,4))]:
        for idx,node in enumerate(inds):
            a[node]=-20+shift
            for b in range(nbits):edge(node,D(b+offset,(idx>>b)&1,0),-1)
            for previous in inds[:idx]:edge(node,previous,lock)
            edge(C1,node,RC)
            for s in range(q):edge(PP[s],node,RP[s]/2);edge(QQ[s],node,RQ[s]/2)
    weights=[]
    for r,(sa,sb,targets,commands) in enumerate(gs):
        node=GI[r];a[node]=-5+rho[r]
        for i in range(aa):
            if i not in sa:edge(node,FA[i],lock)
        for i in range(bb):
            if i not in sb:edge(node,FB[i],lock)
        for b,v in targets:
            edge(node,D(b,v,0),20);edge(node,D(b,v,1),-20)
        active=[int(s in commands) for s in range(q)]
        w=[55-49*active[0]]+[49*(active[s-1]-active[s]) for s in range(1,q)]
        weights.append(w)
        for s in range(q):edge(node,PP[s],100);edge(node,QQ[s],w[s]-100)
    a[C0]=2-40*k;a[C1]=LC+3;edge(C0,C1,-LC)
    for s in range(q):a[PP[s]]=beta[s];a[QQ[s]]=LM+alpha[s];edge(PP[s],QQ[s],-LM)
    
    L=max(abs(a[i])+sum(abs(v) for v in W[i].values()) for i in range(n))
    delta=4*L+4
    peaks=[delta+z+Q(1,2) for z in t]
    codes=[sum((1<<D(b,(i>>b)&1,0))+(1<<D(b,(i>>b)&1,1)) for b in range(k)) for i in range(m)]
    meta={'m':m,'q':q,'k':k,'u':u,'mode':mode,'source_a':aa,'source_b':bb,'R':R,
          'c':c,'l':l,'d':d,'rho':rho,'LD':LD,'LC':LC,'LM':LM,'B':B,'RC':RC,'p':p,'t':t,
          'beta':beta,'alpha':alpha,'T':T,'RP':RP,'RQ':RQ,'lock':lock,'L':L,
          'FA':FA,'FB':FB,'GI':GI,'C0':C0,'C1':C1,'PP':PP,'QQ':QQ,'candidate_specs':gs,'weights':weights}
    return Device(table,names,a,W,delta,peaks,codes,meta)


def save(device: Device,path):
    def enc(x):
        if isinstance(x,Q):return str(x)
        if isinstance(x,dict):return {str(k):enc(v) for k,v in x.items()}
        if isinstance(x,(list,tuple)):return [enc(v) for v in x]
        return x
    d={'table':device.table,'names':device.names,'a':device.a,'W':device.W,
       'delta':device.delta,'peaks':device.peaks,'codes':device.codes,'meta':device.meta}
    Path(path).write_text(json.dumps(enc(d),indent=2)+'\n')

if __name__=='__main__':
    import argparse
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('table');p.add_argument('output');
    p.add_argument('--mode',choices=['column_bits','row_bits','entries']);p.add_argument('--split',type=int)
    args=p.parse_args();tab=json.loads(Path(args.table).read_text());dev=compile_machine(tab,args.split,args.mode)
    save(dev,args.output)
    print(json.dumps({'switches':len(dev.names),'mode':dev.meta['mode'],'split':dev.meta.get('u'),'output':args.output}))
