"""Acute case. Test adjacent groups with the sign restrictions at every real embedding."""
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError('Keep assertions enabled. Omit -O and -OO.')

# The shared exact arithmetic and fan tables live one level up.
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from acute_pairs import mul, plus
from acute_first import (
    A, tables, templates, defaultdict, valid, v, mon, O5, rows, inv, normal,
    mulm, neg, strip, slope, vary, divide, irrf,
)
from collections import Counter
from acute_pairs import sub, source, viable, rawform, strip_two


def next_poly(Mrows):
    """Join two fans at a shared arm and impose the valuation of the product."""
    S, low, high = tables(True)
    idx = defaultdict(set)
    for isT, mirror, z, arms in templates():
        pairs = [(arms[k - 1], arms[k], isT and k == 0) for k in range(0, len(arms), 2)]
        for j in range(len(pairs)):
            for k in range(j + 1, len(pairs)):
                if isT and j:
                    continue
                if any((a[0] == b[0] == 4 and i not in (j, k) for i, (a, b, t0) in enumerate(pairs))):
                    continue
                for x, y in ((j, k), (k, j)):
                    for ix in (0, 1):
                        p = (pairs[x][ix], pairs[x][1 - ix], pairs[x][2])
                        for iy in (0, 1):
                            shared, other, axis = (pairs[y][iy], pairs[y][1 - iy], pairs[y][2])
                            for t, H0, arm0 in high[shared]:
                                if axis and H0 or (not axis and (not H0) and (not valid(arm0[1], other[1]))):
                                    continue
                                idx[p].add((z, ix, iy, t, H0, axis))

    def cmp(t, ax, T, rev):
        assert v(t) != 0
        r = mon(t, 1 if T or ax else -1) + mon(O5, -1 if ax else 1)
        m = min(0, v(t))
        return (mon(), r, -m) if rev else (r, mon(), m)
    for row in Mrows:
        tr, g, t, kind, P, Q, B, p, e = row
        for z, ix, iy, t2, T, axis in idx[B[::-1], P[::-1], g == 0]:
            a, b, u = cmp(inv(t), g == 0, False, ix)
            x, y, w = cmp(t2, axis, T, iy)
            if u + w != v(z):
                continue
            yield (normal(mulm(a, x) + neg(mulm(mon(z), mulm(b, y)))), row, t2, T, axis)


def sg(t, more):
    """Return a numerator for t-1 if more is true and for 1-t otherwise."""
    a, b = rawform((mon(t), mon()))
    return (tuple(A.plus(list(a), [(-x, -y) for x, y in b])) if more
            else tuple(A.plus(list(b), [(-x, -y) for x, y in a])))


def count(f, ss, k, a=0, n=1):
    v0 = sub(f, a, n)
    if not v0 or not all((sub(g, a, n, True) for g in ss)):
        return []
    if n >= 256:
        return [(a, v0, viable(k, a, n))]
    return count(f, ss, k, 2 * a, 2 * n) + count(f, ss, k, 2 * a + 1, 2 * n)


def run():
    ct = Counter()
    out = defaultdict(set)
    for f, row, t2, T, axis in next_poly(rows()):
        tr, g, t, kind, P, Q, B, q, e = row
        # This endpoint was removed before the adjacent groups were tested.
        if g == 0 and tr == (2, 1, 0, 2, 0):
            continue
        assert f
        p = strip_two(strip(f))
        if len(p) < 3 or not slope(p) or vary(p) < 2:
            continue
        ct['initial'] += 1
        if q and divide(p, q)[0]:
            continue
        k = source(tr[1], tr[2], tr[0], tr[-1])
        ss = [sg(t, g != 0)]
        if not T:
            ss.append(sg(t2, axis))
        v0 = count(p, ss, k)
        # Only the first possible root must also allow the source parameter to exceed one.
        while v0 and (not v0[0][-1]):
            v0.pop(0)
        if sum((y for _, y, _ in v0)) >= 2:
            out[p].add((tr, g, t, T, t2, axis))
    print(ct, len(out))
    assert len(out) == 4
    for p, rr in sorted(out.items(), key=lambda row: (len(row[0]), row[0][-2])):
        assert len(p) % 2 == 0 and all((z[0] == (2, 0, 0, 2, 1) for z in rr))
        # A degree-preserving irreducible image certifies the odd degree.
        cert = next(((l, x) for l, x in [(23, 5), (31, 23)] if irrf(p, l, x)))
        print(len(p) - 1, p[0], p[2], cert)
    print('OK')


if __name__ == '__main__':
    run()
