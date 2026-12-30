"""Exhaustive completion at convex sectors in an exact Euclidean parallelogram.

Coordinates are relative to two unit vectors making the actual frame angle.
All numbers are exact. No assumed vertex lattice or finite rotation group.
"""

from functools import cache

from exact import Real
from frames import positions

ZERO, ONE = Real(0), Real(1)
O, E, F = (ZERO, ZERO), (ONE, ZERO), (ZERO, ONE)


def neg(p):
    return -p[0], -p[1]


def add(p, q):
    return p[0]+q[0], p[1]+q[1]


def sub(p, q):
    return p[0]-q[0], p[1]-q[1]


def scale(p, a):
    return p[0]*a, p[1]*a


def det(p, q):
    return p[0]*q[1] - p[1]*q[0]


class Polygon:
    """A counterclockwise polygon, with precomputed unit directions and support lines."""

    __slots__ = ('v', 'u', 'lines', 'box', 'events', 'id')

    def __init__(self, vertices, directions, identifier=-1):
        self.v = vertices
        self.u = directions
        self.id = identifier
        self.lines = tuple((e, det(e, p)) for e, p in zip(directions, vertices))
        xs, ys = zip(*vertices)
        self.box = min(xs), max(xs), min(ys), max(ys)
        # Exterior of a tile is on the left of its reversed boundary.
        self.events = tuple((p, neg(directions[i-1]), directions[i])
                            for i, p in enumerate(vertices))

    def twice_area(self):
        return sum(det(self.v[i-1], p) for i, p in enumerate(self.v))


def through(a, b, i, contact):
    """Incidences inside whole sides on a separating line, relative to reversed tile edges."""
    u, v = a.v[i], a.v[(i+1) % 4]
    out = []
    for j in contact:
        p = b.v[j]
        if u < p < v or v < p < u:
            out.append((p, neg(a.u[i]), a.u[i]))
    if len(contact) == 2:
        j, k = contact
        if j == 0 and k == 3:
            j, k = k, j
        x, y = b.v[j], b.v[k]
        for p in (u, v):
            if x < p < y or y < p < x:
                out.append((p, neg(b.u[j]), b.u[j]))
    return tuple(out)


def interaction(first, second):
    """None means overlap of interiors. Otherwise return any extra through incidences."""
    x1, x2, y1, y2 = first.box
    r1, r2, s1, s2 = second.box
    if x2 < r1 or r2 < x1 or y2 < s1 or s2 < y1:
        return ()
    for a, b in ((first, second), (second, first)):
        for i, (u, origin) in enumerate(a.lines):
            on = []
            for j, q in enumerate(b.v):
                value = det(u, q)
                if value > origin:
                    break
                if value == origin:
                    on.append(j)
            else:
                return through(a, b, i, on) if on else ()
    return None


class Search:
    def __init__(self, f, wall_filter=True, memoize=True):
        self.frame = f
        self.wall_filter = wall_filter
        self.memoize = memoize
        self.dead = set()
        self.hits = 0
        self.positions = positions(f) if wall_filter else {}
        self.x, self.y = f.x, f.y
        self.nodes = self.depth = self.leaves = 0
        self.trials = 0
        self.solution = None
        a, b, d = f.lengths()
        if f.family == 'T':
            self.twocos = ONE
            base = (O, (a, ZERO), (ONE/3, ONE/3), (ZERO, d))
            lengths = (a, b, b, d)
        else:
            c, s = (a-b)/2, (a+b)/2
            self.twocos = 2*c if f.family == 'U' else ZERO
            # In Cartesian coordinates the tile is (0,0), (a,0), (a,b), (c,s).
            if f.family == 'U':
                base = (O, (a, ZERO), (a-b*c/s, b/s), F)
            else:
                base = (O, (a, ZERO), (a, b), (c, s))
            lengths = (a, b, ONE, ONE)
        self.shapes = []
        self._templates(base, lengths)
        self._angle_table()
        # Bound the lifetime of these tables to this one frame.
        self.make = cache(self._make)
        self.rotated = cache(self._rotated)
        self.contacts = cache(interaction)
        self.possibilities = cache(self._possibilities)

    def mul(self, p, q):
        # z = exp(i*theta) obeys z^2 = 2*cos(theta)*z-1.
        v = p[1]*q[1]
        return (p[0]*q[0]-v, p[0]*q[1]+p[1]*q[0]+self.twocos*v)

    def bar(self, p):
        return p[0]+self.twocos*p[1], -p[1]

    def _templates(self, pts, lengths):
        self.templates = []
        for i, p in enumerate(pts):
            for sign in (1, -1):
                order = [(i+sign*j) % 4 for j in range(4)]
                sides = tuple(lengths[j if sign == 1 else j-1] for j in order)
                v = sub(pts[order[1]], p)
                axis = scale(self.bar(v), ONE/sides[0])
                local = tuple(self.mul(axis, sub(pts[j], p)) for j in order)
                if sign < 0:
                    local = tuple(self.bar(q) for q in local)
                u = tuple(scale(sub(local[(j+1) % 4], local[j]), ONE/sides[j])
                          for j in range(4))
                poly = Polygon(local, u)
                if local[1] != (sides[0], ZERO) or u[0] != E:
                    raise ArithmeticError("Edge not aligned")
                if any(self.mul(e, self.bar(e)) != E for e in u):
                    raise ArithmeticError("Nonunit direction")
                if any(det(u[j-1], u[j]) <= 0 for j in range(4)):
                    raise ArithmeticError("Template not strictly convex")
                if poly.twice_area()*self.frame.order != 2*self.x*self.y:
                    raise ArithmeticError("Incorrect tile area")
                self.templates.append(poly)

    def _angle_table(self):
        # All sums strictly between 0 and pi, expressed as unit complex numbers.
        first = [neg(t.u[-1]) for t in self.templates]
        known = {E}
        todo = [E]
        choices = {}
        while todo:
            v = todo.pop()
            for i, angle in enumerate(first):
                gap = self.mul(v, angle)
                if gap[1] <= 0:
                    continue
                choices.setdefault(gap, set()).add(i)
                if gap not in known:
                    known.add(gap)
                    todo.append(gap)
        self.angles = {k: tuple(sorted(v)) for k, v in choices.items()}

    def _rotated(self, ray, spec):
        proto = self.templates[spec]
        return (tuple(self.mul(ray, v) for v in proto.v),
                tuple(self.mul(ray, v) for v in proto.u))

    def _make(self, p, ray, spec):
        vs, us = self.rotated(ray, spec)
        vertices = tuple(add(p, q) for q in vs)
        extra = []
        for x, y in vertices:
            if not (0 <= x <= self.x and 0 <= y <= self.y):
                return None
            # The frame is oriented positively, the tiles negatively.
            if x == 0 or x == self.x:
                if self.wall_filter and y not in self.positions[self.y]:
                    return None
                if 0 < y < self.y:
                    u = F if x == self.x else neg(F)
                    extra.append(((x, y), u, neg(u)))
            if y == 0 or y == self.y:
                if self.wall_filter and x not in self.positions[self.x]:
                    return None
                if 0 < x < self.x:
                    u = E if y == 0 else neg(E)
                    extra.append(((x, y), u, neg(u)))
        tile = Polygon(vertices, us, len(self.shapes))
        tile.events += tuple(extra)
        self.shapes.append(tile)
        return tile

    def _possibilities(self, p, ray, incoming):
        gap = self.mul(self.bar(ray), incoming)
        return tuple(t for spec in self.angles.get(gap, ())
                     if (t := self.make(p, ray, spec)) is not None)

    @staticmethod
    def update(state, events):
        """At a vertex remember all outgoing rays and all reversed incoming rays."""
        changed = state.copy()
        for p, out, back in events:
            a, b = changed.get(p, (frozenset(), frozenset()))
            changed[p] = (a | {out}, b | {back})
        return changed

    @staticmethod
    def sectors(state):
        for p, (outs, backs) in state.items():
            # A canceled ray has known material on both sides.
            free = outs-backs
            if len(free) > 1:
                free = sorted(free, key=lambda v: (v[0].key(), v[1].key()))
            for out in free:
                end = None
                for back in backs-outs:
                    if det(out, back) > 0 and (end is None or det(back, end) > 0):
                        end = back
                if end is not None:
                    yield p, out, end

    @staticmethod
    def signature(state):
        """The reduced oriented boundary, omitting all vertices with no change."""
        key = set()
        for p, (outs, backs) in state.items():
            out, back = outs-backs, backs-outs
            if not out and not back:
                continue
            if len(out) == len(back) == 1 and neg(next(iter(out))) in back:
                continue
            key.add((p, out, back))
        return frozenset(key)

    def fits(self, t, placed):
        extra = []
        for q in reversed(placed):
            result = self.contacts(t, q)
            if result is None:
                return None
            extra.extend(result)
        return extra

    def solve(self):
        frame = ((O, E, F), ((self.x, ZERO), F, neg(E)),
                 ((self.x, self.y), neg(E), neg(F)), ((ZERO, self.y), neg(F), E))
        return self._visit((), self.update({}, frame))

    def _visit(self, placed, state):
        self.nodes += 1
        self.depth = max(self.depth, len(placed))
        if len(placed) == self.frame.order:
            self.solution = placed
            return True
        if self.memoize:
            key = len(placed), self.signature(state)
            if key in self.dead:
                self.hits += 1
                return False
        best = None
        for p, out, end in self.sectors(state):
            alternatives = []
            for t in self.possibilities(p, out, end):
                self.trials += 1
                extra = self.fits(t, placed)
                if extra is not None:
                    alternatives.append((t, extra))
                    if best is not None and len(alternatives) >= len(best):
                        break
            if not alternatives:
                self.leaves += 1
                if self.memoize:
                    self.dead.add(key)
                return False
            if best is None or len(best) > len(alternatives):
                best = alternatives
        if best is None:
            raise RuntimeError("Unfinished patch with no convex sector")
        for t, extra in best:
            next_state = self.update(state, (*t.events, *extra))
            if self._visit((*placed, t), next_state):
                return True
        if self.memoize:
            self.dead.add(key)
        return False
