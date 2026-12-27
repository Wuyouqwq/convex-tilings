# -*- coding: utf-8 -*-
"""Common routines for the acute case. Store a+b√2 as (a,b) and polynomials in ascending degree."""
from itertools import product, permutations
from math import comb
Z,O,N,R = (0,0),(1,0),(-1,0),(2,-1)
def add(x,y):
    return x[0]+y[0],x[1]+y[1]
def mul(x,y):
    a,b=x
    c,d=y
    return a*c+2*b*d,a*d+b*c
def plus(p,q):
    p = p+[Z]*max(0,len(q)-len(p))
    for j,c in enumerate(q): p[j]=add(p[j],c)
    return p
def times(p,q):
    t=[Z]*(len(p)+len(q)-1)
    for i,a in enumerate(p):
        for j,b in enumerate(q): t[i+j]=add(t[i+j],mul(a,b))
    return t
w=[N,O]
basis=[w,[(0,1),N],[Z,Z,R],[(2,0)],plus([O],times(w,w))]

def v2(n):
    return (n & -n).bit_length()-1 if n else float('inf')
def slope(p):
    co={}
    for i,b in enumerate(p):
        n=i//2
        for j in range(n,-1,-1):
            key=(j,i%2)
            co[key]=add(co.get(key,(0,0)),mul((comb(n,j),0),b))
            b=mul(b,(2,-1))
    vals=[(min(4*v2(a),4*v2(b)+2)+e,j) for (j,e),(a,b) in co.items() if (a,b)!=(0,0)]
    return min((x+2*j,j) for x,j in vals)[1] != -min((x+4*j,-j) for x,j in vals)[1]

def sign(x):
    a,b=x
    if not a:return (b>0)-(b<0)
    if not b or a*b>0:return (a>0)-(a<0)
    return ((a>0)-(a<0))*(1 if a*a>2*b*b else -1)
def addvec(x,y):return tuple(a+b for a,b in zip(x,y))
from collections import Counter
O5=(0,)*5
from functools import lru_cache
def mon(x=O5,s=1):return ((x,s),)
def mulm(a,b):
    return tuple((addvec(x,y),i*j) for x,i in a for y,j in b)
def neg(a):return tuple((x,-i) for x,i in a)
@lru_cache(None)
def monom(t):
    if t==O5:return [O]
    i=next(j for j,r in enumerate(t) if r!=0)
    tt=list(t);tt[i]-=2 if i==2 else 1
    return times(basis[i],monom(tuple(tt)))
def normal(terms):
    ss=Counter()
    for x,c in terms:ss[x]+=c
    vs=sorted(x for x,r in ss.items() if r)
    if not vs:return ()
    lo=list(map(min,zip(*vs)))
    e=1 if ss[vs[0]]>0 else -1
    p=[]
    for x in vs:
        t=tuple(a-b for a,b in zip(x,lo))
        assert t[2]%2==0
        p=plus(p,[(e*ss[x]*u,e*ss[x]*v) for u,v in monom(t)])
    while p and p[-1]==Z:p.pop()
    return tuple(p)
@lru_cache(None)
def mapping(n,i):
    u=[O,(0,1)]
    v=[O,O]
    r=[O]
    for _ in range(i):r=times(r,u)
    for _ in range(n-i):r=times(r,v)
    return r
def vary(p):
    signs=[]
    for j in range(len(p)):
        x=Z
        for i,b in enumerate(p):x=add(x,mul(b,mapping(len(p)-1,i)[j]))
        if x!=Z:signs.append(sign(x))
    return sum(a!=b for a,b in zip(signs,signs[1:]))

# Arm indices: AB, AD, BA, BE, DA, DE, EB, ED.
far = (2,4,0,6,1,7,3,5)
def arm(i):
    a,b,c = [(1,0,0),(0,1,0),(1,0,0),(0,0,0),
             (0,1,0),(0,0,1),(0,0,0),(0,0,1)][i]
    yield (a,b,c,0,0), far[i]
    if i in (0,6):
        if i==0:yield (a,b,c,1,0), i
        yield (a-2*(i==0),b,c,0,1), 6-i

def states(name):
    ss = set()
    for row in set(permutations(name)):
        for abc in product(*[[2*i,2*i+1] for i in row]):
            a = [j for i in abc for j in (i,i^1)]
            for v in product(*(arm(i) for i in a)):
                z = tuple(sum(e[::2])-sum(e[1::2])
                          for e in zip(*(u[0] for u in v)))
                ss.add((z,a[0],a[-1],v[0][1],v[-1][1]))
    return ss


fan={f:states(tuple("ABDE".index(i) for i in f)) for f in ("ADD","AEE","DDDE","DEEE")}

@lru_cache(None)
def v(x):return sum(i*j for i,j in zip(x,(0,1,2,4,2)))
def inv(x):return tuple(-i for i in x)
def invs(A):return set(A)|{inv(x) for x in A}
def mm(*A):return {tuple(map(sum,zip(*z))) for z in product(*A)}
W,L,M,Two,F=[tuple(int(i==j) for i in range(5)) for j in range(5)]
H=addvec(L,inv(W))
IA={O5,Two,addvec(F,inv(addvec(W,W)))}
IE={O5,F}
def sets(IA,IE):
    A=invs(mm(IA,{inv(H)}));E=invs(mm(IE,{inv(M)}));D=invs({addvec(M,inv(L))})
    X=mm({H},mm(D,D)|mm(E,E))
    Y=mm({M},mm(D,D,D)|mm(A,E)|mm(D,E,E))
    T=invs(mm(X,{inv(i) for i in IA})|mm(Y,{inv(i) for i in IE}))
    return X,Y,T

def remf(a,b,p):
    r=list(a);n=len(b)
    while len(r)>=n:
        t=r[-1]*pow(b[-1],-1,p)%p
        for i,x in enumerate(b):r[len(r)-n+i]=(r[len(r)-n+i]-t*x)%p
        r.pop()
    while r and r[-1]==0:r.pop()
    return r
def coprimef(a,b,p):
    while b:a,b=b,remf(a,b,p)
    return len(a)==1
def xp(a,f,k,p):
    if k==0:return [1]
    b=xp(a,f,k//2,p)
    for c in [b]+([a] if k%2 else []):
        cc=[0]*(len(b)+len(c)-1)
        for i,x in enumerate(b):
            for j,y in enumerate(c):cc[i+j]=(cc[i+j]+x*y)%p
        b=remf(cc,f,p)
    return b
def irrf(f,p,c):
    f=[(a+c*b)%p for a,b in f]
    if f[-1]==0:return False
    x=[0,1]
    for i in range((len(f)-1)//2):
        x=xp(x,f,p,p)
        y=x+[0]*max(0,2-len(x));y[1]=(y[1]-1)%p
        while y and y[-1]==0:y.pop()
        if not coprimef(f,y,p):return False
    return True
def refine(p,n):
    # Set H=(a+bX)/(n+nX). Count Descartes sign changes on each interval and interior endpoints separately.
    total=0
    for i in range(n):
        q=[]
        a,b=(n-i,i),(n-i-1,i+1)
        for j,c in enumerate(p):
            u=[c]
            for _ in range(j): u=times(u,[a,b])
            for _ in range(len(p)-1-j): u=times(u,[(n,0)]*2)
            q=plus(q,u)
        if i and q[0]==Z: total+=1
        ss=[sign(y) for y in q if y!=Z]
        total+=sum(x!=y for x,y in zip(ss,ss[1:]))
    return total

def outside(p):
    for e in [1,-1]:
        prev=0
        for j in range(-64,65):
            if e==1 and 8<=j<12:
                prev=0
                continue
            y=Z
            for i,(a,b) in enumerate(reversed(p)):
                y=add(mul(y,(j,0)),(a*8**i,e*b*8**i))
            s=sign(y)
            if prev*s<0:return True
            prev=s
    return False
pr=[(7,3)]


def reject(p):
    assert any(irrf(p,l,c) for l,c in pr)
    assert outside(p)

angles=(6,4,5,1)
high=set()
for f,states1 in fan.items():
    high.update((z,i,u,j,q) for z,i,j,u,q in states1)
for i in (2,3):
    high.add((W if i==2 else inv(W),i,far[i],1,4))
    high.add((inv(W) if i==2 else W,1,4,i,far[i]))
def valid(a,b):return angles[a//2]+angles[b//2]<=8
# z is the first arm label divided by the last. Use the last arm as the common term of the three.
def highs():
    from collections import defaultdict
    by=defaultdict(set)
    for z,i,u,j,q in high:
        by[j,q].add((z,u))
    add,sub=set(),set()
    for (j,q),V in list(by.items()):
        for (a,x),(b,y) in product(V,by[q,j]):
            if sorted([v(a),v(b),0])[0]!=sorted([v(a),v(b),0])[1]:continue
            if valid(x,y):add.add(tuple(sorted((a,b))))
            # For a difference of one, leave the terminal angles of the other two terms unrestricted.
            sub.add((a,b))
    return add,sub

def highcheck():
    X,Y,T=sets(IA,IE)
    assert T=={x for states1 in fan.values() for x,*_ in states1}
    assert all(v(x)%2 for x in T)
    assert (len(X),len(Y),len(T))==(11,44,102)
    print('XA, XE, T',len(X),len(Y),len(T))
    for s,ps in zip([1,-1],highs()):
        fs={normal(mon(a)+mon(b,s)+mon(O5,-1)) for a,b in ps}
        assert () not in fs
        gs={p for p in fs if vary(p)>=2 and slope(p)}
        qs={p for p in gs if refine(p,8)>=2}
        for p in qs:reject(p)
        assert (len(ps),len(fs),len(gs),len(qs))==((273,273,6,2) if s==1 else (788,715,0,0))
        print('sign, pairs, poly, prefilter, refined',s,len(ps),len(fs),len(gs),len(qs))

def risk():
    E=invs(mm(IE,{inv(M)}));A=invs(mm(IA,{inv(H)}));D=invs({addvec(M,inv(L))})
    SA=mm({H},mm(E,E))
    SE=mm({M},mm(A,E)|mm(D,E,E))
    XA=mm({H},mm(D,D))
    XE=mm({M},mm(D,D,D))
    for i,j in product([0,1],repeat=2):
        Q=[(SE,SA)[j],(XE,XA)[i],(XE,XA)[1-j],(XE,XA)[1-i]]
        r=tuple(2*(j-i)*t for t in W)
        # Numerators and denominators obtained by solving S, L, U and O for k.
        def forms(f,x):
            if f==0:return mon()+mon(x),mon()
            if f==1:return mon(),mon()+mon(x,-1)
            if f==2:return mon(x)+mon(O5,-1),mon(r)
            if f==3:return mon(),mulm(mon(r),mon(x)+mon(O5,-1))
        for f in range(4):
            for g in range(f+1,4):
                for x,y in product(Q[f],Q[g]):
                    a,b=forms(f,x);c,d=forms(g,y)
                    p=normal(mulm(a,d)+neg(mulm(b,c)))
                    yield p,(i,j,f,g,x,y)

def rtest():
    from collections import defaultdict
    d=defaultdict(list)
    for p,t in risk():d[p].append(t)
    assert () not in d
    ps={p for p in d if vary(p)>=2 and slope(p)}
    qs={p for p in ps if refine(p,8)>=2}
    assert (sum(map(len,d.values())),len(d),len(ps),len(qs))==(1184,1081,0,0)
    print('pairs, poly, prefilter, refined',sum(map(len,d.values())),len(d),len(ps),len(qs))
    for p in qs:reject(p)
    print('leaf OK')

def expand(p):
    out=[Z]*len(p)
    for i,x in enumerate(p):
        n=i//2
        for j in range(n,-1,-1):
            u=2*j+i%2
            out[u]=add(out[u],mul(x,(comb(n,j),0)))
            x=mul(x,R)
    return out

@lru_cache(None)
def rawform(U):
    u,v=U
    lo=tuple(map(min,zip(*(x for x,c in u+v))))
    def gen(t):
        p=[]
        for x,c in t:
            y=tuple(a-b for a,b in zip(x,lo))
            assert y[2]%2==0
            p=plus(p,[(a*c,b*c) for a,b in monom(y)])
        while p and p[-1]==Z:p.pop()
        assert p
        return tuple(p)
    return gen(u),gen(v)

def strip(p):
    for a in ((0,0),(1,0),(0,1)):
        while len(p)>1:
            y=(0,0)
            rev=[]
            for c in reversed(p):
                y=add(mul(a,y),c)
                rev.append(y)
            if y!=(0,0):break
            p=tuple(rev[-2::-1])
    return p

def divide(p,q):
    # Scale both by the leading coefficient of the divisor. Return the scaled remainder and quotient.
    u=list(p)
    v=[(0,0)]*max(0,len(p)-len(q)+1)
    while len(u)>=len(q):
        a=u[-1]
        j=len(u)-len(q)
        v=[mul(q[-1],w) for w in v]
        v[j]=a
        u=[mul(q[-1],w) for w in u]
        for i,b in enumerate(q):
            u[i+j]=add(u[i+j],mul(a,(-b[0],-b[1])))
        assert u.pop()==(0,0)
    return any(w!=(0,0) for w in u),tuple(v)

