"""Check wall endpoints and local angle sums for discrete noncyclic angle sets."""
from itertools import permutations, product, combinations
from fractions import Fraction as F
from math import gcd
from functools import reduce

ANGLES = [
    (F(45,2),90,F(225,2),135), (30,90,120,120), (36,72,90,162),
    (36,90,108,126), (45,F(135,2),90,F(315,2)),
    (F(360,7),F(540,7),90,F(990,7)), (54,72,90,144), (60,60,90,150),
    (15,90,120,135), (20,80,120,140), (30,45,120,165),
    (36,48,120,156), (40,60,100,160), (45,60,105,150),
    (45,90,105,120),
]

def groups(z, total=180):
    if not z:
        if not total:
            yield ()
        return
    for n in range(int(total // z[0]) + 1):
        for tail in groups(z[1:], total - n*z[0]):
            yield (n,) + tail

def orders(z):
    # When angles serve as labels, interchanging equal angles gives equivalent cases.
    for q in sorted(set(permutations(z))):
        if q[0] != min(q) or q[1] > q[3]:
            continue
        if q[0]+q[1] == 180 or q[0]+q[2] == 180 or q[0]+q[3] == 180:
            continue
        yield q

def wall_data(z):
    hs = list(groups(z))
    s = {i for h in hs for i,n in enumerate(h) if n}
    edges = [i for i in range(4) if i in s and (i+1)%4 in s]
    return hs, s, edges

# Reduce in Z[zeta_m] modulo the cyclotomic polynomial. The wall-area test here uses m = 24 or 60.
def polydiv(a, b):
    a = list(a); q = [0]*max(0,len(a)-len(b)+1)
    for k in range(len(q)-1,-1,-1):
        v=a[k+len(b)-1]; q[k]=v
        for j,c in enumerate(b): a[k+j]-=v*c
    return q, a[:len(b)-1]

def cyclo(m):
    p=[-1]+[0]*(m-1)+[1]
    for d in range(1,m):
        if m%d==0:
            p,rem=polydiv(p,cyclo(d)); assert not any(rem)
    return p

class Ring:
    def __init__(self,m):
        self.m=m; self.p=cyclo(m); self.n=len(self.p)-1
    def norm(self,a):
        return tuple(polydiv(a,self.p)[1])
    def add(self,*a): return tuple(map(sum,zip(*a)))
    def mul(self,a,b):
        c=[0]*(len(a)+len(b)-1)
        for i,x in enumerate(a):
            for j,y in enumerate(b): c[i+j]+=x*y
        return self.norm(c)
    def scale(self,k,a): return tuple(k*x for x in a)
    def S(self,deg):
        k=F(deg)*self.m/360; assert k==int(k)
        k=int(k)%self.m; a=[0]*self.m; a[k]+=1; a[-k%self.m]-=1
        return self.norm(a)

def rational_proportional(a,b):
    assert any(b)
    i=next(i for i,x in enumerate(b) if x)
    return all(x*b[i]==y*a[i] for x,y in zip(a,b))

def wall_area_filter(q,s):
    # The only wall edge AB has length L, so X=mL and Y=nL require 2*area/(L**2*sin(phi)) to be rational.
    from area_test import relations
    m=360//reduce(gcd,[int(x) for x in q]+[90]); ring=Ring(m)
    dirs=[0]
    for a in q[1:]: dirs.append(dirs[-1]+180-a)
    # The angle at the start of edge i is q[i]. Give the first edge direction zero.
    def det(i,j): return ring.S(dirs[j]-dirs[i])
    phis={sum(x*y for x,y in zip(h,q)) for h in product(range(5),repeat=4)
          if all(not h[i] or i in s for i in range(4)) and sum(h)>=2}
    phis={p for p in phis if 0<p<=90 and 180-p in phis}
    out=[]
    for r in relations():
        if 90 in q:
            shift=q.index(90)
            r=tuple(r[(i-shift)%4] for i in range(4))
            if next(v for v in r if v)<0: r=tuple(-v for v in r)
        # Use all four signed 3-by-3 minors to obtain a closed length vector and test its first entry.
        L=[]
        for i in range(4):
            j,k,l=[x for x in range(4) if x!=i]
            L.append(ring.scale((-1)**i,ring.add(ring.scale(r[j],det(k,l)),
                  ring.scale(-r[k],det(j,l)),ring.scale(r[l],det(j,k)))))
        if not any(L[0]): continue
        area=ring.add(*(ring.mul(ring.mul(L[i],L[j]),det(i,j))
                        for i,j in combinations(range(4),2)))
        for phi in phis:
            den=ring.mul(ring.mul(L[0],L[0]),ring.S(phi))
            if rational_proportional(area,den): out.append((r,phi))
    return phis,out

def main():
    expected = {
        (36,48,120,156): [], (36,48,156,120): [],
        (45,60,105,150): [(1,-1,0,0)],
        (45,60,150,105): [(1,-1,1,0)],
        (45,90,105,120): [(1,-1,-1,0),(1,-1,0,0),(1,-1,1,0),(2,-2,-1,0),(2,-2,1,0)],
        (45,90,120,105): [(1,-1,-1,0),(1,-1,0,0),(1,-1,1,0),(2,-2,-1,0),(2,-2,1,0)],
    }
    seen=set()
    for z in ANGLES:
        for q in orders(z):
            hs,s,edges = wall_data(q)
            if len(s) <= 2:
                if len(edges)==1:
                    assert edges==[0]
                    phis,out=wall_area_filter(q,s)
                    assert sorted(r for r,_ in out) == sorted(expected[q])
                    seen.add(q)
                    print('order',tuple(map(str,q)),'frame angles',sorted(phis),
                          'short relations passing the rational area test',[r for r,_ in out])
    assert seen==set(expected)

if __name__ == '__main__':
    main()
