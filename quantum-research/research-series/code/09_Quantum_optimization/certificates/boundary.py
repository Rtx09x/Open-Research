"""Certify the depth-three, girth-seven fixed-angle inequality with Arb."""
from itertools import product
from math import comb
from flint import acb, acb_mat, arb, ctx

ctx.prec = 128
GAMMA = ["0.4220840819023261", "0.7984127540558412", "0.9370887965673924"]
BETA = ["0.608757260014991", "0.45927530900125874", "0.23539562255067184"]
HISTORIES = list(product([1, -1], repeat=6))


def orbit(mask, level):
    """Canonical mask up to exchanges of the left and right child at each node."""
    if level == 0:
        return mask
    radix = 2 ** (2 ** (level - 1))
    first, second = sorted((orbit(mask % radix, level - 1),
                            orbit(mask // radix, level - 1)))
    return first + radix * second


def history_tensors(radius):
    gamma = [arb(s, radius) for s in GAMMA]
    beta = [arb(s, radius) for s in BETA]
    mixer = [(acb(t.cos()), acb(0, -t.sin())) for t in beta]
    bare, measured = [], []
    for h in HISTORIES:
        weight = acb(1)/2
        for j in range(2):
            weight *= mixer[j][h[j] != h[j+1]] * mixer[j][h[j+3] != h[j+4]].conjugate()
        measured.append(weight * sum(z * mixer[2][h[2] != z] *
                                     mixer[2][h[5] != z].conjugate() for z in (1, -1)))
        bare.append(weight if h[2] == h[5] else acb(0))
    powers = {}
    def edge(h, j):
        powers_key = tuple((h[i]*j[i]-h[i+3]*j[i+3])//2 for i in range(3))
        if powers_key not in powers:
            powers[powers_key] = acb(0,sum(n*g for n,g in zip(powers_key,gamma))).exp()
        return powers[powers_key]
    pair = acb_mat([[edge(h,j) for j in HISTORIES] for h in HISTORIES])
    return gamma, bare, measured, pair


def check(radius, strict_center):
    gamma, bare, measured, pair = history_tensors(radius)
    angles = [gamma[0]*((h[0]-h[3])//2) for h in HISTORIES]
    branch = {0:[a.cos() for a in angles], 1:[acb(0,a.sin()) for a in angles]}
    for depth in (1,2,3):
        masks = sorted({orbit(k, depth) for k in range(2**(2**depth))})
        radix = 2**(2**(depth-1))
        weights = measured if depth == 3 else bare
        joined = acb_mat([[weights[i]*branch[k%radix][i]*branch[k//radix][i]
                           for i in range(64)] for k in masks])
        if depth < 3:
            propagated = joined * pair
            branch = {k:[propagated[j,i] for i in range(64)] for j,k in enumerate(masks)}
    kernel = joined * pair * joined.transpose()
    tree = (1-kernel[0,0].real)/2
    if strict_center:
        assert arb("0.7923983075273") < tree < arb("0.7923983075274")
    totals = arb(0)
    for s in range(1,9):
        indices = [i for i,mask in enumerate(masks) if mask.bit_count()==s]
        # Upper bound on the possible loss per Fourier coefficient at cardinality s.
        upper = max([arb(0)] + [(kernel[i,j].real/2).upper() for i in indices for j in indices])
        totals += comb(8,s)*upper
    epsilon = totals/8
    print(f"radius {radius}, tree {tree.str(15)}, loss per identification < {epsilon.upper().str(9)}")
    if strict_center:
        assert epsilon < arb("0.000517")
        assert 56*epsilon < tree
    else:
        # Three 30-site mixers and three 29-edge cost layers on the tree cone.
        lower = arb("0.7923983075273")-267*radius
        assert lower > arb("0.65") and epsilon < arb("0.00767")
        assert 56*epsilon < lower
    return tree, epsilon


if __name__ == "__main__":
    check(arb(0), True)
    check(arb("0.0005"),False)
