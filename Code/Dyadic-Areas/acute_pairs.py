"""Acute case with two marks present. Use only fan generation and integer polynomial arithmetic."""
from collections import Counter,defaultdict
from itertools import product
from functools import lru_cache
from acute_base import (mon,mulm,neg,normal,W,Two,O5,inv,addvec,mul,times,plus,expand,
                        rawform,vary,sign,strip,slope,irrf,outside,v2,valid,H,M,L)
from acute_first import tables,templates,code,sources,mv

ONE=mon()
def power(x,e):return x if e==1 else x[::-1]
def monf(x):return mon(x),ONE
def r(i,j):return mon(tuple(2*(j-i)*u for u in W))
def kk(i,j,b,y):
    a,d=y
    if b==0:return a+d,d
    if b==1:return d,d+neg(a)
    if b==2:return a+neg(d),mulm(d,r(i,j))
    assert b==3
    return d,mulm(a+neg(d),r(i,j))
def yy(i,j,b,k):
    a,d=k
    if b==0:return a+neg(d),d
    if b==1:return a+neg(d),a
    x=mulm(a,r(i,j))
    assert b in (2,3)
    return x+d,(d if b==2 else x)


@lru_cache(None)
def source(i,j,b,a):
    z=3-code(i,j)[b]
    y=addvec(H if z==2 else M,mv(addvec(L,inv(M)),2*a-z))
    return kk(i,j,b,monf(y))

def marks():
    for i,j in product(range(2),repeat=2):
        for b in range(1,4):
            for a in range(4-code(i,j)[b]):
                yield i,j,b,source(i,j,b,a)
def short():
    S=tables(False)[0]
    for i,j in product(range(2),repeat=2):
        for y in {y for y,_ in S[j]}:
            yield i,j,0,kk(i,j,0,monf(y))
def unpaid():
    for X,y,_ in sources(tables(True)[0]):
        b,i,j=X[:3]
        if b<1 or X[-1] and code(i,j)[b^1]:continue
        yield i,j,b,X[-1]
def requests():
    T=list(templates())
    assert len(list(unpaid()))==13
    for i,j,b,n in unpaid():
        k=source(i,j,b,n)
        for ist,_,z,arms in T:
            if not ist or arms[0]!=((0,2) if j else (6,3)):continue
            outer=arms[-1]
            if b==1 and outer!=((1,4) if n else (7,5)):continue
            for p in range(1,len(arms)):
                if arms[p] not in ((0,2),(6,3)):continue
                f=int(arms[p][0]==0)
                h=p+1 if p%2 else p-1
                nb=arms[h] if h<len(arms) else None
                a,d=yy(i,j,0,k)
                y=power((mulm(mon(z),a),d),-(-1)**p)
                for I,J,role in product(range(2),range(2),(1,2,3)):
                    if code(I,J)[role]!=f:continue
                    meta=(role,i,j,b,n,code(i,j)[b],outer,nb,tuple(t[0] for t in arms),p)
                    yield (I,J,role,kk(I,J,role,y)),meta

def mixed(i,j,g,op):
    return g in (2,3) and not (i if g==2 else j) and op==(4,1)

def static_cut(i,j,g,op):
    if op is None:return ''
    if g==1:
        if op[1] in (2,3):return 'B'
        if j and op[1] not in (6,7):return 'S'
    if mixed(i,j,g,op):return 'axis'
    return ''

def cutP(i,j,g,r):return static_cut(i,j,g,r[7])

@lru_cache(None)
def Wcols():
    # Generate only internal arm marks. Static opposite matches are excluded. The third position must still be a target.
    _,low,high=tables(True)
    Wset=defaultdict(lambda:defaultdict(set))
    for i,j,g in product((0,1),(0,1),(1,2,3)):
        for z,T,P,Q,e,op,edge in low[code(i,j)[g]]:
            if edge or P[1] in (2,3) or static_cut(i,j,g,op):continue
            for t,Ht,B in high[Q]:
                if B[1] in (2,3) or T and Ht:continue
                if not T and not Ht and not valid(P[1],B[1]):continue
                x=mon(t,1 if Ht else -1)+mon()
                k=kk(i,j,g,power((neg(x) if T else x,mon(z)),e))
                if pos(k):Wset[i,j,g][k].add((t,Ht,z,e,T,*op,*P,*Q,*B,edge))
    return Wset

@lru_cache(None)
def vpoly(p):
    vals=tuple(min(4*v2(a),4*v2(b)+2)+i for i,(a,b) in enumerate(expand(p)))
    a=min(vals[:2],default=float('inf'))
    b=min(vals[2:],default=float('inf'))
    return (min(a,b),a<=b)
@lru_cache(None)
def valkey(i,j,k):
    n,d=rawform(k)
    a=plus(list(n),[(-u,-v) for u,v in d])
    assert any(t!=(0,0) for t in a)
    w2=[(1,0),(-2,0),(1,0)]
    b=plus(times(n,w2) if j>i else list(n),times(d,w2) if i>j else list(d))
    return tuple(map(vpoly,(n,d,tuple(a),tuple(b))))
def vmatch(i,j,x,y):
    # x and y are ordered fractions. Exclude zero values, zero denominators and the constant one before calling.
    d=None
    lo,hi=-float('inf'),float('inf')
    for (a,A0),(b,B0) in zip(valkey(i,j,x),valkey(i,j,y)):
        if A0 and B0:
            if d is not None and d!=a-b:return False
            d=a-b
        elif A0:hi=min(hi,a-b)
        elif B0:lo=max(lo,a-b)
    return lo<hi and (d is None or lo<d<hi)

def cross(a,b):
    return normal(mulm(a[0],b[1])+neg(mulm(a[1],b[0])))

def cutp(i,j,r):
    b,ix,jx,f,d,_,end,nb,arms,pos=r
    if cutP(i,j,b,r):return False
    if nb is None and b==1 and j+ix==2:return False
    if f!=1 and ix and nb and end[1] in (0,1,3):return False
    return True
@lru_cache(None)
def pos(k):
    p,q=rawform(k)
    return all(vary(t)>0 or sign(tuple(sum(a[j]*6**i*5**(len(t)-1-i) for i,a in enumerate(t)) for j in (0,1)))>0 for t in (q,plus(list(p),[(-x,-y)for x,y in q])))


def columns():
    P,W=defaultdict(dict),Wcols()
    for (i,j,b,k),r in requests():
        if pos(k) and pos(source(*r[1:5])):P[i,j,b].setdefault(k,set()).add(r)
    for (i,j,b),X in P.items():
        for tag,fun in (('M',marks),('S',short)):
            other=defaultdict(set)
            for a,h,g,k in fun():
                if (i,j)==(a,h) and b!=g and pos(k):other[k].add(g)
            yield tag,(i,j,b,None),X,other
        for g in range(1,4):
            if g==b:continue
            if b<g:yield 'P',(i,j,b,g),X,P.get((i,j,g),{})
            left,right=defaultdict(lambda:defaultdict(set)),defaultdict(lambda:defaultdict(set))
            for k,rs in X.items():
                for r in rs:
                    if not cutp(i,j,r):continue
                    op=r[7] if b+g==5 else ()
                    if op is not None:left[op][k].add(r)
            for k,rs in W[i,j,g].items():
                for r in rs:right[r[5:7][::-1] if b+g==5 else ()][k].add(r)
            for op in left.keys()&right.keys():yield 'W',(i,j,b,g),left[op],right[op]
    H=(mon(Two),ONE)
    allH={yy(0,0,1,k):() for i,j,b,k in set(key for key,r in requests()) if (i,j,b)==(0,0,1)}
    yield 'H',(0,0,0,0),allH,{H:()}
def parts(X,i,j,tag):
    q=defaultdict(list)
    for f in X:q[valkey(i,j,f) if tag!='H' else ()].append(f)
    return q.values()
def initial():
    T=Counter();by=defaultdict(list)
    for tag,I,X,Y in columns():
        i,j,b,g=I
        for xx,yy in product(parts(X,i,j,tag),parts(Y,i,j,tag)):
            if tag!='H' and not vmatch(i,j,xx[0],yy[0]):continue
            for f,k in product(xx,yy):
                T[tag,0]+=1
                p=cross(f,k)
                if not p:
                    assert tag=='W' and I==(0,1,2,3)
                    assert X[f]=={(2,1,0,2,0,1,(0,6),(7,5),(6,7,6,7,1,0),2)}
                    T['identity']+=1
                    continue
                if not slope(p):continue
                T[tag,1]+=1
                if vary(p)<2:continue
                T[tag,2]+=1
                by[strip(p)].append((tag,I,f,k,X[f],Y[k]))
    hist=[tuple(T[tag,k]for k in range(3)) for tag in 'HMSPW']
    print('H M S P W',hist,'identity',T['identity'],'distinct',len(by),flush=True)
    assert hist==[(136,3,0),(344,129,26),(1609,696,0),(3534,1542,383),(31934,13937,2894)]
    assert T['identity']==1 and len(by)==2386
    return by

def strip_two(q):
    # Two monic quadratics with no real roots.
    for c in ((2,0),(2,1)):
        while len(q)>2:
            r=list(q)
            for j in range(len(q)-1,1,-1):
                x,y=mul(r[j],c)
                a,b=r[j-1];r[j-1]=a+x,b+y
                a,b=r[j-2];r[j-2]=a-x,b-y
            if r[0]!=(0,0) or r[1]!=(0,0):break
            q=tuple(r[2:])
    return q


@lru_cache(None)
def bins(d,a,n):
    # h=((n-a+a√2)+(n-a-1+(a+1)√2)T)/(n+nT)
    L=[[(1,0)]];R=[[(1,0)]]
    for _ in range(d):
        L.append(times(L[-1],[(n-a,a),(n-a-1,a+1)]))
        R.append(times(R[-1],[(n,0)]*2))
    return tuple(times(L[i],R[d-i]) for i in range(d+1))

@lru_cache(65536)
def sub(f,a,n,positive=False):
    z=[]
    for row,t in zip(bins(len(f)-1,a,n),f):
        if t!=(0,0):z=plus(z,[mul(t,x) for x in row])
    s=[sign(v) for v in z if v!=(0,0)]
    return 1 in s if positive else sum(x!=y for x,y in zip(s,s[1:]))

@lru_cache(None)
def viable(f,a,n):
    x,d=rawform(f)
    return sub(d,a,n,True) and sub(tuple(plus(list(x),[(-u,-v)for u,v in d])),a,n,True)

def local(row,a,n):
    tag,I,f,k,rs,os=row
    if not viable(f,a,n) or not viable(k,a,n):return None
    def good(s):return {r for r in s if viable(source(*r[1:5]),a,n)}
    rs=good(rs)
    if tag=='P':os=good(os)
    if rs and os:return tag,I,f,k,rs,os

def zones(p,rows,a=0,n=1,right=0):
    v=sub(p,a,n)
    if not v or v+right<2:return
    rs=[r for w in rows if (r:=local(w,a,n))]
    if not rs:return
    if n==256:
        yield from rs
        return
    yield from zones(p,rs,2*a,2*n,right+sub(p,2*a+1,2*n))
    yield from zones(p,rs,2*a+1,2*n,right)

def checkrow(degree,w):
    tag,I,f,k,rs,os=w
    a=(1,1,0,1,1,1,(1,4),(6,0),(6,7,7,6,0,1),4)
    b=(2,1,0,1,2,1,(1,4),(6,0),(6,7,7,6,0,1),4)
    if tag=='M':
        assert degree==4 and I==(0,0,3,None) and os=={2}
        assert rs=={(3,1,0,1,2,1,(1,4),(6,3),(6,7,7,6,0,1),4)}
    elif tag=='P':
        assert degree==6 and I==(1,0,1,2) and rs=={a} and os=={b}
    else:
        assert tag=='W'
        for t,H,z,e,T,l,r,*extra in os:
            assert not H and T
            if degree==6:
                assert (z,e)==((1,-1,0,0,-1),1)
                if rs=={a}:assert I==(1,0,1,2) and t==(1,-3,2,0,0)
                else:assert rs=={b} and I==(1,0,2,1) and t==(1,-1,0,0,0) and (l,r) in ((6,0),(7,5))
            else:
                assert degree==10 and I==(0,1,2,1)
                assert (t,z,e,l,r)==((-1,1,-2,0,1),(0,-1,0,0,1),-1,5,7)
                assert rs<={(2,1,1,2,0,0,(7,5),(6,3),(0,1,7,6,6,7),3),
                            (2,1,1,2,0,0,(6,3),None,(0,1,6,7,7,6),5)}
    return degree,tag,I[2]

def verify():
    if not __debug__:raise RuntimeError("Keep assertions enabled")
    images=[(l,x)for l in range(3,312)if all(l%d for d in range(2,l))for x in range(l)if x*x%l==2]
    last=Counter()
    total=0
    for q,rows in initial().items():
        t=strip_two(q)
        if len(t)<3 or not slope(t):continue
        v=list(zones(t,rows))
        if not v:continue
        total+=1
        assert any(irrf(t,l,x) for l,x in images)
        if len(t)%2==0 or outside(t):continue
        last.update(checkrow(len(t)-1,w) for w in v)
    print('certified',total,'final',last)
    assert total==436 and last=={(4,'M',3):1,(6,'P',1):1,(6,'W',1):1,(6,'W',2):1,(10,'W',2):1}
    print('OK')

if __name__=='__main__':verify()
