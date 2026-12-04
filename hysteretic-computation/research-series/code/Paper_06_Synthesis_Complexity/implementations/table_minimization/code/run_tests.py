
from __future__ import annotations
from pathlib import Path
from fractions import Fraction as Q
from itertools import product,permutations
import json,random,time,copy
from cell_search import verify_tree
from threshold_bridge import table_circuit,compile_circuit,state_code
from new_simulator import ExactDevice
from verify_exact import ExactDevice as OtherEngine
from boolean_bridge import toy_cycle_function,check_menu
from counting import at_most_bound,reduction_exponents,anchored_probability_bound
from height_atlas import (device_from_cell,response_catalogue,all_logical_map_libraries,
                         embed_cycle_anchored,embed_exhaustive,distinct_heights)
from compact_reciprocal import Device
ROOT=Path(__file__).resolve().parents[1]


def check_atlases():
    stats=[];catalogues={};all_libraries={}
    for n in [1,2]:
        a=json.loads((ROOT/'results'/f'atlas_n{n}.json').read_text());v=verify_tree(a)
        bad=copy.deepcopy(a);bad['leaves'][0]['vector'][0]='987654321'
        try:verify_tree(bad)
        except AssertionError:pass
        else:raise AssertionError('Tampered atlas accepted')
        cats=[];signatures=set();valid=events=intervals=0
        for leaf in a['leaves']:
            cat=response_catalogue(device_from_cell(a['spec'],leaf['vector']))
            valid+=cat['valid_pulses'];events+=cat['events'];intervals+=cat['raw_intervals']
            signature=(cat['baselines'],frozenset(cat['maps']))
            if signature not in signatures:signatures.add(signature);cats.append(cat)
        catalogues[n]=cats
        row={**v,'switches':n,'distinct_response_catalogues':len(cats),
             'height_intervals_checked':intervals,'valid_pulses':valid,'switch_events':events,
             'tampered_certificate_rejected':True,'full_table_counts':[]}
        for m in range(2,(1<<n)+1):
            libs=set()
            for cat in cats:libs |= all_logical_map_libraries(cat,m)
            realized=set()
            for lib in libs:realized.update(product(lib,repeat=2))
            row['full_table_counts'].append({'states':m,'commands':2,'total_tables':m**(2*m),
                                           'realizable_tables':len(realized),'logical_map_libraries':len(libs)})
            all_libraries[n,m]=libs
        stats.append(row)
    
    
    assert stats[0]['full_table_counts'][0]['realizable_tables']==7
    assert all_libraries[1,2] <= all_libraries[2,2]
    return stats,catalogues


def check_embeddings(catalogues):
    rng=random.Random(8032026);checks=0
    for _ in range(350):
        M=rng.randrange(2,7);m=rng.randrange(2,min(M,5)+1);h=rng.randrange(1,5)
        maps=tuple(tuple(rng.choice(list(range(M))+[None]) for _ in range(M)) for _ in range(h))
        cat={'baselines':tuple(range(M)),'maps':maps}
        q=rng.randrange(1,5);cyc=tuple((i+1)%m for i in range(m))
        table=(cyc,)+tuple(tuple(rng.randrange(m) for _ in range(m)) for _ in range(q-1))
        a=embed_cycle_anchored(table,cat);b=embed_exhaustive(table,cat)
        assert (a is None)==(b is None);checks+=1
    
    replays=0
    for n in [1,2]:
        atlas=json.loads((ROOT/'results'/f'atlas_n{n}.json').read_text())
        for leaf in atlas['leaves'][::max(1,len(atlas['leaves'])//20)]:
            dev=device_from_cell(atlas['spec'],leaf['vector']);cat=response_catalogue(dev)
            if not cat['maps']:continue
            ids=tuple([0]*3+list(range(len(cat['maps']))))
            hs=distinct_heights(ids,cat);assert len(set(hs))==len(hs)
            d=Device((),dev.names,dev.a,dev.W,dev.delta,list(hs),[],{})
            e=ExactDevice(d)
            for j,p in enumerate(ids):
                for mask in cat['baselines']:
                    expected=cat['maps'][p][mask]
                    try:actual=e.pulse(mask,j)['mask']
                    except AssertionError:actual=None
                    assert actual==expected;replays+=1
    return {'root_propagation_vs_exhaustive':checks,'distinct_height_replays':replays}


def check_compiler():
    devices=pulses=events=dual=0;max_palette=0;max_switches=0
    def one(c,m=None,other=False):
        nonlocal devices,pulses,events,dual,max_palette,max_switches
        d=compile_circuit(c,m=m);result=check_menu(d)
        max_palette=max(max_palette,result['distinct_nonzero_values']);max_switches=max(max_switches,len(d.a))
        e=ExactDevice(d);ee=OtherEngine(d) if other else None
        for x,code in enumerate(d.codes):
            expected=c.evaluate(x)
            for s in range(2):
                out=e.pulse(code,s)
                assert out['mask']==state_code(expected[s],c.k)
                pulses+=1;events+=out['events']
                if ee:
                    alt=ee.pulse(code,s)
                    assert out['mask']==alt['mask'] and out['events']==alt['events'];dual+=1
        devices+=1
    for m in [2,3]:
        for j,vals in enumerate(product(range(m),repeat=2*m)):
            table=(vals[:m],vals[m:]);one(table_circuit(table),m,other=j<3)
    for k in range(1,6):
        for seed in range(6):
            c=toy_cycle_function(k,5+seed,100*k+seed)
            assert all(c.evaluate(x)[0]==(x+1)%(1<<k) for x in range(1<<k))
            one(c,other=seed==0)
    
    from threshold_bridge import Gate,Circuit
    c=Circuit(1,(Gate(((0,2),),1),),((0,),(1,)))
    try:check_menu(compile_circuit(c))
    except ValueError:pass
    else:raise AssertionError('Non-unit circuit incorrectly accepted by palette lemma')
    return {'devices':devices,'all_two_state_two_command_tables':16,
            'all_three_state_two_command_tables':729,'toy_cycle_function_circuits':30,
            'pulses':pulses,'switch_events':events,'cross_engine_pulses':dual,
            'max_nonzero_strength_values':max_palette,'max_switches':max_switches,
            'non_unit_weight_scope_violation_rejected':True,
            'qualification':'Toy Boolean circuits are not claimed to be secure PRFs.'}


def check_counting():
    for n in range(1,16):
        assert at_most_bound(n) <= 1 << (32*n**3)
    rows=[]
    for beta in [2,3]:
        for c in [1,2,5,10]:
            for eps in [Q(1,12),Q(1,24)]:rows.append(reduction_exponents(beta,c,eps))
    tails=[]
    for k,N in [(16,8),(24,16),(32,32)]:
        
        tails.append({'state_bits':k,'budget':N,'log2_tail_bound':32*N**3-(1<<k)*k})
    
    exact=anchored_probability_bound(6,2)
    assert exact<1
    return {'integer_count_bounds_checked':15,'exact_exponent_checks':len(rows),
            'exponent_examples':rows[:2]+rows[-2:],'tail_bound_examples':tails,
            'small_exact_tail_numerator_bits':exact.numerator.bit_length(),
            'small_exact_tail_denominator_bits':exact.denominator.bit_length(),
            'qualification':'These arithmetic checks do not establish the PRF assumption.'}


def main():
    start=time.time();print('Checking complete small atlases',flush=True)
    a,cats=check_atlases();print(a,flush=True)
    print('Checking embeddings',flush=True);b=check_embeddings(cats)
    print('Checking Boolean compilation and palette',flush=True);c=check_compiler()
    print('Checking counting and reduction arithmetic',flush=True);d=check_counting()
    result={'status':'PASS','atlas':a,'embedding':b,'compiler':c,'counting':d,
            'seconds':round(time.time()-start,3),
            'qualification':'Finite exact checks; cryptographic hardness is a written conditional theorem, not empirically verified security.'}
    (ROOT/'results/verification.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2),flush=True)
if __name__=='__main__':main()
