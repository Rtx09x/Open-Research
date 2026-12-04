"""Compute inner logical filtrations and the full weighted outer normalizer."""
from itertools import product
from math import comb
from collections import Counter
import sympy as s
P=[s.eye(2),s.Matrix([[0,1],[1,0]]),s.diag(1,-1),s.Matrix([[0,-s.I],[s.I,0]])]

def costs(n,words):
 c={0:0}
 for k in range(1,n+1):
  rows=[]
  for a,b in product(range(k+1),repeat=2):
   H=s.Matrix(2,2,lambda u,v:sum(comb(n-k,l)*s.conjugate(words[u][a+l])*words[v][b+l] for l in range(n-k+1)));rows.append([(X*H).trace().expand() for X in P])
  A=s.Matrix(rows);r=A.rank()
  for j in range(4):
   if j not in c and A.col_join(s.eye(4)[j,:]).rank()==r:c[j]=k
  assert r==len(c)
  if r==4:break
 return [c[i] for i in range(4)]

def check():
 a=costs(4,[[1/s.sqrt(2),0,0,0,1/s.sqrt(2)],[0,0,1/s.sqrt(6),0,0]]);b=costs(7,[[s.Integer(v)/s.sqrt(30) for v in w] for w in [[3,0,0,0,0,1,0,0],[0,0,1,0,0,0,0,-3]]]);assert a==[0,2,2,3] and b==[0,3,3,3]
 gs=[tuple('IXZY'.index(c) for c in u) for u in ['XZZXI','IXZZX','XIXZZ','ZXIXZ']];st={(0,)*5}
 for g in gs:st|={tuple(x^y for x,y in zip(v,g)) for v in st}
 assert len(st)==16;w=[a,[0,3,2,2],[0,3,2,2],a,b];hist=Counter()
 for p in product(range(4),repeat=5):
  if p in st or any(sum(bool(x and y and x!=y) for x,y in zip(p,g))%2 for g in gs):continue
  hist[sum(u[j] for u,j in zip(w,p))]+=1
 assert hist=={7:24,9:6,11:6,13:12};print('Weighted normalizer:',dict(sorted(hist.items())))
if __name__=='__main__':check()
