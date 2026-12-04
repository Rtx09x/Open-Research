
import json,time
from pathlib import Path
from encoding_search import minimize_degree
from synthesis import verify_certificate
R=Path(__file__).resolve().parents[1]/'results'
records=json.loads((R/'unary_types_through6.json').read_text())['records'];out=[]
start=time.monotonic()
for rec in records:
    f=rec['f']
    if len(f)>6 or rec.get('minimum') is None:continue
    result=minimize_degree(f,degree=1,limit=300000)
    if 'witness' in result:verify_certificate(result['witness'])
    for cert in result.get('rejected',[]):verify_certificate(cert)
    record={'f':f,'unrestricted_minimum':rec['minimum'],**result};out.append(record)
    print(f,rec['minimum'],result.get('minimum'),result['status'],result.get('lp_attempts'),round(time.monotonic()-start,2),flush=True)
    (R/'affine_minima_through6.json').write_text(json.dumps({'records':out,'seconds':time.monotonic()-start},indent=2))
