# Keeping a regular hexagon strictly inside

**You Wu**

Suppose a regular hexagon lies strictly inside a rectangle and the rest consists of $N$ similar nonrectangular convex tiles. The frame may be chosen. The [six-trapezoid construction and bands](hexagon-counts.md) give $N=6$ and every $N\ge8$, even for a prescribed aspect ratio. Six is necessary since all sides are exposed. We give the missing seven and show that with **triangles** the exact range is $N\ge8$.

Throughout the constructions the written point $(x,y)$ denotes $(x,\sqrt3\,y)$ and the hexagon has vertices $(\pm2,0),(\pm1,\pm1)$.

## Seven trapezoids

Put $s=(1+\sqrt{13})/2$, so $s^2=s+3$. Take the frame

$$
[-12-3s,2+s]\times[-1-s,2s-2].
$$

Write $L=(-2,0)$, $C=(-1,1)$ and $P=(-1,-1)$. Continue the line $LC$ both ways to the walls, reaching $A=(-3-s,-1-s)$ and $T=(2s-4,2s-2)$. Draw the three horizontal segments from $C$, the right tip and $P$ to the right wall, using the hexagon edges where appropriate. Draw $PB$ parallel to $LC$ to $B=(-1-s,-1-s)$. Join the midpoints $Q,Q'$ of $LA,PB$.

The unit trapezoid has bases $s,s+1$ and actual height $\sqrt3$. There are two unit copies on the right. The top tile has long base $s+3$ and the bottom one has short base $s+3$. Their scales are $2s-3,s$ since $(s+1)(2s-3)=s+3=s^2$. The full-height tile on the left has short base $9+2s=s(3s-1)$, hence scale $3s-1$. For the two tilted copies the bases have lengths $s+1,s$, and $Q'-Q=(3/2,-1/2)$ is perpendicular to them with actual length $\sqrt3$. Thus the scales sum to $6s$ and are not commensurable.

This settles the least odd count with a free frame. It does not settle seven trapezoids in a prescribed square with strict containment.

## Why seven triangles cannot suffice

The [angle count](hexagon-counts.md#which-triangles) forces angles $30^\circ,60^\circ,90^\circ$ for at most seven triangles. Six distinct triangles are needed along the six sides. At any vertex of the hexagon where three triangles meet, one must touch the hexagon at that vertex alone. Such a triangle cannot serve another vertex. Hence at least five vertices have just two incident triangles, with sectors $180^\circ,60^\circ$.

The five $60^\circ$ corners belong to distinct triangles. Call these the marked triangles. Both arms of each marked corner lie on supporting lines of hexagon sides and so cannot lie on the frame. The remaining edge is perpendicular to a hexagon side. No two hexagon side directions are perpendicular. One pair of opposite walls must therefore be covered entirely by unmarked triangles. Each triangle can cover at most one of these two walls.

We must have exactly seven triangles, just five marked corners and a third triangle at the exceptional vertex. Otherwise a sixth marked corner would leave at most one unmarked triangle. Both unmarked triangles cover a whole wall each, and every triangle touches the hexagon. All directions are multiples of $30^\circ$ relative to one another by propagation across seams. Turn the picture so that hexagon sides are horizontal and inclined at $\pm60^\circ$. The walls unavailable to the marked triangles are then horizontal.

Look near the four ends of the vertical walls. If no marked triangle covers an end segment, each unmarked triangle must cover an entire vertical wall as well as a horizontal one. Their areas alone fill the rectangle. Hence we can suppose a marked triangle covers the upper end of the left wall. Its vertical side is its long leg, its short leg horizontal and its hypotenuse on a sloping support of the hexagon. To rise toward the left from a shoulder the support must come from the lower left shoulder. Thus its vertical leg covers the wall from the lower shoulder level to the top.

If a marked triangle covers the bottom end of that wall, the reflected argument takes it up to the upper shoulder level. If the bottom-wall triangle covers it, its vertical leg must rise above the lower shoulder level to reach the strictly interior hexagon (only the wall endpoint is highest). The top-wall triangle cannot cover that end without occupying the entire wall. Each case overlaps the first triangle along a positive wall segment, impossible on the same side.

## Starting at eight, nine and ten

Use short legs as scales.

1. In $[-3,3]\times[-5,5]$ cut off the upper right and lower left corners along $x+y=\pm2$. The two scales are six. Cut the remaining band at $y=\pm1$. Its upper and lower portions are triangles of scale four. In the middle, outside the hexagon, remain the equilateral triangle $(-3,1),(-2,0),(-1,1)$ and its half-turn image. Bisect each by a vertical median. The scales are $6,6,4,4,1,1,1,1$.
2. Move the right wall to $x=7$ and extend $x+y=2$. The upper right scale changes from six to ten. The extra triangle $(3,-1),(3,-5),(7,-5)$ has scale four. The other seven stay put.
3. Move the left wall symmetrically to $x=-7$ for ten triangles.

Joining the three side midpoints of any triangle adds three to the count and preserves the similarity class. The three starting drawings thus give every $N\ge8$.

[Counts for a prescribed rectangle](hexagon-counts.md) · [Record G0096](../../Results/Topics/G0096.md)
