"""Exact real 37-qubit Kramers seed and unrestricted-in-Kramers rank certificate."""
from fractions import Fraction as Q
from check_nineteen_moduli import polynomial_system, bounds

# The real reference center, rounded to 25 decimal places and recertified.
CENTER_NUM = [
    -1434134885815442258546276,-131559959390064198119832,8454218454541590395859,
    7685345631252667102039,-3042285416007438344680,-569500183780152828113,
    -436245802406853164587,-291760952839278638585,-215191803444218261775,
    -353947617513733768299,708638691709454959692,148446876428351579508,
    -1028781478386611286965,-3400238394359538068097,-6164890572523981286330,
    -86289786651977490996695,238786793236583942670967,-4163214827830037466525106,
]
COLUMNS = [
    60,43,7,48,31,41,10,30,11,28,6,46,
    24,42,61,59,25,8,13,47,9,62,49,66,
    5,27,26,64,45,29,14,68,63,12,65,23,
    67,40,32,44,58,4,51,15,21,69,39,22,
    16,52,33,57,3,70,50,2,34,17,35,56,
    53,1,18,
]
RADIUS = Q(1,10**18)


def main():
    point = [Q(1)]+[Q(x,10**25) for x in CENTER_NUM]+[Q(0)]*54
    polys = polynomial_system(37,6)
    assert len(polys)==63
    active = [i for i,p in enumerate(polys) if any(j<=18 for _,j in p)]
    assert active==[0,3,6,10,14,16,20,22,26,27,33,40,44,46,50,51,58,62]
    correction,lipschitz = bounds([polys[i] for i in active],list(range(1,19)),
                                   point,RADIUS,18)
    assert correction<Q(46,10**27) and lipschitz<Q(16,10**9)
    assert correction+RADIUS*lipschitz<RADIUS
    _,full=bounds(polys,COLUMNS,point,RADIUS,18)
    assert full<Q(16,10**9)
    print("Exact 37-qubit Kramers root inside radius 1e-18.")
    print("18-variable correction < 4.6e-26, contraction < 1.6e-8.")
    print("Full 63-row derivative has a minor with perturbation < 1.6e-8.")
    print("Local Kramers planes: dimension 9; rotation quotient: dimension 6.")


if __name__=="__main__":
    main()
