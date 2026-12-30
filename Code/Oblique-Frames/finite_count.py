"""Bound the remaining noncyclic similarity classes with cyclotomic arithmetic and rational intervals."""
from fractions import Fraction as F
from functools import lru_cache, reduce
from itertools import permutations
from math import gcd, lcm

from finite_nc import ANGLES, Ring

SKIP = {(36,48,120,156), (45,60,105,150), (45,90,105,120)}


def orders(z):
    """Take one cyclic order up to dihedral symmetry and discard orders with a supplementary pair."""
    for q in sorted(set(permutations(z))):
        if q != min(tuple(q[(s+e*i)%4] for i in range(4))
                    for s in range(4) for e in (-1,1)):
            continue
        if any(q[0]+q[i] == 180 for i in (1,2,3)):
            continue
        yield q


def relations(q):
    blocks = [(i,1) for i in range(4)]
    for i in range(4):
        if 90 in (q[i],q[(i+1)%4]):
            blocks.append((i,2))
    rs=set()
    for i,k in blocks:
        for tail in [(b,) for b in blocks]+[(a,b) for a in blocks for b in blocks]:
            r=[0]*4; r[i]+=k
            for j,h in tail: r[j]-=h
            if not min(r)<0<max(r): continue
            g=reduce(gcd,r)
            if next(x for x in r if x)<0: g=-g
            rs.add(tuple(x//g for x in r))
    return sorted(rs)


@lru_cache(None)
def pi_bounds():
    # Use the Machin formula and alternating series bounds.
    def atan_bounds(x):
        s=sum((-1)**k*x**(2*k+1)/F(2*k+1) for k in range(16))
        return s, s+x**33/F(33)
    a,b=atan_bounds(F(1,5)); c,d=atan_bounds(F(1,239))
    return 16*a-4*d,16*b-4*c


@lru_cache(None)
def sin_bounds(deg):
    deg=F(deg)%360
    sign=1
    if deg>180: deg-=180; sign=-1
    if deg>90: deg=180-deg
    if deg==0: return F(0), F(0)
    if deg==90: return F(sign), F(sign)
    pl,ph=pi_bounds(); lo,hi=pl*deg/180,ph*deg/180
    assert hi < pl/2  # After reduction, the remaining angles lie strictly between 0 and 90 degrees.
    def series(x):
        term=x; s=term
        for k in range(1,16):
            term*=-x*x/F((2*k)*(2*k+1)); s+=term
        return s, s+(-term*x*x/F(32*33))
    a=series(lo)[0]; b=series(hi)[1]
    return (a,b) if sign==1 else (-b,-a)


def coeff_bounds(terms):
    lo=hi=F(0)
    for k,angle in terms:
        a,b=sin_bounds(angle)
        if k<0: a,b=b,a
        lo+=k*a; hi+=k*b
    return lo,hi


def count(q, *, collect=False, short_rows=None):
    den=reduce(lcm,(F(t).denominator for t in (*q,90)),1)
    g=reduce(gcd,(int(t*den) for t in (*q,90)))
    ring=Ring(360*den//g)
    dirs=[F(0)]
    for t in q[1:]: dirs.append(dirs[-1]+180-t)
    def delta(i,j): return dirs[j]-dirs[i]
    def det(i,j): return ring.S(delta(i,j))
    def projective_equal(a,b):
        return all(ring.mul(a[i],b[j])==ring.mul(a[j],b[i])
                   for i in range(4) for j in range(i))
    sym=[]
    for s in range(4):
        for e in (-1,1):
            if all(q[i]==q[(s+e*i)%4] for i in range(4)):
                sym.append(tuple((s+i if e==1 else s-i-1)%4 for i in range(4)))
    candidates=[]; degenerate=[]; ambiguous=[]; accepted=[]
    rs=relations(q) if short_rows is None else sorted(short_rows)
    for r in rs:
        L=[]; signs=[]
        for i in range(4):
            j,k,l=[x for x in range(4) if x!=i]
            terms=[((-1)**i*r[j],delta(k,l)),
                   (-(-1)**i*r[k],delta(j,l)),
                   ((-1)**i*r[l],delta(j,k))]
            v=ring.add(*(ring.scale(h,ring.S(t)) for h,t in terms))
            L.append(v)
            if not any(v): signs.append(0); continue
            a,b=coeff_bounds(terms)
            signs.append(1 if a>0 else -1 if b<0 else None)
        if not any(any(x) for x in L):
            degenerate.append(r); continue
        if 0 in signs or (1 in signs and -1 in signs): continue
        if None in signs:
            ambiguous.append(r)  # Retain unresolved cases for review.
        accepted.append(r)
        if not any(any(projective_equal(L,[M[k] for k in p]) for p in sym)
                   for M,_ in candidates):
            candidates.append((L,r))
    if collect:
        return candidates, degenerate, ambiguous, accepted
    return len(rs), len(candidates), degenerate, ambiguous, accepted


def main():
    total=0; norders=0; nr=0; nd=0; na=0
    for z in ANGLES:
        z=tuple(sorted(z))
        if z in SKIP: continue
        rows=[]
        for q in orders(z):
            r,c,d,a,ok=count(q)
            rows.append((q,r,c,len(d),len(a)))
            total+=c; norders+=1; nr+=r; nd+=len(d); na+=len(a)
            if d or a: print('check',q,'rank deficient',d,'unresolved signs',a)
        print('angles',tuple(map(str,z)),'orders',len(rows),'candidates',sum(t[2] for t in rows))
        for q,r,c,d,a in rows:
            print(' ',tuple(map(str,q)),'relations',r,'classes',c,'rank deficient',d,'unresolved signs',a)
    print('total orders',norders,'relations',nr,'candidates',total,'rank deficient',nd,'unresolved signs',na)
    assert (norders,nr,total,nd,na)==(34,1970,731,2,0)


if __name__=='__main__':
    main()
