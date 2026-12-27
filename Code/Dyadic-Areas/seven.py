"""Independent checks for the seven-angle case. Use Python 3.10+ and run python -B seven.py.

seven_tables builds the five-position tables. seven_real and seven_mod provide exact arithmetic.
Generate candidates, check coverage of proper factors and pass individual expressions to seven_check.
No additional data files are needed. Coefficients (a,b) represent a+b*c with c²=2, in ascending degree.
"""
from collections import Counter, defaultdict
from functools import lru_cache
from math import comb, isqrt

import seven_mod as F
import seven_real as K
from seven_tables import jobs, mul, sub
from seven_check import check

if not __debug__:
    raise RuntimeError("These checks require Python assertions. Do not use -O")


def divide(p, q):
    """Return the quotient only if it has integral coefficients. The divisor has positive integer leading coefficient."""
    lead = q[-1][0]
    assert q[-1] == (lead, 0) and lead > 0
    out = []
    p = list(p)
    while len(p) >= len(q):
        x, y = p.pop()
        if x % lead or y % lead:
            return None
        t = x//lead, y//lead
        out.append(t)
        for j, r in enumerate(q[-2::-1], 1):
            a, b = p[-j]
            u, v = K.mul(t, r)
            p[-j] = a-u, b-v
    return tuple(reversed(out)) if all(t == K.ZERO for t in p) else None


@lru_cache(None)
def reduced(u, v):
    """Compute the numerator-denominator gcd in Q(c)[z], then verify cancellation by cross multiplication."""
    a, b = list(u), list(v)
    while b:
        a, b = b, K.negrem(a, b)
    if len(a) == 1:
        return u, v
    q = K.canonical(a)
    x, y = divide(u, q), divide(v, q)
    assert x and y and mul(x, v) == mul(y, u)
    return x, y


def cross(x, y):
    return sub(mul(x[0], y[1]), mul(y[0], x[1]))


def basic(p):
    """Remove all powers of z, z+1 and z+c. None of these factors vanishes on the positive axis."""
    for a in (K.ZERO, (1, 0), K.C):
        while (r := divide(p, (a, (1, 0)))):
            p = r
    return K.canonical(p)


def variations(p):
    return K.changes(K.sign(x) for x in p)


@lru_cache(None)
def possible(f, kind):
    """Discard only when the coefficient signs suffice to rule out the required range."""
    n, d = f
    if kind == '>1':
        return possible((sub(n, d), d), '+')
    if kind == '(0,1)':
        return possible(f, '+') and possible((sub(d, n), d), '+')
    return bool(n) and (K.sign(n[-1])*K.sign(d[-1]) > 0 or
                        variations(n) > 0 or variations(d) > 0)


@lru_cache(None)
def ends(p):
    """Expand in Y=z²-(2-c) and take the leading terms just inside both ends of the slope interval."""
    a = [K.ZERO]*len(p)
    for i, x in enumerate(p):
        y = x
        for j in range(i//2, -1, -1):
            k = 2*j + i % 2
            u, v = a[k]
            b = comb(i//2, j)
            a[k] = u+y[0]*b, v+y[1]*b
            y = K.mul(y, K.R)
    pts = [(K.val(x)+i % 2, i//2) for i, x in enumerate(a) if x != K.ZERO]
    return min((v+2*j, j) for v, j in pts), min((v+4*j, -j) for v, j in pts)


def matrix(A, B, side):
    """Signed leading Y exponent of a cross product. Use None for zero and negative exponents at the right endpoint."""
    rows = A+B
    cut = len(A)
    out = [[None]*len(B) for _ in A]
    den = [ends(d)[side] for n, d in rows]

    def visit(ids):
        k = ids[0]
        buckets = defaultdict(list)
        same = []
        for i in ids:
            p = cross(rows[k], rows[i])
            if not p:
                same.append(i)
                continue
            a, b = ends(p)[side]
            # Subtract both denominator valuations to obtain the valuation of the difference of the fractions.
            key = a-den[k][0]-den[i][0], b-den[k][1]-den[i][1]
            buckets[key].append(i)
        # Use the lower valuation across buckets and recurse only within a bucket. Restore denominators when recording results.
        for key in sorted(buckets, reverse=True):
            t = buckets[key]
            for i in t:
                for j in same:
                    x, y = sorted((i, j))
                    if x < cut <= y:
                        out[x][y-cut] = key[1]+den[x][1]+den[y][1]
            if min(t) < cut <= max(t):
                visit(t)
            same.extend(t)

    visit(list(range(len(rows))))
    return out


def generate():
    counts = Counter()
    polys = set()
    for name, U, V in jobs():
        A, B = ([reduced(f.n, f.d) for f in col] for col in (U, V))
        left, right = matrix(A, B, 0), matrix(A, B, 1)
        # The common value exceeds one for critical keys and diff, and lies in (0,1) for G and sum.
        kind = '+' if name == 'unit' else '(0,1)' if name in ('G', 'sum') else '>1'
        counts['all'] += len(A)*len(B)
        for x, row1, row2 in zip(A, left, right):
            for y, i, j in zip(B, row1, row2):
                if i is None:
                    assert j is None and not cross(x, y) and name == 'sum'
                    counts['id'] += 1
                    continue
                assert j is not None and i+j >= 0
                if i+j == 0:
                    continue
                counts['slope'] += 1
                if not possible(x, kind) or not possible(y, kind):
                    continue
                counts['shape'] += 1
                p = cross(x, y)
                if not variations(p):
                    continue
                p = basic(p)
                if len(p) >= 4:
                    polys.add(p)
                    counts['positive'] += 1
    assert counts == dict(all=1044974, id=3, slope=58258, shape=37891, positive=32296)
    assert len(polys) == 29131 and max(map(len, polys)) == 18
    print("Cross products", dict(counts), "distinct", len(polys), "maximum degree", max(map(len, polys))-1, flush=True)
    return polys


# Fixed trial divisors. Verify divisibility anew each time, independently of the source of the list.
FIXED = (
    ((-6, -4), (-12, -7), (-4, -2), (1, 3), (2, 0)),
    ((4, 6), (22, 12), (32, 13), (17, 8), (7, 0)),
    ((2, 0), (2, 0), (1, 0)),
    ((2, 3), (5, 4), (7, 0)),
    ((1, 1), (2, 0)),
    ((4, 6), (18, 6), (10, 8), (7, 0)),
    ((2, 1), (2, 1), (1, 0)),
    ((4, 6), (10, 8), (12, 4), (7, 0)),
    ((2, 1), (1, 0)),
    ((-8, -6), (-20, -16), (-16, -11), (0, -1), (5, 1), (2, 0)),
    ((0, -1), (1, 0)),
    ((2, 1), (2, 2), (2, 0)),
    ((-8, -6), (-12, -10), (-4, -1), (6, 2), (4, 0)),
    ((-16, -10), (-36, -26), (-28, -21), (-4, 1), (12, 4), (7, 0)),
    ((-12, -8), (-24, -14), (-10, -5), (1, 3), (2, 0)),
    ((-12, -8), (-16, -14), (-6, -3), (3, 1), (2, 0)),
    ((-2, 2), (0, 2), (1, 0)),
    ((-6, -2), (0, 0), (7, 0)),
    ((-6, -4), (-8, -5), (-2, -1), (1, 3), (2, 0)),
    ((2, -2), (2, 0), (3, 0), (1, 0)),
    ((-6, -4), (-6, -3), (2, 2), (4, 0)),
    ((-2, 0), (2, 2), (1, 5), (2, 0)),
    ((-6, -4), (-6, -3), (1, 1), (2, 0)),
    ((2, 0), (1, 0)),
    ((-6, -4), (-12, -7), (-2, -1), (2, 6), (4, 0)),
    ((-2, -2), (-4, -3), (2, -1), (4, 0), (2, 0)),
    ((20, 2), (22, 19), (-2, 25), (7, 0)),
    ((-2, -2), (-4, -3), (0, 0), (3, 1), (2, 0)),
    ((-72, -52), (-288, -208), (-460, -312), (-260, -194), (4, 69), (174, 93), (54, 74), (28, 0)),
    ((-2, -1), (-2, -1), (0, 1), (1, 0)),
    ((-2, -2), (-2, -1), (1, 0), (1, 0)),
    ((-8, -6), (-12, -10), (-5, -2), (3, 1), (2, 0)),
    ((0, 1), (5, 2), (1, 5), (2, 0)),
    ((2, 3), (21, 14), (38, 29), (17, 29), (14, 0)),
    ((2, 1), (3, 0)),
    ((-4, -4), (-8, -6), (-2, -2), (2, 0), (1, 0)),
    ((-32, -20), (-72, -52), (-60, -48), (-18, -6), (12, 4), (7, 0)),
    ((-4, 8), (28, 0), (22, 12), (24, 1), (7, 0)),
    ((-2, -1), (-2, -1), (1, 1), (2, 0)),
    ((-4, -3), (-4, -2), (1, 0), (1, 0)),
    ((-2, -1), (0, -1), (1, 0)),
    ((-12, -8), (-24, -14), (-16, -9), (-3, 1), (3, 3), (2, 0)),
    ((-4, -6), (6, 2), (22, 26), (31, 15), (14, 0)),
    ((-6, -4), (-6, -3), (1, 0), (1, 0)),
)

PRIMES = (17, 23, 31, 41, 47, 71, 73, 79, 89, 97, 103)
MERSENNE = 131071


def endpoints(p):
    """Evaluate p(-1) and p(-c) together by Horner's method."""
    a = b = x = y = 0
    for u, v in reversed(p):
        a, b = u-a, v-b
        x, y = u-2*y, v-x
    return (a, b), (x, y)


def cap(p):
    """Subtract the root lower bound from sign changes in forbidden intervals. Proper factors also have strictly smaller degree."""
    n = len(p)-1
    left = (-1)**n
    a, b = endpoints(p)
    m = K.changes((left, K.sign(b), K.sign(a), K.boundary(p, 1)))
    r = K.changes((left, K.sign(a, -1), K.sign(p[0], -1),
                   K.sign(b, -1), K.boundary(p, -1)))
    return n-max(m, r, 1)


def degrees(poly, q):
    """Enumerate factor degrees in a degree-preserving reduction. Remove all repeated factors of each degree in turn."""
    f = F.monic(poly, q)
    D = {0}
    x, i = [0, 1], 1
    while 2*i < len(f):
        x = F.power(x, q, f, q)
        g = F.pgcd(f, F.sub(x, [0, 1], q), q)
        while len(g) > 1:
            assert (len(g)-1) % i == 0
            for _ in range((len(g)-1)//i):
                D |= {j+i for j in D}
            f = F.div(f, g, q)
            g = F.pgcd(f, g, q)
        if len(f) <= 1:
            break
        x = F.rem(x, f, q)
        i += 1
    if len(f) > 1:
        D |= {j+len(f)-1 for j in D}
    assert max(D) == len(poly)-1
    return D


def proper(p):
    D = set(range(3, cap(p)+1))
    for n in PRIMES:
        r = next(x for x in range(n) if x*x % n == 2)
        for c in (r, -r):
            if not D:
                return set()
            image = [(x+y*c) % n for x, y in p]
            if image[-1]:
                D &= degrees(image, n)
        if n == 23:
            # Filter odd and even degrees further using real-root conditions in the conjugate and positive embeddings, respectively.
            if any(d % 2 for d in D) and not K.pos(p, -1, 13, 4):
                D = {d for d in D if d % 2 == 0}
            if any(d % 2 == 0 for d in D):
                v = [K.scale(t, 3**(len(p)-j)) for j, t in enumerate(p)]
                if variations(K.shift(v, (-2, 0))) < 2:
                    D = {d for d in D if d % 2}
    return D


def norm_ok(p, d):
    """The product of f(-c)/f(-1) in the two split images must lie in the subgroup generated by two."""
    n = MERSENNE
    assert p[-1][1] == 0 and p[-1][0] % n

    def value(f, t):
        v = 0
        for a in reversed(f):
            v = (v*t+a) % n
        return v

    def side(r):
        # divisors omits factors with zero constant term. First check that the input has nonzero constant term.
        assert (p[0][0]+r*p[0][1]) % n
        out = set()
        for f in F.divisors(p, n, r, {d})[d]:
            a, b = value(f, -r), value(f, -1)
            if a and b:
                out.add(a*pow(b, -1, n) % n)
        return out

    left, right = side(512), side(-512)
    allowed = {1 << t for t in range(17)}
    return any(x*y % n in allowed for x in left for y in right)


def whole(p):
    """Test only whether p itself can be the minimal polynomial. This test cannot exclude proper factors."""
    if not all(K.oddok(p, x) for x in endpoints(p)) or not K.annex(p):
        return ()
    for s in (1, -1):
        if (-1)**(len(p)-1)*K.boundary(p, s) < 0:
            return ()
    roots = K.roots(list(p))
    if not roots or roots[0] or roots[4]:
        return ()
    return tuple(high for high in (False, True) if roots[2+high])


def split(p):
    for q in FIXED:
        if len(q) >= len(p):
            continue
        # Multiply by enough powers of the leading coefficient to detect base-field divisibility by integer long division.
        lead = q[-1][0]**(len(p)-len(q)+1)
        a = tuple(K.scale(t, lead) for t in p)
        r = divide(a, q)
        if r:
            assert mul(r, q) == a
            return q, K.canonical(r)


def walk(polys):
    counts = Counter()
    out = set()

    def visit(p, D):
        n = len(p)-1
        if n in D:
            out.update((high, p) for high in whole(p))
        D = {d for d in D if d < n}
        if not D:
            return
        counts['pairs'] += len(D)
        pieces = split(p)
        if pieces:
            counts['split'] += 1
            for q in pieces:
                visit(q, D)
        else:
            for d in D:
                counts['norm'] += 1
                assert not norm_ok(p, d), (p, d)

    for p in polys:
        D = proper(p)
        counts['degrees'] += len(D)
        visit(p, D | {len(p)-1})
    assert counts == dict(pairs=471, degrees=368, split=306, norm=107)
    assert Counter(high for high, _ in out) == {True: 24, False: 11}
    print("Proper factor checks", dict(counts), "candidate intervals", len(out), flush=True)
    return out


def main():
    for q in PRIMES + (MERSENNE,):
        assert all(q % i for i in range(2, isqrt(q)+1))
    assert MERSENNE == 2**17-1 and 512**2 % MERSENNE == 2
    assert len(FIXED) == 44 and max(map(len, FIXED)) == 8
    counts, same_type = Counter(), Counter()
    for high, p in sorted(walk(generate())):
        path, pairs = check(p, high)
        counts[high, len(path)] += 1
        if pairs:
            same_type[high] += 1
    assert same_type == {True: 5}
    for high, expected in ((True, (1, 16, 5, 2)), (False, (2, 8, 1, 0))):
        row = tuple(counts[high, i] for i in range(4))
        assert row == expected
        print("Upper interval" if high else "Lower interval", "added 0, 1, 2 or 3 positions", row,
              "of which used the same-type complete vertex test", same_type[high])
    print("OK")


if __name__ == '__main__':
    main()
