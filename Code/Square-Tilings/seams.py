"""Enumerate straight tromino tilings for the chapter on seams and crossings.

Requires Python 3.10 or later. Run with --show for the drawings and orbit sizes.
All placements, tests and symmetries use integer cells. No files are written.
"""

import argparse
from collections import Counter
from functools import lru_cache
from itertools import product


def require(condition, message):
    if not condition:
        raise ValueError(message)


def row_words(n):
    """All horizontal placements. Bit x means cell x or the cut after cell x."""
    def extend(x, occupied, crossed):
        if x == n:
            yield occupied, crossed
            return
        # A vertical cell, either continuing or starting in this row.
        yield from extend(x+1, occupied, crossed)
        if x+3 <= n:
            yield from extend(x+3, occupied | (7 << x), crossed | (3 << x))

    return tuple(extend(0, 0, 0))


def boards(n, *, no_seam, no_cross):
    """Each output is a tuple of horizontal cell masks from bottom to top."""
    words = row_words(n)
    full = (1 << n) - 1
    cuts = full >> 1
    dead = set()

    @lru_cache(None)
    def allowed(busy, required):
        return tuple((h, c) for h, c in words
                     if not (h & busy) and (c & required) == required)

    def visit(y, once, twice, previous, missing):
        # once and twice include the current row in their remaining lengths.
        if y == n:
            if not (once | twice) and (not no_seam or not missing):
                yield ()
            return
        state = y, once, twice, previous, missing
        if state in dead:
            return
        busy = once | twice
        if no_seam and y and not busy:
            return
        required = 0
        if no_cross and y:
            # At (x+1,y), a vertical continuation in column x or x+1,
            # or a horizontal crossing in the previous row, already suffices.
            required = cuts & ~(busy | (busy >> 1) | previous)
        found = False
        for h, crossed in allowed(busy, required):
            starts = full & ~(busy | h)
            if starts and y+3 > n:
                continue
            for tail in visit(y+1, twice, starts, crossed, missing & ~crossed):
                found = True
                yield (h,) + tail
        # Only failures can be shared without losing different prefixes.
        if not found:
            dead.add(state)

    yield from visit(0, 0, 0, 0, cuts)


def decode(rows):
    """Recover unlabeled bars and verify every maximal run, independently."""
    n = len(rows)
    tiles = []
    for horizontal in (False, True):
        for j in range(n):
            run = []
            for i in range(n):
                x, y = (i, j) if horizontal else (j, i)
                if bool(rows[y] & (1 << x)) == horizontal:
                    run.append((x, y))
                    if len(run) == 3:
                        tiles.append(frozenset(run))
                        run = []
                else:
                    require(not run, "A run ends with a partial bar")
            require(not run, "A partial bar reaches the frame")
    require(len(tiles)*3 == n*n and len(set().union(*tiles)) == n*n,
            "The bars do not partition the board")
    return frozenset(tiles)


def audit(tiles, n):
    """Direct cell-owner check, independent of the row transition masks."""
    owner = {point: i for i, tile in enumerate(tiles) for point in tile}
    require(len(owner) == n*n, "Missing or overlapping cells")
    vertical = sum(all(owner[x-1, y] != owner[x, y] for y in range(n))
                   for x in range(1, n))
    horizontal = sum(all(owner[x, y-1] != owner[x, y] for x in range(n))
                     for y in range(1, n))
    crosses = sum(len({owner[x-1, y-1], owner[x-1, y],
                       owner[x, y-1], owner[x, y]}) == 4
                  for x in range(1, n) for y in range(1, n))
    return vertical + horizontal, crosses


def transform(tiles, function):
    return frozenset(frozenset(function(x, y) for x, y in tile) for tile in tiles)


def orbit(tiles, n):
    copies = set()
    for _ in range(4):
        copies.add(tiles)
        copies.add(transform(tiles, lambda x, y: (n-1-x, y)))
        tiles = transform(tiles, lambda x, y: (n-1-y, x))
    return frozenset(copies)


def symmetry_classes(drawings, n):
    unseen = set(drawings)
    classes = []
    while unseen:
        group = orbit(next(iter(unseen)), n)
        require(group <= unseen, "List is not closed under square symmetries")
        unseen.difference_update(group)
        classes.append(group)
    return classes


def turns(tiles, n):
    """Try both quarter turns of every proper square of whole bars."""
    for size in range(3, n, 3):
        for left, bottom in product(range(n-size+1), repeat=2):
            inside = frozenset(tile for tile in tiles if
                               all(left <= x < left+size and bottom <= y < bottom+size
                                   for x, y in tile))
            if 3*len(inside) != size*size:
                continue

            def rotate(x, y):
                return left+size-1-(y-bottom), bottom+(x-left)

            moved = transform(inside, rotate)
            other = transform(transform(moved, rotate), rotate)
            yield (left, bottom, size), {(tiles-inside) | moved, (tiles-inside) | other}


def representative_27(a, b):
    """The four batches of vertical bars in the normal form, q = 3."""
    starts = ((0, [*range(a), *range(3+a, 6)]), (2, range(6, 9)),
              (4, range(3)), (6, [*range(3, 3+b), *range(6+b, 9)]))
    rows = [(1 << 9)-1] * 9
    for base, columns in starts:
        for x in columns:
            for y in range(base, base+3):
                rows[y] &= ~(1 << x)
    return decode(rows)


def example_75():
    """Horizontal starting columns from the hand construction."""
    starts = [(1, 6, 10), (1, 6, 10), (6, 10), (4, 8, 12),
              (12,), (1,), (0,), (4, 8)]
    starts.extend(tuple(12-x for x in row) for row in starts[:7][::-1])
    return decode(tuple(sum(7 << x for x in row) for row in starts))


def picture(tiles, n):
    """H and V mark individual cells. The first printed row is at the bottom."""
    cells = {}
    for tile in tiles:
        letter = "H" if len({y for x, y in tile}) == 1 else "V"
        for point in tile:
            cells[point] = letter
    return tuple("".join(cells[x, y] for x in range(n)) for y in range(n))


def check_27(show):
    # Count all tilings without seam or crossing filters.
    counts = Counter()
    free = set()
    for rows in boards(9, no_seam=False, no_cross=False):
        counts[sum(h.bit_count() for h in rows)//3] += 1
        # Two necessary conditions for the absence of through seams.
        if not all((rows[y-1] | rows[y]) != 511 for y in range(1, 9)):
            continue
        if not all(any(h & (3 << x) == 3 << x for h in rows) for x in range(8)):
            continue
        tiles = decode(rows)
        seams, crosses = audit(tiles, 9)
        if not seams:
            require(crosses == 2, "Unexpected crossing count at order 27")
            free.add(tiles)
    expected = [1, 70, 1203, 5703, 11603]
    require(counts == Counter(dict(zip(range(0, 28, 3), expected + expected[::-1]))),
            "Incorrect histogram by number of horizontal bars")
    restricted = [decode(rows) for rows in boards(9, no_seam=True, no_cross=False)]
    require(len(restricted) == len(free) == 16 and set(restricted) == free,
            "The two seam tests disagree at order 27")
    groups = symmetry_classes(free, 9)
    reps = [representative_27(a, b) for a, b in ((1, 1), (1, 2), (2, 1))]
    require({orbit(t, 9) for t in reps} == set(groups)
            and [len(orbit(t, 9)) for t in reps] == [8, 4, 4],
            "The three representatives fail the orbit test")
    adjacency = {}
    for t in free:
        moves = list(turns(t, 9))
        require(len(moves) == 5 and all(s == 3 for (_, _, s), _ in moves),
                "Unexpected set of movable squares")
        adjacency[t] = set()
        for box, choices in moves:
            neighbors = choices & free
            if neighbors:
                require(box == (3, 3, 3), "A noncentral turn preserved all cuts")
                adjacency[t].update(neighbors)
    require(Counter(map(len, adjacency.values())) == {0: 12, 1: 4}
            and all(t in adjacency[u] and u != t for t in free for u in adjacency[t]),
            "Unexpected graph of legal turns")
    require([len(adjacency[t]) for t in reps] == [0, 0, 1],
            "Wrong legal turns on the representatives")
    print(f"27 bars: {sum(counts.values()):,} tilings. Horizontal counts 0, 3, ..., 27")
    print("         ", [counts[k] for k in sorted(counts)])
    print("          16 without through seams. Orbits 8, 4, 4. Two crossings each.")
    print("          Each has five movable squares. Legal graph: 2 edges, 12 isolates.")
    if show:
        print("          (1,1)        (1,2)        (2,1)   [bottom row first]")
        for line in zip(*(picture(t, 9) for t in reps)):
            print("        " + "    ".join(line))


def check_75(show):
    drawings = [decode(rows) for rows in boards(15, no_seam=True, no_cross=True)]
    require(len(drawings) == len(set(drawings)) == 32, "Wrong count at order 75")
    require(all(audit(t, 15) == (0, 0) for t in drawings), "An invalid drawing survived")
    require(example_75() in drawings, "The hand construction is missing")
    groups = symmetry_classes(drawings, 15)
    sizes = sorted(map(len, groups))
    require(sizes == [4, 4, 8, 8, 8], "Incorrect symmetry classes at order 75")
    print(f"75 bars: {len(drawings)} tilings without through seams or crossings.")
    print("         Orbit sizes", sizes)
    if show:
        print("Hand construction [bottom row first]")
        print("\n".join(picture(example_75(), 15)))
        print("Orbit representatives [bottom row first]")
        reps = sorted((len(group), min(picture(t, 15) for t in group)) for group in groups)
        print("  ".join(f"orbit of {size}".ljust(15) for size, _ in reps))
        for line in zip(*(rep for size, rep in reps)):
            print("  ".join(line))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--show", action="store_true", help="print the example boards")
    args = parser.parse_args()
    check_27(args.show)
    check_75(args.show)
