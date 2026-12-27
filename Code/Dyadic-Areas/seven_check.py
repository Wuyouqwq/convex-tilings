"""Final tests for the seven-angle case. Use one modular image for the entire half-interval of each candidate minimal polynomial P."""
from collections import Counter
from functools import lru_cache
from math import factorial, gcd

SMALL = factorial(4096)


def image(P, t):
    """Choose a modulus from the norm of P(t) so c²=2, P(t)=0 and the leading coefficient of P is invertible."""
    a = b = 0
    for x, y in reversed(P):
        a, b = a*t+x, b*t+y
    n = abs(a*a-2*b*b)
    if not n or not b:
        return 1, 0
    while (g := gcd(n, SMALL*b)) > 1:
        n //= g
    c = -a*pow(b, -1, n) % n
    d, e = P[-1]
    while (g := gcd(n, d+e*c)) > 1:
        n //= g
    assert (a+b*c) % n == (c*c-2) % n == 0 and gcd(n, d+e*c) == 1
    return n, c % n


def attempt(n, c, z, high):
    """Add positions incrementally in a fixed modular image. First check that the chosen source has positive remaining multiplicity."""
    @lru_cache(None)
    def inv(a):
        try:
            return pow(a, -1, n)
        except ValueError:
            raise ValueError(gcd(n, a)) from None

    def quot(X, Y):
        return {x*t % n for y in Y for t in [inv(y)] for x in X}

    def both(X):
        return X | {inv(x) for x in X}

    w, ell = z+1, z+c
    M, g = (2-c)*z*z % n, w*w % n
    S, B = (1+g) % n, (1+inv(g)) % n
    h, u, d = ell*inv(w) % n, M*inv(w*ell) % n, ell*ell*inv(M) % n
    W = [u, h, h*d % n]
    Z = [ell*x % n for x in (inv(d*d), inv(d), 1, d)]
    b, p = (1+inv(g*(1+u))) % n, h*(h+2)*inv(2+2*h) % n
    r = M*b*inv(S*h) % n

    # Coverage keys are (i, j) with j=k-1. A and E tabulate angle multipliers after adding the specified positions.
    base = [(i, x) for i in (0, 1) for x in W]
    base += [(i, (inv(1-x)-1) % n) for i in (0, 1) for x in (u, p)]
    base.append((1, (inv(1-r)-1) % n))
    if high:
        base.append((1, (h-inv(g)-1) % n))

    def step(path):
        A = [1, 2, B] + [(1+inv(g*(1+x))) % n for x in W]
        E = [1, 2, S] + [(1+inv(1+x)) % n for x in W]
        E += [(1+t*inv(1-x)) % n for t in (1, g) for x in (u, p)]
        E.append((1+g*inv(1-r)) % n)
        if high:
            E.append((1-inv(h-inv(g))) % n)

        marks = base.copy()
        for i, j, R, D in path:
            marks.append((i, j))
            t = g if i else 1
            if D == 'L':
                (E if i else A).append((1-inv(j+1)) % n)
            elif D == 'E':
                E.append((1+t*(j+1)) % n)
            else:
                assert D == 'O'
                (A if i else E).append((1+inv(t*(j+1))) % n)
        if any(len(X) != len(set(X)) for X in (marks, A, E)):
            return None

        # Count each residue class by source multiplicity. Deduct fixed identity copies and covered terms individually.
        V = E + [M*inv(e) % n for e in E]
        X = [h*x*y*inv(M) % n for j, x in enumerate(V) for y in V[:j+1]]
        XA = Counter(W+X) - Counter([h]*len(E))
        XE = Counter(Z + [x*t % n for a in A for t in (h*inv(a) % n, a*inv(h) % n) for x in V])
        XE -= Counter([h, M*inv(h) % n, M*h*inv(2) % n, 2*inv(h) % n])
        L0 = XA - Counter([h, u, p])
        L1 = XE - Counter([h, u, p, r] + ([h*inv(B) % n] if high else []))
        E0 = XE - Counter([h, u, 2*p % n])
        E1 = XE - Counter([M*inv(h) % n, M*b*inv(h) % n, h*g % n])
        q = Counter()
        for i, (left, axis, other) in enumerate(((L0, E0, XE), (L1, E1, XA))):
            t = g if i else 1
            for x, m in left.items():
                q[i, (inv(1-x)-1) % n, 'L'] += m
            for x, m in axis.items():
                q[i, ((x-1)*inv(t)-1) % n, 'E'] += m
            for x, m in other.items():
                q[i, (inv(t*(x-1))-1) % n, 'O'] += m
        for i, j, R, D in path:
            assert q[i, j, R] > 0
            q[i, j, R] -= 1

        J = {j for (i, j, R), m in q.items() if m}
        if J & set(W):
            return None
        H0 = both(quot(Z, E))
        H = both(quot(X, A)) | H0
        U, UI = quot(W, A), quot(A, W)
        UA = quot(W, A[1:]) | UI
        Y = quot(W, J) | quot(J, W)
        T = H | U | UI | Y
        G, GI = quot([u, h], set(A) | J), quot(set(A) | J, [u, h])
        if 1 in T:
            return None

        def arms(t):
            """Check the larger endpoint only for two AEE terms summing to one. The second half of V gives forward E."""
            out = set()

            def add(f, a):
                if a != 1:
                    out.add((f, a))

            s = len(E)
            for a in A:
                for i, x in enumerate(V):
                    for j, y in enumerate(V):
                        v = h*x*y*inv(a*M) % n
                        if v == t:
                            if i >= s:
                                add('E', E[i-s])
                            if i >= s or x not in (1, 2):
                                add('A', a)
                        if t*v % n == 1 and i < s and (j < s or a == 2 or E[j-s] not in (1, 2)):
                            add('E', x)
            return out

        def via(t, roots=W):
            return {a*inv(t) % n for a in roots} & J

        conflicts = []
        for (i, j, R), m in q.items():
            if m and any(q[i, j, r1] for r1 in 'LEO' if r1 != R):
                conflicts.append({j})
        ends = 0
        for x in H:
            y = (1-x) % n
            if y not in T:
                continue
            if x not in H0 and y not in H0 | Y | U | UI:
                ends += 1
                if not any((a == b or 2 not in (i, j)) and (inv(i)+inv(j)) % n == 1
                           for a, i in arms(x) for b, j in arms(y)):
                    continue
            conflicts.append(via(y) | via(inv(y)))
        for x in G:
            y = (1-x) % n
            if y in GI:
                conflicts.append(via(x, [u, h]) | via(inv(y), [u, h]))
        for x in UA | set(W):
            y = (1+x) % n
            if y in (T if x in UA else H | UI | Y):
                conflicts.append(via(y) | via(inv(y)))
        if not conflicts:
            return path, ends
        if not all(conflicts) or len(path) >= 3:
            return None

        # Add a position from a source involved in the conflict. Success requires all tests to pass.
        keys = set.union(*conflicts)
        opts = [(i, j, R, D) for (i, j, R), m in q.items()
                if m and j in keys and (i, j) not in marks
                for D in ('OLE' if i else 'LOE') if not q[i, j, D]]
        opts.sort(key=lambda x: (-sum(x[1] in t for t in conflicts), q[x[:3]]))
        for option in opts:
            ans = step(path+(option,))
            if ans is not None:
                return ans
        return None

    try:
        return step(())
    finally:
        inv.cache_clear()


def check(P, high):
    """Check a candidate minimal polynomial P. The high flag means z>c. Raise an error if the certificate is incomplete."""
    t = 10007
    n, c = image(P, t)
    while n > 2:
        try:
            result = attempt(n, c % n, t, high)
        except ValueError as exc:
            # Remove common factors that make denominators noninvertible and restart with the smaller modulus.
            g, = exc.args
            assert 1 < g <= n and n % g == 0
            n //= g
            continue
        if result is not None:
            return result
        break
    raise ArithmeticError(P)
