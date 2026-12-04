
from __future__ import annotations
from fractions import Fraction as Q
from copy import deepcopy

def fit_window(device, span=Q(1), cap=Q(2)):
    span,cap=Q(span),Q(cap)
    if span<=0 or cap<=span:raise ValueError('Need cap > span > 0')
    if device.meta.get('mode')!='threshold_circuit_bridge':
        raise ValueError('This transformation is certified only for the bridge compiler.')
    offsets=[p-device.delta for p in device.peaks]
    if min(offsets)<=0:raise ValueError('Expected all peaks above the span')
    enlarged=max(device.delta,2*span*max(offsets)/(cap-span))
    scale=span/enlarged;out=deepcopy(device)
    out.a=[x*scale for x in device.a]
    out.W=[{j:w*scale for j,w in row.items()} for row in device.W]
    out.delta=span;out.peaks=[span+offset*scale for offset in offsets]
    out.meta['amplitude_transform']={'original_span':str(device.delta), 'enlarged_span':str(enlarged),
                                    'coefficient_scale':str(scale),'target_span':str(span),'cap':str(cap)}
    assert span<min(out.peaks)<=max(out.peaks)<cap
    assert max(abs(a)+sum(abs(w) for w in row.values()) for a,row in zip(out.a,out.W)) < span/4
    return out

def main():
    import json
    from pathlib import Path
    from threshold_bridge import compile_circuit,counter_reset_circuit,table_circuit
    from verify_exact import ExactDevice
    records=[]
    for circuit,m in [(counter_reset_circuit(2),4),(counter_reset_circuit(4),16),
                      (table_circuit([[1,2,0],[2,0,1],[0,0,0]]),3)]:
        original=compile_circuit(circuit,m)
        for cap in [Q(11,10),1+Q(1,10**6)]:
            d=fit_window(original,Q(1),cap);r=ExactDevice(d).check_all()
            records.append({'states':m,'commands':len(circuit.outputs),'span':'1','cap':str(cap),
                            'max_peak':str(max(d.peaks)), 'verification':r})
    result={'status':'PASS','cases':records,'qualification':'Freely placed peaks in the window, not an arbitrary prescribed list of peaks.'}
    out=Path(__file__).resolve().parents[1]/'results/amplitude_verification.json'
    out.write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
if __name__=='__main__':main()
