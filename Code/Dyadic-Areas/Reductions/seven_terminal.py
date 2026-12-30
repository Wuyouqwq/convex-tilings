"""Verify the 24 one-position certificates for the seven-angle case.

Rows of candidates.txt are numbered from 1 in lexicographic coefficient order.
The certificate for each row supplies (i, k, designated position).
"""
from ast import literal_eval
from collections import defaultdict
from functools import lru_cache
from itertools import product
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError('Keep assertions enabled. Omit -O and -OO.')

# The shared exact arithmetic and fan tables live one level up.
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
base = Path(__file__).resolve().parent
import seven_tables as B
from seven_check import image
h, M, S, s = (B.h, B.M, B.S, B.s)
g, a, b = (B.w * B.w, B.IA[3], B.IA[4])
l = B.ell
extra = {}


def add(ids, i, k, r):
    for j in ids:
        assert j not in extra
        extra[j] = (i, k, r)


# a and b denote the multipliers a_u and a_h, respectively.
add([1], 0, 1 / (M / h - 1), 'L')
add([18], 0, 1 / (M / h - 1), 'E')
add([2], 0, h * S - 1, 'O')
add([10], 1, (h * S - 1) / g, 'O')
add([3], 0, 1 / (M * h / 2 - 1), 'L')
add([4, 6], 1, 1 / (1 - M * s / h), 'O')
add([5], 0, 1 / (2 * h / a - 1), 'L')
add([7], 0, M / l - 1, 'O')
add([8, 9, 15, 20], 0, l - 1, 'O')
add([11], 1, 1 / (1 - M / (h * S)), 'O')
add([12], 1, (2 * S / h - 1) / g, 'O')
add([13, 14], 1, 1 / (1 - M * h / 2), 'E')
add([16], 0, M * s / h - 1, 'L')
add([17], 1, 1 / (1 - s / h), 'E')
add([19], 0, 2 * h - 1, 'O')
add([21], 0, b * S / h - 1, 'O')
add([22], 1, 1 / (1 - h * M / (s * S)), 'O')
add([23], 1, (2 * M / h - 1) / g, 'O')
add([24], 0, h * M / (2 * a) - 1, 'O')


def check(P, extra):
    # This modular image need not be a field. Every division tests invertibility.
    z = 10007
    n, c = image(P, z)
    assert n > 2 and (c * c - 2) % n == 0

    @lru_cache(None)
    def ev(p):
        a = 0
        for b, d in p[::-1]:
            a = (a * z + b + d * c) % n
        return a

    @lru_cache(None)
    def inv(x):
        return pow(x, -1, n)

    def val(x):
        return ev(x.n) * inv(ev(x.d)) % n

    def div(x, y):
        return x * inv(y) % n

    def both(X):
        X = set(X)
        return X | {inv(x) for x in X}
    assert not ev(P)
    inv(ev(P[-1:]))
    u, h, v = W = list(map(val, B.W))
    s, S, F = map(val, [B.s, B.S, B.eh])
    A, E = (B.IA.copy(), B.IE.copy())
    i, K, R0 = extra
    key0 = (i, val(K))
    t = g if i else B.one
    x = {'L': lambda: 1 - 1 / K, 'E': lambda: 1 + t * K, 'O': lambda: 1 + 1 / (t * K)}[R0]()
    (A if (i, R0) in [(0, 'L'), (1, 'O')] else E).append(x)
    a, e = (list(map(val, A)), list(map(val, E)))
    assert len(set(a)) == len(a) and len(set(e)) == len(e)
    D = defaultdict(lambda: defaultdict(list))
    H, arms, Y = (defaultdict(set) for _ in range(3))
    G = set()

    # Keep every source of a modular key. A collision alone proves no equality.
    def danger(kind, x, name, p=0, q=0):
        for i, r in product((0, 1), 'LEO'):
            if ((i, r) in [(0, 'L'), (1, 'O')]) != (kind == 'A'):
                continue
            if r == 'L' and name == 'y' and (p == q):
                continue
            t = g if i else B.one
            k = {'L': lambda: 1 / (1 - x), 'E': lambda: (x - 1) / t, 'O': lambda: 1 / (t * (x - 1))}[r]()
            if B.uniform(k.d) * B.uniform(B.sub(k.n, k.d)) != -1:
                D[i, val(k)][r].append((k, name, p, q))
    for i, y in product((0, 1), W):
        D[i, (1 + y) % n]['S'].append(None)
    for b in B.Z:
        danger('E', b, 'z')
        for f in e:
            for x in both([div(val(b), f)]):
                H[x].add(('D', 0))
    for b, f in product(A, E):
        for name, x in zip('abcd', [B.h * B.M / (b * f), B.M * b / (B.h * f), B.h * f / b, b * f / B.h]):
            danger('E', x, name, val(b), val(f))
    for b, f in product(E, E):
        p, q = (val(b), val(f))
        for name, x in zip('xyt', [B.h * B.M / (b * f), B.h * b / f, B.h * b * f / B.M]):
            danger('A', x, name, p, q)
            for t in a:
                r = div(val(x), t)
                X = x / A[a.index(t)]
                for y, vv, dir0 in [(X, r, 'AB'), (1 / X, inv(r), 'AD')]:
                    if B.uniform(y.d) * B.uniform(B.sub(y.d, y.n)) != -1:
                        H[vv].add((dir0, t))
                if t in (2, s) and (name != 't' or p not in (1, 2) or q not in (1, 2)):
                    arms[r].add(('A', t))
                if q in (2, S) and name in 'xy':
                    arms[r].add(('E', q))
                if p in (2, S) and (name == 't' or (name == 'y' and (t == 2 or q not in (1, 2)))):
                    arms[inv(r)].add(('E', p))
    # One full column of a critical added key must agree with K as a rational function.
    for key, tab in D.items():
        i, k = key
        if 'S' in tab:
            assert len(tab) == 1 and key != key0
            continue
        if key == key0:
            assert R0 not in tab and any((all((not (K - x[0]).n for x in col)) for col in tab.values()))
            if len(tab) == 1:
                continue
        else:
            assert len(tab) == 1
        for r, col in tab.items():
            for _, name, p, q in col:
                eps = (
                    {'x': [0], 'y': [0], 'a': [0, 1], 'b': [0], 'c': [1]}.get(name, [])
                    if r == 'L' and key != key0 else [0, 1]
                )
                for j, t in enumerate(W):
                    if any((j - y in (0, 1) for y in eps)):
                        y = div(t, (k - 1) % n)
                        Y[y].add((key, r, name, p, q, j))
                        if j in eps and (i or j == 0 or key == key0):
                            G.add(y)
    O = a[:6] + a[7:]
    U = both((div(b, t) for b, t in product(W, O)))
    G.update((div(b, t) for b, t in product(W[:2], O)))
    T = set(H) | U | both(Y)
    allT = both(T)
    assert 1 not in allT and all(((1 + x) % n not in allT for x in U))
    assert all(((1 - inv(x)) % n not in G for x in G))
    # Possible ends of the common large term at two AEE vertices.
    pairs = {(('A', 2), ('A', 2)), (('E', 2), ('E', 2)), (('A', s), ('E', S)), (('E', S), ('A', s))}
    for x, L in H.items():
        y = (1 - x) % n
        if y not in T:
            continue
        J, R = (Y.get(y, set()), Y.get(inv(y), set()))
        assert y not in U
        if y in H:
            assert not J | R and ('D', 0) not in L | H[y]
            assert not pairs.intersection(product(arms[x], arms[y]))
            continue
        # Only the three identities treated geometrically can pass these checks.
        assert all((k != key0 for k, *_ in J | R))
        if L == {('AD', s)} and not R and all(
            i == 1 and (r, l, d, j) == ('L', 'b', S, 0)
            for (i, _), r, l, b, d, j in J
        ):
            continue
        if x == div(s, h) and L == {('AD', s)} and not J and all(
            i == 1 and (r, l, b, d, j) == ('E', 'c', s, S, 1)
            for (i, _), r, l, b, d, j in R
        ):
            continue
        assert x == div(h, F) and L <= {('AB', 1), ('AB', 2)} and not R and all(
            (i, r, l, b, d, j) in [(0, 'L', 'y', F, 2, 1), (1, 'L', 'c', 2, F, 1)]
            for (i, _), r, l, b, d, j in J
        )


def verify(polys):
    rows = sorted(set(polys))
    assert len(rows) == len(extra) == 24
    for j, P in enumerate(rows, 1):
        check(P, extra[j])
    print('OK 24 x 1')


if __name__ == '__main__':
    rows = (base / 'candidates.txt').read_text(encoding='utf-8-sig').splitlines()
    verify(map(literal_eval, rows))
