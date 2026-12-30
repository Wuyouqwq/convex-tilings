"""Search a one-parameter family at fixed angles using right limits and separate tests at each breakpoint."""
from functools import lru_cache
from math import gcd


def plus(a,b):
    return tuple(x+y for x,y in zip(a,b))


class Cell:
    # s^2=A+B*s; 30: s=sqrt(3), 36: s=(1+sqrt(5))/2.
    # The endpoint (u,v,d) denotes (u+v*s)/d with d > 0.
    def __init__(self,m,lo=(0,0,1),point=False):
        assert m in (10,12)
        self.m=m
        self.A,self.B=(3,0) if m==12 else (1,1)
        self.lo,self.point=lo,point
        self.end=self.hi=(-self.B,1,self.A)
        assert lo[2]>0 and self.compare(lo,(0,0,1))>=0 and self.compare(lo,self.end)<0

    def sign(self,u,v):
        a,b=self.A,self.B
        x=2*u+v*b
        if not v: return (x>0)-(x<0)
        if x*v>=0: return 1 if v>0 else -1
        return (1 if v>0 else -1)*(1 if v*v*(b*b+4*a)>x*x else -1)

    def compare(self,t,h):
        u,v,d=t
        a,b,c=h
        return self.sign(u*c-a*d,v*c-b*d)

    def times_s(self,t):
        u,v,w,x=t
        a,b=self.A,self.B
        return (a*v,u+b*v,a*x,w+b*x)

    def lengths(self):
        u,v,d=self.lo
        p=(d,0,0,0) if self.point else (1,0,0,0)
        r=(u,v,0,0) if self.point else (0,0,1,0)
        q=tuple(x-y for x,y in zip(p,self.times_s(r)))
        y=tuple(x-z for x,z in zip(self.times_s(p),r))
        return p,q,r,y

    def check(self,t):
        u,v,w,x=t
        if not w and not x: return self.sign(u,v)
        assert not self.point
        a,b=self.A,self.B
        i,j,k=self.lo
        val=self.sign(k*u+w*i+a*x*j,k*v+x*i+(w+b*x)*j)
        slope=self.sign(w,x)
        if val*slope<0:
            # -(u+v*s)/(w+x*s)
            m,n,d=a*v*x-u*(w+b*x),u*x-w*v,w*(w+b*x)-a*x*x
            assert d
            if d<0: m,n,d=-m,-n,-d
            if self.compare((m,n,d),self.hi)<0:
                g=gcd(m,n,d)
                self.hi=m//g,n//g,d//g
                assert self.compare(self.hi,self.lo)>0
        return val or slope

def make_geometry(cell,control_angles=None):
    m=cell.m
    angles=control_angles or [1,m//2-2,m//2-1,2]
    assert len(angles)==4 and sum(angles)==m and all(0<a<m//2 for a in angles)
    # In the basis (1, exp(i*alpha)), the projection det(unit_j,P)/sin(alpha) is affine in r.
    zero=(0,0,0,0)
    origin=zero+zero
    def neg(t): return tuple(-x for x in t)
    def rotate(v):
        x,y=v[:4],v[4:]
        return neg(y)+plus(x,cell.times_s(y))
    def orbit(t):
        v=t+zero
        out=[]
        for _ in range(m):
            out.append(v)
            v=rotate(v)
        assert v==out[0]
        return out
    shifts=[orbit(t) for t in cell.lengths()]

    @lru_cache(None)
    def proj(v,j):
        if not j: return v[4:]
        x,y=v[:4],v[4:]
        return proj(plus(y,cell.times_s(x))+neg(x),j-1)

    @lru_cache(None)
    def sign(t): return cell.check(t)

    @lru_cache(None)
    def side(a,b,j):
        if a==b: return 0
        return sign(tuple(x-y for x,y in zip(proj(a,j),proj(b,j))))

    # Integer approximations only order the gaps. Every geometric predicate uses exact signs.
    @lru_cache(None)
    def rank_coord(P,f):
        u,v,w,x=(a-b for a,b in zip(proj(P,0),proj(P,f)))
        i,j,k=cell.lo
        S=1732051 if m==12 else 1618034
        h=1000000
        return (h*u+S*v)*k*h+(h*w+S*x)*(h*i+S*j+k)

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
        f=phi
        assert 0<f<m//2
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
                return (rank_coord(P,f),n,j)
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
                    # Include tests for distinct symbolic points coinciding at an isolated parameter value.
                    if not cell.point:
                        for V in nxt:
                            assert side(R,V,0) or side(R,V,1)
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



def test(m,f,lo=(0,0,1),point=False,depth=36,cap=4000,mode=1):
    cell=Cell(m,lo,point)
    run=make_geometry(cell)
    res=run(f,depth,cap,mode)
    return res,cell.hi


def cover(m,f,mode=1):
    lo=(0,0,1)
    field=Cell(m)
    while lo!=field.end:
        if lo!=(0,0,1):
            (unresolved,n,d),_=test(m,f,lo,point=True,mode=mode)
            if unresolved: raise RuntimeError(('point',m,f,lo,n,d))
            yield 'point',lo,lo,n,d
        (unresolved,n,d),hi=test(m,f,lo,mode=mode)
        if unresolved: raise RuntimeError(('interval',m,f,lo,hi,n,d))
        assert field.compare(lo,hi)<0 and field.compare(hi,field.end)<=0
        yield 'interval',lo,hi,n,d
        lo=hi


def main():
    from pathlib import Path
    import argparse
    arg=argparse.ArgumentParser(description=__doc__)
    arg.add_argument('--save',action='store_true',help='write the table of intervals and points')
    arg.add_argument('--alternate',action='store_true',help='use the alternative gap order')
    args=arg.parse_args()
    if not __debug__: raise RuntimeError('enable Python assertions')
    if args.alternate and args.save: raise ValueError('only the default order can be saved')
    rows=['alpha\tphi\ttype\tleft\tright\tnodes\tdepth\tresult']
    for m,f in [(12,1),(12,2),(12,3),(10,1),(10,2)]:
        alpha=360//m
        data=list(cover(m,f,mode=int(not args.alternate)))
        for typ,l,r,n,d in data:
            rows.append(f'{alpha}\t{f*alpha}\t{typ}\t{l}\t{r}\t{n}\t{d}\tDEAD')
        print(alpha,f*alpha,'intervals',(len(data)+1)//2,'points',len(data)//2,
              'nodes',sum(t[-2] for t in data),'max_depth',max(t[-1] for t in data),
              'max_nodes',max(t[-2] for t in data),flush=True)
    if args.save:
        path=Path(__file__).with_name('cyclic-cells.tsv')
        path.write_text('\n'.join(rows)+'\n',encoding='utf-8')
    print('covered',len(rows)-1,'open 0')


if __name__=='__main__':
    main()
