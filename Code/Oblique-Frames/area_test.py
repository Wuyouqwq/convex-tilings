"""Test rational area identities for the continuous family of noncyclic angles."""
from itertools import combinations_with_replacement
from math import gcd
from fractions import Fraction as F
from collections import Counter

def primitive(v):
    g = gcd(*v)
    if not g:
        return None
    if next(x for x in v if x)<0:
        g = -g
    return tuple(x//g for x in v)

def relations():
    # Edges 0 and 3 meet at R. Equate one block with one or two blocks and keep primitive rows of mixed signs.
    blocks = [(i,k) for i in range(4) for k in (1,2) if k==1 or i in (0,3)]
    out=set()
    for a in blocks:
        for n in (1,2):
            for bs in combinations_with_replacement(blocks,n):
                z=[0]*4
                z[a[0]] += a[1]
                for i,k in bs:
                    z[i] -= k
                if min(z)<0<max(z):
                    out.add(primitive(z))
    return sorted(out)

def data(n, order, r):
    # t = 1/n
    e = n*n+1
    D = e*e
    s,c = 2*n,n*n-1
    trig = {'A':(s*e,c*e), 'C':(c*e,-s*e), 'D':(2*s*c,s*s-c*c)}
    (si,ci),(sj,_),(sk,ck) = [trig[q] for q in order]
    a,b,c,d=r
    L = (c*ci-b*sk-d*sj, c*D+a*sk+d*ck, -b*D-a*ci-d*si, c*si-b*ck+a*sj)
    assert L[0]*D == ci*L[1]+sk*L[2] and L[3]*D == si*L[1]+ck*L[2]
    area=L[0]*L[3]*D+sj*L[1]*L[2]
    assert area==si*L[0]*L[1]+sk*L[2]*L[3]
    return L,area,(D,trig['A'][0],trig['D'][0])

def eliminate(rows):
    # Pivot on the leading nonzero entry and remove the common factor after each elimination.
    pivots={}
    for row in rows:
        row=primitive(row)
        while row:
            i=next(i for i,x in enumerate(row) if x)
            if i not in pivots:
                pivots[i]=row
                break
            q=pivots[i]
            row=primitive([x*q[i]-y*row[i] for x,y in zip(row,q)])
    return pivots

def solve(rows):
    """Check consistency and recover the unique solution for three independent columns."""
    pivots = eliminate(rows)
    if 3 in pivots:
        return None
    assert len(pivots) == 3, "a consistent rank-deficient system needs a separate check"
    ans = [F(0)]*3
    for i in reversed(range(3)):
        ans[i] = (F(pivots[i][3])-sum(ans[j]*pivots[i][j] for j in range(i+1,3)))/pivots[i][i]
    assert all(sum(x*y for x,y in zip(ans,row)) == row[3] for row in rows)
    return tuple(ans)


def check(order, r):
    """Identify the obstruction giving a nonzero equation of degree at most 12."""
    i,j,u = {'ACD':(0,3,0), 'ADC':(0,1,1), 'CAD':(2,3,2)}[order]
    # Clearing denominators gives degree at most 12 in all three columns and on the right.
    # At t = 1/n the homogeneous substitution in data multiplies the whole row by n**12.
    values = [data(n,order,r) for n in range(2,15)]
    assert any(any(L) for L,_,_ in values), "all closure cofactors vanish identically"
    if any(all(L[z] == 0 for L,_,_ in values) for z in range(4)):
        return "zero_side"
    rows = [[L[i]**2*S[u], L[i]*L[j]*S[u], L[j]**2*S[u], area]
            for L,area,S in values]
    sol = solve(rows)
    if sol is None:
        return "inconsistent"
    if min(sol)<0:
        return "negative"
    if order == 'ADC' and sol[2]==0:
        return "corner"
    if order == 'CAD' and (sol[0]==0 or sol[1]==0):
        return "corner"
    raise AssertionError((order,r,sol))


def main():
    rs = relations()
    assert len(rs)==68
    expected = {'ACD':{'zero_side':2, 'inconsistent':66},
                'ADC':{'zero_side':7, 'inconsistent':59, 'corner':2},
                'CAD':{'zero_side':5, 'inconsistent':38, 'negative':23, 'corner':2}}
    for order in expected:
        stats = Counter(check(order,r) for r in rs)
        assert stats==expected[order]
        print("R"+order, dict(sorted(stats.items())))


if __name__=="__main__":
    main()
