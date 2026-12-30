"""Check that the wedge search retains these known positive examples."""
from finite_nc import Ring
from corner_wedge import make_geometry

def main():
    if not __debug__:
        raise RuntimeError('enable Python assertions')
    trials=0
    for name,q,m in [('square',(90,90,90,90),4),
                     ('60-degree parallelogram',(60,120,60,120),12),
                     ('60-degree right kite',(60,90,120,90),12)]:
        ring=Ring(m)
        u=ring.S(90)
        if q[0]==90:
            L=(u,u,u,u)
        elif q[1]==120:
            L=(u,ring.scale(2,u),u,ring.scale(2,u))
        else:
            v=ring.scale(2,ring.S(60))
            L=(v,u,u,v)
        phi=q[0]
        high=0
        for k in range(4):
            for step in (-1,1):
                angles=tuple(q[(k+step*i)%4] for i in range(4))
                lengths=tuple(L[(k+step*i-(step<0))%4] for i in range(4))
                test=make_geometry(angles,lengths)
                for mode in (0,1):
                    ok,n,d=test(phi,depth=24,cap=1500,mode=mode)
                    assert ok and d==24 and n<1500,(name,k,step,mode,n,d)
                    trials+=1
                    high=max(high,n)
        print(name, 'retained 16/16, maximum nodes',high)
    assert trials==48

if __name__=='__main__':
    main()
