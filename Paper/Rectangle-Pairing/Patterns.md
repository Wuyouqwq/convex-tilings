# Tilings without a single pair

[Main results](README.md) · [Next · Positive density](Rows.md)

Work on the integer lattice with $a>b\ge1$. Use $H(x,y)$ for the horizontal tile $[x,x+a]\times[y,y+b]$ and $V(x,y)$ for the vertical tile $[x,x+b]\times[y,y+a]$. A cell $(x,y)$ is the unit square with that lower left corner. A *partner* of a tile is any other tile with which it has convex union. We use the maximum norm for square neighborhoods.

**Pattern lemma.** In a tiling of the whole plane with no partners, after a translation and possibly a reflection, the sets of lower left corners of the horizontal and vertical tiles are respectively

$$
L=\mathbb Z(a,a)+\mathbb Z(b,-b),\qquad (a,0)+L .
\tag{2}
$$

Conversely these sets give such a tiling. There are exactly $4ab$ distinct patterns in fixed integer coordinates, including the two choices of handedness.

**Window lemma.** Let a closed square of radius $64a$ about an integer point be contained in the tiled rectangle. If it meets no tile of $U$, the tiles meeting the concentric square of radius $4a$ agree with one pattern in (2) or its reflection. For two such centers at unit distance the patterns are identical.

Here $U$ is defined in [the introduction](README.md). The window hypothesis rules out even a tile with a partner just outside the square if the tile itself meets the square. The proof will use only bounded neighborhoods. It makes no assumption that a finite pattern can be extended to a tiling of the plane.

## 1. The short ends cannot be staggered

Suppose two horizontal tiles meet end to end with a vertical offset. After reflection and translation write them as

$$
H(0,0),\qquad H(a,\delta),\qquad 0<\delta<b .
$$

Zero offset would give a pair immediately. In the following table each cell has two adjacent sides blocked by tiles already placed. Thus the corresponding corner of the covering tile is fixed. Of its two possible orientations, the last column would give a pair. The middle column is therefore forced if there are no partners nearby.

| Cell | Forced placement | Placement giving a pair |
|---|---|---|
| $(a-1,b)$ | $V(a-b,b)$ | $H(0,b)$ |
| $(a-b-1,b)$ | $H(-b,b)$ | $V(a-2b,b)$ |
| $(-1,b-1)$ | $V(-b,b-a)$ | $H(-a,0)$ |
| $(0,-1)$ | $V(0,-a)$ | $H(0,-b)$ |
| $(b,-1)$ | $H(b,-b)$ | $V(b,-a)$ |

For the first cell the lower side is blocked by the first tile and the right side by the second. For the next cell the right side is blocked by the first new vertical tile. For the last three cells the forced corners are respectively the upper right at $(0,b)$, the upper left at $(0,0)$ and the upper left at $(b,0)$. Here $b-a\le-1$ ensures that the tile placed at the third step blocks the left side at the fourth.

Now the cell $(a,0)$ has its left side blocked by the first tile and its lower side by $H(b,-b)$. Both possible tiles starting there overlap $H(a,\delta)$ in their interiors. This is impossible. The entire test, including both starting tiles, takes place within distance $4a$ of the original contact. Rotations and reflections give the other cases.

## 2. One tile determines its neighbors

Consider $H(0,0)$. Its right short end can meet only vertical tiles in positive length, by Section 1. Two such tiles sharing this end would themselves meet end to end with equal abscissas, giving a pair. Hence a single vertical tile covers the end. The same applies on the left. The two lower ordinates are in $[b-a,0]$.

If both neighbors extend above $y=b$, they enclose a slot of width $a$ immediately above our tile. All tiles meeting that bottom edge of the slot have their lower sides at $y=b$ and their widths sum to $a$. One horizontal tile would be a partner of $H(0,0)$. With only vertical tiles there would be at least two adjacent ones at the same height, also a pair. The same obstruction holds if both neighbors extend below $y=0$. Consequently one lower ordinate is $0$ and the other is $b-a$.

Reflect if necessary to obtain

$$
V(-b,b-a),\quad H(0,0),\quad V(a,0)
$$

from left to right. The first two cell tests of Section 1 still apply, since $V(a,0)$ blocks the first cell on its right. We get $V(a-b,b)$ and $H(-b,b)$. The upper short end of $V(a,0)$ must be covered by a horizontal tile $H(s,a)$, with $b\le s\le a$. Any $s<a$ overlaps $V(a-b,b)$, so we get $H(a,a)$. By the half-turn about the center of $H(0,0)$ the same argument gives $H(b,-b)$ and $H(-a,-a)$.

Each new horizontal tile already has one short-end neighbor specifying its handedness. For example $V(a-b,b)$ is the right neighbor of $H(-b,b)$ and the left neighbor of $H(a,a)$. Thus the rule repeats, forcing all translates by the two generators in (2) and their negatives. Each such horizontal tile forces its vertical neighbor on the right. The left neighbor also belongs to $(a,0)+L$, since

$$
(-b,b-a)-(a,0)=-(a,a)-(b,-b).
$$

A tiling of the plane without a partner must have a horizontal tile. Indeed, a vertical tile needs a horizontal tile across either short end. This proves that one of the stated patterns is forced, once we show it covers the plane.

## 3. Existence and the count of patterns

Two horizontal tiles with starts in $L$ can overlap in their interiors only if their difference $(ai+bj,ai-bj)$ satisfies

$$
|ai+bj|<a,\qquad |ai-bj|<b .
$$

Adding gives $|2ai|<a+b<2a$, so $i=0$, then $j=0$. For two vertical tiles interchange the bounds. For a mixed overlap translate the horizontal tile to the origin. An overlapping vertical tile would require

$$
-a-b<ai+bj<0,\qquad -a<ai-bj<b .
$$

Adding leaves only $i=-1,0$. If $i=-1$, the first lower bound gives $bj>-b$ while the second lower bound gives $j<0$. If $i=0$, the first upper bound gives $j<0$ while the second gives $-bj<b$. Neither is possible.

The fundamental parallelogram of $L$ has area $2ab$. One tile of each orientation per period has precisely this area. The packing is periodic and locally finite, so any uncovered point would give an open gap of positive area in a period. This proves coverage. A nonzero horizontal or vertical vector in $L$ has length at least $2a$ because $ai=\pm bj$ forces its nonzero coordinate to be $2ai$. A full-edge partner would require an axial displacement of length $a$ or $b$. None occurs.

The horizontal starts alone recover the lattice coset within a fixed handedness. Its index is $2ab$. The two choices for which short end has a neighbor starting at the same height distinguish the reflected patterns, giving $4ab$ possibilities altogether.

## 4. How much of a pattern is forced in a finite window?

We record the margins because an appeal to the plane classification by itself would give no quantitative estimate.

The five placements in Section 1 and the final blocked cell lie within $4a$ of the proposed contact. To propagate from one horizontal tile to each of the four horizontal neighbors in Section 2, all short-end contacts that must be tested lie within $4a$ of its lower left corner. Indeed, we use its own two ends, the upper or lower end of an adjacent vertical tile and the short ends of the four new horizontal tiles. Each of these tiles starts within $2a$ of the original start and has diameter at most $a$ in the maximum norm. Another $4a$ suffices for every stagger test. The slot tests use only immediate neighbors. Thus a margin of $8a$ around the current start suffices for one propagation step and the determination of the new handedness.

Choose a tile covering the center of the large window. If it is vertical, use the short-end argument to find a horizontal tile next to it. In either case we have a horizontal seed with start $z$ within $2a$ of the center. We know its handedness. Consider the corresponding infinite pattern, in order to specify the finite list of tiles we want to force.

Any tile of that pattern meeting the square of radius $4a$ starts within $5a$ of its center. If it is vertical, it is forced by a horizontal tile starting within another $a$. Hence every required horizontal start lies within $8a$ of $z$. After reflecting the coordinates if necessary its displacement from $z$ is $(ai+bj,ai-bj)$. Thus $a|i|,b|j|\le8a$. First take $|i|$ steps along the signed first generator and then $|j|$ along the signed second. Even allowing the full propagation margin, the distance from the window center never exceeds

$$
2a+8a+8a+8a=26a<64a.
$$

All the required tiles are therefore present. Since the infinite pattern covers the plane, this forces the tiling throughout the smaller square. More precisely, we have forced all the pattern tiles **meeting the closed square**, including tiles touching it at a single point. Their union covers a neighborhood of each of its points, so no extra tile can meet it.

Two consecutive such smaller squares overlap in a square of radius at least $3a$. Take a tile covering the center of that overlap, then a horizontal tile if needed and one of its short-end neighbors. They fit in the overlap and determine both handedness and translation. Thus the two patterns agree. This proves the window lemma.

[Next · A positive fraction for every other ratio](Rows.md)
