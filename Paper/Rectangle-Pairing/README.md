# How many pairs of congruent rectangles can be merged?

**You Wu**

Two adjacent dominoes in a tiled rectangle sometimes make a square, sometimes a longer rectangle, and sometimes a shape with a reentrant corner. How many disjoint pairs with convex union can we find if we insist that all the unions have the same shape and size?

For rectangles of any fixed aspect ratio other than two, we can always pair a positive fraction of the tiles. This remains uniform as the ratio approaches two from either side. At two itself, in a square of side $L$ tiled by unit dominoes, the worst tilings allow only order $L\log L$ pairs among $L^2/2$ tiles. Even allowing the two shapes of union to be used together gives the same order.

## Statements

A rectangle is tiled by $N\ge2$ congruent closed rectangles with nonempty interiors. The tiling is finite, the interiors are disjoint and partial edge contacts are allowed. The tile aspect ratio is $r\ge1$, the long side divided by the short side. There are no restrictions on the placement of a tile other than those imposed by the tiling.

In a given tiling $T$, a pair consists of two tiles whose union is convex. We choose pairs **in place**, using each original tile at most once. Write $\nu(T)$ for the maximum number of pairs whose unions are mutually congruent, allowing rotation, and $\nu_*(T)$ for the maximum when the union shapes may differ.

**Theorem 1.** If $r\ne2$, every tiling satisfies

$$
\boxed{\displaystyle \nu(T)\ge 10^{-8}\frac{N}{r}.}
$$

The constant is explicit and has not been optimized. For example, throughout $3/2\le r\le 5/2$, with the single exception $r=2$, we have $\nu(T)/N\ge4\cdot10^{-9}$.

**Theorem 2.** Let $W\ge H\ge1$ be integers, with $WH$ even and at least four. For tilings by $2\times1$ dominoes of the $W\times H$ rectangle, put

$$
\Lambda(W,H)=\min_T\nu(T),\qquad
\Lambda_*(W,H)=\min_T\nu_*(T).
$$

There are absolute constants $c,C>0$ such that

$$
\boxed{\displaystyle
cW\log(H+1)\le\Lambda(W,H)\le\Lambda_*(W,H)\le CW\log(H+1).}
$$

Here and below, $\log$ denotes the natural logarithm unless a base is indicated. The area condition ensures a tiling exists, since one dimension is even. Conversely the integrality of the dimensions follows from the existence of a domino tiling, as we show below.

Thus $r=2$ is the unique fixed ratio at which the fraction of tiles that can be paired may tend to zero. Even then it is necessary that the short side of the frame, in units of the short side of a tile, tend to infinity. More precisely, if the goal is to delete as few tiles as possible and pair all the rest into congruent convex pieces, the worst possible deletion count is $N-2\Lambda(W,H)$. As a fraction of $N=WH/2$ this is

$$
1-\Theta\!\left(\frac{\log(H+1)}{H}\right).
$$

## Reading the proof

1. [Tilings without a single pair](Patterns.md) classifies the possible local patterns. A large square containing no tile with a partner has a smaller concentric square on which the tiling is forced. This finite statement is essential.
2. [A positive fraction for every other ratio](Rows.md) proves Theorem 1. A word read along a row has bounded value from wall to wall. In either of the two possible local patterns its value grows in the same direction. The test degenerates exactly for dominoes.
3. [The lower bound for dominoes](Domino-Lower.md) measures how far a pattern can run at distance $y$ from a wall. It can run for at most $8y+7$ steps. Summing the resulting lower bounds over the depths gives the logarithm.
4. [A matching upper bound](Domino-Upper.md) constructs tilings with few possible pairs. Reflection produces regions that can be retiled independently. We fit regions of many sizes into a rectangle and pay a cost proportional to the long side at each scale.

The preliminary arguments below reduce the problem to counting tiles that have a partner. The proofs in the four chapters use no enumeration.

## 1. Geometry of a pair

Every tile is parallel to the frame. Two rectangles sharing a nondegenerate segment have the same pair of axes. A generic polygonal path between two interior points avoids the finitely many vertices and crosses sides transversely, so these axes propagate from any tile on a wall.

The boundary of a convex union of two tiles has only horizontal and vertical edges. After merging collinear segments this union is a rectangle. The line separating the two original rectangles cuts the union from one side to the opposite side. Hence the contact is a whole side of both tiles. Conversely any such contact gives a rectangular union. For unequal tile sides $a>b$, a pair must have the same orientation on both sides of the contact. The two possible unions have dimensions

$$
2a\times b,\qquad a\times 2b,
$$

up to interchange of their axes. They are distinct up to congruence. A horizontal and a vertical $2a\times b$ union count as the same shape.

Let $U=U(T)$ be the set of tiles having at least one partner. Make the tiles vertices of a graph and join every possible pair. Each tile has degree at most four. Take any maximal matching $M$. Every vertex of $U$ is matched or adjacent to a matched vertex, by maximality. Each matched edge accounts for its two endpoints and at most three further neighbors at each end. Thus $|U|\le8|M|$. At least half the matching has a common union shape. We obtain

$$
\frac{|U|}{16}\le\nu(T)\le\nu_*(T)\le\frac{|U|}{2}.
\tag{1}
$$

This makes it possible to prove both theorems by studying tiles with no partner, without optimizing the matching locally.

**Exact count in one drawing.** For unequal sides, keep only edges of the graph that give the first union shape. Each component is a path, possibly a single vertex, because the centers along it advance on one line with a fixed spacing. The same is true for the second shape. Let $o_1,o_2$ count paths with an odd number of vertices in these two graphs, including isolates. An even path can be fully matched, and an odd path leaves exactly one vertex unmatched in a maximum matching. Therefore

$$
N-2\nu(T)=\min(o_1,o_2).
$$

Each graph includes both orientations of the corresponding union. The formula need not compute $N-2\nu_*(T)$, since the two separate matchings can use the same tiles.

## 2. Grids and integer coordinates

A tiling with just one orientation is a rectangular grid. Its bottom row is forced from one corner to the other, and we can remove successive rows. For square tiles, following alternate rows in opposite directions gives a path through all tiles, with consecutive tiles sharing an edge. Pairing along this path yields $\nu(T)=\lfloor N/2\rfloor$.

Suppose $a>b$ and $a/b$ is irrational. Every horizontal line avoiding vertices gives a decomposition of the frame width as $ia+jb$ with $i,j$ nonnegative integers. This pair is unique and is the same on all such lines. If both orientations occur, $i,j>0$. Let $P$ count the tiles of width $a$. Integrating their number along the height gives $iH=bP$. A vertical line through a tile of height $a$ gives $H=ka+\ell b$ with $k>0$. This implies $ik\,a/b=P-i\ell$, a contradiction.

In the resulting grid with $m$ columns and $n$ rows, pairing along rows or along columns gives the exact answer

$$
\nu(T)=\max\left(n\left\lfloor\frac m2\right\rfloor,
                 m\left\lfloor\frac n2\right\rfloor\right)\ge\frac{N}{3}.
$$

The expression is exact because the two directions of pairing give different union shapes. At least one of $m,n$ is at least two. This proves Theorem 1 for the square and irrational cases.

It remains to take $a>b$ relatively prime positive integers after a common change of scale. Put the lower left corner of the frame at the origin. Every vertical side has integer abscissa. To see this, take a horizontal line meeting its relative interior and missing all vertices, then add the widths $a,b$ met from the left wall. The same reasoning applies to ordinates and to the dimensions $W,H$ of the frame. Hence we can work on the integer lattice, including when the original drawing had T-junctions. We may interchange the frame axes so that $W\ge H$.

## 3. Squares tiled by $2P^2$ rectangles

Let $P$ be prime. Tile a square by $2P^2$ congruent rectangles, allowing the shape to vary between tilings. The least possible value of $\nu(T)$ among all these tilings is exactly $\Lambda(2P,2P)$, and only dominoes can attain it. In particular the worst deletion count is $2P^2-2\Lambda(2P,2P)$.

To see the restriction on shape, let the square side be $S$. For either tile dimension $a$, make a graph with an edge for each of the two sides of length $a$ of every tile, keeping coincident copies and using only the actual endpoints of each side. The degree counts tile corners, since each corner contributes to just one of the selected sides. Only the four frame corners have odd degree. Thus a path of such edges joins two frame corners. Its coordinate increments are multiples of $a$, proving $S/a$ integral. The same holds for the other dimension $b$.

The unordered pair $(S/a,S/b)$ is a factor pair of $2P^2$. For $P$ odd the possibilities are

$$
(1,2P^2),\qquad (2,P^2),\qquad (P,2P).
$$

For $P=2$ they are $(1,8)$ and $(2,4)$. When the factors $m,n$ are coprime, a generic horizontal or vertical line gives $i/m+j/n=1$, so $m\mid i$ and $n\mid j$. Each such line meets only one orientation. Intersecting generic horizontal lines with one generic vertical line forces a single orientation throughout. The resulting grid has an even dimension and pairs completely. The remaining pair $(P,2P)$ gives the domino problem on a square of side $2P$.

It remains to see why dominoes can do strictly worse than a grid. In the all-horizontal tiling of a $2P$ square, replace the two dominoes with lower left corners $(0,1),(0,2)$ by vertical dominoes with starts $(0,1),(1,1)$. The corner domino at $(0,0)$ can no longer be part of a square pair. The new vertical dominoes cannot be part of any long pair. For square pairs the first stack of horizontal dominoes now has two odd paths of lengths $1$ and $2P-3$ in vertices. All other stacks are even and the two vertical dominoes pair together. Thus the best square pairing leaves exactly two tiles. The best long pairing leaves at least the two new vertical tiles. Consequently this single flip has changed $\nu$ from $P^2$ to $P^2-1$. This proves the claim for every prime $P$, including two.

The reduction uses the factor pairs at $2P^2$ and is specific to rectangular tiles. Theorems 1 and 2 themselves have no primality hypothesis.

[Next · Tilings without a single pair](Patterns.md)
