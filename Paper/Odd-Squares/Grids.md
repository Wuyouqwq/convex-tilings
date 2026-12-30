# When is every tiling a grid?

[Contents](README.md) · [Next: turning smaller squares](Turns.md)

**Theorem.** Let $N$ be odd. Every tiling of a square by $N$ congruent convex pieces is a grid if and only if $N$ is squarefree or the square of a prime. In particular, for an odd prime the only possibility is a row of parallel strips.

Normalize the side of the square to one. By [odd rigidity](../Odd-Congruent-Tilings/odd-rigidity.md) we have congruent rectangles. Here is a way to read their dimensions without following a single seam through a T-junction.

## A graph of whole sides

Fix either tile dimension $a$. From each rectangle take two opposite sides of length $a$. For a square tile choose either pair. Use these sides as the edges of a multigraph. Coincident edges are counted twice, and an edge has just its two original endpoints, even if other edges end in its interior.

At each vertex the degree is the number of tile corners there. It is even at interior vertices, where two or four right angles occur, and at vertices in the relative interior of a side of the square. At each corner of the square it is one. A component containing one corner therefore contains another. Along a path joining the two, both coordinate increments are integer multiples of $a$, and at least one has absolute value one. Thus $1/a$ is an integer.

Apply the argument to both dimensions. The possible shapes are exactly

$$
\frac1r\times\frac1s,\qquad r\le s,\qquad rs=N.
$$

Area gives the product, and the ordinary grid realizes each pair. If $N$ is prime, one dimension is one. Two strips spanning the square in different directions would overlap.

**Another proof.** For a rectangle $[x,x']\times[y,y']$ score its four corners by

$$
\big(f(x')-f(x)\big)\big(f(y')-f(y)\big),\qquad
f(t)=\mathbf 1_{a\mathbb Z}(t).
$$

This score is additive under horizontal and vertical cuts. Extend all edges into grid lines to see that the scores of the tiles add to that of the square. Each tile scores zero by periodicity. Place the lower left corner of the square at the origin. Its score is $(f(1)-1)^2$, so $f(1)=1$. Both proofs give the familiar more general assertion that each tile dimension divides at least one dimension of a rectangular frame.

## Turning one cell

If $r=s$, all tiles are squares. If $r<s$ and $\gcd(r,s)=1$, a horizontal line missing the vertices gives

$$
i/r+j/s=1.
$$

Consequently $r\mid i$ and $s\mid j$. Only one orientation occurs along the line. The same holds on every generic vertical line. Intersecting all the horizontal lines with one such vertical line shows that all the tiles agree in orientation. Peel off the bottom row, then the next, to obtain a grid. This last argument also handles square tiles.

Conversely, let $r<s$ and $d=\gcd(r,s)>1$. Divide the square into $d^2$ equal square cells. Each cell admits a grid of the given tile, so we can turn one cell through a right angle and leave all the others alone.

Thus a nongrid tiling exists precisely when $N=p^2t$ for some prime $p$ and integer $t>1$. In one direction take a prime divisor of $d$. In the other take $(r,s)=(p,pt)$. This proves the theorem, including the case $N=1$.

For $N>1$ the number of distinct rectangular shapes that allow both orientations in a single tiling is

$$
\left\lfloor\frac{\tau(N)}2\right\rfloor-2^{\omega(N)-1}.
$$

Indeed, among the unequal factor pairs of $N$, a coprime pair assigns each full prime power to one factor or the other. Here $\tau$ counts positive divisors and $\omega$ counts distinct prime factors.

For odd $N$ the first example is $27=3^2\cdot3$. Can a sequence of local turns always put the tiles back in order? [The answer depends on the short side.](Turns.md)
