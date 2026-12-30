# The least square tiling by Reid's quadrilateral

**You Wu**

[Classification and six-tile construction](opposite-angles.md) · [Contents](README.md)

The quadrilateral with vertices

$$
A=(0,0),\quad R=(3,0),\quad B=(3,1),\quad S=(2,2)
$$

has side lengths $a=3,b=1,c=\sqrt2,d=2\sqrt2$, in that order, and area $7/2$. Its angles at $A,R,B,S$ are $45^\circ,90^\circ,135^\circ,90^\circ$. We allow copies to be reflected. The six-piece rectangle is due to Reid, as recorded in [Barequet, Golomb and Klarner](references.md). Three columns and seven rows of those rectangles make a square of side 21. We show that **126 tiles are necessary**.

The proof needs no integrality assumption on interior vertices. We use the [two local rules](opposite-angles.md#two-local-rules-for-both-candidates) and the [integral wall argument](opposite-angles.md#dimensions-and-constructions). They imply that every wall consists of sides $a,b$, and that a tile with $a$ on the wall has its other long side $d$ matched by a whole $d$ or by $c+c$. In the latter case the two short sides meet at their right ends, so both outside ends are obtuse. For a full $d$ match the acute ends must coincide. Otherwise the acute and right angles at the wall leave $45^\circ$, forcing another wall tile whose inner long arm starts against a short arm at a right end. This violates the same two-short-side rule.

## A unit wall side forces seven units of wall

Place a side $RB$ of length one from $(0,0)$ to $(1,0)$ on the bottom wall, with the interior above it. The coordinates below are in order of deduction. Subscripts refer to the row.

| Tile | $A$ | $R$ | $B$ | $S$ |
|---:|---|---|---|---|
| 1 | $(0,3)$ | $(0,0)$ | $(1,0)$ | $(2,1)$ |
| 2 | $(1,0)$ | $(4,0)$ | $(4,1)$ | $(3,2)$ |
| 3 | $(0,3)$ | $(3,3)$ | $(3,2)$ | $(2,1)$ |
| 4 | $(6,3)$ | $(3,3)$ | $(3,2)$ | $(4,1)$ |
| 5 | $(7,0)$ | $(4,0)$ | $(4,1)$ | $(5,2)$ |
| 6 | $(7,0)$ | $(7,3)$ | $(6,3)$ | $(5,2)$ |

![The forced six tiles, numbered in order of deduction, over a wall of lengths 1, 3 and 3.](../../Figures/reid.svg)

1. The obtuse angle at $B_1$ leaves just one acute angle on the wall, giving row 2.
2. The matching of $A_2S_2$ has begun with $B_1S_1$. Its second part must be another side $c$, with its obtuse end at $S_2$. This gives row 3.
3. The free sector at $S_2$ now has angle $135^\circ$, and the free sector at $B_2$ has angle at most $90^\circ$ by the wall rule. No opposite edge can extend past either endpoint of $S_2B_2$. Its length $\sqrt2<2$ forces one side $c$, right at $B_2$, giving row 4.
4. The bound at $B_2$ has been attained. The equality case of the wall rule reflects tile 2 across $R_2B_2$, giving row 5. Along the wall we have now read $RB,AR,RA$, of lengths $1,3,3$.
5. The side $A_4S_4$ passes straight through $S_5$, leaving just a right angle there. Across $A_5S_5$ the two-short-side option would require an obtuse angle there. The full $d$ match with acute end at $A_5$ gives row 6.

The last three tiles are half-turn images of the first three. They fill the whole $7\times3$ rectangle.

## Peeling a strip

Two such intervals of length seven on the same wall have disjoint interiors unless they coincide. Indeed, a positive overlap has integral length $j$, since wall edges have integer lengths. The two forced rectangles overlap in area $3j$, and their intersection up to boundaries consists of common whole tiles. Thus $7\mid 6j$, whence $j=7$. A forced interval contains only one unit wall side.

All remaining wall sides have length three, so both frame dimensions belong to

$$
\{3i+7j:i,j\in\mathbb Z_{\ge0}\}.
$$

If one dimension is seven or fourteen, the corresponding wall consists entirely of forced intervals. Remove the complete strip of depth three. The remaining rectangle, if any, has the same wall length, so the process continues. Its other dimension must therefore be divisible by three. Conversely every such size is obtained directly from Reid's rectangles.

In a square, the integral side length $L$ satisfies $2L^2=7N$. Thus $L=7k$ and $N=14k^2$. Neither seven nor fourteen is divisible by three, while 21 works. This proves minimality.

The same construction gives every $126m^2$. The proof does not show that these are the only possible counts, or that an arbitrary tiling decomposes into six-tile rectangles.

**A sufficient condition for larger rectangles.** If $X,Y$ belong to the displayed semigroup and $21\mid XY$, Reid's rectangles tile the frame. If the factors three and seven divide different dimensions, use a grid. If one dimension is divisible by 21, split the other into threes and sevens and orient each strip separately.
