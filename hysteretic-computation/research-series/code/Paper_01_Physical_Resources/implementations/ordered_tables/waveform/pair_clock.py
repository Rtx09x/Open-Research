


from fractions import Fraction as F


def compile_machine(levels, sizes, up, down):
    levels = list(map(F, levels))
    widths = [b-a for a,b in zip(levels,levels[1:])]
    if len(levels)!=len(sizes) or not levels or any(m<1 for m in sizes):
        raise ValueError("provide a nonempty state group for every level")
    if len(up)!=len(widths) or len(down)!=len(widths) or any(w<=0 for w in widths):
        raise ValueError("levels must increase and maps must be specified in every band")
    for k,(u,d) in enumerate(zip(up,down)):
        if (len(u)!=sizes[k] or len(d)!=sizes[k+1] or
                any(v not in range(sizes[k+1]) for v in u) or
                any(v not in range(sizes[k]) for v in d)):
            raise ValueError("invalid adjacent-level transition")
    data = sum(sizes)
    n = data+10*len(widths)
    span = 10*(1+levels[-1]-levels[0])
    eps = min(widths,default=F(1))/(5000*(data+1))
    groups=[]
    first=0
    for m in sizes:
        groups.append(list(range(first,first+m)))
        first+=m
    bias=[F(0)]*n
    wires=[{} for _ in range(n)]

    def wire(i,j,v):
        assert i!=j
        wires[i][j]=wires[i].get(j,F(0))+v
        if wires[i][j]==0:
            del wires[i][j]

    
    windows=[(50,96,49,4),(74,78,46,45),(86,90,42,41),
             (53,54,35,32),(56,57,20,16)]
    for k,w in enumerate(widths):
        for a,(uo,uc,do,dc) in enumerate(windows):
            r=data+10*k+2*a
            s=r+1
            lo=levels[k]
            bias[r]=lo+w*uo/100
            wire(r,s,lo+w*do/100+span-bias[r])
            bias[s]=lo+w*dc/100+span
            wire(s,r,lo+w*uc/100-bias[s])

    for k,group in enumerate(groups):
        for local,i in enumerate(group):
            bias[i]=span/2+levels[0]+eps*F(local+1,2*(data+1))
            for band,w in enumerate(widths):
                pilot=data+10*band
                wire(i,pilot,w/2)
                wire(i,pilot+1,w/2)
            lower_indegree=0
            if k>0:
                for src,dst in enumerate(up[k-1]):
                    if dst==local:
                        wire(i,groups[k-1][src],-eps)
                        lower_indegree+=1
            if k<len(widths):
                for src,dst in enumerate(down[k]):
                    if dst==local:
                        wire(i,groups[k+1][src],-eps)

            def gate(band,slot,c,offset=0):
                r=data+10*band+2*slot
                amplitude=-span/2+widths[band]*(F(c,100)-F(1,2))+offset
                wire(i,r,amplitude)
                wire(i,r+1,-amplitude)
            if k>0:
                gate(k-1,1,78)        
                gate(k-1,4,82)        
            if k<len(widths):
                gate(k,2,88)          
                gate(k,3,68,-eps*lower_indegree)  

    def encode(k,j):
        state=set().union(*groups[:k]) if k else set()
        state.add(groups[k][j])
        state.update(range(data,data+10*k))
        return frozenset(state)
    return span,bias,wires,[[encode(k,j) for j in range(m)] for k,m in enumerate(sizes)]
