from pathlib import Path
import json,time
from synthesis import Problem,verify_certificate
ROOT=Path(__file__).resolve().parents[1];R=ROOT/'results'
from project_paths import reference_models
O,G=reference_models()
O=O/'results';G=G/'results'
targets=[]
for name in ('five_hysteron_three_body_decimal.json','six_hysteron_uniform_pairwise_decimal.json','capacity_n6_period_15.json','capacity_n7_period_35.json'):
    d=json.loads((O/name).read_text());targets.append((name,d['n'],d['path'][::2]))
summary=[]
for name,n,codes in targets:
    f=list(range(1,len(codes)))+[0]
    for degree in range(1,min(3,(n-1)//2)+1):
        start=time.monotonic();cert=Problem(codes,f,n,degree,common=False).solve()
        verify_certificate(cert)
        fname=f'cycle_n{n}_q{len(codes)}_degree{degree}_split.json'
        (R/fname).write_text(json.dumps(cert,indent=2))
        summary.append({'name':name,'n':n,'q':len(codes),'degree':degree,
                        'common':False,'status':cert['status'],'file':fname,'seconds':time.monotonic()-start})
        print(summary[-1],flush=True)
        if cert['status']=='feasible':break
(R/'cycle_degree_profiles.json').write_text(json.dumps(summary,indent=2))
