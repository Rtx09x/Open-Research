
from dataclasses import dataclass
from open_ports import OpenCircuit, Gate, compile_open
from readout import HeldReadout

def simplify(cc:OpenCircuit)->OpenCircuit:
    cc.check();k=cc.inputs;live=set()
    def visit(j):
        if j<k or j in live:return
        live.add(j)
        for x,_ in cc.gates[j-k].weights:visit(x)
    for row in cc.outputs:
        for j in row:visit(j)
    refs={j:j for j in range(k)};g=[];memo={}
    for j,old in enumerate(cc.gates,k):
        if j not in live:continue
        ws={}
        for a,w in old.weights:ws[refs[a]]=ws.get(refs[a],0)+w
        key=(tuple(sorted((a,w) for a,w in ws.items() if w)),old.threshold)
        if key not in memo:memo[key]=k+len(g);g.append(Gate(key[0],key[1]))
        refs[j]=memo[key]
    out=OpenCircuit(cc.state_bits,cc.input_bits,tuple(g),tuple(tuple(refs[j] for j in row) for row in cc.outputs));out.check();return out

@dataclass(frozen=True)
class Budget:
    switches:int
    edges:int|None=None
    degree:int|None=None
    def __post_init__(self):
        if self.switches<0 or (self.edges is not None and self.edges<0) or (self.degree is not None and self.degree<0):raise ValueError('Nonnegative resource limits required.')

def plan(cc:OpenCircuit,budget:Budget,readout_bits=(),required_distinguishable_states:int|None=None):


    if required_distinguishable_states is not None:
        if required_distinguishable_states<1:raise ValueError('Positive state count required.')
        bound=(required_distinguishable_states-1).bit_length()
        if budget.switches<bound:
            return {'status':'PROVEN_INFEASIBLE','reason':'Distinct baseline encodings exceed the number of binary configurations.',
                    'lower_bound_switches':bound,'budget_switches':budget.switches},None
    candidates=[];best=None
    for name,c in [('direct',cc),('shared_and_pruned',simplify(cc))]:
        d=compile_open(c);r=d.resource_report();N=d.switches+len(readout_bits)
        E=r['internal_edges']+2*len(readout_bits)
        deg=max((len(row)+int(i//4 in readout_bits and i%4 in (0,2)) for i,row in enumerate(d.core.W)),default=0)
        if readout_bits:deg=max(2,deg)
        failures=[]
        if N>budget.switches:failures.append('switches')
        if budget.edges is not None and E>budget.edges:failures.append('edges')
        if budget.degree is not None and deg>budget.degree:failures.append('degree')
        candidate={'name':name,'switches':N,'internal_edges_including_readout':E,'max_internal_degree':deg,'violated_limits':failures}
        candidates.append(candidate)
        if not failures and (best is None or (N,E)<best[0]):best=((N,E),d,candidate)
    if best is None:return {'status':'NO_CERTIFIED_DESIGN_FOUND','budget':budget.__dict__,'candidates':candidates,
                            'warning':'This does NOT prove that no suitable architecture fits.'},None
    _,d,cand=best
    return {'status':'FEASIBLE_CONSTRUCTION','budget':budget.__dict__,'selected':cand,'candidates':candidates,
            'output_latch_extension_required':bool(readout_bits),'not_claimed':'Global optimality, manufacturing feasibility, wall-clock speed or energy advantage.'},d
