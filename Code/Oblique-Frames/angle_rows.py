"""Test necessary angle counts for four labelled vertices using exact arithmetic."""
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, lcm

ONE = (1, 1, 1, 1)
TYPES = (((2, 1, 0, 0), (2, 2, 1, 1)), ((3, 0, 0, 0), (6, 4, 4, 4)))


def dot(u, v):
    return sum(a*b for a, b in zip(u, v))


def minus(u, v):
    return tuple(a-b for a, b in zip(u, v))


def cross(u, v):
    a,b,c = u
    x,y,z = v
    return b*z-c*y, c*x-a*z, a*y-b*x


def normalise(x):
    d = lcm(*(q.denominator for q in x))
    y = tuple(int(q*d) for q in x)
    g = gcd(*y)
    return tuple(e//g for e in y)


def rows_at_most(x):
    """For x proportional to the angles, list rows w >= 0 of weight at least 3 with w.x <= sum(x)."""
    x = normalise(x)
    def generate(i, rest, prefix):
        if i == 4:
            if sum(prefix) >= 3:
                yield prefix
            return
        for k in range(rest//x[i]+1):
            yield from generate(i+1, rest-k*x[i], prefix+(k,))
    yield from generate(0, sum(x), ())


def canonical(p, q):
    return min(tuple(sorted(zip(p, q))), tuple(sorted(zip(q, p))))


def line_segment(t, w):
    """Return the endpoints in the closure of sum(x) = t.x = w.x = 2 in the open unit cube."""
    cols = list(zip(ONE,t,w))
    def minor(i):
        a,b,c = cols[:i]+cols[i+1:]
        return (-1)**i*dot(a, cross(b,c))
    h = tuple(minor(i) for i in range(4))
    if not any(h):
        return None
    i = next(i for i in range(4) if h[i])
    u = cols[:i]+cols[i+1:]
    det = dot(u[0], cross(u[1],u[2]))
    p = [F(dot((2,2,2), cross(u[(j+1)%3], u[(j+2)%3])),det) for j in range(3)]
    p.insert(i,F(0))
    low, high = [], []
    for r,s in zip(p,h):
        if s:
            lo,hi = sorted((-r/s,(1-r)/s))
            low.append(lo)
            high.append(hi)
        elif not 0 < r < 1:
            return None
    if max(low) >= min(high):
        return None
    ends = [tuple(r+s*k for r,s in zip(p,h)) for k in (max(low), min(high))]
    assert all(dot(row,x) == 2 for x in ends for row in (ONE,t,w))
    return canonical(*ends)


def noncyclic(p,q):
    return all(p[i]+p[j] != 1 or q[i]+q[j] != 1 for i,j in combinations(range(4),2))


def candidates(cyclic=False):
    # t records three angles meeting at an interior vertex. The centre need only
    # be proportional to an interior solution. At each step add an independent row of weight at most one full turn there.
    lines = set()
    points = set()
    for t,center in TYPES:
        for w in rows_at_most(center):
            line = line_segment(t,w)
            if line and (cyclic or noncyclic(*zip(*line))):
                lines.add(line)
    for line in lines:
        p,q = zip(*line)
        for w in rows_at_most(tuple(a+b for a,b in line)):
            a,b = dot(p,w),dot(q,w)
            if a == b:
                continue
            s = (2-a)/(b-a)
            if 0 < s < 1:
                x = tuple(sorted(r+(u-r)*s for r,u in line))
                cyclic_pair = x[0]+x[3]==1 and x[0]<x[1]<F(1,2)
                if (cyclic and cyclic_pair) or (not cyclic and noncyclic(x,x)):
                    points.add(x)
    return lines, points


def full_cone(vectors, dimension):
    """Do the rows minus ONE generate their whole span as a cone of the given dimension?"""
    if dimension == 2:
        for i,j in combinations(range(4),2):
            pairs = [(v[i],v[j]) for v in vectors if v[i] or v[j]]
            if not any(a*d-b*c for (a,b),(c,d) in combinations(pairs,2)):
                continue
            for a,b in pairs:
                signs = [a*d-b*c for c,d in pairs]
                if max(signs) <= 0 or min(signs) >= 0:
                    return False
            return True
        return False
    # The fourth angle is positive, so projection onto the first three coordinates
    # is injective on the hyperplane orthogonal to the angle vector.
    vs = [v[:3] for v in vectors]
    independent = False
    for u,v in combinations(vs,2):
        n = cross(u,v)
        if not any(n):
            continue
        independent = True
        signs = [dot(n,z) for z in vs]
        if max(signs) <= 0 or min(signs) >= 0:
            return False
    return independent


def inventory(p,q):
    # An affine row is constant on the segment if it takes the same value at both ends.
    wrows = [w for w in rows_at_most(tuple(a+b for a,b in zip(p,q)))
             if dot(w,p) == dot(w,q) == 2]
    halves = [tuple(a//2 for a in w) for w in wrows if all(a%2==0 for a in w)]
    if not any(sum(v) >= 3 for v in halves):
        return None
    if not full_cone([minus(w,ONE) for w in wrows],3 if p==q else 2):
        return None
    return halves


def check_cyclic():
    # In sorted order the angles are a, b, pi-b, pi-a. The supplements of three angles meeting inside form a half-turn.
    _, points = candidates(cyclic=True)
    assert len(points) == 5
    kept = {}
    for p in sorted(points):
        halves = inventory(p,p)
        if not halves:
            print("cyclic rejected", *(str(180*q) for q in p[:2]))
            continue
        angles = set()
        for v in halves:
            for w in product(*(range(c+1) for c in v)):
                a = dot(w,p)
                if 0<a<=F(1,2):
                    angles.add(a*180)
        pair = tuple(t*180 for t in p[:2])
        kept[pair] = sorted(angles)
        print("cyclic", *(str(t) for t in pair), "frame", *(str(t) for t in sorted(angles)))
    assert kept == {(30,60):[30,60,90], (36,72):[36,72],
                    (F(360,7),F(540,7)):[F(360,7),F(540,7)], (60,80):[60,80]}


def main():
    lines, points = candidates()
    good_lines = {line:h for line in sorted(lines) if (h:=inventory(*zip(*line)))}
    good_points = {p:h for p in sorted(points) if (h:=inventory(p,p))}
    assert (len(lines),len(points),len(good_lines),len(good_points)) == (15,49,1,17)
    print("candidate spans",len(lines),len(points))
    print("after inventory",len(good_lines),len(good_points))
    line, = good_lines
    h = F(1,2)
    assert line == ((0,h),(h,h),(h,1),(1,0))
    print("line", ' '.join(f'{a}->{b}' for a,b in line), good_lines[line])
    counts = {}
    for x, halves in good_points.items():
        if any(tuple(sorted((a,h,a+h,1-2*a))) == x for a in x):
            reason = "on-line"
        else:
            # One usable label cannot give a wall edge. With two usable labels, each
            # corner requires at least two tile angles, hence a combined row of size at least four.
            support = sum(any(v[i] for v in halves) for i in range(4))
            if support < 2 or (support == 2 and max(map(sum,halves))<4):
                reason = "no-wall"
            else:
                reason = "keep"
        counts[reason] = counts.get(reason,0)+1
        print(reason, ' '.join(str(a*180) for a in x))
    assert counts == {'on-line':8,'no-wall':2,'keep':7}
    print(counts)
    check_cyclic()


if __name__ == "__main__":
    main()
