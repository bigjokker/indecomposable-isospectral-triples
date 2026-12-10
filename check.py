"""Exact finite inputs for the lattice construction. Python 3.9+, standard library."""
from collections import Counter
from itertools import product
from math import factorial, isqrt


PHI = (((0, 1), (-1, 0)), ((1, 1), (1, 0)), ((-1, 1), (1, 0)))
H = ((2, 1), (1, 2))


def transpose(a):
    return tuple(zip(*a))


def mv(a, x):
    return tuple(sum(i*j for i, j in zip(row, x)) for row in a)


def mm(a, b):
    return transpose(tuple(mv(a, col) for col in transpose(b)))


def gram(a, basis):
    return mm(transpose(basis), mm(a, basis))


def dot(v, w):
    return sum(i*j for i, j in zip(v, w))


def det(a):
    if len(a) == 1:
        return a[0][0]
    return sum((-1)**j*v*det([r[:j]+r[j+1:] for r in a[1:]])
               for j,v in enumerate(a[0]) if v)


def mod3(v):
    return tuple(i%3 for i in v)


def hexagons():
    units = [x for x in product((-1,0,1), repeat=2) if dot(x,mv(H,x)) == 2]
    return [transpose((u,v)) for u in units for v in units if dot(u,mv(H,v)) == 1]


def finite_graph_check():
    group = hexagons()
    assert len(group) == len({tuple(mod3(row) for row in g) for g in group}) == 12
    profiles = []
    for phi in PHI:
        profile = Counter()
        for x in product(range(3), repeat=2):
            y = mv(phi,x)
            orbit = min(mod3(mv(g,x) + mv(g,y)) for g in group)
            profile[orbit, x[0]==0] += 1
        profiles.append(profile)
    assert profiles[0] == profiles[1] == profiles[2] and sum(profiles[0].values())==9
    conjugacies = [[sum(all(mod3(u)==mod3(v) for u,v in zip(mm(g,p), mm(q,g)))
                         for g in group) for q in PHI] for p in PHI]
    assert conjugacies == [[2,0,0],[0,2,0],[0,0,2]], conjugacies
    print("Nine marked residues in each plane agree by hexagonal symmetry.")
    print("Hexagonal conjugacy counts:",conjugacies)


def basis_gram(i,c):
    ambient = tuple(tuple(((3,1),(1,c))[r//2][s//2]*H[r%2][s%2]
                          for s in range(4)) for r in range(4))
    p = PHI[i]
    basis=((1,0,0,0),(0,1,0,0),(p[0][0],p[0][1],3,0),(p[1][0],p[1][1],0,3))
    return gram(ambient,basis)


def lift_gram(i,r,t,c=4):
    g=basis_gram(i,c)
    n=4+r
    a=[[0]*n for _ in range(n)]
    for k in range(4):
        for j in range(4):
            a[k][j]=t*g[k][j]
    for j in range(r):
        d=2*(j+1)
        a[0][0]+=d
        a[0][4+j]=a[4+j][0]=3*d
        a[4+j][4+j]=9*d
    return a


def check_seed(bases):
    pairings=[]
    for i,b in enumerate(bases):
        assert abs(det(b))==1
        a=gram(basis_gram(i,4),b)
        d=det(a)
        assert d==297**2
        bound=max(a[k][k] for k in range(4))
        limits=[]
        for k in range(4):
            minor=[row[:k]+row[k+1:] for j,row in enumerate(a) if k!=j]
            limits.append(isqrt(bound*det(minor)//d))
        counts=Counter(dot(x,mv(a,x)) for x in product(*(range(-l,l+1) for l in limits)))
        assert all(counts[a[k][k]]==2 for k in range(4))
        assert len({a[k][k] for k in range(4)})==4 and all(a[0][j] for j in (1,2,3))
        assert a[0][0]==12 and a[1][1]==16
        pairings.append(abs(a[0][1]))
    assert pairings==[1,4,2]
    print("The three determinant-88209 bases have distinguished inner products",pairings)


def main():
    import json
    from pathlib import Path
    finite_graph_check()
    check_seed(json.loads(Path(__file__).with_name("bases.json").read_bytes()))
    for r,t in ((1,10),(2,19)):
        ds=[det(lift_gram(i,r,t)) for i in range(3)]
        expected=9**r*t**4*297**2*2**r*factorial(r)
        assert ds==[expected]*3
        print(f"Dimension {4+r}, t={t}: three independently formed Grams have determinant {expected}.")


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Run with ordinary Python assertions enabled.")
    main()
