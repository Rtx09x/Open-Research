


from fractions import Fraction as F
from scipy.optimize import linprog
import numpy as np,json
from reciprocal_toggle import matrix,ROOT
from check_reciprocal_theorems import inequalities
from reference_checker import verify
from robust_resources import radius

def main():
 enc=[0,3];paths=[[[2,0,1],[2]],[[3],[0,1,3]]];A,pairs=matrix(4,enc,paths);v=len(A[0]);AA=np.array(A)
 opt=linprog([0]*v+[-1],A_ub=np.c_[-AA,np.ones(len(A))],b_ub=np.zeros(len(A)),bounds=[(None,None)]*(v-2)+[(1,1),(2,2),(0,None)],method='highs');assert opt.success
 P=[F(float(x)).limit_denominator(10**6) for x in opt.x[:-1]];B=[F(0)]*10+[F(1),F(1)]
 op=linprog([0]*v,A_ub=-AA,b_ub=np.zeros(len(A)),bounds=[(None,None)]*(v-2)+[(0,0),(1,1)],method='highs');assert op.success
 C=[F(float(x)).limit_denominator(10**6) for x in op.x];rows=inequalities(4,enc,paths);assert rows==A
 slacks=[]
 for row in rows:
  z=[sum(x*y for x,y in zip(row,z)) for z in [P,B,C]];assert z[0]>0 and z[1]>=0 and z[2]>=0;slacks.append(list(map(str,z)))
 replays=[];sample=[]
 for D,e in [(F(1),F(1,10**k)) for k in range(1,8)]+[(F(1),F(10**k)) for k in range(7)]+[(F(13,17),F(5,19))]:
  lam=min(D,e);theta=[lam*x+(D-lam)*y+(e-lam)*z for x,y,z in zip(P,B,C)]
  w={'n':4,'encoding':enc,'span':str(D),'biases':list(map(str,theta[:4])),'terms':[[u,1<<v,str(theta[4+k])] for k,(i,j) in enumerate(pairs) for u,v in [(i,j),(j,i)] if theta[4+k]]}
  problem={'table':[[1],[0]],'waveforms':[[0,str(D+e),0]]};rr=verify(problem,w);assert rr['events_replayed']==8;replays.append(rr)
  r=radius(problem,w,'bias_only');sample.append({'H':str(D+e),'Delta':str(D),'bias_radius_supremum':r['radius_supremum']})
 out={'status':'PASS','encoding':enc,'paths':paths,'P':list(map(str,P)),'B':list(map(str,B)),'C':list(map(str,C)),'edges':pairs,'slacks':slacks,'minimum_reference_slack':str(min(F(z[0]) for z in slacks)),'exact_replays':replays,'bias_radii':sample,'flip_count':8,'formula':'lambda=min(Delta,H-Delta); theta=lambda*P+(Delta-lambda)*B+(H-Delta-lambda)*C'}
 (ROOT/'results/reciprocal_eight_event_family.json').write_text(json.dumps(out,indent=2));print(json.dumps({k:v for k,v in out.items() if k not in ['slacks','exact_replays','bias_radii']},indent=2))
if __name__=='__main__':main()
