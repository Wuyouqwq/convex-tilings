"""Filter noncyclic candidates by edge labels, endpoint angles and exact relations for any tile count."""
from nc_products import products
from itertools import product
from math import gcd
from functools import reduce
from finite_nc import ANGLES, groups
from finite_count import orders, count, SKIP


def blocks(q):
    for i in range(4):
        j = (i+1)%4
        yield i, 1, i, j
        yield i, 1, j, i
        if q[i] == 90:
            yield i, 2, j, j
        if q[j] == 90:
            yield i, 2, i, i


def marked_rows(q):
    # Each directed block records its edge label, multiplicity and left and right angle labels.
    # Read both sides from left to right and allow every choice of directions on the opposite side.
    def marked(i,x,j,y):
        return i!=j and ((360-q[x]-q[y]) in q or q[x]==q[y]==90)
    def compatible(x,y,v):
        return v[x]>0 and v[y]>(x==y)
    half = list(groups(q))
    def breakpoint_ok(i,x,j,y):
        if q[x]==q[y]==90:
            return i!=j
        return any(compatible(x,y,v) for v in half)
    def relation(B,tail):
        row = [0]*4
        row[B[0]] += B[1]
        for item in tail:
            row[item[0]] -= item[1]
        if not min(row)<0<max(row):
            return
        g = reduce(gcd,row)
        if next(r for r in row if r)<0:
            g = -g
        return tuple(r//g for r in row)
    ans={}
    choices=list(blocks(q))
    for first,second in product(choices,repeat=2):
        i,k,x,y=first
        j,m,u,v=second
        # In a one-to-one match reverse the seam, if necessary, to put the marked endpoint on the left.
        if not marked(i,x,j,u):
            continue
        row=relation(first,[second])
        if row:
            ans.setdefault(row,(first,second))
        for third in choices:
            h,n,w,z=third
            if not marked(i,y,h,z) or not breakpoint_ok(j,v,h,w):
                continue
            row=relation(first,[second,third])
            if row:
                ans.setdefault(row,(first,second,third))
    return ans


def admit(L,row):
    return all(sum(a*b for a,b in zip(row,col))==0 for col in zip(*L))


def filtered(q):
    candidates,dependent,ambiguous,accepted=count(q,collect=True)
    assert not ambiguous
    valid=[r for r in marked_rows(q) if r in accepted]
    keep=[(L,r) for L,r in candidates if any(admit(L,u) for u in valid)]
    return len(candidates),keep


def entries():
    for angles in ANGLES:
        z=tuple(sorted(angles))
        if z in SKIP:
            continue
        for q in orders(z):
            _,keep=filtered(q)
            for L,r in keep:
                phis=products(q,L)
                if phis:
                    yield q,L,r,phis


def main():
    counts=[0,0,0,0]
    for angles in ANGLES:
        z=tuple(sorted(angles))
        if z in SKIP:
            continue
        local=[0,0,0,0]
        for q in orders(z):
            num,keep=filtered(q)
            local[0]+=num
            local[1]+=len(keep)
            for L,r in keep:
                phis = products(q,L)
                if phis:
                    local[2]+=1
                    local[3]+=len(phis)
        counts=[a+b for a,b in zip(counts,local)]
        print(' '.join(map(str,z)),local)
    print('total',counts)
    assert counts==[731,186,48,93]


if __name__=='__main__':
    main()
