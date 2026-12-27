"""Acute case with three positions, intermediate fans along a path and two endpoint types."""
from itertools import product
from functools import lru_cache
from collections import defaultdict,Counter
from acute_base import (v,inv,valid,mon,mulm,neg,normal,slope,vary,strip,refine,addvec,
                        irrf,outside,times,remf,divide,high,O5)
from acute_first import tables,templates,seeds,rows
from acute_pairs import Wcols,cross,vmatch,source,viable,sub,strip_two

def axes():
    # Two marked axial ends belong to the same group and meet the same leaf directly. Allow the specified AAB in the third fan.
    _,low,_=tables(False)
    data=defaultdict(set)
    for b in (0,1):
        for z,T,P,Q,e,op,edge in low[b]:
            if edge:data[Q].add((z,T))
    ps=set()
    S={(t,b,q,c,l,H) for (q,b),V in tables(False)[2].items() for t,H,(c,l) in V}
    S.update((t,b,q,c,l,False) for t,c,l,b,q in high if not v(t))
    for t,b,q,c,l,T in S:
        for (x,u),(y,o) in product(data[l,c],data[q,b]):
            if T+u+o!=1 or min(v(x),0)+v(t)!=min(v(y),0):continue
            ps.add(normal(mulm(mon(x)+mon(O5,1 if u else -1),mon(t))+mon(y)+mon(O5,1 if o else -1)))
    assert () not in ps
    pre=[p for p in ps if slope(p)]
    assert all(vary(p)<2 for p in pre)
    assert (len(ps),len(pre))==(244,88)
    print('axes',len(ps),len(pre))

def columns():
    E=defaultdict(lambda:defaultdict(set))
    for (i,j,g),fs in Wcols().items():
        for k,rs in fs.items():
            for r in rs:E[i,j,g][r[5:7] if g!=1 else ()].add(k)
    for i,j in product((0,1),repeat=2):
        G=[(E[i,j,3][n[::-1]],u) for n,u in E[i,j,2].items() if E[i,j,3][n[::-1]]]
        yield i,j,E[i,j,1][()],G

PRIME=(1<<31)-1
C=1<<16
assert C*C%PRIME==2 and all(PRIME%q for q in range(2,46341))

@lru_cache(None)
def image(p):
    v=tuple((a+b*C)%PRIME for a,b in strip(p)) if p else ()
    assert not p or v[-1]
    return v

def degree(p,q):
    x,y=image(p),image(q)
    assert x or y
    while y:x,y=y,remf(x,y,PRIME)
    return len(x)-1

def check(i,j,L,G):
    row=[]
    def pairs(groups):
        T=defaultdict(dict)
        S={(o,y) for a,b in groups for o,y in product(a,b) if vmatch(i,j,o,y)}
        for o,y in S:
            p=cross(o,y)
            if not p or slope(p) and vary(p)>=2:T[o][y]=p
        row.extend((len(S),sum(map(len,T.values()))))
        return T
    # Fix O each time. Check U first for j=0 and L first for j=1.
    if not j:
        U=pairs(G)
        T=pairs([(U,L)])
    else:
        T=pairs([({v for a,b in G for v in a},L)])
        U=pairs((T.keys()&a,b) for a,b in G)
    d=[degree(p,q) for o in U.keys()&T.keys() for p,q in product(U[o].values(),T[o].values())]
    assert all(k==0 for k in d)
    return tuple(row+[len(d),sum(d)])

def triple():
    wanted=[(2416,103,7136,535,1205,0),(16857,1392,5254,191,2301,0),
            (4371,185,4999,272,430,0),(4474,459,8961,946,2087,0)]
    for i,j,L,G in columns():
        r=check(i,j,L,G)
        print('triple',i,j,r,flush=True)
        assert r==wanted[2*i+j]

def candidates(state,words,high0):
    # Read the shared incoming short term before the long term. Return allowed successors or equations still to exclude.
    t,long,short=state
    for is_t,z,pairs in words:
        for j in range(int(is_t),len(pairs)):
            if pairs[j]!=(short,long):continue
            for l in range(1 if is_t else len(pairs)):
                if l==j:continue
                if any(m not in (l,j) and a[0]==b[0]==4 for m,(a,b) in enumerate(pairs)):continue
                for k in (0,1):
                    other,shared=pairs[l][1-k],pairs[l][k]
                    for p,T,(a,b) in high0[shared]:
                        if not v(p) or is_t and T:continue
                        if not is_t and not T and not valid(b,other[1]):continue
                        e=1-2*k
                        if min(0,-v(t))+e*min(0,v(p))!=v(z):continue
                        if not is_t and T and p==t and e==-1 and z==inv(t):
                            yield True,(t,other[::-1],(b,a))
                        else:
                            yield False,('A' if is_t else 'B' if T else 'C',t,p,e,z)

def short(seeds):
    words=[]
    for T,_,z,arms in templates():
        words.append((T,z,tuple((arms[i-1],arms[i]) for i in range(0,len(arms),2))))
    high0=tables(False)[2]
    seen=set(seeds);work=list(seen);bad=set()
    assert len(seen)==15
    while work:
        s=work.pop()
        for ok,x in candidates(s,words,high0):
            if not ok:bad.add(x)
            elif x not in seen:seen.add(x);work.append(x)
    ps=set()
    for tag,t,p,e,z in bad:
        a=mon()+mon(inv(t))
        b=mon(p)+neg(mon()) if tag=='A' else mon()+mon(p) if tag=='B' else mon()+neg(mon(p))
        ps.add(normal(mulm(a,b)+neg(mon(z)) if e==1 else a+neg(mulm(mon(z),b))))
    assert () not in ps
    q={p for p in ps if slope(p)}
    r={p for p in q if vary(p)>=2}
    numbers=(len(seen),len(bad),len(ps),len(q),len(r))
    print('short: states, forbidden, polynomials, slope, real',numbers)
    assert numbers==(18,1266,1213,385,0)
    inverse={normal(mon(addvec(x,y))+neg(mon())) for x,y in product({x[0] for x in seen},repeat=2)}
    assert all(p and not (slope(p) and vary(p)>=2 and refine(p,8)>=2) for p in inverse)
    return seen

def turn(t,s,N,P,H):return inv(t),'C' if s=='A' else 'A',N[::-1],H[::-1],P[::-1]
def mark(row):
    t,ht,z,e,T,x,y,a,b,p,q,i,j,edge=row
    return t,('B' if ht else 'A' if T else 'C'),(a,b),(p,q),(i,j)

origins=defaultdict(set)
for tr,f,t,s,N,P,H,p,e in rows():
    assert not e
    if f==0 and tr==(2,1,0,2,0):
        assert (N,P,H)==((1,4),(7,5),(0,6)) # Vacant positions at the opposite end of case D.
        continue
    origins[turn(t,'A' if f else 'C',N,P,H)].add((tr,f,p))
assert sum(map(len,origins.values()))==23
def jobs(start,cols):
    for (i,j,f),fs in cols.items():
        for g in (1,2,3):
            if f==g:continue
            data=defaultdict(lambda:defaultdict(set))
            back=defaultdict(lambda:defaultdict(set))
            for k,R in fs.items():
                for r in R:
                    if start(r):data[r[5:7] if f+g==5 else ()][k].add(r)
            for k,R in cols[i,j,g].items():
                for r in R:back[r[5:7][::-1] if f+g==5 else ()][k].add(r)
            for arm,G in data.items():
                if back[arm]:yield (i,j,f,g,arm),G,back[arm]
def intervals(p):return tuple(sub(p,i,8) for i in range(8))
@lru_cache(None)
def divs(q,p):return not p or not divide(q,p)[0]
def good(records,q):
    cells=intervals(q)
    positions=[i for i,v in enumerate(cells) if v and sum(cells[i:])>=2]
    for tag,x,y,a,b in records:
        for tr,f,p in origins[mark(a)]:
            if not divs(q,p):continue
            m,i,j,n,v=tr
            k=source(i,j,m,v)
            if any(all(viable(z,h,8) for z in (x,y,k)) for h in positions):return True
    return False

def endpoint(start,full):
    cnt=Counter(); polys=defaultdict(set)
    for tag,left,right in jobs(start,Wcols()):
        i,j,f,g,arm=tag
        for x,y in product(left,right):
            cnt['all']+=1
            if not vmatch(i,j,x,y):continue
            cnt['match']+=1
            p=cross(x,y)
            assert p
            p=strip(p)
            if not slope(p):continue
            cnt['slope']+=1
            if vary(p)<2:continue
            cnt['real']+=1
            if sum(intervals(p))<2:continue
            for a,b in product(left[x],right[y]):
                polys[p].add((tag,x,y,a,b))
    print('M' if full else 'S',cnt,'distinct',len(polys),flush=True)
    assert tuple(cnt[t] for t in ('all','match','slope','real'))+ (len(polys),)==(
        (49008,6013,2665,788,438) if full else (13267,1686,750,29,26))
    primes=Counter();extra=[]
    for p,records in polys.items():
        if full and not good(records,p):continue
        q=strip_two(p)
        assert len(q)>=3
        if (len(q)%2==0 or outside(q)) and (w:=witness(q)):
            primes[w]+=1
            continue
        extra.append(q)
    if full:
        assert sum(primes.values())==37 and not extra
    else:
        assert sum(primes.values())==25
        assert extra==[((0,4),(4,-16),(18,6),(-24,3),(24,-12),(-5,3))]
        quadratic=((4,2),(-4,-2),(1,0))
        cubic=((2,4),(-2,-11),(20,-2),(-7,0))
        assert times([(7,0)],extra[0])==times([(5,-3)],times(quadratic,cubic))
        assert vary(quadratic)<2 and witness(cubic)==17
        print('one exact quadratic times cubic')
    print('irreducible',sum(primes.values()),sorted(primes.items()),flush=True)
    
def witness(q):
    for p in (7,17,23,31,41,47,71,79,127,137,191,239):
        assert all(p%d for d in range(2,p))
        for c in range(p):
            if c*c%p==2 and irrf(q,p,c):return p
    return None

def verify():
    if not __debug__:raise ValueError("Keep assertions enabled")
    axes()
    triple()
    ends=short(seeds())
    assert len(ends)==18
    endpoint(lambda r:r[1] and (inv(r[0]),r[7:9],r[9:11]) in ends,False)
    endpoint(lambda r:mark(r) in origins,True)
    print('OK')
if __name__=='__main__':verify()
