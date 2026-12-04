"""Check the one-site shortening test directly on two small physical codes."""
from math import comb
from sympy import I, Matrix, Rational, diag, sqrt, simplify, zeros

pauli = (Matrix([[0,1],[1,0]]), Matrix([[0,-I],[I,0]]), diag(1,-1))


def leakage(n,d,words):
    norm=sum(comb(n,i)*v*v for i,v in words[0].items())
    assert norm==sum(comb(n,i)*v*v for i,v in words[1].items())
    reduced=[]
    for logical in pauli:
        def entry(i,j):
            a,b=int(i).bit_count(),int(j).bit_count()
            return sum(comb(n-d,s)*logical[r,l]*words[r].get(a+s,0)*words[l].get(b+s,0)
                       for s in range(n-d+1) for r in range(2) for l in range(2))/norm
        reduced.append(Matrix(2**d,2**d,entry))
    return reduced


def shortening_matrix(n,d,words):
    assert all(m.is_zero_matrix for m in leakage(n,d-1,words))
    leading=leakage(n,d,words)
    assert any(not m.is_zero_matrix for m in leading)
    half=2**(d-1)
    directions=[]
    for basis in pauli:
        weighted=[]
        for m in leading:
            blocks=[[m[r*half:(r+1)*half,c*half:(c+1)*half] for c in range(2)] for r in range(2)]
            assert (blocks[0][0]+blocks[1][1]).is_zero_matrix
            weighted.append(sum((basis[c,r]*blocks[r][c] for r in range(2) for c in range(2)),zeros(half)))
        directions.append(weighted)
    return Matrix(3,3,lambda i,j:simplify(sum((x*y).trace() for x,y in zip(directions[i],directions[j]))))


if __name__=='__main__':
    seven=shortening_matrix(7,3,({0:1,5:Rational(1,3)},{2:Rational(1,3),7:-1}))
    print('Seven-qubit shortening matrix',seven)
    assert seven==diag(*[seven[0,0]]*3) and seven[0,0]>0
    six=shortening_matrix(6,2,({0:sqrt(5),4:1},{2:1,6:sqrt(5)}))
    print('Six-qubit shortening matrix',six)
    assert six==diag(six[0,0],six[0,0],0) and six[0,0]>0
