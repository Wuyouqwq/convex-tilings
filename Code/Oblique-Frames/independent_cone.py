"""Check area cones by rational projection. Export and verify Farkas certificates."""
import argparse
import json
import sys
from fractions import Fraction as F
from functools import lru_cache, reduce
from itertools import combinations, combinations_with_replacement, product
from math import gcd, lcm


def quotient(a, b):
    a=list(a); out=[0]*(len(a)-len(b)+1)
    for i in range(len(out)-1,-1,-1):
        out[i]=a[i+len(b)-1]
        for j,v in enumerate(b): a[i+j]-=out[i]*v
    return out,a[:len(b)-1]


@lru_cache(None)
def cyclotomic(m):
    p=[-1]+[0]*(m-1)+[1]
    for d in range(1,m):
        if m%d==0:
            p,r=quotient(p,cyclotomic(d)); assert not any(r)
    return tuple(p)


class Field:
    def __init__(self,m):
        self.m=m; self.p=cyclotomic(m); self.n=len(self.p)-1

    def rem(self,p):
        p=list(p)
        while len(p)>self.n:
            v=p.pop()
            if v:
                k=len(p)-self.n
                for i in range(self.n): p[k+i]-=v*self.p[i]
        return tuple(p+[0]*(self.n-len(p)))

    def add(self,*v): return tuple(map(sum,zip(*v)))

    def mul(self,a,b):
        c=[0]*(2*self.n-1)
        for i,u in enumerate(a):
            for j,v in enumerate(b): c[i+j]+=u*v
        return self.rem(c)

    def sine(self,t):
        k=F(t)*self.m/360; assert k.denominator==1
        p=[0]*self.m; k=int(k)%self.m
        p[k]+=1; p[-k%self.m]-=1
        return self.rem(p)


def field_for(q):
    d=reduce(lcm,(F(x).denominator for x in (*q,90)),1)
    g=reduce(gcd,(int(x*d) for x in (*q,90)))
    return Field(360*d//g)


@lru_cache(None)
def walls(q):
    # Determine the multiplicity of the fourth angle from the first three.
    hs=[]
    for a in range(int(180//q[0])+1):
        for b in range(int((180-a*q[0])//q[1])+1):
            for c in range(int((180-a*q[0]-b*q[1])//q[2])+1):
                d=(180-a*q[0]-b*q[1]-c*q[2])/F(q[3])
                if d>=0 and d.denominator==1: hs.append((a,b,c,int(d)))
    used={i for h in hs for i,n in enumerate(h) if n}
    edges=tuple(i for i in range(4) if i in used and (i+1)%4 in used)
    def corner(v):
        occurrences=[i for i,n in enumerate(v) for _ in range(n)]
        ports=lambda i: int(i in edges)+int((i-1)%4 in edges)
        if len(occurrences)==1: return ports(occurrences[0])==2
        return sum(ports(i)>0 for i in occurrences)>=2
    phis=set()
    for h in hs:
        for u in product(*(range(n+1) for n in h)):
            t=sum(n*a for n,a in zip(u,q))
            if not 0<t<=90: continue
            v=tuple(a-b for a,b in zip(h,u))
            if corner(u) and corner(v): phis.add(F(t))
    return edges,tuple(sorted(phis))


def dot(a,b): return sum(x*y for x,y in zip(a,b))


def gram_solve(gram,rhs,idx):
    """Solve the normal equations by Bareiss elimination. Return None for dependent columns."""
    n=len(idx)
    a=[[gram[i][j] for j in idx]+[rhs[i]] for i in idx]
    prev=1
    for k in range(n-1):
        p=a[k][k]
        if not p: return None
        for i in range(k+1,n):
            for j in range(k+1,n+1):
                v=a[i][j]*p-a[i][k]*a[k][j]
                a[i][j],rem=divmod(v,prev); assert not rem
            a[i][k]=0
        prev=p
    if not a[-1][-2]: return None
    x=[F(0)]*n
    for i in range(n-1,-1,-1):
        x[i]=(F(a[i][-1])-sum(a[i][j]*x[j] for j in range(i+1,n)))/a[i][i]
    return x


def primitive(v):
    den=reduce(lcm,(F(x).denominator for x in v),1)
    a=[int(x*den) for x in v]; g=reduce(gcd,a,0)
    return tuple(x//g for x in a) if g else tuple(a)


def certificate(cols,b):
    """Return ('primal',x) or ('dual',y) and check the witness by dot products."""
    n=len(cols); d=len(b)
    def dual(y):
        return all(dot(y,c)>=0 for c in cols) and dot(y,b)<0
    y=primitive([-x for x in b])
    if dual(y): return 'dual',y
    if not any(b): return 'primal',(F(0),)*n
    gram=[[dot(u,v) for v in cols] for u in cols]
    rhs=[dot(c,b) for c in cols]
    # A nonnegative least-squares optimum can be represented by independent active columns.
    for k in range(min(n,d),0,-1):
        for idx in combinations(range(n),k):
            x=gram_solve(gram,rhs,idx)
            if x is None or any(t<0 for t in x): continue
            r=[sum(x[j]*cols[idx[j]][i] for j in range(k))-b[i] for i in range(d)]
            if not any(r):
                ans=[F(0)]*n
                for i,v in zip(idx,x): ans[i]=v
                assert all(sum(ans[j]*cols[j][i] for j in range(n))==b[i] for i in range(d))
                return 'primal',tuple(ans)
            y=primitive(r)
            if dual(y): return 'dual',y
    raise AssertionError('no projection certificate found')


def systems(q,L):
    f=field_for(q); edges,phis=walls(tuple(map(F,q)))
    dirs=[F(0)]
    for a in q[1:]: dirs.append(dirs[-1]+180-a)
    area=f.add(*(f.mul(f.mul(L[i],L[j]),f.sine(dirs[j]-dirs[i]))
                 for i,j in combinations(range(4),2)))
    pairs=[f.mul(L[i],L[j]) for i,j in combinations_with_replacement(edges,2)]
    for phi in phis:
        yield phi,[f.mul(p,f.sine(phi)) for p in pairs],area


def cofactor(q,r):
    """Reconstruct the length cofactors from just the angle order and short relation."""
    f=field_for(q); dirs=[F(0)]
    for a in q[1:]: dirs.append(dirs[-1]+180-a)
    out=[]
    for i in range(4):
        j,k,l=[v for v in range(4) if v!=i]
        terms=((r[j],dirs[l]-dirs[k]),(-r[k],dirs[l]-dirs[j]),
               (r[l],dirs[k]-dirs[j]))
        out.append(f.add(*(tuple((-1)**i*c*v for v in f.sine(t)) for c,t in terms)))
    return out


def verify(cols,b,kind,w):
    if kind=='dual':
        return len(w)==len(b) and dot(w,b)<0 and all(dot(w,c)>=0 for c in cols)
    if kind=='primal':
        return len(w)==len(cols) and all(x>=0 for x in w) and all(
            sum(w[j]*cols[j][i] for j in range(len(cols)))==b[i] for i in range(len(b)))
    return False


def main():
    p=argparse.ArgumentParser()
    p.add_argument('--compare',action='store_true',help='compare each case with the simplex test in nc_products')
    p.add_argument('--certificates',action='store_true',help='emit a JSON Lines separation certificate for each rejected angle')
    p.add_argument('--verify',action='store_true',help='verify JSON Lines certificates from standard input')
    args=p.parse_args()
    if args.verify:
        n=0
        for line in sys.stdin:
            if line.strip():
                d=json.loads(line)
                q=tuple(map(F,d['q'])); L=cofactor(q,d['r'])
                options={p:(cols,b) for p,cols,b in systems(q,L)}
                cols,b=options[F(d['phi'])]
                assert list(map(list,cols))==d['cols'] and list(b)==d['target']
                assert verify(cols,b,d['kind'],d['w']); n+=1
        print('verified',n); return
    # Share only the candidate list. Recompute the area, wall angles and cone certificates here.
    from marked_seams import filtered, orders, ANGLES, SKIP
    if args.compare:
        from nc_products import products, wall_options
    counts=[0,0,0,0,0,0]; missing=0
    for z in ANGLES:
        z=tuple(sorted(z))
        if z in SKIP: continue
        for q in orders(z):
            _,keep=filtered(q)
            for L,r in keep:
                counts[0]+=1
                edges,phis=walls(tuple(map(F,q)))
                if args.compare:
                    e,p=wall_options(tuple(map(F,q)))
                    assert (edges,phis)==(e,p),(q,edges,phis,e,p)
                passed=[]
                for phi,cols,b in systems(q,L):
                    kind,w=certificate(cols,b)
                    assert verify(cols,b,kind,w)
                    if kind=='primal':
                        passed.append(phi); counts[4]+=1
                    else:
                        counts[3]+=1
                        if args.certificates:
                            print(json.dumps(dict(q=list(map(str,q)),r=r,phi=str(phi),cols=cols,
                                                  target=b,kind=kind,w=w),separators=(',',':')))
                    counts[2]+=1
                if passed: counts[1]+=1
                if not phis: counts[5]+=1
                if args.compare:
                    assert passed==products(q,L),(q,r,passed,products(q,L)); missing+=1
    if args.certificates:
        print('summary',counts,'compared',missing,file=sys.stderr)
    else:
        print('candidates,passed,angle systems,dual,primal,no wall angle:',counts,'compared',missing)


if __name__=='__main__':
    main()
