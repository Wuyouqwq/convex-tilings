"""Five-position tables for the seven-angle case. Output lists of fractions for cross multiplication.

Formal arithmetic takes place in Z[c][z]. A single modular image only groups the fractions.
Whenever modular values coincide, prove equality coefficient by coefficient.
"""
from collections import defaultdict
from functools import lru_cache
from itertools import combinations, product

from seven_real import ZERO, sign

ONE = ((1, 0),)


def trim(p):
    while p and p[-1] == ZERO:
        p = p[:-1]
    return p


def sub(p, q):
    n = max(len(p), len(q))
    a = p + (ZERO,)*(n-len(p))
    b = q + (ZERO,)*(n-len(q))
    return trim(tuple((u-x, v-y) for (u, v), (x, y) in zip(a, b)))


@lru_cache(30000)
def mul(p, q):
    if p == ONE:
        return q
    if q == ONE:
        return p
    out = [[0, 0] for _ in range(len(p)+len(q)-1)]
    for i, (a, b) in enumerate(p):
        for j, (x, y) in enumerate(q):
            out[i+j][0] += a*x + 2*b*y
            out[i+j][1] += a*y + b*x
    return trim(tuple(map(tuple, out)))


class Frac:
    """Numerator and denominator use ascending powers of z. Retain the original expression to trace its source."""
    def __init__(self, n, d=ONE):
        assert d
        self.n, self.d = n, d

    def __mul__(self, other):
        b = frac(other)
        return Frac(mul(self.n, b.n), mul(self.d, b.d))

    def __truediv__(self, other):
        b = frac(other)
        return Frac(mul(self.n, b.d), mul(self.d, b.n))

    def __rtruediv__(self, other):
        return frac(other) / self

    def __neg__(self):
        return Frac(tuple((-a, -b) for a, b in self.n), self.d)

    def __sub__(self, other):
        b = frac(other)
        return Frac(sub(mul(self.n, b.d), mul(self.d, b.n)), mul(self.d, b.d))

    def __rsub__(self, other):
        return frac(other) - self

    def __add__(self, other):
        return self - (-other)

    __rmul__ = __mul__
    __radd__ = __add__


def frac(x):
    return x if isinstance(x, Frac) else Frac(((x, 0),) if x else ())


one = frac(1)
c, z = Frac(((0, 1),)), Frac((ZERO, (1, 0)))
w, ell = 1+z, z+c
M, S, h = (2-c)*z*z, 1+w*w, ell/w
u, d2 = M/(w*ell), ell*ell/M
W = (u, h, h*d2)
Z = (ell/d2/d2, ell/d2, ell, ell*d2)
s, eh = S/(w*w), 1+1/(1+h)
ordinary = [one, 2*one, s] + [1+1/(w*w*(1+y)) for y in W]
IA = ordinary + [u/(1+u)]
IE = [one, 2*one, S, eh]

N = 1000000007**2
C, Z_VALUE = 404504992771821330, 126733272
assert (C*C-2) % N == 0


@lru_cache(None)
def evaluate(p):
    x = 0
    for a, b in reversed(p):
        x = (x*Z_VALUE + a + b*C) % N
    return x


def val(x):
    return evaluate(x.n)*pow(evaluate(x.d), -1, N) % N


def put(table, x):
    key = val(x)
    if key in table:
        assert not (x-table[key]).n
    else:
        table[key] = x
    return key


def uniform(p):
    signs = {sign(x) for x in p} - {0}
    return signs.pop() if len(signs) == 1 else 0


def full_sources():
    """Solve for the multiplier at a fully static complete vertex, retaining all angle orientations and parameters."""
    for e, g in product(IE, repeat=2):
        for typ, x in [('AA', h*M/(e*g)), ('AB', h*e/g), ('AC', h*e*g/M)]:
            yield 'A', x, (typ, val(e), val(g))
    for x in Z:
        yield 'E', x, ('Z', val(x), 0)
    for a, e in product(IA, IE):
        for typ, x in [('EA', h*M/(a*e)), ('EB', M*a/(h*e)),
                       ('EC', h*e/a), ('ED', a*e/h)]:
            yield 'E', x, (typ, val(a), val(e))


def dangerous():
    D = {(i, r): {} for i in (0, 1) for r in 'SLEO'}
    src = defaultdict(set)
    for i in (0, 1):
        t = w*w if i else one
        for y in W:
            put(D[i, 'S'], 1+y)
        for letter, x, label in full_sources():
            for r, k in [('L', 1/(1-x)), ('E', (x-1)/t), ('O', 1/((x-1)*t))]:
                if (letter == 'A') != ((i, r) in ((0, 'L'), (1, 'O'))):
                    continue
                # If the denominator and numerator minus denominator have opposite signs throughout the positive axis, k cannot exceed one.
                if uniform(k.d)*uniform(sub(k.n, k.d)) == -1:
                    continue
                key = put(D[i, r], k)
                src[i, r, key].add(label)
        for r, b in combinations('SLEO', 2):
            assert D[i, r].keys().isdisjoint(D[i, b])
    return D, src


def full_ratios():
    H, source = {}, defaultdict(set)
    V = IE + [M/e for e in IE]
    for a, x, y in product(IA, V, V):
        q = h*x*y/(M*a)
        for t, way in ((q, 'AB'), (1/q, 'AD')):
            source[put(H, t)].add((way, val(a)))
    for x, e in product(Z, IE):
        for t in (x/e, e/x):
            source[put(H, t)].add(('D', 0))
    return H, source


def short_ratios(D, src):
    Y, G, source = {}, {}, defaultdict(set)
    # At a long perpendicular end the multiplier source fixes the second D orientation. Axial ends allow either orientation.
    directions = {'AA': (0,), 'AB': (0,), 'EA': (0, 1), 'EB': (0,), 'EC': (1,)}
    for (i, r, key), labels in src.items():
        k = D[i, r][key]
        for name, b, g in labels:
            eps = directions.get(name, ()) if r == 'L' else (0, 1)
            for t, y in enumerate(W):
                if not any(t-q in (0, 1) for q in eps):
                    continue
                ratio = y/(k-1)
                source[put(Y, ratio)].add((i, r, name, b, g, t))
                if t in eps and (i or not t):
                    put(G, ratio)
    return Y, G, source

def merge(*columns):
    out = {}
    for column in columns:
        for x in column:
            put(out, x)
    return out


def both(table):
    return merge(table.values(), (1/x for x in table.values()))


def jobs():
    """Check all sources for three pairs of formal identities, then generate four forbidden families and the critical cross products."""
    D, ds = dangerous()
    H, hs = full_ratios()
    Y, G, ys = short_ratios(D, ds)
    U = {}
    for (j, x), a in product(enumerate(W), ordinary):
        put(U, x/a)
        if j < 2:
            put(G, x/a)
    Up = both(U)
    T = merge(H.values(), Up.values(), both(Y).values())

    assert tuple(len(D[i, r]) for i in (0, 1) for r in 'SLEO') == (3, 22, 70, 74, 3, 65, 21, 15)
    sizes = tuple(map(len, (H, U, Up, Y, G, T)))
    assert sizes == (466, 18, 36, 687, 314, 1858)
    assert 1 not in T
    assert not any((x+1) % N in T for x in Up)
    assert not any((1-pow(x, -1, N)) % N in G for x in G)
    hits = {}
    for x in H:
        y = (1-x) % N
        if y not in T:
            continue
        assert not (H[x]+T[y]-1).n
        assert y not in H and y not in Up
        hits[x] = (hs[x], ys[y], ys[pow(y, -1, N)])

    b, d, e = val(s), val(S), val(eh)
    assert hits == {
        val(u): ({('AD', b)}, {(1, 'L', 'EB', b, d, 0)}, set()),
        val(s/h): ({('AD', b)}, set(), {(1, 'E', 'EC', b, d, 1)}),
        val(h/eh): ({('AB', 1), ('AB', 2)},
                    {(0, 'L', 'AB', e, 2, 1), (1, 'L', 'EC', 2, e, 1)}, set()),
    }

    for i in (0, 1):
        for r, b in combinations('SLEO', 2):
            yield f'd{i}{r}{b}', list(D[i, r].values()), list(D[i, b].values())
    yield 'unit', list(T.values()), [one]
    yield 'diff', list(T.values()), [1+x for x in Up.values()]
    yield 'G', list(G.values()), [1-1/x for x in G.values()]
    yield 'sum', list(T.values()), [1-x for x in H.values()]
