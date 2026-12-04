


from fractions import Fraction as F
from pathlib import Path
import json
ROOT=Path(__file__).resolve().parent.parent


def add(*vectors):return tuple(sum(v[j] for v in vectors) for j in range(len(vectors[0])))
def mul(c,v):return tuple(F(c)*x for x in v)
def sub(a,b):return add(a,mul(-1,b))
def vec(*x):return tuple(map(F,x))


def guard_rows(bias,W,span,H,source,paths):
    n=len(bias);zero=mul(0,H);state=source;rows=[];events=[]
    def lo(i):return add(bias[i],*(W[i][j] for j in range(n) if state>>j&1))
    def stable(h,where):
        for i in range(n):rows.append((where+':'+str(i),sub(h,lo(i)) if state>>i&1 else sub(add(lo(i),span),h)))
    for sign,start,end,path in [(1,zero,H,paths[0]),(-1,H,zero,paths[1])]:
        h=start;stable(h,'start')
        for i in path:
            assert bool(state>>i&1)==(sign<0)
            level=add(lo(i),span) if sign>0 else lo(i)
            rows.append(('chronology',mul(sign,sub(level,h))))
            rows.append(('interior event',mul(sign,sub(end,level))))
            for j in range(n):
                if j!=i and bool(state>>j&1)==(sign<0):
                    candidate=add(lo(j),span) if sign>0 else lo(j)
                    rows.append(('unique winner',mul(sign,sub(candidate,level))))
            state^=1<<i;h=level;stable(h,'landing');events.append((sign,i,level))
        stable(end,'endpoint')
    return rows,events,state


def make_matrix(n,zero,edges):
    W=[[zero]*n for _ in range(n)]
    for i,j,w in edges:
        assert i!=j and W[i][j]==zero
        W[i][j]=W[j][i]=w
    return W


def general_unary():
    
    d=vec(1,0,0);D=vec(2,1,0);H=vec(10,1,1);zero=vec(0,0,0)
    P=add(H,mul(20,d));b=add(mul(4,H),mul(61,d))
    E=[(0,1,mul(-10,d)),(2,3,mul(-10,d))]
    E += [(i,j,P) for i in (0,1) for j in (2,3)]
    E += [(4,0,add(mul(-2,H),mul(-23,d))),(4,1,add(mul(-2,H),mul(-37,d))),
          (4,2,add(mul(-2,H),mul(-35,d))),(4,3,add(mul(-2,H),mul(-24,d)))]
    W=make_matrix(5,zero,E)
    rows,events,final=guard_rows([d,d,d,d,b],W,D,H,3,[[4,2,3],[0,1,4]])
    expected=[add(D,d),add(D,mul(6,d)),add(D,mul(7,d)),mul(8,d),mul(4,d),mul(2,d)]
    assert [h for sign,i,h in events]==expected and final==12
    
    rows += [('outside data throughout',add(H,D,mul(41,d))),
             ('other nonfixed tag while selected tag on',add(mul(4,H),D,mul(70,d))),
             ('other fixed tag while selected tag on',add(mul(8,H),D,mul(129,d))),
             ('initial tag choice separation',d),
             ('next tag after helper erasure',sub(D,d))]
    K=add(mul(9,H),mul(128,d));Q=add(mul(5,H),mul(69,d))
    fixedb=add(mul(2,Q),d)
    fw=make_matrix(3,zero,[(0,1,mul(-10,d)),(0,2,mul(-1,Q)),(1,2,mul(-1,Q))])
    more,ev,fin=guard_rows([d,d,fixedb],fw,D,H,3,[[2],[2]])
    assert [h for sign,i,h in ev]==[add(D,d),d] and fin==3
    rows += [('fixed '+name,v) for name,v in more]
    assert all(v[0]>=1 and all(x>=0 for x in v[1:]) for name,v in rows)
    return {'basis':['d>0','Delta-2d>=0','H-Delta-8d>=0'],'margin':'at least d','guard_count':len(rows),'rows':[{'guard':name,'coefficients':list(map(str,v))} for name,v in rows]}


def acyclic():
    
    
    H=vec(1,0,0,0);R=vec(0,1,0,0);S=vec(0,0,1,0);T=vec(0,0,0,1);zero=vec(0,0,0,0)
    D=add(H,S);ai=add(mul(-1,H),mul(-1,R))
    C=add(mul(F(3,8),H),mul(-2,D));aj=add(ai,C)
    P=add(mul(-1,aj),D,mul(4,H),T)
    u=mul(F(1,4),H);v=mul(F(3,4),H);d0=mul(F(1,2),H);e=mul(F(1,8),H)
    si=sub(sub(d0,ai),P);ti=sub(sub(sub(v,D),aj),P);bi=sub(sub(u,D),si)
    assert add(bi,ti)==e
    W=make_matrix(3,zero,[(0,1,P),(0,2,si),(1,2,ti)])
    rows,events,final=guard_rows([ai,aj,bi],W,D,H,1,[[2,1],[0,2]])
    assert [h for sign,i,h in events]==[u,v,d0,e] and final==2
    rows += [('outside data off',add(mul(2,D),mul(3,H))),
             ('unselected tags with selected tag',add(mul(2,D),H)),
             ('initial incoming tag off',sub(add(D,e),H)),
             ('initial unrelated tag off',add(D,mul(F(11,4),H))),
             ('next outgoing tag after reset',sub(u,e)),
             ('occupied fixed point',H)]
    assert all(v[0]>=F(1,8) and all(x>=0 for x in v[1:]) for name,v in rows)
    return {'basis':['H>0','-a_source-H>=0','Delta-H>=0','P+a_target-Delta-4H>=0'],'margin':'at least H/8','guard_count':len(rows),'rows':[{'guard':name,'coefficients':list(map(str,v))} for name,v in rows]}

if __name__=='__main__':
    result={'status':'PASS','arithmetic':'exact rational coefficient algebra; no solver or finite-parameter sampling','general_unary':general_unary(),'acyclic':acyclic()}
    (ROOT/'results/symbolic_guards.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({'status':result['status'],'arithmetic':result['arithmetic'],'unary_guards':result['general_unary']['guard_count'],'acyclic_guards':result['acyclic']['guard_count']},indent=2))
