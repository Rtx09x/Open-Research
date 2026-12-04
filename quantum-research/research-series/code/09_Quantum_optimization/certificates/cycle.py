"""Certify the total cut change caused by a single short cycle."""
from flint import acb, acb_mat, arb
from boundary import history_tensors, check

_, bare, measured, pair = history_tensors(arb(0))
tree, _ = check(arb(0), True)


def message(weights, child1, child2):
    col = acb_mat(64, 1, [w*a*b for w,a,b in zip(weights,child1,child2)])
    return list((pair*col).entries())


branch = [acb(1)]*64
for _ in range(3):
    branch = message(bare, branch, branch)


def transfer(weights, branch):
    return acb_mat([[weights[i]*branch[i]*pair[i,j] for j in range(64)] for i in range(64)])


regular = transfer(bare, branch)
marked = transfer(measured, branch)
powers = {0:acb_mat([[int(i==j) for j in range(64)] for i in range(64)])}
for i in range(1,8):
    powers[i] = powers[i-1]*regular


def edge_shift(length, depth):
    if depth == -1:
        product = marked*marked*powers[length-2]
    else:
        path = branch
        for d in range(depth+1,0,-1):
            path = message(measured if d in (depth,depth+1) else bare,branch,path)
        special = transfer(measured if depth==0 else bare,path)
        product = special*powers[length-1]
    trace = sum(product[i,i] for i in range(64))
    assert trace.imag.contains(0)
    return (1-trace.real)/2-tree


intervals = {3:("-0.246499","-0.246498"),4:("0.144208","0.144210"),
             5:("-0.063539","-0.063537"),6:("0.016709","0.016711"),
             7:("-0.003279","-0.003277")}
for length, (lo,hi) in intervals.items():
    shifts = [edge_shift(length, -1)]
    # A cycle at depth d occurs in this causal cone exactly if 2d+length <= 6.
    shifts += [2**d*edge_shift(length,d) for d in range((6-length)//2+1)]
    total = length * sum(shifts)
    assert arb(lo) < total < arb(hi)
    print(f"cycle {length} total expected-cut correction {total.str(13)}")
