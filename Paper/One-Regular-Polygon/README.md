# One regular polygon in a tiling of a rectangle

**You Wu**

A rectangle can be cut into a regular hexagon and four congruent right triangles. Can we replace four by an odd number if we are free to choose both the regular polygon and the shape of the other pieces? A square provides a trivial example. It is the only possibility.

**Theorem.** Let a rectangle be tiled by one regular polygon $P$ and an odd number $N$ of mutually congruent convex tiles. Then $P$ is a square and every piece is a rectangle with sides parallel to the frame.

Here $P$ is a distinguished piece. No other fillers are present. The pieces are compact and have positive area, their interiors are pairwise disjoint and their union is the closed rectangle. Reflections are allowed. The polygon may meet a wall. A vertex may lie in the interior of another piece's side. Conversely, $N+1$ unit squares in a row give an example for every prescribed odd $N$.

## Proof

Write $n$ for the number of sides of $P$. If $n$ is even, [the odd-area theorem](../Odd-Area/README.md) applies with each tile of area one. It makes every piece a rectangle, so $n=4$.

For odd $n$ we begin with a count that works for either parity. The tiles are polygons. Indeed, each pair of pieces can be separated by a line. These finitely many lines together with the walls contain all the boundaries. Let $k$ count the genuine corners of one tile.

At every vertex of the subdivision discard any straight sector, and ignore points left with no angle. At the four corners of the frame the remaining angles sum to $\pi/2$. Let $J$ and $I$ count points where they sum to $\pi$ and $2\pi$, respectively. Thus $J$ counts both changes of tile along an open wall and T-junctions inside the frame. At the three kinds of points we see at least one, two and three genuine angles. Write $U$ for the total excess over these minima. Counting the angles and then adding them in units of $\pi$ gives

$$
kN+n=4+2J+3I+U,\qquad (k-2)N+n-2=2+J+2I.
$$

Subtract twice the first count from three times the second and rearrange:

$$
J+2U=(6-k)N+4-n.
$$

For $k\ge6$ the right side is at most one. No frame corner can split and there can be at most one change of piece in going once around the frame. A cyclic list cannot change just once. A single convex piece would therefore contain all four frame corners, leaving no room for the others.

It remains to treat tiles with three, four or five corners.

* For $n=3$, [one equilateral triangle](triangle-case.md) proves that $N$ is even. The proof for triangular and pentagonal tiles is by hand. The quadrilateral case uses a finite list of angle equations followed by arguments about directions and the pairing of edges along a wall.
* For odd $n\ge5$, [the argument for all orders at once](odd-orders.md) proves that even for similar tiles with commensurable linear scales the sum of the primitive integral scales is even. Take every scale equal to one.

Both cases contradict oddness. $\square$

## What the two finite calculations do

The order of the regular polygon and the number of tiles are unbounded. The computations concern local angle equations. In particular, a list of feasible angle orders is **not** a list of tilings.

| Case | Reduction | Reproduction |
|---|---|---|
| Equilateral triangle with quadrilateral tiles | [Rank and angle lists](triangle-angles.md), [direction moments](triangle-moments.md) and [wall pairing](triangle-pairing.md) | [Exact Python program](../../Code/Triangle-Filler/check.py) |
| Odd order $n\ge5$ | [Simultaneous angle enumeration](odd-orders.md), [lengths](odd-lengths.md) and [pentagonal tiles](odd-pentagon-tiles.md) | [Programs and output guide](../../Code/Regular-Polygon/README.md) |

The second enumeration leaves 37 triangular, 31 quadrilateral and 18 pentagonal lists, including the order $n$ in each list. In the first calculation one can reproduce the rank reduction by running `python check.py` in [Code/Triangle-Filler](../../Code/Triangle-Filler/check.py). The rank calculation and the geometric exclusions have different jobs. For example, [two ten-tile drawings](triangle-examples.md) explain the exceptions in the wall-pairing argument.

## If the hypotheses change

* **Any number of copies.** For [odd $n\ge11$](odd-large.md) congruent tiles are impossible regardless of their number. For commensurable scales the remaining possibility in that range is a quadrilateral at $n=13$ with several sizes and even scale sum. For $n=3$ the [pentagonal tiles](triangle-pentagons.md) can be classified without a parity assumption.
* **Several regular polygons.** With [regular pentagons of arbitrary sizes and similar triangles](odd-several.md), the sum of the primitive integral triangle scales is still even. For equilateral fillers, [five congruent blue triangles and three yellow ones](../Odd-Area/Blue-Minimum.md) show how much a second change of hypothesis can matter.
* **Additional rectangles.** For a [regular polygon of odd prime order $p\ge5$](extra-rectangles.md), an odd number of congruent tiles must be at least $p+2$, even with extra rectangles of arbitrary sizes and orientations. The main theorem does not settle existence for a heptagon or a nonagon under this change. With an equilateral filler and **odd** $N$ congruent quadrilaterals of cyclic angles $90^\circ,120^\circ,120^\circ,30^\circ$, [the lower bound is 41](triangle-rectangles.md). Attainment is open.

[Catalogue statement](../../Results/Topics/G0095.md#t250161) · [Additional rectangles](../../Results/Topics/G0136.md) · [Other papers](../README.md)
