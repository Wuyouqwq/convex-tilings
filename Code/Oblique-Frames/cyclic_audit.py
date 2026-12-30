"""Replay the cyclic cells without root finding, sharing the wedge geometry of cyclic_grid."""
from ast import literal_eval
from csv import DictReader
from itertools import groupby, permutations
from math import isqrt
from pathlib import Path
from cyclic_grid import Cell, make_geometry


def sign_at(m,t,l):
    # Clear denominators to obtain a+b*sqrt(D). Use integer square roots in place of Cell.sign.
    u,v,w,x=t
    i,j,k=l
    assert k>0 and m in (10,12)
    if m==12:
        a=k*u+i*w+3*j*x
        b=k*v+i*x+j*w
        d=3
    else:
        a=2*(k*u+i*w+j*x)+k*v+i*x+j*(w+x)
        b=k*v+i*x+j*(w+x)
        d=5
    if not b:
        return (a>0)-(a<0)
    n=isqrt(d*b*b)
    floor=a+(n if b>0 else -n-1)
    return 1 if floor>=0 else -1


class Segment(Cell):
    def __init__(self,m,l,r):
        self.m,self.lo,self.stop,self.point=m,l,r,l==r
        self.A,self.B=(3,0) if m==12 else (1,1)

    def check(self,t):
        # Opposite endpoint signs would invalidate the proposed cell.
        a=sign_at(self.m,t,self.lo)
        b=sign_at(self.m,t,self.stop)
        assert a*b>=0,(self.lo,self.stop,t)
        return a or b


def replay():
    path=Path(__file__).with_name('cyclic-cells.tsv')
    with path.open(encoding='utf-8') as f:
        rows=list(DictReader(f,delimiter='\t'))
    keys=[]
    total=0
    for key,group in groupby(rows,lambda t:(int(t['alpha']),int(t['phi']))):
        keys.append(key)
        alpha,phi=key
        m=360//alpha
        prev=(0,0,1)
        for idx,row in enumerate(group):
            l,r=map(literal_eval,(row['left'],row['right']))
            assert l==prev and r[2]>0 and row['result']=='DEAD'
            if idx%2:
                assert row['type']=='point' and l==r
            else:
                assert row['type']=='interval'
                i,j,k=l
                u,v,w=r
                assert sign_at(m,(k*u-w*i,k*v-w*j,0,0),l)>0
            cell=Segment(m,l,r)
            unresolved,n,d=make_geometry(cell)(phi//alpha,36,4000,1)
            assert not unresolved and n==int(row['nodes']) and d==int(row['depth'])
            prev=r
            total+=n
        assert idx%2==0 and prev==((0,1,3) if m==12 else (-1,1,1))
        print('replayed',key,idx+1,flush=True)
    assert keys==[(30,30),(30,60),(30,90),(36,36),(36,72)]
    print('verified',len(rows),'nodes',total)


def controls():
    # Try a square, three rhombi and the T_{1/2} kite in both search orders, with all shifts and reversals.
    one=(1,0,0,0)
    root=(0,1,0,0)
    count=0
    for m,f,angles,lengths in [
        (12,3,[3]*4,[one]*4),
        (12,2,[2,4,2,4],[one]*4),
        (10,1,[1,4,1,4],[one]*4),
        (10,2,[2,3,2,3],[one]*4),
        (12,2,[2,3,4,3],[root,one,one,root])]:
        for step in (1,-1):
            for start in range(4):
                ids=[(start+j*step)%4 for j in range(4)]
                cell=Segment(m,(1,0,3),(1,0,3))
                cell.lengths=lambda: [lengths[i if step==1 else i-1] for i in ids]
                run=make_geometry(cell,[angles[i] for i in ids])
                for mode in (0,1):
                    unresolved,n,d=run(f,20,4000,mode)
                    assert unresolved and n<4000
                    count+=1
    print('known tilings retained',count)


def reid():
    tiles=[[(0,0),(3,0),(1,2),(0,1)],[(0,1),(2,3),(1,4),(0,4)],
           [(1,2),(3,0),(3,3),(2,3)],[(1,4),(2,3),(3,3),(3,6)],
           [(0,4),(1,4),(2,5),(0,7)],[(0,7),(2,5),(3,6),(3,7)]]
    def signature(t):
        return min(tuple((x-u)**2+(y-v)**2 for x,y in p for u,v in p)
                   for p in permutations(t))
    assert len(set(map(signature,tiles)))==1
    def inside(t,x,y):
        return all((u-a)*(y-6*b)>(v-b)*(x-6*a)
                   for (a,b),(u,v) in zip(t,t[1:]+t[:1]))
    counts=[0]*6
    for i in range(3):
        for j in range(7):
            for dx,dy in [(3,1),(3,5),(1,3),(5,3)]:
                ids=[k for k,t in enumerate(tiles) if inside(t,6*i+dx,6*j+dy)]
                assert len(ids)==1
                counts[ids[0]]+=1
    assert counts==[14]*6
    print('Reid',counts)


if __name__=='__main__':
    if not __debug__: raise RuntimeError('enable Python assertions')
    reid()
    controls()
    replay()
