# Completing a regular hexagon to a rectangle

[Odd area](README.md) · [The triple-angle theorem](triple-angle.md) · [Coordinates and checks](../../Code/Examples/README.md)

*This note describes a result of You Wu and Yubei Xiang on odd tilings of a rectangle.*

How many congruent convex pieces can be fitted around a given regular hexagon to make a rectangle? One can put a right triangle in each corner of a tight bounding box. That triangle will never do for six. There is, however, a single tile that works at both counts.

**Theorem.** The possible numbers of additional pieces are precisely $4,6,8,\ldots$. The rectangle is free to vary and the hexagon may touch its boundary. The same list is obtained if we divide the hexagon into three pentagons by joining its center to the midpoints of alternate sides and then allow the three pentagons to move independently.

With the hexagon intact, exactly one tile up to congruence works for both four and six pieces. If the hexagon has side two, this tile is a right trapezoid of height $\sqrt3$ with bases $\sqrt3-\tfrac12$ and $\sqrt3+\tfrac12$. It works for every count on the list.

![Four trapezoids surrounding the hexagon. Two more trapezoids form a strip that can be repeated.](../../Figures/hexagon.svg)

## The construction

Put $r=\sqrt3$. Place the hexagon between horizontal lines a distance $2r$ apart, with its top and bottom sides on those lines. Place vertical walls at distance $s$ beyond the left and right tips. In each gap draw a horizontal segment from the tip to the wall. We obtain four right trapezoids of height $r$ with bases $s,s+1$ and sloping side two.

Two copies fit along their sloping sides to form an $r$ by $(2s+1)$ rectangle. To add this rectangle as a vertical strip we need $2s+1=2r$. This gives the tile in the theorem. Repeating the strip gives all even counts from four on. We can make the three cuts in the hexagon at the end.

## Why two pieces cannot suffice

The [triple-angle theorem](triple-angle.md) excludes an odd number even when the pentagons move freely. We prove that three such pentagons and at most two further convex pieces cannot fill a rectangle, even if the further pieces are unrelated.

A convex neighbor of a pentagon can share segments of at most one of its sides. Otherwise a chord of the neighbor would enter the pentagon. Each pentagon has at most four neighbors, so at least one side lies on the frame. Its two right angles are nonadjacent and its other three angles are $120^\circ$. A pentagon can fill at most one corner of the frame. Two adjacent corners would make its right angles adjacent, and opposite corners would give parallel sides.

Initially mark the four corners. For each pentagon missing the corners, mark a $120^\circ$ endpoint of a side on the frame. For a pentagon occupying a corner, replace that corner mark by marks at the other ends of the two incident edges. Both ends have angle $120^\circ$. No two of the new marks can coincide, since two such angles cannot fit at a boundary point. There are now seven marks.

At each mark choose an angle of a further piece. Such an angle exists because the space to be filled is either $90^\circ$ at a corner or $60^\circ$ elsewhere. The corresponding exterior turn is at least $90^\circ$. If a piece received four marks, all four turns would be exactly $90^\circ$, so the piece would contain all four frame corners. Thus each further piece receives at most three marks. Two pieces cannot receive seven.

## What four pieces determine

Take the hexagon intact. At most two sides can lie on the frame since no two hexagon sides are perpendicular. Each of the other sides needs a distinct neighbor. With four pieces we therefore have exactly two opposite sides on the frame and one neighbor along each sloping side.

In the right gap the two pieces both contain the tip. At least one contains the midpoint of the right wall, hence the segment from that point to the tip. The other piece is confined to one half of the gap. By hypothesis the two pieces have equal area. Each half has that same area, so the confined piece must fill its half. If the tip is on the wall the halves are already separate. Applying the same argument on the left, equality of the gap areas places both tips at the same distance $s$ from their respective walls. Thus all four pieces have precisely the form in the construction, with triangles in the limiting case $s=0$.

Six of those triangles would give a rectangle of area $9r$. Each frame length is a sum of whole edges and so has the form $u+vr$ with $u,v$ nonnegative integers. The product has zero rational part. Hence the two lengths must be $a,br$ with $a,b$ positive integers and $ab=9$. To contain the incircle we need $a\ge4$ and $b\ge2$, which is impossible.

## Why the strip is forced

Let $s>0$ and suppose six copies work, in any arrangement. Each frame corner requires a right angle, since the tile angles are $60^\circ,90^\circ,90^\circ,120^\circ$ and a hexagon angle is too large. These are four different trapezoids. The two right angles of one trapezoid are only $r$ apart, whereas each frame side is at least $2r$. At least four trapezoids meet the hexagon along segments. One of them must occupy a frame corner. Its edge directions show that a hexagon side is parallel to a frame side. Rotate the picture to make this direction horizontal.

**Both horizontal sides touch the frame.** Suppose the top side misses. On each sloping hexagon side choose the neighboring trapezoid on the last segment next to the tip. The four trapezoids are distinct. Among these four, a corner trapezoid has horizontal bases, since vertical bases would make its sloping side inclined at $30^\circ$ to the horizontal. It lies within $r$ of the top or bottom wall.

The tips are more than $r$ below the top and at least $r$ above the bottom. Consequently neither upper slope near its tip can belong to a corner trapezoid. This accounts for both noncorner pieces. The two lower slopes must meet the bottom corner trapezoids. This places the tips precisely $r$ above the bottom, and the hexagon rests on the bottom wall. Along each lower slope the two edges span the same height $r$ and hence coincide. The horizontal clearance at each tip is $s$.

Only the two top corner trapezoids can meet the top side of the hexagon. To reach it along a horizontal edge below the top wall they must have horizontal bases. The upper gap is therefore $r$. The resulting frame has area $(4+2s)3r$, while the hexagon and six trapezoids together have area $(9+6s)r$. This contradiction proves contact at the top, and reflection proves contact at the bottom.

**The perpendicular legs balance by themselves.** Orient all boundaries counterclockwise. On any fixed line of directions, count lengths in one direction positively and in the other negatively. Internal edges cancel after subdivision. Opposite sides cancel on the rectangle and on the hexagon. Thus the six trapezoids contribute zero together.

On each trapezoid the two bases contribute either zero or $\pm1$ in total, since their lengths differ by one. The sloping leg contributes zero or $\pm2$. Only the perpendicular leg can contribute an irrational term, $\pm r$. Its coefficient in the total must vanish. In particular every perpendicular leg has a parallel mate.

**The original four trapezoids occur again.** At each endpoint of the top and bottom hexagon sides a trapezoid fills a $60^\circ$ gap. These four trapezoids are distinct, as each has a single acute angle. At least two must also occupy frame corners. For such a piece the long base runs along the frame and the sloping leg coincides with the hexagon slope. The corresponding tip is therefore $s$ from the vertical wall. If these corner pieces occurred on both the left and the right, the frame would have exactly the original width and height, leaving room for only four pieces. So both occur on the same side, say the left.

Consider the upper right gap. If the sloping leg lay on the top wall, the long base would point down along the hexagon slope. The perpendicular leg would be inclined at $30^\circ$ to the horizontal. All four corner pieces have their perpendicular legs parallel to the axes, and the remaining piece in the lower right gap has its perpendicular leg vertical or inclined at $-30^\circ$. This leaves the $30^\circ$ leg without a mate. Reflection rules out the same choice below. Thus the original four trapezoids fit around the hexagon just as in the construction.

Any unused space lies in vertical strips. There can be only one nonempty strip, since one trapezoid cannot fill a rectangle. The other two trapezoids must fill it together. Their four right angles are required at the four corners. The common cut therefore coincides with the sloping side of each trapezoid. The strip has dimensions $r$ and $2s+1$. Its height is $2r$, which forces $s=r-1/2$. $\square$


## An alternative using the width alone

The height is now $2r$, so the width is $3s+9/2$. At each end of a horizontal hexagon side a single trapezoid fills the remaining $60^\circ$. Its long base and sloping side issue from that vertex. Suppose at the upper right its sloping side lies on the frame.

The long base then runs along the upper right slope of the hexagon. If $s>1$ it runs past the tip. The piece from the lower right also reaches the tip, since both of its available edges have length at least two. The angles there would total at least $180^\circ+120^\circ+90^\circ$.

Thus $s\le1$. On the top wall the sloping side ends in a $120^\circ$ angle, which cannot lie at a frame corner. The next tile must contribute $60^\circ$, using at least $s+1$ of wall. The tile to the left of the hexagon also uses at least $s+1$. We obtain a width of at least

$$
(s+1)+2+2+(s+1)>3s+9/2.
$$

This too is impossible. By symmetry all four long bases are on the frame, with the four sloping sides coinciding with the four hexagon slopes. This gives the same four trapezoids without using irrationality in the last step.
