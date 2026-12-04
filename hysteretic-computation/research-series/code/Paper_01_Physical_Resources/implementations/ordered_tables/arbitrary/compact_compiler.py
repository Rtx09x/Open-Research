


from itertools import product
import json
import random
from pathlib import Path


def active(mask):
    while mask:
        lowbit=mask & -mask
        yield lowbit.bit_length()-1
        mask ^= lowbit


def compile_table(table):
    m=len(table)
    q=len(table[0])
    if m<2 or q<1 or any(len(row)!=q or any(v not in range(m) for v in row) for row in table):
        raise ValueError("provide at least two states and one ordered command")
    k=(m-1).bit_length()
    separator=2*k; first=2*k+1
    n=2*k+q+1
    
    span=8*(n+2)
    heights=[2*(k+s+2)+1 for s in range(1,q+1)]
    default_lower=-1
    thresholds={}
    added=set(); removed=set()
    def assign(edge,level,up):
        if edge in thresholds and thresholds[edge]!=level:
            raise AssertionError("inconsistent edge assignment")
        (added if up else removed).add(edge)
        thresholds[edge]=level
    
    scale=n+1
    span*=scale
    heights=[h*scale for h in heights]
    default_lower*=scale
    for i,row in enumerate(table):
        base_up=[first]+[k+j for j in active(i)]+[separator]
        base_up.extend(j for j in range(k) if not (i>>j)&1)
        for s,target in enumerate(row,1):
            state=i
            up=base_up+list(range(first+1,first+s))
            for step,j in enumerate(up,1):
                assert not state & (1<<j)
                assign((state,j),2*(step+1)*scale-span,True)
                state |= 1<<j
            
            down=[first]+[j for j in range(k) if not (target>>j)&1]+[separator]
            aux=(state>>k)<<k
            aux &= ~((1<<first)|(1<<separator))
            down.extend(active(aux))
            for j in down:
                assert state & (1<<j)
                old=state
                state ^= 1<<j
                assign((state,j),scale+old.bit_count(),False)
            assert state==target
    if added & removed:
        raise AssertionError("a cube edge was selected in both directions")
    return n,span,heights,default_lower,thresholds


def replay(table,result):
    n,span,heights,default,thresholds=result
    def level(mask,j,up):
        return thresholds.get((mask & ~(1<<j),j),default)+(span if up else 0)
    def stable(mask,h):
        return all(level(mask,j,False)<h if mask>>j&1 else level(mask,j,True)>h for j in range(n))
    m=len(table); k=(m-1).bit_length()
    for source,row in enumerate(table):
        assert stable(source,0)
        for s,(target,h) in enumerate(zip(row,heights),1):
            state=source; u=d=0; field=0
            while True:
                pool=sorted((level(state,j,True),j) for j in range(n) if not state>>j&1)
                if not pool or pool[0][0]>h:break
                val,j=pool[0]
                assert field<val<h and (len(pool)==1 or val<pool[1][0])
                state |= 1<<j; field=val;u+=1
                assert stable(state,field)
            assert stable(state,h)
            field=h
            while True:
                pool=sorted(((level(state,j,False),j) for j in active(state)),reverse=True)
                if not pool or pool[0][0]<0:break
                val,j=pool[0]
                assert 0<val<field and (len(pool)==1 or val>pool[1][0])
                state ^= 1<<j;field=val;d+=1
                assert stable(state,field)
            assert state==target and stable(state,0)
            assert u==k+s+1 and d==u+source.bit_count()-target.bit_count()


def main():
    tested=0
    for m,q in ((2,1),(2,2),(2,3),(3,1),(4,1)):
        for values in product(range(m),repeat=m*q):
            table=[values[i*q:(i+1)*q] for i in range(m)]
            replay(table,compile_table(table))
            tested+=1
    rng=random.Random(20261127)
    for m,q,times in ((3,3,32),(5,8,8),(17,5,3),(64,4,1),(1000,2,1),(2,64,1)):
        for _ in range(times):
            table=[[rng.randrange(m) for _ in range(q)] for _ in range(m)]
            replay(table,compile_table(table))
            tested+=1
    report={'integer_simulations_passed':tested,'largest_state_test':1000,'largest_alphabet_test':64}
    Path(__file__).with_name('compact_compiler_checks.json').write_text(json.dumps(report,indent=2)+'\n')
    print(report)


if __name__=='__main__':
    main()
