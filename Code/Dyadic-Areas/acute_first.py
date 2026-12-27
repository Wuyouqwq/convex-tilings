"""Four fan classes, two marked ends, equal perpendiculars and adjacent groups. Rebuild the expected tables from fan words."""
from itertools import product,permutations
from collections import defaultdict,Counter
from functools import lru_cache
import acute_base as A
from acute_base import (O5,W,L,M,H,Two,F,arm,v,mon,neg,normal,mulm,inv,addvec,
                        valid,vary,refine,mul,add,irrf,outside,strip,divide,slope)

def seeds():
    """Triples (t, long term, short term) at the other position of the T-leaf group adjoining a short perpendicular at risk."""
    out=set()
    for t,raw in (
        ((-1,-1,0,0,1),"1406 1436 1457 7557 7560"),
        ((-1,-1,2,0,0),"4157 7557"),
        ((-1,1,-2,0,1),"1406 1436 1441"),
        ((-1,1,0,0,0),"7541 7557"),
        ((1,-1,0,1,0),"1406 1436 1457"),
    ):
        for seq in raw.split():
            out.add((t,tuple(map(int,seq[:2])),tuple(map(int,seq[2:]))))
    return out

Q17=((20,8),(-32,-40),(64,29),(-32,-23),(17,0))
Q46=((88,56),(-304,-252),(612,402),(-662,-392),(472,200),(-188,-59),(46,0))
Q49=((88,48),(-272,-184),(440,338),(-448,-378),(330,229),(-178,-57),(49,0))

def rows():
    """Include the 24 rows already canceled against M.W and retain case D, S 147506."""
    d,u,s,r=(-1,1,0,0,0),(-1,-1,0,0,1),(-1,1,-2,0,1),(-1,-1,2,0,0)
    a,b=(1,-1,0,1,0),(0,-1,2,0,0)
    for tr,f,t,codes,p in (
        ("11021",0,d,"757557",()),
        ("11021",3,u,"067557 751406 751441 757557",()),
        ("11022",0,(1,-1,0,0,0),"757557",Q17),
        ("11121",3,a,"751400 751441 757557",()),
        ("20021",3,d,"147557",()),
        ("20021",3,(1,-3,2,0,0),"751457",Q17),
        ("21020",0,s,"147506",()),
        ("21020",3,r,"751414 751457",()),
        ("21131",3,b,"577557 757557",()),
        ("30021",1,a,"757557",()),
        ("30021",2,d,"147557",()),
        ("30022",1,d,"757557",Q46),
        ("30120",2,r,"751414 751457",()),
        ("30121",2,d,"757557",()),
        ("31131",2,b,"577557 757557",()),
    ):
        for key in codes.split():
            P,Q,B=(tuple(map(int,key[a:a+2])) for a in (0,2,4))
            yield tuple(map(int,tr)),f,t,"MW" if f else "MS",P,Q,B,p,False

def templates():
    for name in ('ADD','DDDE','AEE','DEEE'):
        T = name in ('AEE','DEEE')
        for seq in set(permutations(tuple("ABDE".index(k) for k in name))):
            for a in product(*[[2*i,2*i+1] for i in seq]):
                word = [j for i in a for j in (i,i^1)]
                mirror = any(word[u-1]==word[u]==4 for u in range(2,len(word),2))
                for items in product(*(arm(i) for i in word)):
                    z = tuple(sum(x[::2])-sum(x[1::2]) for x in zip(*(a[0] for a in items)))
                    ends = tuple(zip(word,(x[1] for x in items)))
                    yield T,mirror,z,ends

def code(i,j):
    return j,i,1-j,1-i

def tables(clean):
    marks=defaultdict(set)
    low=defaultdict(set)
    high=defaultdict(set)
    for T,mirror,z,arms in templates():
        if mirror and clean:continue
        P,Q=arms[0],arms[-1]
        high[Q[::-1]].add((z,T,P))
        for p,arm0 in enumerate(arms[:-1]):
            if arm0 not in ((0,2),(6,3)):continue
            f=int(arm0[0]==0)
            op=arms[p+1 if p%2 else p-1]
            if not p and T:marks[f].add((inv(z),op[::-1]))
            low[f].add((z,T,P,Q,(-1)**p,op,not p))
    return marks,low,high

def mv(t,u):
    return tuple(x*u for x in t)

def sources(marks):
    for i,j in product(range(2),repeat=2):
        for y,op in marks[j]:
            yield (0,i,j,y),y,op
        for f in (1,2,3):
            a0=code(i,j)
            n=3-a0[f]
            for a in range(n+1):
                y=addvec((H if n==2 else M),mv(addvec(L,inv(M)),2*a-n))
                if f==1 and (a<n-1 or j and a==n):continue
                if n==3 and f>1 and a>=2:continue
                if f==2 and i>j and a:continue
                if f==3 and i>=j and not a:continue
                yield (f,i,j,n,a),y,(1,4) if a else (7,5)
    yield (-1,1,1), Two, None

def marker(X,y,g):
    f,i,j=X[:3]
    if f<0:return mon(y),mon(),v(y)
    r=mon(mv(W,2*(j-i)))
    d=mon(y)+neg(mon())
    n,h=((mon()+mon(y),mon()),(mon(),neg(d)),(d,r),(mon(),mulm(r,d)))[f]
    nr=mulm(n,r)
    z,q=((n+neg(h),h),(n+neg(h),n),(h+nr,h),(h+nr,nr))[g]
    u=v(y)
    assert u%2
    lo=min(0,u)
    mid=min(4 if i==j else 2,u)
    return z,q,(None,u-lo,mid,mid-lo)[f^g]
@lru_cache(None)
def eq(num,den,z,e,t,s,Ht):
    if e<0:num,den=den,num
    return normal(mulm(mon(z,-1 if s else 1),num)
                  +mulm(mon(t,-1 if Ht else 1)+neg(mon()),den))

def first(positions):
    S,low,high=tables(True)
    HH,low0,high0=tables(False)
    for t,a,u,b,q in A.high:
        if not v(t):high0[q,b].add((t,False,(a,u)))
    for X,y,op in sources(S):
        f,i,j=X[:3]
        for g in ((2,) if f<0 else range(4)):
            if g==f:continue
            if f>0 and g==0 and X[-1] and code(i,j)[f^1]:continue
            num,den,m=marker(X,y,g)
            for z,T,P,Q,e,opp,edge in (low if f>=0 else low0)[code(i,j)[g]]:
                if not g and not T:continue
                if g^f==1:
                    if edge or f>0 and not T:continue
                    if g*f==0 and opp!=op:continue
                    if g*f!=0 and not (opp==(1,4) and X[-1] or opp==(7,5) and X[-1]<X[-2]):continue
                if g==1 and f>0 and not edge and opp[1] in (2,3):continue
                if g==1 and f!=0 and j and not edge and opp[1] not in (6,7):continue
                if f>=0 and not edge and g>1 and code(i,j)[g^1] and opp==(4,1):continue
                if edge:P=P[0],(0 if code(i,j)[g^1] else 6)
                same=T and g!=0
                lo=e*m+v(z)
                for t,Ht,B in (high if f>=0 else high0)[Q]:
                    if same and Ht or not same and not Ht and not valid(P[1],B[1]):continue
                    if g==1 and j and edge and B[1] not in (6,7):continue
                    if f>0 and (P[1] in (2,3) or B[1] in (2,3)):continue
                    pair=(0,lo,v(t))
                    if pair.count(min(pair))==1:continue
                    p=eq(num,den,z,e,t,same,Ht)
                    if not p and f>0 and not edge:
                        positions[X,g,P,Q,B].add(opp)
                    yield p,(X,g,t,T,Ht,P,Q,B,edge)


def next_poly(Mrows):
    S,low,high=tables(True)
    idx=defaultdict(set)
    for isT,mirror,z,arms in templates():
        pairs=[(arms[k-1],arms[k],isT and k==0) for k in range(0,len(arms),2)]
        for j in range(len(pairs)):
            for k in range(j+1,len(pairs)):
                if isT and j:continue
                if any(a[0]==b[0]==4 and i not in (j,k) for i,(a,b,t0) in enumerate(pairs)):continue
                for x,y in ((j,k),(k,j)):
                    for ix in (0,1):
                        p=pairs[x][ix],pairs[x][1-ix],pairs[x][2]
                        for iy in (0,1):
                            shared,other,axis=pairs[y][iy],pairs[y][1-iy],pairs[y][2]
                            for t,H0,arm0 in high[shared]:
                                if axis and H0 or not axis and not H0 and not valid(arm0[1],other[1]):continue
                                idx[p].add((z,ix,iy,t,H0,axis))
    def cmp(t,ax,T,rev):
        assert v(t)!=0
        r=mon(t,1 if T or ax else -1)+mon(O5,-1 if ax else 1)
        m=min(0,v(t))
        return (mon(),r,-m) if rev else (r,mon(),m)
    for row in Mrows:
        tr,g,t,kind,P,Q,B,p,e=row
        for z,ix,iy,t2,T,axis in idx[B[::-1],P[::-1],g==0]:
            a,b,u=cmp(inv(t),g==0,False,ix)
            x,y,w=cmp(t2,axis,T,iy)
            if u+w!=v(z):continue
            yield normal(mulm(a,x)+neg(mulm(mon(z),mulm(b,y)))),row

def psign(p,x,d=1,sgn=1):
    r,s=(sum(v[j]*x**i*d**(len(p)-1-i) for i,v in enumerate(p)) for j in (0,1))
    return A.sign((r,s*sgn))

splits=(
 ((6,2),(-4,-20),(28,14),(-10,-15),(7,0)),
 ((20,8),(-32,-40),(62,35),(-30,-29),(17,0)),
 ((4,0),(-4,-4),(6,3),(-4,-1),(1,0)),
 ((18,6),(-22,-26),(34,16),(-10,-15),(7,0)),
 ((4,3),(-4,-3),(1,0)),
 ((0,4),(-4,-12),(14,16),(-22,-9),(12,5),(-5,-1),(1,0)),
 ((-12,-8),(28,20),(-24,-17),(6,5),(1,0)),
 ((4,4),(-8,-12),(14,9),(-10,-3),(3,0)),
 ((6,0),(-6,-4),(4,4),(-2,-2),(1,0)),
)

images=((7,3),(7,4),(17,6),(17,11),(23,5),(23,18),(31,8),(31,23),
        (41,17),(47,7),(47,40),(71,12),(73,32),(79,9),(89,25),(103,65))
def d8(p):
    # At the specified prime the reduction is square-free, has no linear or quadratic factor and has exactly one cubic factor.
    d={(8,0):(73,32,-46),(16,0):(7,4,-56),(24,0):(47,7,-69)}
    if len(p)!=9 or p[0] not in d or p[-1]!=(19,-11):return False
    l,c,x0=d[p[0]]
    q=[(a+b*c)%l for a,b in p]
    assert q[-1] and A.coprimef(q,[j*q[j]%l for j in range(1,9)],l)
    x=[0,1]
    for e in (0,0,3):
        x=A.xp(x,q,l,l)
        r=x+[0]*max(0,2-len(x))
        r[1]=(r[1]-1)%l
        while r and not r[-1]:r.pop()
        a,b=q,r
        while b:a,b=b,A.remf(a,b,l)
        assert len(a)-1==e
    assert psign(p,x0,128,-1)*psign(p,x0+1,128,-1)<0
    return True

def basic(p):
    return not slope(p) or vary(p)<2 or refine(p,8)<2

def remainder(p):
    p=strip(p)
    if basic(p):return 'strip'
    irr=any(irrf(p,l,c) for l,c in images)
    if irr and (len(p)%2==0 or outside(p)):return 'bad'
    if d8(p):return '3+5'
    for s in splits:
        if len(s)>=len(p):continue
        r,q=divide(p,s)
        if not r and vary(s)<2 and vary(q)<2:return 'split'
    assert irr
    if not divide(p,Q17)[0]:return 'Q17'
    if not divide(p,Q46)[0]:return 'Q46'
    if not divide(p,Q49)[0]:return 'Q49'
    if p==((12,8),(-36,-20),(50,15),(-32,-5),(9,0)):
        return 'odd'
    if p==((8,0),(-16,-8),(16,20),(-12,-24),(50,-12),(-30,10),(42,-27)):
        assert psign(p,1)>0 and psign(p,11,10)<0
        return 'Q51'
    raise AssertionError(p)

def check_de():
    # Mark 147506 in case D as EB. Check the lower fan, opposite arm and upper fan.
    got=set()
    X=(2,1,0,2,0)
    y=(-1,-1,2,0,0)
    u,b,_=marker(X,y,0)
    t=(-1,1,-2,0,1)
    P,Q,B=(1,4),(7,5),(0,6)
    word=lambda arms:''.join(str(a) for a,c in arms)
    high={word(a) for Ht,mir,z,a in templates()
          if not Ht and not mir and a[0]==B and a[-1]==Q[::-1] and z==t}
    assert high=={'014545'}
    for T,mir,z,a in templates():
        if not T or mir or a[0]!=P or a[-1]!=Q:continue
        for j,h in enumerate(a):
            if h!=(6,3):continue
            f=eq(u,b,z,(-1)**j,t,False,False)
            # This row can only be an identity.
            if not f:got.add((word(a),j,a[j+1 if j%2 else j-1]))
    assert got=={('106767',2,(0,2)),('106767',4,(7,5))}

def summary(tag,by):
    k=Counter()
    left=[]
    for p,table in by.items():
        if not p or basic(p):continue
        if tag=='next' and all(x[-2]==Q17 for x in table):
            assert divide(p,Q17)[0]
            k['Q17pin']+=1
            continue
        label=remainder(p)
        k[label]+=1
        if label.startswith('Q'):
            left.extend((label,r) for r in table)
    wanted={'H':(1789,318,0,0),'S':(164737,36774,24,0),'M':(23221,6293,32,75),'next':(2220,1359,0,21)}
    assert (sum(map(len,by.values())),len(by)-int(() in by),len(by[()]),sum(k.values()))==wanted[tag]
    print(tag,sum(map(len,by.values())),len(by)-int(() in by),len(by[()]),dict(sorted(k.items())))
    return left

def verify():
    if not __debug__:raise ValueError('Keep assertions enabled')
    assert all(c*c%q==2 and all(q%h for h in range(2,q)) for q,c in images)
    assert psign(Q49,1)>0 and psign(Q49,6,5)<0
    assert psign(Q17,1)>0 and psign(Q17,11,10)<0
    tab={k:defaultdict(set) for k in ('H','S','M','next')}
    positions=defaultdict(set)
    for p,r in first(positions):
        f=r[0][0]
        tab['H' if f<0 else 'S' if not f else 'M'][p].add(r)
    for p,r in next_poly(set(rows())):tab['next'][p].add(r)
    for tag in ('H','S'):
        assert not summary(tag,tab[tag])
    assert not tab['H'][()]
    start=set()
    for X,g,t,T,Ht,P,Q,B,edge in tab['S'][()]:
        assert not T and Ht and g in (1,2)
        if edge:
            assert g==2
        else:
            start.add((t,P[::-1],B[::-1]))
    assert start==seeds()

    extra=summary('M',tab['M'])
    found=set()
    active=set()
    for label,(X,g,t,T,Ht,P,Q,B,edge) in extra+[('',r) for r in tab['M'][()]]:
        assert T and not Ht
        if label=='Q49':
            assert X==(2,1,0,2,0) and g==0
            continue
        if label=='Q17' and X[0]==3:
            assert X==(3,0,0,2,1) or X==(3,0,1,2,2) and t==(1,-1,0,0,0) and g!=0
            continue
        if edge:
            active.add((X,g))
        else:
            q={'Q17':Q17,'Q46':Q46,'':()}[label]
            found.add((X,g,t,'MW' if g else 'MS',P,Q,B,q,edge))
    assert all((X,g^1) not in active for X,g in active)
    assert found==set(rows()),found^set(rows())
    for key,codes,arm0 in (((1,1,0,2,1),('067557','751406','751441'),(6,0)),
                           ((1,1,1,2,1),('751400','751441'),(6,3))):
        for seq in codes:
            P,Q,B=(tuple(map(int,seq[a:a+2])) for a in (0,2,4))
            assert positions[key,3,P,Q,B]=={arm0}
    check_de()

    extra=summary('next',tab['next'])
    assert not tab['next'][()]
    for label,(X,g,t,kind,P,Q,B,q,edge) in extra:
        if label=='Q49':
            assert X==(2,1,0,2,0) and g==0
        else:
            assert label=='Q51' and t==(1,-1,0,1,0) and kind=='MW'
    direct=set()
    for a,b in product(found,repeat=2):
        if a[1] or not b[1]:continue
        if a[4:7]==(b[4][::-1],b[6][::-1],b[5][::-1]):
            direct.add(addvec(a[2],b[2]))
    assert direct=={(-1,0,2,0,0),(1,-2,2,0,0)}
    print('seeds, M rows',len(start),len(found))
    print('OK')

if __name__=='__main__':
    verify()

