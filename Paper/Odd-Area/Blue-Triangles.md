# Five blue triangles, then seventeen

**You Wu**

The rectangles and regular polygons of even order in the [odd-area theorem](README.md) cannot be replaced by equilateral triangles. Here is a counterexample in a square. It also leads to a counting problem with an exact answer.

![Two squares with five and eight blue triangles, and a three by one strip with nine](../../Figures/blue-triangles.svg)

Use a finite tiling with two kinds of tiles, both present. The **blue** triangles are congruent, with angles $15^\circ,15^\circ,150^\circ$. Call the longest side the base and give it length 1. The other sides have length $t=2\sin15^\circ=\sqrt{2-\sqrt3}$. The **yellow** triangles are equilateral, of arbitrary sizes.

**Theorem.** In a rectangle of dimensions $m\ge n$ such a tiling exists exactly when both dimensions are positive integers. The possible numbers of blue triangles are precisely

$$
B=2mn+3k,\qquad n\le k\le 2mn,\quad k\in\mathbb Z.
$$

If the common blue size can be chosen, a rectangle admits an **odd** number of blues exactly when its aspect ratio is rational.

## The pictures

Let $A,B$ be the bottom corners of a unit square and $C,D$ the top corners, left to right. Erect an equilateral triangle $ABE$ inward. On $CE,DE$ erect equilateral triangles $CEF,DEG$ towards $A,B$ respectively. Join $AF,BG$.

Since $AC=AE=1$ and $\angle CAE=30^\circ$, the base angles of $ACE$ are $75^\circ$. Subtracting $60^\circ$ leaves $15^\circ$ at both ends. By symmetry $AF$ bisects the angle at $A$. This gives two blue triangles on the left, two on the right, and one more above $E$. All five have a unit base.

For the second picture replace diagonal $AE$ of the kite $ABEF$ by $BF$. Each half now has two unit sides meeting at $30^\circ$. As in $ACE$, put an equilateral triangle on the short side and join the two apices. This replaces one blue and one yellow by four blues and two yellows.

For an $a\times1$ strip erect $a$ consecutive unit equilateral triangles on the bottom and join their apices. Fill each end as in $ACE$. Join each apex to the two top points directly above the ends of its base. The zigzag leaves $2a-1$ blue triangles along the top and four at the ends, giving $2a+3$.

Cut the $n$ horizontal rows into a total of $k$ strips of positive integer length. This realizes $n\le k\le mn$. For $mn\le k\le2mn$ use unit squares, changing the diagonal in $k-mn$ of them. This also proves sufficiency in the aspect-ratio assertion. With a rational ratio, choose a square grid and change just one square if the count was even.

## Why the lengths are commensurable

Start on a horizontal wall and propagate directions through the tiles. Every direction is a multiple of $15^\circ$. Call it even or odd according to the parity of the multiplier. A yellow triangle uses a single parity. A blue base has the opposite parity from its legs.

On the rational span of all lengths, including subdivided segments, choose rational-linear maps $f,g$ to the reals. Replace lengths in even directions by their $f$-values and in odd directions by their $g$-values. Given any $f$, impose

$$
g(t)=t f(1),\qquad g(1)=f(t)/t .
$$

This is possible since $1,t$ are rationally independent. Each triangle undergoes a single signed dilation of its sides, so it closes. The resulting steps integrate to coordinates, since the face boundaries generate the cycles. Each signed area is the old area times a square and their sum is $f(m)f(n)$ by cancellation. If $m,n$ were incommensurable we could prescribe $f(m)=1,f(n)=-1$. This proves necessity for the aspect-ratio assertion, without using parity of the count.

Now set $f(m)=0$. Every triangle collapses. Hence each even whole side is commensurable with $m$, by separating any independent length with a linear map. Blue bases cannot have both parities, or the even lengths would include both $1,t$. Denote the even and odd blue lengths by $u,v$. With $f=0$ we now need only $g(v)=0$ for all blue tiles to collapse. The same argument makes every odd yellow length commensurable with $v$.

If the bases were odd, in units of $t$ the frame and even yellow lengths would be rational and the odd yellow lengths rational multiples of $1/t$. Four times the area identity gives

$$
4mn/t^2=B+\sqrt3(a+b/t^2)=B+3b+\sqrt3(a+2b),
$$

where $a,b$ are sums of squares of the corresponding rational coefficients. The left side is rational, impossible since $a+b>0$. Thus the bases are even, $m,n$ are rational, and the even and odd yellow lengths are respectively rational and rational multiples of $t$.

## Why the dimensions are integers

Take the bottom left corner as origin. Mark a point when $x-y/\sqrt3$ is an integer. On oriented segments parallel to $0^\circ,60^\circ,-60^\circ$ take the indicator of a mark at the end minus that at the start. Count zero on all other directions.

A yellow triangle counts all three edges or none. Only the base of a blue triangle can contribute. If its direction is counted, the linear expression changes by $0$ or $\pm1$, preserving the mark. The sum is therefore zero on every face. The increments add under subdivision, so only the top and bottom sides of the frame remain. Neither top corner is marked, by rationality and $n>0$. The bottom left corner is marked, so the bottom right must be marked too. Hence $m$ is integral. Rotate the argument for $n$.

## Counting the oblique bases

Let $U$ be the sum of squares of the even yellow side lengths, one per tile, and $V$ the corresponding sum for odd yellows after dividing their lengths by $t$. Comparing rational and irrational parts of

$$
4mn=(2-\sqrt3)B+\sqrt3 U+(2\sqrt3-3)V
$$

gives $2B=4mn+3V$ and $B=U+2V$.

In fact $V$ is the number of blue bases oblique to the frame. The coordinates lie in $\mathbb Q(\sqrt3)$. Indeed this holds for the vectors of whole sides, and on each maximal straight seam the subdivisions are differences of partial sums of whole edges, all commensurable along the seam. Replace each coordinate $a+b\sqrt3$ by $b$. Points on each such seam remain collinear. The frame collapses, so the new signed areas add to zero.

An axial blue base or an even yellow triangle has a side that collapses. For the other two cases the following pairs of counterclockwise vectors from one vertex suffice, up to quarter-turns, reflection with reversed order, and rational dilation.

| Tile | Vectors before | Vectors after | Signed area |
|---|---|---|---:|
| Oblique blue base | $(\sqrt3/2,1/2),((\sqrt3-1)/2,(\sqrt3-1)/2)$ | $(1/2,0),(1/2,1/2)$ | $1/8$ |
| Odd yellow of side $t$ | $(1/2,1-\sqrt3/2),(1-\sqrt3/2,1/2)$ | $(0,-1/2),(-1/2,0)$ | $-1/8$ |

Thus the count equals $V$, an even integer by $2B=4mn+3V$. Write $V=2k$. We obtain

$$
B=2mn+3k,\qquad U=2mn-k,
$$

so $k\le2mn$.

For the other inequality, place the origin at the center. Sum $\oint x\,dy$ over the yellow triangles with a horizontal side. Horizontal segments give zero and internal seams of this family cancel. All remaining contributions lie on blue bases inclined at $\pm60^\circ$. A base spans $1/2$ horizontally and $\sqrt3/2$ vertically. Even if only the positive contributions along it are counted, it gives at most

$$
(m/2-1/4)\sqrt3/2 .
$$

Indeed, for the favorable orientation translating the whole base toward the favorable wall can only increase its positive part. At the wall its abscissas have one sign and the midpoint is a quarter unit from the wall.

If there are $s$ such bases, sum $-\oint y\,dx$ for yellows with a vertical side, using the remaining $2k-s$ oblique bases. Together these two families have area $U\sqrt3/4$. Thus

$$
2mn-k\le (m-\tfrac12)s+(n-\tfrac12)(2k-s)\le(2m-1)k.
$$

This proves $k\ge n$ and completes the theorem.

## Squares and primes

For side $d$ the progression runs from $2d^2+3d$ to $8d^2$ by threes. At $d=1$ we get 5 and 8. At $d=2$ we get $14,17,20,23,26,29,32$. From $d=3$ on we have at least 27. Thus the next odd count after five is seventeen.

The prime counts are exactly the primes congruent to $5\bmod6$ **except 11 and 41**. Indeed $3\mid d$ gives only multiples of three. Otherwise $B\equiv2\pmod3$. For $d=1,2,4$ the progressions cover the numbers in this class in $[5,8],[14,32],[44,128]$. Starting at $d=4$, the next admissible side is at most $d+2$ and $2(d+2)^2+3(d+2)\le8d^2$. The remaining gaps contain only $11,35,38,41$ in this class.

[Drawing and numerical checks](../../Code/Examples/blue_triangles.py) · [Construction](../../Results/Topics/G0027.md) · [Counting](../../Results/Topics/G0028.md)

For the minimum with an [unrestricted blue prototype](Blue-Minimum.md) one must also rule out quadrilaterals and pentagons. The [angle problem](Blue-Angles.md) instead lets the blue pieces have different shapes and sizes.
