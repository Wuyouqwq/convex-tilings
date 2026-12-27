"""Integer slices for the four-angle and five-angle cases. Python 3.9+ with the standard library only."""
from itertools import product, permutations
from math import gcd, lcm

H = [(0, 0, -1, -1, -1), (2, 0, 1, 0, 0), (0, 2, 0, -1, -1)]


def primitive(p):
    g = gcd(*p)
    return tuple(a // g for a in p)


counts={4:[[1,0,0,0,0],[6,2,1,1,0],[26,10,6,6,0],[55,30,24,24,3]],
        5:[[1,0,0,0,0],[3,1,0,0,0],[12,7,0,0,0],[41,30,3,1,1],[70,53,15,9,4]]}
endpoints={4:{((1,2,2,3,4),),((1,4,5,6,8),),((2,3,4,7,8),)},
           5:{((1,1,2,2,3,3),(1,1,2,3,2,3)),((2,2,4,5,5,6),),
              ((2,3,4,4,5,6),),((2,4,5,6,7,8),),((2,6,8,9,11,12),)}}

def solve(n):
    found = set()
    I = range(n)
    perms = list(permutations(I))

    def canon(P):
        return min(tuple(sorted(tuple(p[i] for i in t) + (p[n],) for p in P))
                   for t in perms)

    def height(p, r):
        return sum(p[i] * r[i] for i in I) - 2 * p[n]

    def rows(p, i, b):
        if i == n:
            yield ()
            return
        for k in range(b // p[i] + 1):
            for tail in rows(p, i+1, b - k*p[i]):
                yield (k,) + tail

    def cut(P, h):
        V = {p for p in P if h[p] == 0}
        for p in P:
            if h[p] >= 0:
                continue
            for q in P:
                if h[q] <= 0:
                    continue
                J = [i for i in I if p[i] == q[i] == 0 or
                     (p[i] == p[n] and q[i] == q[n])]
                if sum(all(t[i]*p[n] == p[i]*t[n] for i in J) for t in P) == 2:
                    V.add(primitive(tuple(h[q]*a - h[p]*b for a, b in zip(p, q))))
        return canon(V)

    root = tuple(p+(1,) for p in product((0, 1), repeat=n) if sum(p) == n-2)
    level = {root}
    for depth in range(n):
        cnt = [len(level), 0, 0, 0, 0]
        nxt = set()
        for P in sorted(level):
            m = lcm(*(p[n] for p in P))
            y = primitive(tuple(sum(p[i]*(m//p[n]) for p in P) for i in range(n+1)))
            R = []
            for r in rows(y, 0, 2*y[n]):
                if sum(r) < 3:
                    continue
                h = {p: height(p, r) for p in P}
                if not any(h.values()):
                    R.append(r)
                elif min(h.values()) < 0 < max(h.values()):
                    nxt.add(cut(P, h))
            W = [tuple(a//2 for a in r) for r in R if all(a%2 == 0 for a in r)]
            if not W:
                continue
            cnt[1] += 1
            A = {i for i in I if any(w[i] for w in W)}
            if len(A) < 2 or len(A) + max(map(sum, W)) < 6:
                continue
            cnt[2] += 1
            if any(max(sum(w)-w[i] for w in W) < 2 for i in A):
                continue
            cnt[3] += 1
            if n == 4:
                D = P[0][4]
                M = D & -D
                if len(P) != 1 or M < 4 or (M == 4 and any(a%4 == 0 for a in P[0][:4])):
                    continue
            elif len(P) == 1:
                if any(min(sum((3*r[i]-2)*v[i] for i in I) for r in R) >= 0 for v in H):
                    continue
            cnt[4] += 1
            found.add(P)
            print('   ', P)
        print(n, depth, cnt)
        assert cnt == counts[n][depth]
        level = nxt
    assert found == endpoints[n] and not level


if __name__ == '__main__':
    if not __debug__:raise ValueError('Keep assertions enabled')
    solve(4)
    solve(5)
    print('OK')
