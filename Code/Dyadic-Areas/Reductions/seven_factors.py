"""Recover bounded proper factors and verify the seven-angle certificates."""
from pathlib import Path
import sys
from collections import Counter
from math import comb
from ast import literal_eval
from itertools import product

if not __debug__:
    raise RuntimeError('Keep assertions enabled. Omit -O and -OO.')

# The shared exact arithmetic and fan tables live one level up.
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from seven_arms import jobs
import seven as S
from seven import K, F


def generate():
    totals = Counter()
    polys = set()
    for name, U, V in jobs():
        kind = '+' if name == 'unit' else '(0,1)' if name in ('G', 'sum') else '>1'
        A, B = ([x for f in col if S.possible((x := S.reduced(f.n, f.d)), kind)] for col in (U, V))
        totals['all'] += len(U) * len(V)
        totals['real'] += len(A) * len(B)
        if not A or not B:
            continue
        l, r = (S.matrix(A, B, i) for i in (0, 1))
        for x, a, b in zip(A, l, r):
            for y, i, j in zip(B, a, b):
                if i is None:
                    assert j is None and (not S.cross(x, y)) and (name == 'sum')
                    totals['id'] += 1
                elif i + j > 0:
                    p = S.cross(x, y)
                    totals['band'] += 1
                    if S.variations(p):
                        p = S.basic(p)
                        if len(p) >= 4:
                            polys.add(p)
    print(totals, len(polys), max(map(len, polys)) - 1, flush=True)
    assert totals == dict(all=236997, real=234729, band=14763, id=3)
    assert len(polys) == 12285 and max(map(len, polys)) == 18
    return polys


# Lucas-Lehmer primality test for 2^61 - 1. Here R^2 = 2 modulo P.
P = 2 ** 61 - 1
R = 2 ** 31
u = 4
for _ in range(59):
    u = (u * u - 2) % P
assert u == 0 and (R * R - 2) % P == 0


def center(x):
    return (x + P // 2) % P - P // 2


def restore(f, D):
    """Recover the leading coefficient times a monic proper factor from two images of equal degree."""
    a, b = f[-1]
    assert not b and a % P and K.norm(f[0]) % P
    plus, minus = (F.divisors(f, P, r, D) for r in (R, -R))
    for d in D:
        bound = comb(d, d // 2) * sum((abs(x) + 2 * abs(y) for x, y in f))
        assert 2 * bound < P, (bound, f)
        for g, h in product(plus[d], minus[d]):
            # In the second coordinate, 2^29 is the inverse of 2R modulo P.
            q = tuple(
                (center(a * (x + y) * ((P + 1) // 2)), center(a * (x - y) * 2 ** 29))
                for x, y in zip(g, h)
            )
            if any((abs(x) > bound or abs(y) > bound for x, y in q)):
                continue
            if not K.annex(q) or not all((K.oddok(q, t) for t in S.endpoints(q))):
                continue
            if not K.negrem(list(f), list(q)):
                yield K.canonical(q)


def run():
    counts = Counter()
    out = set()
    for f in generate():
        D = set(range(3, len(f) - 1))
        for p, r in ((7, 3), (17, 6), (23, 5), (31, 8)):
            assert (r * r - 2) % p == 0
            if not D:
                break
            if f[-1][0] % p:
                for u in (r, -r):
                    D &= S.degrees([(x + y * u) % p for x, y in f], p)
        counts['degrees'] += len(D)
        if S.whole(f):
            out.add(f)
        if D:
            for q in restore(f, D):
                counts['factors'] += 1
                if S.whole(q):
                    out.add(q)
    print(counts, Counter((len(q) - 1 for q in out)), len(out), flush=True)
    assert counts == dict(degrees=2377, factors=499) and len(out) == 24
    return sorted(out)


def terminal(qs):
    base = Path(__file__).resolve().parent
    data = (base / 'candidates.txt').read_text(encoding='utf-8-sig').splitlines()
    assert qs == [literal_eval(x) for x in data]
    from seven_terminal import verify
    verify(qs)


if __name__ == '__main__':
    terminal(run())
