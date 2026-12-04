"""Disjoint forced-cell certificate within the specified 55-odd-form library."""
from phase import setup,rref
B,o,e,qr,red=setup();n=len(e);rr,ps=rref(red,range(n),n);cnt=0
for z in range(1,8):
 for a in range(8):
  if (a&z).bit_count()%2:continue
  r=sum(1<<j for j,i in enumerate(e) if B[i]>>7==z and ((B[i]&3)|((B[i]>>3&1)<<2))==a)
  for row,p in zip(rr,ps):
   if r>>p&1:r^=row
  assert r==1<<n;cnt+=1
assert cnt==28;print('All 28 disjoint cells have odd parity in every completion.')
