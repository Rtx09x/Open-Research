#!/usr/bin/env python3



from fractions import Fraction as F
from itertools import combinations, product
from pathlib import Path
import json,random,sys
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'code/vendor'))
from reference_checker import verify
from robust_resources import trace_forms, parameters, radius

def potential(x,a,W,D,h):
 n=len(a);S=[[ (W[i][j]+W[j][i])/2 for j in range(n)] for i in range(n)];A=[[W[i][j]-S[i][j] for j in range(n)] for i in range(n)]
 return sum((a[i]+D/2-h+sum(A[i])/2)*((x>>i)&1) for i in range(n))+sum(S[i][j]*((x>>i)&1)*((x>>j)&1) for i in range(n) for j in range(i+1,n))

def potential_tests():
 rng=random.Random(99117);enabled=0;boundary=0
 for trial in range(160):
  n=2+trial%4;D=F(rng.randrange(1,20),7);lo=F(-3,5);hi=lo+F(rng.randrange(1,20),11);mid=(lo+hi)/2
  a=[F(rng.randrange(-25,25),13) for i in range(n)];W=[[F(0) if i==j else F(rng.randrange(-20,20),17) for j in range(n)] for i in range(n)]
  asym=max(sum(abs(W[i][j]-W[j][i])/2 for j in range(n)) for i in range(n));bound=(hi-lo-D+asym)/2
  for x in range(1<<n):
   for i in range(n):
    xi=1 if not (x>>i&1) else -1;l=a[i]+sum(W[i][j]*((x>>j)&1) for j in range(n));trigger=l+(D if xi==1 else 0)
    h=trigger+xi*F(rng.randrange(0,6),19)
    if not lo<=h<=hi:continue
    delta=potential(x^(1<<i),a,W,D,mid)-potential(x,a,W,D,mid)
    assert delta<=bound;(enabled:=enabled+1)
    if hi-lo+asym<=D:assert delta<=0;boundary+=1
 
 families=[]
 d=json.loads((ROOT/'results/reciprocal_toggle_family.json').read_text());P=list(map(F,d['strict_reference']));W=[[F(0)]*4 for _ in range(4)]
 for k,(i,j) in enumerate(combinations(range(4),2)):W[i][j]=W[j][i]=P[4+k]
 families.append((d['encoding'],d['paths'],P[:4],W,F(1)))
 d=json.loads((ROOT/'results/reciprocal_degree_two_check.json').read_text());w=d['reference_witness'];W=[[F(0)]*5 for _ in range(5)]
 for i,mask,v in w['terms']:W[i][mask.bit_length()-1]=F(v)
 families.append((w['encoding'],d['paths'],list(map(F,w['biases'])),W,F(w['span'])))
 identities=[]
 for enc,paths,a,W,D in families:
  work=F(0);events=0
  for source,path in zip(enc,paths):
   x=source
   for xi,leg in zip([1,-1],path):
    for i in leg:
     h=a[i]+sum(W[i][j]*((x>>j)&1) for j in range(len(a)))+(D if xi==1 else 0)
     work+=xi*h;events+=1;x^=1<<i
  assert work==D*events/2;identities.append({'switches':len(a),'events_per_closed_cycle':events,'field_work':str(work),'Delta':str(D)})
 return {'enabled_flip_checks':enabled,'nonincrease_checks_inside_bound':boundary,'closed_cycle_identities':identities}

def reciprocal_frozen():
 d=json.loads((ROOT/'results/reciprocal_degree_two_check.json').read_text());base=d['reference_witness'];k=5;extra=5;n=k+extra
 w={'n':n,'span':base['span'],'biases':list(base['biases'])+['-20']*extra,'terms':list(base['terms']),'encoding':[x+((1<<extra)-1)*2**k for x in base['encoding']]}
 
 
 for j in range(extra):
  w['biases'][j]=str(F(w['biases'][j])-F(1,100));w['terms'] += [[j,1<<(k+j),'1/100'],[k+j,1<<j,'1/100']]
 p={'table':[[1],[0]],'waveforms':[[0,2,0]]};verify(p,w);theta,parents=parameters(w);_,_,traces=trace_forms(p,w)
 active=sorted({i for t in traces for act in t['actions'] for i in act['bits']});assert active==list(range(k))
 compressed={'n':k,'span':w['span'],'biases':[str(theta[f'a{i}']+sum(theta[key] for j,key in parents[i] if j not in active and w['encoding'][0]>>j&1)) for i in active],
 'encoding':[x&((1<<k)-1) for x in w['encoding']], 'terms':[[i,mask,v] for i,mask,v in w['terms'] if i<k and mask.bit_length()-1<k]}
 assert compressed['biases']==base['biases'];verify(p,compressed)
 old=radius(p,w,'bias_only');new=radius(p,compressed,'bias_only');assert F(new['radius_supremum'])>=F(old['radius_supremum'])
 return {'old_n':n,'new_n':k,'active':active,'old_bias_radius':old['radius_supremum'],'new_bias_radius':new['radius_supremum'],'original_witness':w,'compressed_witness':compressed,'problem':p}

def set_cover_test():
 rng=random.Random(881);instances=0;exact_designs=0;subsets=0
 for _ in range(60):
  p=rng.randrange(2,7);r=rng.randrange(1,9);profiles=sorted({rng.randrange(1,1<<p) for j in range(r)})
  
  covers=[mask for mask in range(1<<p) if all(mask&x for x in profiles)];opt=min(mask.bit_count() for mask in covers)
  enc=[0]+[x for v in profiles for x in [v,v|(1<<p)]];table=[[0]]+[[2*j+2] for j in range(len(profiles)) for _ in range(2)];H=p+1;D=2*H+1
  problem={'table':table,'waveforms':[[0,H,0]]}
  for mask in range(1<<p):
   subsets+=1
   if not all(mask&x for x in profiles):
    missing=next(x for x in profiles if not x&mask)
    assert (missing&mask)==0 
    continue
   w={'n':p+1,'encoding':enc,'span':str(D),'biases':['-1/2']*p+[str(F(H,1)+F(1,2)-D)],'terms':[[p,1<<j,'-1'] for j in range(p) if mask>>j&1]}
   verify(problem,w);exact_designs+=1
  assert opt==min(mask.bit_count() for mask in covers);instances+=1
 return {'set_cover_instances':instances,'subsets_checked':subsets,'exact_physical_cover_designs':exact_designs,'scope':'fixed feature encoding and feature-to-output wiring; not free-encoding minimum switch hardness'}

def main():
 out={'status':'PASS','potential':potential_tests(),'reciprocal_frozen':reciprocal_frozen(),'fixed_feature_wiring':set_cover_test()};(ROOT/'results/additional_theorems_checks.json').write_text(json.dumps(out,indent=2));small=json.loads(json.dumps(out));small['reciprocal_frozen']={k:v for k,v in small['reciprocal_frozen'].items() if k not in ['original_witness','compressed_witness','problem']};print(json.dumps(small,indent=2))
if __name__=='__main__':main()
