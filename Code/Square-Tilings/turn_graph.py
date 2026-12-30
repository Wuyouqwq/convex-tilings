"""Exact turn graphs for straight trominoes in the 9 by 9 square.

Run with Python 3.10+. Uses the standard library. --svg names a new file.
A node is an unlabeled tiling in a fixed frame. A move is a quarter turn
of a proper square which contains every tile it meets in positive area.
"""

import argparse
from collections import Counter, deque
from functools import lru_cache
from itertools import product


def require(condition, message):
    if not condition:
        raise ValueError(message)


def bits(mask):
    """Set bit positions, in increasing order."""
    while mask:
        bit = mask & -mask
        yield bit.bit_length() - 1
        mask ^= bit


def block(n, width, height):
    """Cells of a bottom-left rectangle, rows stored with stride n."""
    return sum(((1 << width) - 1) << (n*y) for y in range(height))


def placements(n):
    """First-empty-cell recursion. Return three bit masks per tiling.

    V marks vertical cells. X and Y mark cells joined to their right
    and upper neighbors, respectively, within a single bar.
    """
    full = (1 << (n*n)) - 1
    up = 1 + (1 << n) + (1 << (2*n))
    records = []

    def fill(empty, v, x, y):
        if not empty:
            records.append((v, x, y))
            return
        i = (empty & -empty).bit_length() - 1
        if i % n <= n-3:
            bar = 7 << i
            if bar & empty == bar:
                fill(empty ^ bar, v, x | (3 << i), y)
        bar = up << i
        if bar & empty == bar:
            fill(empty ^ bar, v | bar, x, y | ((1 + (1 << n)) << i))

    fill(full, 0, 0, 0)
    require(len({v for v, _, _ in records}) == len(records), "Repeated tiling")
    return records


def windows(n, w, h):
    """Start position and the two sets of bonds cut by the window boundary."""
    for j in range(n-h+1):
        for i in range(n-w+1):
            start = i + n*j
            bx = by = 0
            if i:
                bx |= block(n, 1, h) << (start-1)
            if i+w < n:
                bx |= block(n, 1, h) << (start+w-1)
            if j:
                by |= block(n, w, 1) << (start-n)
            if j+h < n:
                by |= block(n, w, 1) << (start+n*(h-1))
            yield start, bx, by


def permute(mask, targets):
    return sum(1 << targets[i] for i in bits(mask))


@lru_cache(None)
def rotation(stride, side):
    """Both quarter turns of the lower-left square, preserving row stride."""
    left, right = {}, {}
    for x, y in product(range(side), repeat=2):
        left[x+stride*y] = side-1-y + stride*x
        right[x+stride*y] = y + stride*(side-1-x)
    return left, right


@lru_cache(None)
def quarter_turns(stride, side, local):
    square = block(stride, side, side)
    # A quarter turn also exchanges horizontal and vertical.
    return tuple(square ^ permute(local, table) for table in rotation(stride, side))


def turn_edges(records, n, side):
    """Enumerate both senses before deleting loops and repeated neighbors."""
    positions = list(windows(n, side, side))
    square = block(n, side, side)
    # Cross-check the boundary test by counting wholly contained bars.
    horizontal = block(n, side-2, side)
    vertical = block(n, side, side-2)
    index = {v: i for i, (v, _, _) in enumerate(records)}
    graph = []
    counts = Counter()
    for i, (v, x, y) in enumerate(records):
        row = set()
        has_loop = False
        h_starts, v_starts = x & (x >> 1), y & (y >> n)
        for start, bx, by in positions:
            inside = (((h_starts >> start) & horizontal).bit_count()
                      + ((v_starts >> start) & vertical).bit_count())
            cut = bool(x & bx or y & by)
            require(cut == (3*inside != side*side), "Inconsistent boundary test")
            if cut:
                continue
            local = (v >> start) & square
            a, b = quarter_turns(n, side, local)
            if side == 3:
                require(local in (0, square) and a == b == (square ^ local),
                        "A small square was not a grid")
            counts["squares"] += 1
            counts["same sense result"] += int(a == b)
            counts["fixed"] += int(a == local)
            has_loop |= a == local
            for new in {a, b}:
                if new != local:
                    row.add(index[v ^ ((new ^ local) << start)])
        counts["vertices with a fixed turn"] += int(has_loop)
        require(i not in row, "Unexpected loop")
        graph.append(tuple(sorted(row)))
    check_graph(graph)
    return graph, counts


def check_graph(graph):
    for i, row in enumerate(graph):
        require(len(set(row)) == len(row) and i not in row, "Loop or multiple edge")
        require(all(i in graph[j] for j in row), "Missing reverse move")


def union_graph(first, second):
    require(len(first) == len(second), "Graph orders differ")
    graph = []
    for a, b in zip(first, second):
        require(set(a).isdisjoint(b), "The small and large move lists intersect")
        graph.append(tuple(sorted(a + b)))
    return graph


def edge_count(graph):
    return sum(map(len, graph)) // 2


def search(graph, seeds):
    """Unweighted distance, number of shortest paths and one predecessor."""
    distance = [-1]*len(graph)
    ways = [0]*len(graph)
    parent = [-1]*len(graph)
    queue = deque(seeds)
    for i in seeds:
        distance[i], ways[i] = 0, 1
    while queue:
        i = queue.popleft()
        step = distance[i] + 1
        for j in graph[i]:
            if distance[j] < 0:
                distance[j] = step
                parent[j] = i
                queue.append(j)
            if distance[j] == step:
                ways[j] += ways[i]
    return distance, ways, parent


def grid_search(graph, h, v):
    dh, ways, _ = search(graph, [h])
    dv = search(graph, [v])[0]
    near = [min(x, y) for x, y in zip(dh, dv)]
    require(min(near) >= 0 and min(dh) >= 0, "Disconnected graph")
    require(near == search(graph, [h, v])[0], "Two-source search mismatch")
    print(f"  Edges {edge_count(graph):,}. Grid distance {dh[v]}. "
          f"Shortest routes between grids {ways[v]:,}.")
    print("  Nearest-grid shells", histogram(near))
    print("  From horizontal grid", histogram(dh))
    print("  Degree histogram", dict(sorted(Counter(map(len, graph)).items())))
    return dh, dv, near


def histogram(values):
    counts = Counter(values)
    return [counts[i] for i in range(max(counts)+1)]


def symmetries(records, n):
    """Vertex permutations I, R, R^2, R^3, M, RM, R^2 M and R^3 M."""
    index = {v: i for i, (v, _, _) in enumerate(records)}
    mirror = [n-1-i%n + n*(i//n) for i in range(n*n)]
    r = [index[quarter_turns(n, n, v)[0]] for v, _, _ in records]
    m = [index[permute(v, mirror)] for v, _, _ in records]
    maps = []
    for p in (list(range(len(records))), m):
        current = p
        for _ in range(4):
            maps.append(current)
            current = [r[x] for x in current]
        require(current == p, "Rotation order failed")
    require(all(m[m[i]] == i and m[r[m[i]]] == maps[3][i] for i in maps[0]),
            "Dihedral relations failed")
    return maps


def frame_orbits(perms):
    groups = []
    owner = [-1]*len(perms[0])
    for i in range(len(owner)):
        if owner[i] >= 0:
            continue
        group = tuple(sorted({p[i] for p in perms}))
        for x in group:
            require(owner[x] < 0, "Intersecting symmetry orbits")
            owner[x] = len(groups)
        groups.append(group)
    return groups, owner


def check_action(graph, perms):
    for p in (perms[1], perms[4]):
        for i, neighbors in enumerate(graph):
            require(all(p[j] in graph[p[i]] for j in neighbors)
                    and len(neighbors) == len(graph[p[i]]), "Move not equivariant")


def orbit_graph(graph, groups, owner):
    result = []
    for i, group in enumerate(groups):
        neighbors = {owner[j] for j in graph[group[0]]} - {i}
        result.append(tuple(sorted(neighbors)))
    check_graph(result)
    return result


def distance_summary(graph, groups, label):
    """All unordered pair distances and vertex eccentricities.

    Give one bit to one fixed representative per orbit. The bits reaching
    each destination at step d encode sources of distance at most d.
    Weight each representative by its orbit size when counting pairs.
    """
    reached = [0]*len(graph)
    by_size = {}
    for i, group in enumerate(groups):
        bit = 1 << i
        reached[group[0]] = bit
        size = len(group)
        by_size[size] = by_size.get(size, 0) | bit
    all_bits = (1 << len(groups))-1
    active = all_bits
    eccentricity = [0]*len(graph)
    counts = []
    depth = 0
    while active:
        following = []
        growing = total = 0
        for i, row in enumerate(graph):
            old = reached[i]
            combined = old
            for j in row:
                combined |= reached[j]
            following.append(combined)
            new = combined ^ old
            if new:
                growing |= new
                for weight, mask in by_size.items():
                    total += weight*(new & mask).bit_count()
        require(growing & ~active == 0, "A source restarted after saturation")
        for bit in bits(active ^ growing):
            for v in groups[bit]:
                eccentricity[v] = depth
        if growing:
            require(total % 2 == 0, "Unordered count not integral")
            counts.append(total//2)
        active, reached = growing, following
        depth += 1
    require(all(row == all_bits for row in reached), "Graph is disconnected")
    require(sum(counts) == len(graph)*(len(graph)-1)//2, "Pair count mismatch")
    require(counts[0] == edge_count(graph), "Edge count mismatch")
    print(f"{label}: radius {min(eccentricity)}, diameter {max(eccentricity)}")
    print("  Eccentricities", dict(sorted(Counter(eccentricity).items())))
    print("  Unordered distances 1 through diameter", counts)
    return counts, eccentricity

def bands(records, rotate):
    """All six-vertical-bar candidates, followed by their quarter turns."""
    ids = {mask: i for i, (mask, _, _) in enumerate(records)}
    answer = set()
    for low, high in [(0, 4), (0, 5), (1, 5), (1, 6), (2, 6)]:
        for a, b in product([4] if low == 0 else [1, 4, 7],
                            [4] if high == 6 else [1, 4, 7]):
            mask = sum(1 << (x+9*y)
                       for j, k in [(low, a), (high, b)]
                       for x in (0, k, 8) for y in range(j, j+3))
            i = ids[mask]
            answer.add(i)
            if (low, high, a, b) == (1, 5, 4, 4):
                p = i
    require(len(answer) == 21, "Band construction failed")
    return answer | {rotate[i] for i in answer}, p, rotate[p]


def potential(mask, n):
    """Signed coefficients of vertical cells in the 3 by 3 square basis."""
    remaining = [[(mask >> (x+n*y)) & 1 for x in range(n)] for y in range(n)]
    value = []
    for y in range(n-2):
        for x in range(n-2):
            coefficient = remaining[y][x]
            value.append(coefficient)
            if coefficient:
                for j in range(y, y+3):
                    for i in range(x, x+3):
                        remaining[j][i] -= coefficient
    require(all(not any(row) for row in remaining), "Bad square decomposition")
    return value


def norm(a, b):
    return sum(abs(x-y) for x, y in zip(a, b))


def layer_graph(records, n):
    """Exchange a single bar and the adjacent layer of three transverse bars."""
    index = {v: i for i, (v, _, _) in enumerate(records)}
    tests = []
    for w, h in [(3, 4), (4, 3)]:
        region = block(n, w, h)
        start = block(n, 3, 3) if w == 3 else block(n, 1, 3)
        end = start << (n if w == 3 else 3)
        for i, bx, by in windows(n, w, h):
            tests.append((bx, by, region << i, start << i, end << i))
    graph = []
    for v, x, y in records:
        row = set()
        for bx, by, region, start, end in tests:
            if x & bx or y & by:
                continue
            if v & region in (start, end):
                row.add(index[v ^ start ^ end])
        graph.append(tuple(sorted(row)))
    check_graph(graph)
    return graph


def check_bands_and_diameter(records, small, graph, groups, owner, perms, grids):
    """Independent diameter test with only two grid searches and 22 sources."""
    dh, dv, near = grids
    far, p, r = bands(records, perms[1])
    require(far == {i for i, d in enumerate(near) if d == 10} and max(near) == 10,
            "Extremal bands failed")
    require(all(len(small[i]) == len(graph[i]) == 4 for i in far),
            "Band degrees failed")
    require((dh[p], dv[p], dh[r], dv[r]) == (10, 13, 13, 10),
            "Endpoint distances failed")
    print("  At distance ten", Counter((dh[i], dv[i]) for i in far))
    print("  Orbit sizes there", Counter(len(groups[j]) for j in {owner[i] for i in far}))
    candidates = {i for i, (x, y) in enumerate(zip(dh, dv)) if x+y >= 20}
    selected = {owner[i] for i in candidates}
    require((len(candidates), len(selected)) == (146, 22), "Candidate count failed")
    require(set(groups[owner[p]]) == {p, r}, "Wrong endpoint orbit")
    print("  Candidates with grid distance sum at least twenty",
          Counter(dh[i]+dv[i] for i in candidates))
    maxima = Counter()
    for j in sorted(selected):
        root = groups[j][0]
        dist = search(graph, [root])[0]
        maxima[max(dist)] += 1
        expected = {p, r} - {root} if root in (p, r) else set()
        require({i for i, d in enumerate(dist) if d >= 20} == expected and
                max(dist) <= 20, "Unexpected diametral pair")
    print("  Eccentricities of 22 representatives", dict(sorted(maxima.items())))
    middle = geodesics(small, graph, p, r, perms, near)
    return p, middle, r


def geodesics(small, graph, p, r, perms, near):
    """Count shortest vertex paths by number of large turns on each path."""
    dp, wp, _ = search(graph, [p])
    dr, wr, _ = search(graph, [r])
    require(dp[r] == 20 and wp[r] == wr[p], "Diameter check failed")
    layers = [[] for _ in range(dp[r]+1)]
    for i, x in enumerate(dp):
        if x+dr[i] == dp[r]:
            layers[x].append(i)
    for row in layers:
        require(sum(wp[i]*wr[i] for i in row) == wp[r], "Geodesic count failed")
    ways = {p: Counter({0: 1})}
    for row in layers[:-1]:
        following = {}
        for i in row:
            for j in graph[i]:
                if dp[j] != dp[i]+1 or dp[j]+dr[j] != dp[r]:
                    continue
                target = following.setdefault(j, Counter())
                big = int(j not in small[i])
                for k, count in ways[i].items():
                    target[k+big] += count
        ways = following
    require(ways[r] == {3: wp[r]} and wp[r] == 4263837488, "Turn polynomial failed")
    middle = layers[10]
    require(len(middle) == 160 and
            all(len({m[i] for m in perms}) == 8 for i in middle),
            "Midpoint symmetries failed")
    chosen = max(middle, key=lambda i: wp[i]*wr[i])
    print("  Vertices on shortest paths by layer", list(map(len, layers)))
    print("  Shortest paths by number of large turns", dict(ways[r]))
    print("  Minimum grid distance on these paths", min(near[i] for row in layers for i in row))
    print("  Busiest midpoint, paths to each end", wp[chosen], wr[chosen])
    return chosen


def elementary_check(records, small, graph, basic_grids, full_grids):
    hs, vs, dist = basic_grids
    _, _, full = full_grids
    leaves = {i for i, row in enumerate(small) if len(row) == 1}
    require(leaves == {i for i, d in enumerate(dist) if d == 13} and max(dist) == 13,
            "Elementary extremizers failed")
    require(all(full[i] == 5 for i in leaves), "Leaf shortcut failed")
    left = {i for i in leaves if (hs[i], vs[i]) == (13, 22)}
    right = {i for i in leaves if (hs[i], vs[i]) == (22, 13)}
    require(len(left) == len(right) == 16 and left | right == leaves,
            "Leaf classification failed")
    # Via the two grids any pair has distance <= (S(i)+S(j))/2.
    total = [x+y for x, y in zip(hs, vs)]
    require(max(total) == 35 and {i for i, d in enumerate(total) if d == 35} == leaves,
            "Elementary diameter candidates failed")
    for i in left:
        d = search(small, [i])[0]
        require({j for j, x in enumerate(d) if x == 35} == right, "Leaf distances failed")
    print("  Leaf pairs at elementary diameter", len(left)*len(right))
    coeff = [potential(mask, 9) for mask, _, _ in records]
    h = coeff[hs.index(0)]
    v = coeff[vs.index(0)]
    require(all(norm(h, a) == hs[i] and norm(v, a) == vs[i] for i, a in enumerate(coeff)),
            "Grid norm test failed")
    print("  Square coefficient lower bounds between opposite leaf sets",
          dict(sorted(Counter(norm(coeff[i], coeff[j]) for i in left for j in right).items())))
    costs = Counter(norm(coeff[i], coeff[j])
                    for i, row in enumerate(graph) for j in row if j > i and j not in small[i])
    print("  Square coefficient lower bounds on large edges", dict(sorted(costs.items())))
    # Every 6 by 6 turn admits an equally short replacement inside its own square.
    pieces = placements(6)
    local = turn_edges(pieces, 6, 3)[0]
    turns = symmetries(pieces, 6)
    distribution = Counter()
    for i, (mask, _, _) in enumerate(pieces):
        distance = search(local, [i])[0]
        a = potential(mask, 6)
        for rotation in (turns[1], turns[3]):
            j = rotation[i]
            b = potential(pieces[j][0], 6)
            require(0 <= distance[j] == norm(a, b), "Local distance failed")
            distribution[distance[j]] += 1
    require(len(pieces) == 64 and max(distribution) == max(costs) == 10,
            "Local cost bound failed")
    print("  Replacement costs, 64 local tilings in both senses", dict(sorted(distribution.items())))


def near_layer_check(records, graph, grids, h, v):
    dh, dv, _ = grids
    wh = search(graph, [h])[1]
    wv = search(graph, [v])[1]
    area = Counter(records[i][0].bit_count()//9 for i, d in enumerate(dh) if d == 2)
    both = {i for i in range(len(records)) if dh[i] == dv[i] == 2}
    routes = Counter((wh[i], wv[i]) for i in both)
    require(area == {2: 177, 5: 64, 3: 64, 4: 24, 6: 8}, "Second shell failed")
    require(routes == {(1, 2): 8, (2, 1): 8} and dh[v] == 4 and wh[v] == 32,
            "Grid midpoint counts failed")
    print("  Area counts two steps from H", dict(sorted(area.items())))
    print("  Midpoints of shortest H to V paths by route counts", dict(routes))


def layer_summary(records, perms, quick):
    """The swap graph preserves the number of horizontal bars."""
    graph = layer_graph(records, 9)
    print("Layer exchanges. Edges", edge_count(graph))
    for i, row in enumerate(graph):
        require(all(perms[1][j] in graph[perms[1][i]] for j in row),
                "Complementary swap components failed")
    for k in range(0, 14, 3):
        pool = [i for i, (mask, _, _) in enumerate(records)
                if 27-mask.bit_count()//3 == k]
        index = {i: j for j, i in enumerate(pool)}
        sub = [tuple(index[j] for j in graph[i]) for i in pool]
        require(all(d >= 0 for d in search(sub, [0])[0]), "Disconnected swap class")
        print(f"  Horizontal bars {k} or {27-k}. Each has {len(pool)} vertices "
              f"and {edge_count(sub)} edges.")
        if not k or quick:
            continue
        maps = [[index[p[i]] for i in pool] for p in perms[::2]]
        for p in maps:
            for i, row in enumerate(sub):
                require({p[j] for j in row} == set(sub[p[i]]), "Bad layer symmetry")
        groups, _ = frame_orbits(maps)
        distance_summary(sub, groups, f"  Class {k} or {27-k}")


def draw(filename, records, chosen, grids):
    """Create the three-panel figure from the enumerated bars."""
    svg = [
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1100 410" '
        'width="1100" height="410" role="img" aria-labelledby="title desc">',
        '<title id="title">The unique diametral pair and a midpoint</title>',
        '<desc id="desc">The endpoints P and its quarter turn are ten moves '
        'each from a common midpoint Z. Teal bars are horizontal and ochre '
        'bars vertical. The distances to the two grids are printed below.</desc>',
        '<rect width="1100" height="410" rx="13" fill="#fbfaf6"/>',
        '<g text-anchor="middle" fill="#193942" font-family="Georgia,serif">',
    ]
    dh, dv, _ = grids
    for i, cx, name in zip(chosen, [166, 550, 934], ["P", "Z", "R(P)"]):
        _, x, y = records[i]
        svg.append(f'<text x="{cx}" y="39" font-size="27" font-style="italic">{name}</text>')
        svg.append(f'<g transform="translate({cx-135} 60)">')
        svg.append('<rect width="270" height="270" fill="#193942"/>')
        for starts, w, h, color in [(x & (x >> 1), 3, 1, "#258384"),
                                    (y & (y >> 9), 1, 3, "#da9045")]:
            for pos in bits(starts):
                u, v = pos % 9, pos // 9
                svg.append(f'<rect x="{30*u+1}" y="{30*(9-v-h)+1}" rx="2" '
                           f'width="{30*w-2}" height="{30*h-2}" fill="{color}"/>')
        svg.append('</g>')
        svg.append(f'<text x="{cx}" y="374" font-size="21">'
                   f'd(H) = {dh[i]} &#160;&#160; d(V) = {dv[i]}</text>')
    for cx in [358, 742]:
        svg.append(f'<text x="{cx}" y="185" font-size="19">10 turns</text>')
        svg.append(f'<path d="M {cx-38} 202 h 76 m -7 -5 l 7 5 -7 5" '
                   'fill="none" stroke="#193942" stroke-width="2"/>')
    svg.extend(['</g>', '</svg>'])
    with open(filename, "x", encoding="utf-8", newline="\n") as out:
        out.write("\n".join(svg)+"\n")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--quick", action="store_true",
                        help="omit all-pairs statistics, keep both diameter tests")
    parser.add_argument("--svg", metavar="FILE", help="create the figure in a new file")
    args = parser.parse_args()
    records = placements(9)
    require(len(records) == 37160, "Board count failed")
    index = {mask: i for i, (mask, _, _) in enumerate(records)}
    h, v = index[0], index[(1 << 81)-1]
    small, a = turn_edges(records, 9, 3)
    large, b = turn_edges(records, 9, 6)
    graph = union_graph(small, large)
    print("Tilings", len(records))
    print("  Small windows", dict(a))
    print("  Large windows", dict(b))
    print("  Simple large edges", edge_count(large))
    require((edge_count(small), edge_count(large), edge_count(graph))
            == (161020, 45936, 206956), "Simple edge counts failed")
    perms = symmetries(records, 9)
    check_action(small, perms)
    check_action(large, perms)
    groups, owner = frame_orbits(perms)
    fixed = [sum(i == j for i, j in enumerate(p)) for p in perms]
    require(sum(fixed) == 8*len(groups) and len(groups) == 4808, "Orbit count failed")
    print("Frame symmetry fixed counts", fixed)
    print("  Orbit size counts", dict(sorted(Counter(map(len, groups)).items())))
    print("Both sizes")
    grids = grid_search(graph, h, v)
    near_layer_check(records, graph, grids, h, v)
    chosen = check_bands_and_diameter(records, small, graph, groups, owner, perms, grids)
    print("  Figure, V masks from left to right", [records[i][0] for i in chosen])
    print("Elementary turns")
    basic = grid_search(small, h, v)
    elementary_check(records, small, graph, basic, grids)
    if not args.quick:
        for label, edges in [("Both", graph), ("Elementary", small)]:
            counts, _ = distance_summary(edges, groups, label)
            require((len(counts), counts[-1]) == ((20, 1) if edges is graph else (35, 256)),
                    "All-pairs and grid-based diameter tests disagree")
            quotient = orbit_graph(edges, groups, owner)
            distance_summary(quotient, [(i,) for i in range(len(quotient))],
                             label+" modulo frame symmetries")
    layer_summary(records, perms, args.quick)
    if args.svg:
        draw(args.svg, records, chosen, grids)
    print("All requested checks passed.")


if __name__ == "__main__":
    main()
