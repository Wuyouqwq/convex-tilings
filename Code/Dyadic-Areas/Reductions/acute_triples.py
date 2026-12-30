"""Three registrations in the acute case. Match valuation bounds and test common real roots."""
from pathlib import Path
import sys
from collections import defaultdict
from itertools import product
from functools import lru_cache

if not __debug__:
    raise RuntimeError('Keep assertions enabled. Omit -O and -OO.')

# The shared exact arithmetic and fan tables live one level up.
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from acute_paths import columns
from acute_pairs import vmatch, valkey, sub, viable
from acute_pairs import cross
from acute_base import strip


def buckets(i, j, A):
    """Subtract the first exact valuation of the numerator or denominator."""
    G = defaultdict(list)
    for f in sorted(A):
        d = valkey(i, j, f)
        b = next((x for x, t in d[:2] if t))
        G[tuple(((x - b, t) for x, t in d))].append(f)
    return list(G.values())


def blocks(i, j, L, G):
    la = buckets(i, j, L)
    for O, U in G:
        for x, y in product(buckets(i, j, O), buckets(i, j, U)):
            if not vmatch(i, j, x[0], y[0]):
                continue
            for z in la:
                if vmatch(i, j, x[0], z[0]) and vmatch(i, j, y[0], z[0]):
                    yield (x, y, z)


# Test the first equality and both positivity conditions by bounded bisection.
@lru_cache(None)
def poly(x, y):
    return strip(cross(x, y))


@lru_cache(None)
def windows(x, y):
    f = poly(x, y)

    def solve(a, n):
        if not viable(x, a, n) or not viable(y, a, n):
            return []
        # An identically zero difference imposes no restriction on two roots.
        v = sub(f, a, n) if f else 2
        if not v:
            return []
        if n == 512:
            return [(a, v)]
        return solve(2 * a, 2 * n) + solve(2 * a + 1, 2 * n)
    h = solve(0, 1)
    return dict(h) if sum((v for a, v in h)) >= 2 else {}


def verify():
    for i, j, L, G in columns():
        # Pair the two smallest compatible classes before adjoining the third.
        pairs = defaultdict(set)
        for x, y, z in blocks(i, j, L, G):
            a, b, c = sorted((x, y, z), key=len)
            pairs[tuple(a), tuple(b)].update(c)
        sets = defaultdict(set)
        for (a, b), C in pairs.items():
            for x, y in product(a, b):
                sets[x, y].update(C)
        data = defaultdict(set)
        for (x, y), C in sets.items():
            for a in windows(x, y):
                for z in C:
                    if viable(z, a, 512):
                        data[x, y, a].add(z)
        # Sum the minimum of the three variation bounds in each common interval.
        remain = set()
        for (x, y, a), C in data.items():
            for z in C:
                if a in windows(x, z) and a in windows(y, z):
                    u, v, w = (windows(x, y), windows(x, z), windows(y, z))
                    if sum((min(u[t], v[t], w[t]) for t in u.keys() & v.keys() & w.keys())) >= 2:
                        remain.add((x, y, z, a))
        print(i, j, len(sets), len(data), sum(map(len, data.values())), len(remain), flush=True)
        assert not remain
    print('OK', poly.cache_info().misses)


if __name__ == '__main__':
    verify()
