"""Enumerate convex gaps in an infinite wedge. Only a completely closed search tree rules out a case."""
from fractions import Fraction as F
from math import gcd,lcm
from functools import reduce,lru_cache
from finite_count import sin_bounds
from finite_nc import Ring
from marked_seams import entries


def plus(a,b):
    return tuple(x+y for x,y in zip(a,b))


def setup(q,L):
    den = reduce(lcm,(F(t).denominator for t in (*q,90)))
    g = reduce(gcd,(int(t*den) for t in (*q,90)))
    m = 360*den//g
    ring = Ring(m)
    assert ring.n==len(L[0]) and m%2==0
    unit=F(360,m)
    angles=[int(t/unit) for t in q]
    assert sum(angles)==m
    return m,ring,unit,angles


def make_geometry(q,L):
    m,ring,unit,angles=setup(q,L)
    powers=[ring.norm([0]*j+[1]+[0]*(m-1-j)) for j in range(m)]
    origin=(0,)*ring.n
    # P encodes 2i times a complex coordinate. Each L_i is 2i times a length up to a common real scale.
    # Bound Re(P*zeta**(-j)) by rationals. If the bounds overlap zero, test exact vanishing.
    @lru_cache(None)
    def real_sign(v):
        if not any(v):
            return 0
        lo=hi=0
        for i,a in enumerate(v):
            if not a: continue
            x,y=sin_bounds(90-i*unit)
            if a<0: x,y=y,x
            lo+=a*x
            hi+=a*y
        if lo>0 or hi<0:
            return 1 if lo>0 else -1
        sym=ring.add(*(ring.scale(v[i],ring.add(powers[i],powers[-i])) for i in range(ring.n)))
        assert not any(sym), "interval bounds failed to resolve a nonzero real part"
        return 0

    parity=real_sign(ring.mul(L[0],powers[-1]))
    assert parity in (1,-1)
    shifts=[[ring.scale(parity,ring.mul(length,p)) for p in powers] for length in L]

    @lru_cache(None)
    def height(v,j):
        return -real_sign(ring.mul(v,powers[-j]))

    # Compare integer bounds on each projection first. On overlap use the exact cyclotomic representation.
    scale=10**16
    weights=[]
    for j in range(m):
        line=[]
        for i in range(ring.n):
            lo,hi=sin_bounds(90-(i-j)*unit)
            lower=-(hi*scale).__ceil__()
            upper=-(lo*scale).__floor__()
            line.append((lower,upper))
        weights.append(line)

    @lru_cache(None)
    def bounds(p,j):
        lo=hi=0
        for x,(a,b) in zip(p,weights[j]):
            if x<0: a,b=b,a
            lo+=x*a; hi+=x*b
        return lo,hi

    @lru_cache(None)
    def side(a,b,j):
        if a==b: return 0
        x,y=bounds(a,j)
        u,v=bounds(b,j)
        if x>v: return 1
        if y<u: return -1
        return height(tuple(x-y for x,y in zip(a,b)),j)

    @lru_cache(None)
    def tile(start,i,step,j):
        points=[start]
        dirs=[]
        for _ in range(4):
            dirs.append(j)
            h=i if step==1 else (i-1)%4
            points.append(plus(points[-1],shifts[h][j]))
            i=(i+step)%4
            j=(j+m//2-angles[i])%m
        assert points[-1]==start
        return tuple(points[:-1]),tuple(dirs)

    def inside(P,T):
        return all(side(P,b,d)>=0 for b,d in zip(*T))

    @lru_cache(None)
    def disjoint(T,U):
        return (any(all(side(p,b,d)<=0 for p in U[0]) for b,d in zip(*T))
             or any(all(side(p,b,d)<=0 for p in T[0]) for b,d in zip(*U)))

    @lru_cache(None)
    def mask(d,n):
        return sum(1<<((d+i)%m) for i in range(n))

    @lru_cache(None)
    def occupy(P,T):
        points,dirs=T
        if P in points:
            i=points.index(P)
            return mask(dirs[i],(dirs[i-1]+m//2-dirs[i])%m)
        for b,d in zip(points,dirs):
            if side(P,b,d)==0 and inside(P,T):
                return mask(d,m//2)
        return 0

    can=[True]+[False]*m
    for n in range(1,m+1):
        can[n]=any(n>=a and can[n-a] for a in angles+[m//2])

    @lru_cache(None)
    def gaps(used):
        if not used: return ()
        out=[]
        for j in range(m):
            if (used>>j)&1 or not (used>>((j-1)%m))&1: continue
            n=1
            while not (used>>((j+n)%m))&1:
                n+=1
            if not can[n]: return None
            if n<m//2: out.append((n,j))
        return tuple(out)

    def test(phi,depth=32,cap=6000,mode=0):
        f=int(F(phi)/unit)
        assert f*unit==phi and 0<f<m//2
        stats=[0,0]
        full=(1<<m)-1
        def dfs(tiles,state):
            stats[0]+=1
            stats[1]=max(stats[1],len(tiles))
            choices=[]
            for P,used in state.items():
                holes=gaps(used)
                if holes is None:
                    return False
                for n,j in holes:
                    choices.append((n,P,j))
            if len(tiles)>=depth or not choices or stats[0]>=cap:
                return True
            def rank(item):
                n,P,j=item
                return (bounds(P,0)[0]-bounds(P,f)[0],n,j)
            def options(n,P,j,limit):
                result=[]
                for i,a in enumerate(angles):
                    if a>n or not can[n-a]:
                        continue
                    for step in (-1,1):
                        T=tile(P,i,step,j)
                        if T in result: continue
                        if any(side(b,origin,0)<0 or side(b,origin,f)>0 for b in T[0]):
                            continue
                        if not all(disjoint(T,U) for U in reversed(tiles)):
                            continue
                        result.append(T)
                        if len(result)>=limit: return result
                return result
            order=sorted(choices,key=rank) if mode else sorted(choices)
            next_tiles=options(*order[0],9)
            for item in order[1:]:
                if not next_tiles: return False
                alt=options(*item,len(next_tiles))
                if len(alt)<len(next_tiles): next_tiles=alt
            for T in next_tiles:
                nxt=dict(state)
                for R in T[0]:
                    if R in nxt: continue
                    used=0
                    if not side(R,origin,0): used|=mask(m//2,m//2)
                    if not side(R,origin,f): used|=mask(f,m//2)
                    for U in tiles: used|=occupy(R,U)
                    nxt[R]=used
                for R in nxt:
                    addition=occupy(R,T)
                    assert not nxt[R]&addition
                    nxt[R]|=addition
                if dfs(tiles+(T,),nxt):
                    return True
            return False
        open_case=dfs((),{origin:full^mask(0,f)})
        return open_case,*stats
    return test


def main():
    kept=[]; trials=nodes=high=0; max_nodes=0; shapes=0
    for q,L,r,phis in entries():
        shapes+=1
        test=make_geometry(q,L)
        for phi in phis:
            trials+=1
            row=[]
            for angle in dict.fromkeys([phi,180-phi]):
                for mode in [1,0]:
                    ok,n,d=test(angle,mode=mode)
                    row.append((ok,n,d))
                    nodes+=n;high=max(high,d);max_nodes=max(max_nodes,n)
                    if not ok: break
                if not ok: break
            print(shapes,','.join(map(str,q)),r,str(phi),'tested',row,flush=True)
            if ok:
                kept.append((q,r,phi))
                print('OPEN',','.join(map(str,q)),r,str(phi),row,flush=True)
    print('shapes',shapes,'pairs',trials,'open',len(kept),'nodes',nodes,'depth',high,'max_nodes',max_nodes)
    assert (shapes,trials,len(kept))==(48,93,0)


if __name__=='__main__':
    main()
