"""Apply the necessary frame-area cone condition and retain possible smaller frame angles."""
from fractions import Fraction as F
from functools import lru_cache, reduce
from itertools import combinations_with_replacement, product
from math import gcd, lcm

from finite_nc import Ring


@lru_cache(None)
def wall_options(q):
    """Extract possible wall edges and smaller frame angles from half-turn sums."""
    def halves(i, left, prefix):
        if i == 4:
            if left == 0:
                yield prefix
            return
        for n in range(int(left // q[i]) + 1):
            yield from halves(i+1, left-n*q[i], prefix+(n,))

    hs = tuple(halves(0, F(180), ()))
    labels = {i for h in hs for i,n in enumerate(h) if n}
    edges = tuple(i for i in range(4) if i in labels and (i+1)%4 in labels)
    ports = {i: int(i in edges)+int((i-1)%4 in edges) for i in range(4)}

    def corner_possible(v):
        # A single tile at a corner needs two wall edges. Otherwise the first and last tiles each need one.
        if sum(v) == 1:
            return any(n and ports[i] == 2 for i,n in enumerate(v))
        return sum(n for i,n in enumerate(v) if ports[i]) >= 2

    phis=set()
    for h in hs:
        for u in product(*(range(n+1) for n in h)):
            t = sum(a*b for a,b in zip(u,q))
            if not 0 < t <= 90:
                continue
            v = tuple(a-b for a,b in zip(h,u))
            if corner_possible(u) and corner_possible(v):
                phis.add(t)
    return edges, tuple(sorted(phis))


def cone_contains(columns, target):
    """Test Mx=b with x >= 0 over the rationals by elimination and phase I simplex with the Bland rule."""
    if not columns:
        return not any(target)
    n=len(columns)
    rows=[[F(c[i]) for c in columns]+[F(t)] for i,t in enumerate(target)]
    # Remove redundant equations and detect inconsistencies.
    rank=0
    for j in range(n):
        k=next((i for i in range(rank,len(rows)) if rows[i][j]),None)
        if k is None:
            continue
        rows[rank],rows[k]=rows[k],rows[rank]
        p=rows[rank][j]
        rows[rank]=[v/p for v in rows[rank]]
        for i in range(len(rows)):
            if i != rank and rows[i][j]:
                p=rows[i][j]
                rows[i]=[a-p*b for a,b in zip(rows[i],rows[rank])]
        rank+=1
        if rank == len(rows):
            break
    if any(not any(row[:n]) and row[n] for row in rows[rank:]):
        return False
    if rank == 0:
        return True
    rows=rows[:rank]
    for i,row in enumerate(rows):
        if row[-1]<0:
            rows[i]=[-v for v in row]
    # Start with the artificial variables as a basis and maximize the negative of their sum.
    tab=[row[:n]+[F(i==j) for j in range(rank)]+[row[-1]]
         for i,row in enumerate(rows)]
    basis=list(range(n,n+rank))
    cost=[F(0)]*n+[F(-1)]*rank
    while True:
        if all(tab[i][-1] == 0 for i,b in enumerate(basis) if b>=n):
            return True
        enter=next((j for j in range(n+rank) if j not in basis and
                    cost[j]-sum(cost[basis[i]]*tab[i][j] for i in range(rank))>0),None)
        if enter is None:
            return False
        eligible=[i for i in range(rank) if tab[i][enter]>0]
        assert eligible, 'the phase I objective is bounded above by zero'
        leave=min(eligible,key=lambda i:(tab[i][-1]/tab[i][enter],basis[i]))
        p=tab[leave][enter]
        tab[leave]=[v/p for v in tab[leave]]
        for i in range(rank):
            if i != leave and tab[i][enter]:
                p=tab[i][enter]
                tab[i]=[a-p*b for a,b in zip(tab[i],tab[leave])]
        basis[leave]=enter


def products(q,L):
    """The vertex angles q are in degrees. All edge vectors L_i use a common cyclotomic basis."""
    q=tuple(map(F,q))
    den=reduce(lcm,(t.denominator for t in (*q,F(90))),1)
    g=reduce(gcd,(int(t*den) for t in (*q,F(90))))
    ring=Ring(360*den//g)
    if len(L)!=4 or any(len(v)!=ring.n for v in L):
        raise ValueError('L must use the cyclotomic basis determined by q')
    dirs=[F(0)]
    for t in q[1:]:
        dirs.append(dirs[-1]+180-t)
    area=ring.add(*(ring.mul(ring.mul(L[i],L[j]),ring.S(dirs[j]-dirs[i]))
                    for i in range(4) for j in range(i+1,4)))
    edges,phis=wall_options(q)
    if not edges:
        return []
    # Since multiplication is commutative, i <= j suffices for all terms of X*Y.
    pair=[ring.mul(L[i],L[j]) for i,j in combinations_with_replacement(edges,2)]
    return [phi for phi in phis
            if cone_contains([ring.mul(v,ring.S(phi)) for v in pair],area)]
