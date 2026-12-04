
import json
from itertools import product
from pathlib import Path
from order_search import solve, simulate


def main():
    counts={}
    for strict,common in product((True,False),repeat=2):
        mode=f"{'strict' if strict else 'aligned'}, {'shared' if common else 'per-edge'} span"
        counts[mode]={}
        def check(table,a=None,b=None,cap=4):
            result=solve(table,a,b,strict,common,cap)
            if result['status']=='minimum':
                assert simulate(result['witness'])
            status=result['status']
            counts[mode][status]=counts[mode].get(status,0)+1
            return result
        for m,q in [(1,1),(1,2),(2,1),(2,2)]:
            for flat in product(range(m),repeat=m*q):
                table=[list(flat[i*q:(i+1)*q]) for i in range(m)]
                check(table,cap=3)
        assert check([[1],[0]],1,1)['status']=='infeasible'
        assert check([[1],[2],[0]],1,1,3)['minimum']==3
        assert check([[0],[0],[0]],1,1,3)['status']=='minimum'
    result=solve([[1,0],[0,1]],3,3,max_n=4)
    assert result['status']=='minimum' and simulate(result['witness'])
    out=Path(__file__).parent
    (out/'example_swap_identity.json').write_text(json.dumps(result,indent=2)+'\n')
    (out/'order_search_checks.json').write_text(json.dumps(counts,indent=2)+'\n')
    print(counts)
    print("swap then identity with three flips per leg:",result['minimum'],"switches")

if __name__=='__main__':
    main()
