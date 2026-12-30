"""Acute case. Test the two endpoint types at the first leafless double mark."""
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError('Keep assertions enabled. Omit -O and -OO.')

# The shared exact arithmetic and fan tables live one level up.
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from acute_paths import (
    Wcols, seeds, mark, origins, inv, mon, source, vmatch, viable, sub,
    cross, strip_two, strip, slope, vary, irrf, defaultdict, Counter,
)
from acute_pairs import rawform, plus
from acute_first import Q17, Q46


def mono(r):
    """Return the signed numerator for a full-vertex leaf, or no condition for a T-leaf."""
    if r[1]:
        return ()
    u, v0 = rawform((mon(), mon(r[0])))
    if r[4]:
        u, v0 = (v0, u)
    return tuple(plus(list(u), [(-a, -b) for a, b in v0]))


def modvalue(k, x):
    def red(a):
        z = 0
        for u, v0 in a[::-1]:
            z = (z * x + u + 512 * v0) % 131071
        return z
    a, b = map(red, rawform(k))
    assert a or b
    return a * pow(b, -1, 131071) % 131071 if b else -1


def collect(mode):
    """Collect short ends (S), full-vertex leaves (M), or sources pinned to Q17 or Q46."""
    I = defaultdict(set)
    # The 18 states consist of 15 seeds and three further states from the path closure.
    E = seeds() | {((-1, 1, -2, 0, 1), (6, 0), p) for p in [(0, 6), (3, 6), (4, 1)]}
    for (i, j, g), cols in Wcols().items():
        for k, R in cols.items():
            for r in R:
                if mode == 'S':
                    if r[1] and (inv(r[0]), r[7:9], r[9:11]) in E:
                        I[i, j, g, k, r[5:7]].add(((), None))
                    continue
                for (f, a, b, n, z), l, p in origins.get(mark(r), ()):
                    if p:
                        if mode == p:
                            I[i, j, g, k, ()].add(((), None))
                        continue
                    if mode != 'M':
                        continue
                    # Exclude the reversed fan with the forbidden incidence at U.
                    if g == 2 and r[7:13] == (4, 1, 7, 5, 5, 7) and (r[0] == (1, -1, 0, 0, 0)) and (not r[4]):
                        continue
                    I[i, j, g, k, r[5:7]].add((mono(r), source(a, b, f, z)))
    return I


def pin(p, x):
    """Separate a specified source from the two other columns in one projective image."""
    a = defaultdict(set)
    for i, j, g, k, _ in collect(p):
        a[i, j, g].add(modvalue(k, x))
    for (i, j, g), t in sorted(a.items()):
        u = {modvalue(k, x) for h in (1, 2, 3) if h != g for k in Wcols()[i, j, h]}
        assert t.isdisjoint(u)
        print(i, j, g, len(t), len(u))


def pairs(mode):
    T = defaultdict(set)
    for (i, j, g, k, op), rows0 in collect(mode).items():
        for h in (1, 2, 3):
            if h != g:
                T[i, j, g, h, k, op if g + h == 5 else ()].update(rows0)
    for (i, j, g, h, k, op), A in T.items():
        for l, rs in Wcols()[i, j, h].items():
            if not vmatch(i, j, k, l):
                continue
            B = {mono(r) for r in rs if not op or op == r[5:7][::-1]}
            if B:
                yield (k, l, A, B)


def ok(k, l, A, i, n):
    return viable(k, i, n) and viable(l, i, n) and any((not x or viable(x, i, n) for q, x in A))


def accepted(p, k, l, A, B):
    """Use the sign restrictions for every root and the source constraints at the first root."""
    tot = 0
    for i in range(128):
        n = sub(p, i, 128)
        if not n or (not tot and (not ok(k, l, A, i, 128))):
            continue
        if not any((not q or sub(q, i, 128, True) for q in B)):
            continue
        if not any((not q or sub(q, i, 128, True) for q, x in A)):
            continue
        tot += n
        if tot >= 2:
            return True
    return False


def verify_end(mode):
    tab = Counter()
    ans = set()
    for k, l, A, B in pairs(mode):
        tab[0] += 1
        if not any((ok(k, l, A, i, 8) for i in range(8))):
            continue
        tab[1] += 1
        f = cross(k, l)
        assert f
        p = strip_two(strip(f))
        if not slope(p):
            continue
        tab[2] += 1
        if vary(p) < 2:
            continue
        tab[3] += 1
        if accepted(p, k, l, A, B):
            ans.add(p)
    print(mode, tab, len(ans))
    return ans


if __name__ == '__main__':
    m = 131071
    assert all((m % j for j in range(2, 363))) and 512 ** 2 % m == 2
    for p, x in ((Q17, 24688), (Q46, 97068)):
        assert sum(((a + 512 * b) * x ** i for i, (a, b) in enumerate(p))) % m == 0
        pin(p, x)
    assert not verify_end('M')
    P = verify_end('S')
    test = {(6, (0, -4)): (127, 16), (9, (0, 8)): (7, 4), (9, (8, 8)): (41, 24)}
    assert {(len(q) - 1, q[0]) for q in P} == test.keys() and len(P) == 3
    for q in P:
        a, b = test[len(q) - 1, q[0]]
        assert irrf(q, a, b)
        if len(q) == 7:
            assert q == ((0, -4), (4, 12), (4, -22), (2, 10), (28, -24), (6, -3), (14, -10))
    print('OK')
