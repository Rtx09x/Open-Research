



from fractions import Fraction as F
from math import lcm


def integerize(d):
    values = [d['span'], *d['heights']]
    for bias, deps in d['rows']:
        values.append(bias)
        values.extend(w for _, w in deps)
    factor = lcm(*(F(v).denominator for v in values))
    result = dict(d)
    result['rows'] = [(int(F(b)*factor), [(j, int(F(w)*factor)) for j,w in deps]) for b,deps in d['rows']]
    result['span'] = int(F(d['span'])*factor)
    result['heights'] = [int(F(h)*factor) for h in d['heights']]
    result['scale'] = d.get('scale', 1)*factor
    return result


def replay(d, record=False):
    rows=d['rows']; n=len(rows); D=d['span']; bits=[1<<i for i in range(n)]
    margin=None;events=0;traces=[];occupancy=0
    def mark(gap, where):
        nonlocal margin
        if gap<=0: raise ValueError((where, gap))
        margin=gap if margin is None else min(margin,gap)
    def values(x):
        return [b+sum(w for j,w in deps if x&bits[j]) for b,deps in rows]
    def stable(x,h,where):
        for j,lo in enumerate(values(x)):
            mark(h-lo if x&bits[j] else lo+D-h,(where,j))
    for i,x0 in enumerate(d['codes']):
        for s,H in enumerate(d['heights']):
            x=x0;h=0;trace=[];stable(x,h,'baseline');occupancy=max(occupancy,x.bit_count())
            for sign,end in [(1,H),(-1,0)]:
                for _ in range(n+1):
                    low=values(x)
                    cs=[(v+D if sign==1 else v,j) for j,v in enumerate(low) if bool(x&bits[j])==(sign<0)]
                    cs.sort(reverse=sign<0)
                    if not cs or sign*(cs[0][0]-end)>=0: break
                    at,j=cs[0];mark(sign*(at-h),'strict event chronology')
                    if len(cs)>1:mark(sign*(cs[1][0]-at),'unique winner')
                    old=x;x^=bits[j];h=at;events+=1;stable(x,h,'post-event')
                    occupancy=max(occupancy,x.bit_count())
                    if record: trace.append([sign,j,old,at,x])
                else:raise ValueError('too many aligned events')
                h=end;stable(x,h,'endpoint')
            if x!=d['codes'][d['table'][i][s]]:raise ValueError(('wrong target',i,s,x))
            if record:traces.append({'source':i,'command':s,'trace':trace})
    return {'pulses':len(d['codes'])*len(d['heights']),'events':events,'minimum_margin':str(F(margin,d['scale'])) if margin is not None else 'none','maximum_occupancy':occupancy,'traces':traces if record else None}


def export_witness(d):
    scale=d['scale']
    return {'problem':{'table':d['table'],'waveforms':[['0',str(F(H,scale)),'0'] for H in d['heights']]},'witness':{'n':len(d['rows']),'span':str(F(d['span'],scale)),'encoding':d['codes'],'biases':[str(F(b,scale)) for b,_ in d['rows']],'terms':[[i,1<<p,str(F(w,scale))] for i,(_,cs) in enumerate(d['rows']) for p,w in cs]},'meta':{'compiler':d['mode'],'incoming_cap':d['max_incoming']}}
