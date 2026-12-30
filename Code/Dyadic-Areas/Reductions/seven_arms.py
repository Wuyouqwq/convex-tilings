"""Seven-angle case. Generate only pairs with compatible shared arms.

Use the rational functions and formal identity checks in seven_tables.
The jobs() interface supplies the columns used by seven_factors.
"""
from collections import Counter, defaultdict
from itertools import combinations, product
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError('Keep assertions enabled. Omit -O and -OO.')

# The shared exact arithmetic and fan tables live one level up.
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import seven_tables as st
from seven_tables import IA, IE, M, N, W, ell, h, one, put, s, val, w
from seven import possible, reduced

# a, e, A, E denote AD, ED, DA, DE. A dash denotes an unmodified AB or EB.
# A question mark marks the multiplier to recover from a fan product.
TAGS = {
    'A': list(zip(IA, ('-', 'a2', 'as', 'aO', 'aO', 'aO', 'aL'))),
    'E': list(zip(IE, ('-', 'e2', 'eS', 'eO'))),
    'D': [(one, 'D')],
}
O = {'aO', 'eO'}


def full(letters, hole=-1):
    """Enumerate incoming and outgoing arms. Combine powers of m from E,D using m^2=M."""
    rows = [TAGS[k] if j != hole else [(one, '?')] for j, k in enumerate(letters)]
    for tags in product(*rows):
        for bits in product((0, 1), repeat=len(tags)):
            x, p, arms = (one, 0, [])
            for k, (a, tag), b in zip(letters, tags, bits):
                pair = ('E', 'A') if k == 'D' else (tag, k.lower())
                arms.append(pair[::-1] if b else pair)
                y = {'A': h / a, 'E': 1 / a, 'D': ell}[k]
                x = x * (1 / y if b else y)
                p += ((k == 'E') - (k == 'D')) * (1 - 2 * b)
            assert p % 2 == 0
            for _ in range(abs(p) // 2):
                x = x * M if p > 0 else x / M
            pairs = tuple(((a[1], b[0]) for a, b in zip(arms[-1:] + arms[:-1], arms)))
            # The long end aL of a static difference must face ED.
            # At the far end of O, the target E cannot accommodate B.
            if any(('aL' in t and 'e' not in t or ('-' in t and O.intersection(t)) for t in pairs)):
                continue
            yield (x, pairs, bits)


def full_rows():
    H, B = (defaultdict(dict), {})
    for letters in ('AEE', 'EDDD'):
        for x, pairs, bits in full(letters):
            put(B, x)
            for t in pairs:
                if '-' not in t and 'aL' not in t:
                    put(H[t], x)
    return (H, B)


def mark_rows(D):
    """Start from the unrestricted critical keys D. Keep only defined sources that can have k>1."""
    K = defaultdict(dict)
    for letters in ('AEE', 'EDDD'):
        for j, m in enumerate(letters):
            if m == 'D':
                continue
            for x, pairs, bits in full(letters, j):
                x = x if not bits[j] else 1 / x
                face = next((f if e == '?' else e for e, f in pairs if '?' in (e, f)))
                for i in (0, 1):
                    t = w * w if i else one
                    for r, k in [('L', 1 / (1 - x)), ('E', (x - 1) / t), ('O', 1 / (t * (x - 1)))]:
                        if (m == 'A') != ((i, r) in ((0, 'L'), (1, 'O'))):
                            continue
                        old = D[i, r].get(val(k))
                        if old is None:
                            assert st.uniform(k.d) * st.uniform(st.sub(k.n, k.d)) == -1
                            continue
                        assert not (k - old).n
                        if r == 'L':
                            if letters == 'AEE' and face in ('a', 'e'):
                                put(K[i, r, int(face == 'a')], old)
                        elif face != '-' and (not (i == 1 and r == 'E' and (face == 'A'))):
                            for d2 in (0, 1):
                                put(K[i, r, d2], old)
    return K


def short_rows(K):
    Y = defaultdict(dict)
    for (i, r, d2), keys in K.items():
        for k, d1 in product(keys.values(), (0, 1)):
            x = W[d1 + d2] / (k - 1)
            triplet = [('a', 'AE'[d1]), ('EA'[d1], 'AE'[d2]), ('EA'[d2], 'l' + 'AE'[i])]
            for j, (sm, big) in enumerate(triplet):
                if j < 2 and i == 0 and d2 or (j == 2 and r == 'L'):
                    continue
                put(Y[sm, big], x)
                put(Y[big, sm], 1 / x)
    return Y


def axis_rows():
    C = defaultdict(dict)
    for a, b in TAGS['A']:
        if b == 'aL':
            continue
        for d1, d2 in product((0, 1), repeat=2):
            x = W[d1 + d2] / a
            # Denominator arm first. The exposed arm is AB or AD, or A is central.
            for den, num in [(b, 'EA'[d2]), ('AE'[d1], 'a'), ('AE'[d2], 'EA'[d1])]:
                if '-' not in (den, num):
                    put(C[den, num], x)
                    put(C[num, den], 1 / x)
    return C


# Ends of the term shared by two high charges. They cannot both receive
# zero shares from a single double mark.
MATCH = {('A', 'a'), ('E', 'e'), ('a2', 'a2'), ('as', 'eS'), ('e2', 'e2')}
MATCH |= {(b, a) for a, b in MATCH}


def sum_ok(u, v):
    (s1, b1), (s2, b2) = (u, v)
    if (b1, b2) not in MATCH:
        return False
    # At C0 at least one arm comes from D and the other from D or A.
    choices = {'a', 'e', 'A', 'a2', 'eS', 'lA'}
    return s1 in choices and s2 in choices and (s1 in ('a', 'e') or s2 in ('a', 'e'))


def diff_ok(u, v):
    return (u[0], v[0]) in MATCH


def rects(A, B, test, same=False):
    """Group fractions by their arm choices. Use symmetry only for a column paired with itself."""

    def groups(data):
        seen = defaultdict(set)
        for t, row in data.items():
            for key in row:
                seen[key].add(t)
        g = defaultdict(list)
        for key, ts in seen.items():
            g[frozenset(ts)].append(key)
        return list(g.items())
    QA, QB = (groups(A), groups(B))
    for i, (ts, u) in enumerate(QA):
        v = []
        for j, (rs, w0) in enumerate(QB):
            if same and i > j:
                continue
            if any((test(t, r) for t, r in product(ts, rs))):
                v.extend(w0)
        if v:
            yield (u, v)


def jobs():
    # Reuse the columns and formal identity checks without expanding the full products.
    base = list(st.jobs())
    for name, us, vs in base:
        if name.startswith('d') and name != 'diff':
            yield (name, us, vs)
    T = {val(x): x for x in dict(((name, u) for name, u, v in base))['unit']}
    D, _ = st.dangerous()
    H, B = full_rows()
    Y = short_rows(mark_rows(D))
    C = axis_rows()
    U = [y / a for y, a in product(W, IA[:-1])]
    # Y=1 means that a short end and another position share a key, already covered by d.
    for x in list(B.values()) + U:
        assert not (T[val(x)] - x).n
    yield ('unit', [T[k] for k in B] + U, [one])
    # At P=0 a small ratio must lie in (0,1). Reject only when coefficient signs suffice.
    for A in (H, Y, C):
        for row in A.values():
            for k, x in list(row.items()):
                y = T[k]
                assert not (y - x).n
                if A is not C and (not possible(reduced(y.n, y.d), '(0,1)')):
                    del row[k]
    Q = defaultdict(dict)
    for A in (H, Y):
        for r, row in A.items():
            Q[r].update(row)
    for u, v in rects(C, Q, diff_ok):
        yield ('diff', [1 / T[k] for k in v], [1 + T[k] for k in u])
    for A, B, name in ((H, H, 'sum'), (H, Y, 'sum'), (Y, Y, 'G')):
        for u, v in rects(A, B, sum_ok, A is B):
            yield (name, [T[k] for k in v], [1 - T[k] for k in u])


if __name__ == '__main__':
    counts = Counter()
    hits = Counter()
    for name, U, V in jobs():
        name = name[0] if name.startswith('d') and name != 'diff' else name
        counts[name] += len(U) * len(V)
        hits[name] += len({val(x) for x in U} & {val(y) for y in V})
    print('Pairs', counts, 'total', sum(counts.values()), 'modular matches', hits)
