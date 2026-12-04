
from itertools import product
from pathlib import Path
import time,json
from collections import Counter
from encoding_search import isotype,unrestricted_minimum,minimize_degree
R=Path(__file__).resolve().parents[1]/'results';start=time.monotonic();types={}
for f in product(range(7),repeat=7):types.setdefault(isotype(f),list(f))
print('types',len(types),'seconds',time.monotonic()-start,flush=True)
out=[]
for i,f in enumerate(types.values()):
    g=unrestricted_minimum(f,limit=300000)
    p=minimize_degree(f,1,limit=300000) if g.get('minimum') is not None else None
    out.append({'f':f,'geometry':g,'affine':p})
    if p and p.get('minimum')!=g['minimum']:print('DIFFERENCE',f,g,p['status'],p.get('minimum'),flush=True)
    if i%25==0:print(i,round(time.monotonic()-start,2),flush=True)
    (R/'unary_seven_extension.json').write_text(json.dumps({'records':out,'seconds':time.monotonic()-start},indent=2))
print('DONE',len(out),Counter(x['geometry'].get('status',x['geometry'].get('reason')) for x in out),flush=True)
