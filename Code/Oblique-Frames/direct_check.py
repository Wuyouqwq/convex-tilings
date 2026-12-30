"""Check the noncyclic angle rows directly, bypassing the area cone and the list of 731 candidates."""
from argparse import ArgumentParser
from fractions import Fraction
from collections import Counter
from itertools import product
from finite_nc import groups
from finite_count import count, orders
from marked_seams import marked_rows
from corner_wedge import make_geometry
from angle_rows import candidates, inventory


def frame_angles(q):
    # Both endpoints of a possible wall edge must occur in half-turns. This works with repeated angles.
    hs=list(groups(q))
    endpoints={i for h in hs for i in range(4) if h[i]}
    wall={i for i in range(4) if i in endpoints and (i+1)%4 in endpoints}
    port=[int(i in wall)+int((i-1)%4 in wall) for i in range(4)]
    def feasible(u):
        if sum(u)==1:
            return port[u.index(1)]==2
        return sum(k for k,p in zip(u,port) if p)>1
    out=set()
    for h in hs:
        for u in product(*(range(n+1) for n in h)):
            angle=sum(n*t for n,t in zip(u,q))
            if 0<angle<=90 and feasible(u) and feasible(tuple(x-y for x,y in zip(h,u))):
                out.add(angle)
    return sorted(out)


def main():
    if not __debug__:
        raise RuntimeError('enable Python assertions and omit -O and -OO')
    parser=ArgumentParser(description=__doc__)
    parser.add_argument('--tsv',action='store_true',help='write one row per wedge search to standard output')
    table=parser.parse_args().tsv
    if table:
        print('angles_deg\trelation\tframe_angle_deg\ttested_angle_deg\tnodes\tdepth\tresult')
    lines,points=candidates()
    good_lines=[l for l in lines if inventory(*zip(*l))]
    h=Fraction(1,2)
    assert good_lines==[((0,h),(h,h),(h,1),(1,0))]
    points=sorted(p for p in points if inventory(p,p))
    assert len(points)==17
    totals=Counter()
    for point in points:
        z=tuple(t*180 for t in point)
        stats=Counter()
        for q in orders(z):
            phis=frame_angles(q)
            stats['orders']+=1
            if not phis:
                continue
            stats['wall_orders']+=1
            short=marked_rows(q)
            stats['rows']+=len(short)
            selected,dep,amb,_=count(q,collect=True,short_rows=short)
            assert not dep and not amb,(q,dep,amb)
            stats['shapes']+=len(selected)
            for L,r in selected:
                wedge=make_geometry(q,L)
                for phi in phis:
                    stats['pairs']+=1
                    for angle in dict.fromkeys((phi,180-phi)):
                        ok,n,d=wedge(angle,depth=32,cap=25000,mode=1)
                        stats['searches']+=1
                        stats['nodes']+=n
                        stats['maxdepth']=max(stats['maxdepth'],d)
                        stats['maxnodes']=max(stats['maxnodes'],n)
                        if table:
                            print(','.join(map(str,q)),','.join(map(str,r)),phi,angle,n,d,
                                  'OPEN' if ok else 'DEAD',sep='\t')
                        if not ok:
                            break
                    if ok:
                        stats['open']+=1
                        print('OPEN',q,r,phi,flush=True)
        for key,v in stats.items():
            if key.startswith('max'):
                totals[key]=max(totals[key],v)
            else:
                totals[key]+=v
        if not table:
            print(' '.join(map(str,z)),dict(stats),flush=True)
    if not table:
        print('total',dict(totals))
    assert totals==Counter(orders=49,wall_orders=40,rows=481,shapes=205,
                           pairs=401,searches=401,nodes=50249,maxdepth=17,maxnodes=5284)
    assert totals['open']==0


if __name__=='__main__':
    main()
