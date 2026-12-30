"""Five tiles with four nonright corners. Reproduce Chapter 5, Section 5.1.

Run with Python 3.10+ without optimization. No geometric solver is used.
"""
from collections import Counter
from itertools import combinations, permutations, product

if not __debug__:
    raise SystemExit("Assertions are part of this check. Run without -O or -OO.")

TILES = tuple(range(5))
PAIRS = tuple(combinations(TILES, 2))
RENAMINGS = tuple(permutations(TILES))
# (size of a multiple point, number of such points)
PROFILES = ((3, 0), (3, 2), (3, 4), (4, 1))


def graphs():
    """Fill the ordinary points in pair order, then quotient by tile labels."""
    found = set()

    def fill(index, need, points):
        if index == len(PAIRS):
            if not any(need):
                def renamed(perm):
                    return tuple(sorted("".join(sorted(str(perm[i]) for i in e))
                                        for e in points))
                found.add(min(map(renamed, RENAMINGS)))
            return
        i, j = PAIRS[index]
        used = sum(i in e and j in e for e in points)
        for count in range(1 + min(need[i], need[j], 2 - used)):
            left = need.copy()
            left[i] -= count
            left[j] -= count
            if left[i] <= 2 * (4 - j):
                fill(index + 1, left, points + [(i, j)] * count)

    for size, count in PROFILES:
        for high in combinations(combinations(TILES, size), count):
            deficit = [4 - sum(i in e for e in high) for i in TILES]
            fill(0, deficit, list(high))
    return sorted(found)


def faces(rotation):
    """Follow each directed edge to the next neighbor after its reverse."""
    successor = {(w, v): (v, u) for v, cycle in enumerate(rotation)
                 for w, u in zip(cycle, cycle[1:] + cycle[:1])}
    result = []
    while successor:
        arc = next(iter(successor))
        face = []
        while arc in successor:
            face.append(arc[0])
            arc = successor.pop(arc)
        if face[0] >= 5:
            face = face[1:] + face[:1]
        result.append(tuple(face))
    return result


def catalog(graph):
    """Keep center labels fixed. Forget duplicate point labels only at the end."""
    points = [tuple(map(int, s)) for s in graph]
    adj = [tuple(5 + j for j, e in enumerate(points) if i in e)
           for i in TILES] + points
    assert all(len(a) == 4 for a in adj[:5])
    multiplicity = Counter(pair for e in points for pair in combinations(e, 2))
    assert max(multiplicity.values()) <= 2
    doubles = {pair for pair, n in multiplicity.items() if n == 2}

    def forbidden(face):
        return (len(face) == 6 and all(len(adj[v]) == 2 for v in face[1::2])
                and sum(pair in doubles for pair in combinations(sorted(face[::2]), 2)) >= 2)

    def name(face):
        # Equal labels on ordinary points are harmless after checking the lenses.
        seq = tuple(v if v < 5 else 5 + graph.index(graph[v - 5]) for v in face)
        return min(seq[i:] + seq[:i] for i, v in enumerate(seq) if v < 5)

    cycles = [[a[:1] + perm for perm in permutations(a[1:])] for a in adj]
    planar, choices = 0, set()
    for rotation in product(*cycles):
        region = faces(rotation)
        if len(adj) - 20 + len(region) != 2:
            continue
        planar += 1
        lenses = [tuple(sorted(f[::2])) for f in region if len(f) == 4]
        if sorted(lenses) != sorted(doubles):
            continue
        for outside in region:
            if len(outside) == 4 or any(forbidden(f) for f in region if f is not outside):
                continue
            choices.add(min((name(outside[::step]),
                             tuple(sorted(name(f[::step]) for f in region)))
                            for step in (1, -1)))
    return planar, choices


# Number of sphere rotations, number of choices, possible outer sizes.
EXPECTED = {
    0: (32, 1, (5,)), 1: (16, 4, (3, 4)), 3: (8, 4, (3,)),
    4: (8, 3, (3, 4)), 5: (4, 3, (3, 4)), 6: (4, 1, (3,)),
    8: (8, 5, (3, 4)), 10: (4, 1, (3,)), 14: (2, 4, (3,)),
    16: (2, 2, (3,)), 17: (2, 1, (4,)), 22: (2, 4, (3,)),
}


def describe(face):
    # A repeated string is represented by its first index.
    return "".join(map(str, face[::2])), tuple(v - 5 for v in face[1::2])


def main():
    inputs = graphs()
    assert len(inputs) == 25
    observed, high = {}, {}
    print("graph | sphere rotations | choices | outer sizes | incidences")
    for i, graph in enumerate(inputs):
        planar, choices = catalog(graph)
        sizes = tuple(sorted({len(o) // 2 for o, _ in choices}))
        print(i, planar, len(choices), sizes, " ".join(graph), sep=" | ")
        if planar:
            observed[i] = planar, len(choices), sizes
        if any(len(e) > 2 for e in graph):
            for outer, region in sorted(choices):
                if len(outer) <= 6:
                    continue
                others = [f for f in region if len(f) > 4 and f != outer]
                assert i not in high
                high[i] = (describe(outer), tuple(map(describe, others)))
    assert observed == EXPECTED
    assert sum(count for _, count, _ in observed.values()) == 33
    print("Multiple points, at least four outer centers (first index for repeats)")
    for i, (outside, others) in high.items():
        print(i, "outer", outside, "other nonlens faces", others)
    assert high == {
        4: (("0143", (0, 5, 7, 3)), (("021", (2, 4, 0)), ("234", (6, 7, 4)))),
        5: (("0142", (0, 5, 7, 2)), (("031", (3, 4, 0)), ("134", (4, 8, 5)))),
        17: (("0143", (0, 5, 7, 3)), ()),
    }
    print("Verified 25 inputs, 12 planar types, 33 marked outer choices.")


if __name__ == "__main__":
    main()
