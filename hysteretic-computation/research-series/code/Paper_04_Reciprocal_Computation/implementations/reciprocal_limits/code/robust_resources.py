#!/usr/bin/env python3



from fractions import Fraction as F
from pathlib import Path
from collections import defaultdict
import sys,json,itertools,random
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'code/vendor'))
from reference_checker import verify,Rejected

class Form:
    def __init__(self,c=0,d=None):self.c=F(c);self.d={k:F(v) for k,v in (d or {}).items() if v}
    def __sub__(self,o):
        o=o if isinstance(o,Form) else Form(o);d=dict(self.d)
        for k,v in o.d.items():d[k]=d.get(k,F(0))-v
        return Form(self.c-o.c,d)
    def value(self,theta):return self.c+sum(v*theta[k] for k,v in self.d.items())

def parameters(w):
    n=w['n'];theta={'D':F(w['span'])};theta.update({f'a{i}':F(v) for i,v in enumerate(w['biases'])});parents=[[] for _ in range(n)]
    for i,mask,v in w['terms']:
        assert mask>0 and mask&(mask-1)==0 and not mask&(1<<i),'pairwise only'
        j=mask.bit_length()-1;k=f'w{i},{j}';assert k not in theta;theta[k]=F(v);parents[i].append((j,k))
    return theta,parents

def trace_forms(problem,w):
    theta,parents=parameters(w);n=w['n'];rows=[];traces=[]
    def threshold(x,i,up):return Form(0,{f'a{i}':1,**({'D':1} if up else {}),**{k:1 for j,k in parents[i] if x>>j&1}})
    def positive(form,label):
        assert form.value(theta)>0,(label,form.value(theta));rows.append((form,label))
    def stable(x,h,label):
        for i in range(n):positive(h-threshold(x,i,False) if x>>i&1 else threshold(x,i,True)-h,f'{label}:bit{i}')
    for s,code in enumerate(w['encoding']):
        for command,levels in enumerate(problem['waveforms']):
            x=code;actions=[]
            for leg,(a,b) in enumerate(zip(levels,levels[1:])):
                a,b=F(a),F(b)
                if a==b:continue
                rising=a<b;h=Form(a);end=Form(b);stable(x,h,'start');path=[]
                for _ in range(n+1):
                    candidates=[(threshold(x,i,rising).value(theta),i) for i in range(n) if bool(x>>i&1)!=rising]
                    candidates.sort(reverse=not rising)
                    if not candidates or (candidates[0][0]>=b if rising else candidates[0][0]<=b):
                        stable(x,end,'endpoint');break
                    _,i=candidates[0];event=threshold(x,i,rising)
                    positive(event-h if rising else h-event,'inter-event gap')
                    positive(end-event if rising else event-end,'remaining leg')
                    for _,j in candidates[1:]:positive(threshold(x,j,rising)-event if rising else event-threshold(x,j,rising),'winner separation')
                    x^=1<<i;stable(x,event,'postevent');path.append(i);h=event
                else:raise AssertionError('too many flips')
                actions.append({'leg':leg,'up':rising,'bits':path})
            assert x==w['encoding'][problem['table'][s][command]]
            traces.append({'source':s,'command':command,'actions':actions})
    positive(Form(0,{'D':1}),'positive span')
    return theta,rows,traces

def radius(problem,w,kind='all_installed'):
    theta,rows,traces=trace_forms(problem,w);best=None
    for i,(g,label) in enumerate(rows):
        sens=sum(abs(c) for k,c in g.d.items() if kind=='all_installed' or k.startswith('a'))
        if not sens:continue
        r=g.value(theta)/sens
        if best is None or r<best[0]:best=(r,i,label,g)
    assert best is not None
    r,i,label,g=best;bad={k:theta[k]-(r if c>0 else -r) for k,c in g.d.items() if kind=='all_installed' or k.startswith('a')}
    return {'radius_supremum':str(r),'critical_constraint':i,'critical_label':label,'adverse_boundary_values':{k:str(v) for k,v in bad.items()},'constraints':len(rows),'traces':traces}

def materialize(w,theta):
    out={'n':w['n'],'encoding':list(w['encoding']),'span':str(theta['D']),'biases':[str(theta[f'a{i}']) for i in range(w['n'])],
         'terms':[[i,mask,str(theta[f'w{i},{mask.bit_length()-1}'])] for i,mask,_ in w['terms'] if theta[f'w{i},{mask.bit_length()-1}']!=0]}
    return out

def compress(problem,w):
    theta,parents=parameters(w);_,_,traces=trace_forms(problem,w);active={i for t in traces for a in t['actions'] for i in a['bits']};n=w['n'];k=max(map(len,parents),default=0)
    frozen=defaultdict(list)
    for j in range(n):
        if j not in active:frozen[tuple((x>>j)&1 for x in w['encoding'])].append(j)
    groups={profile:bits[:k+1] for profile,bits in frozen.items() if any(profile)}
    kept=sorted(active|{j for bits in groups.values() for j in bits});idx={j:i for i,j in enumerate(kept)}
    terms=[];mapping=[]
    for oldi in kept:
        used=set()
        for j,key in parents[oldi]:
            if j in active:r=j
            else:
                profile=tuple((x>>j)&1 for x in w['encoding'])
                if not any(profile):continue
                r=next(v for v in groups[profile] if v!=oldi and v not in used)
            assert r!=oldi and r not in used;used.add(r);terms.append([idx[oldi],1<<idx[r],str(theta[key])]);mapping.append([oldi,j,idx[oldi],idx[r]])
    out={'n':len(kept),'encoding':[sum(((x>>j)&1)<<idx[j] for j in kept) for x in w['encoding']],
         'span':w['span'],'biases':[w['biases'][j] for j in kept],'terms':terms}
    assert len(set(out['encoding']))==len(w['encoding']);replay=verify(problem,out)
    return out,{'old_n':n,'new_n':len(kept),'fan_in':k,'active_bits':sorted(active),'retained_original_bits':kept,'coefficient_mapping':mapping,'replay':replay}

def test():
    rng=random.Random(271128);samples=[]
    
    
    n=31;D=4;w={'n':n,'span':'4','biases':['-27/8']+['-2']*30,'encoding':[(1<<n)-2,(1<<n)-1],
               'terms':[[0,2,'1/8'],[0,4,'1/4']]}
    for i in range(1,n):
        js=[j for j in range(1,n) if j!=i][:2]
        w['terms']+= [[i,1<<js[0],'1/5'],[i,1<<js[1],'1/7']]
    problem={'table':[[1],[1]],'waveforms':[[0,2,0]]};v=verify(problem,w);small,compression=compress(problem,w)
    assert small['n']==4 and compression['fan_in']==2
    _,oldforms,_=trace_forms(problem,w);_,newforms,_=trace_forms(problem,small)
    old=radius(problem,w);new=radius(problem,small);assert F(new['radius_supremum'])>=F(old['radius_supremum'])
    for name,device in [('original',w),('compressed',small)]:
        theta,_=parameters(device);report=radius(problem,device);r=F(report['radius_supremum'])
        for j in range(120):
            perturbed={k:v+r*F(rng.randrange(-999,1000),1000) for k,v in theta.items()};verify(problem,materialize(device,perturbed))
        bad=theta|{k:F(v) for k,v in report['adverse_boundary_values'].items()}
        try:verify(problem,materialize(device,bad))
        except Rejected:pass
        else:raise AssertionError('critical boundary accepted')
        samples.append({'name':name,'radius':str(r),'random_exact_replays':120,'critical_boundary_rejected':True})
    
    out={'status':'PASS','compression':compression,'original_witness':w,'compressed_witness':small,'problem':problem,'uncertainty_checks':samples}
    (ROOT/'results/robust_compression_checks.json').write_text(json.dumps(out,indent=2));print(json.dumps({k:v for k,v in out.items() if k not in ['original_witness','compressed_witness','compression']},indent=2))
if __name__=='__main__':test()
