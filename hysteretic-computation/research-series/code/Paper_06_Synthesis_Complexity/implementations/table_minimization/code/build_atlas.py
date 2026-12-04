from pathlib import Path
import json,time
from cell_search import enumerate_cells,verify_tree
r=Path(__file__).resolve().parents[1];start=time.time()
for n in [1,2]:
 print('Building parameter-only atlas',n,flush=True)
 a=enumerate_cells(n,0)
 st=verify_tree(a)
 (r/'results'/f'atlas_n{n}.json').write_text(json.dumps(a,separators=(',',':'))+'\n')
 print(n,st,round(time.time()-start,2),flush=True)
