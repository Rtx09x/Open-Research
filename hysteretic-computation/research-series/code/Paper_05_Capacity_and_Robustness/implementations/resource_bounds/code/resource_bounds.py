


from __future__ import annotations
from math import comb

def ceiling(m:int,q:int):
    if type(m) is not int or type(q) is not int or m<1 or q<1:raise ValueError('Positive integer m,q required')
    if m==1:return {'minimum_trivial':0,'new_ceiling':0,'old_ceiling':q+3+2*q+2}
    k=(m-1).bit_length();arr=[]
    for u in range(m.bit_length()):
        a=1<<u
        if a>m:continue
        b=(m+a-1)//a;base=4*k+a+b+2*q+2
        arr +=[(base+2*a*q*k,'column_bits',u),(base+2*m*k,'row_bits',u),(base+m*q,'entries',u)]
    n,mode,u=min(arr);old=m*q+3*m+2*q+2
    return {'m':m,'q':q,'bits':k,'new_ceiling':n,'old_ceiling':old,'combined_ceiling':min(n,old),
            'mode':mode,'split':u,'coupling_palette_cap':2*q+14,
            'meaning':'Sufficient universal size, not an exact instance minimum.'}

def counting_excludes_universality(n:int,m:int,q:int,palette:int|None=None)->bool:
    if min(n,m)<1 or q<2:raise ValueError('n,m>=1 and q>=2 required')
    S=n*(1<<n)+q+1;D=S*(S-1)//2
    lhs=pow(m,m*(q-1))
    if palette is None:
        P=n*(n+1)//2+q+1;rhs=(1<<n)*(P+1)*pow(D,P)
    else:
        if palette<0:raise ValueError('Palette cap must be nonnegative')
        P=n+palette+q+1;rhs=(1<<n)*pow(palette+1,n*(n-1)//2)*(P+1)*pow(D,P)
    return lhs>rhs

def worst_case_lower(m:int,q:int,palette:int|None=None):
    if m<2 or q<2:raise ValueError('m,q>=2 required')
    n=max((m-1).bit_length(),q)
    while counting_excludes_universality(n,m,q,palette):n+=1
    return n

def table_geometry_lower(table):


    from compact_reciprocal import validate
    t=validate(table);m=len(t[0]);q=len(t)
    if m==1:return 0
    changes=[]
    for i in range(m):
        prev=i;r=0
        for row in t:
            if row[i]!=prev:r+=1
            prev=row[i]
        changes.append(r)
    n=max((m-1).bit_length(),max(changes))
    while True:
        good=True
        for r in set(changes):
            needed=sum(v>=r for v in changes)
            capacity=sum(comb(n,w) for w in range(n-r+1))
            if needed>capacity:good=False;break
        if good:return n
        n+=1

if __name__=='__main__':
    import json
    print(json.dumps([dict(ceiling(m,2),worst_case_lower_full=worst_case_lower(m,2),
            worst_case_lower_18_strengths=worst_case_lower(m,2,18))
            for m in [16,64,256,1024,4096]],indent=2))
