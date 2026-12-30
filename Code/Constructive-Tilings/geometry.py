"""Exact tests for convex tilings. Coordinates may be integers or quadratic numbers."""

from functools import lru_cache
from itertools import combinations


def require(condition, message):
    if not condition:
        raise ValueError(message)


def add(p, q):
    return p[0] + q[0], p[1] + q[1]


def sub(p, q):
    return p[0] - q[0], p[1] - q[1]


def scale(k, p):
    return k * p[0], k * p[1]


def dot(p, q):
    return p[0] * q[0] + p[1] * q[1]


def norm2(p):
    return dot(p, p)


def cross(p, q):
    return p[0] * q[1] - p[1] * q[0]


def turn(a, b, c):
    return cross(sub(b, a), sub(c, a))


def edges(face):
    return zip(face, face[1:] + face[:1])


@lru_cache(maxsize=8192)
def area2(face):
    """Twice the signed area."""
    return sum(cross(a, b) for a, b in edges(face))


@lru_cache(maxsize=8192)
def polygon(*points):
    """Normalize to counterclockwise order and check strict convexity."""
    require(len(points) >= 3, "A face needs at least three vertices")
    points = points if area2(points) > 0 else points[::-1]
    require(len(set(points)) == len(points) and
            all(turn(a, b, p) > 0 for a, b in edges(points)
                for p in points if p != a and p != b),
            f"Degenerate, nonconvex or incorrectly ordered face {points}")
    return points


def image(faces, transform):
    return tuple(polygon(*(transform(x, y) for x, y in face)) for face in faces)


def layout(faces):
    """Forget face labels, starting vertices and orientations."""
    return frozenset(frozenset(face) for face in faces)


@lru_cache(maxsize=1024)
def congruence_key(face):
    """All pairwise squared distances, minimized over dihedral labellings."""
    return min(tuple(norm2(sub(p, q)) for p, q in combinations(order[i:] + order[:i], 2))
               for order in (face, face[::-1]) for i in range(len(face)))


@lru_cache(maxsize=8192)
def _bounds(face):
    xs, ys = zip(*face)
    return min(xs), min(ys), max(xs), max(ys)


@lru_cache(maxsize=8192)
def separated(p, q):
    """Disjoint interiors iff an edge line weakly separates two convex polygons."""
    x0, y0, x1, y1 = _bounds(p)
    u0, v0, u1, v1 = _bounds(q)
    if x1 <= u0 or u1 <= x0 or y1 <= v0 or v1 <= y0:
        return True
    return any(all(turn(a, b, c) <= 0 for c in other)
               for face, other in ((p, q), (q, p)) for a, b in edges(face))


def check_partition(faces, box):
    """Containment, area and all pairwise tests imply coverage of a closed box."""
    x0, y0, x1, y1 = box
    for face in faces:
        require(polygon(*face) == face, f"Clockwise face {face}")
        require(all(x0 <= x <= x1 and y0 <= y <= y1 for x, y in face),
                f"Face outside the frame {face}")
    require(sum(map(area2, faces)) == 2 * (x1 - x0) * (y1 - y0),
            "Face areas do not add up to the frame area")
    for p, q in combinations(faces, 2):
        require(separated(p, q), f"Overlapping interiors {p} and {q}")


def point_segment_clear(p, a, b, radius2):
    """Compare squared distance to radius2 without division."""
    v, w = sub(b, a), sub(p, a)
    if dot(w, v) <= 0:
        return norm2(w) >= radius2
    if dot(w, v) >= norm2(v):
        return norm2(sub(p, b)) >= radius2
    return cross(v, w) ** 2 >= radius2 * norm2(v)


@lru_cache(maxsize=256)
def clearance(p, q, radius2):
    """After separation, a closest pair has at least one vertex."""
    return separated(p, q) and all(
        point_segment_clear(c, a, b, radius2)
        for face, other in ((p, q), (q, p))
        for c in face for a, b in edges(other)
    )
