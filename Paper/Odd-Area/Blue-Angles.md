# The flattest triangles in a rectangle

**You Wu**

In a finite triangulation of a rectangle, choose the triangle whose largest angle is smallest. How large can that angle be? The sharp guarantee is $120^\circ$. If we are forbidden to choose an equilateral triangle, the answer jumps to $150^\circ$. Both bounds hold in **every** rectangle. The equality drawings with the fewest pieces are quite different.

![A six-triangle square, a rectangle containing five blue pieces, and a strip with two equilateral ends](../../Figures/extremal-angles.svg)

Throughout we allow T-junctions, partial common edges and arbitrary sizes. Congruence is not required. Only genuine corners count. All pieces have positive area and pairwise disjoint interiors. For a different extremal problem with mutually congruent convex blue tiles of unrestricted shape see [Five blue pieces or eight pieces in all?](Blue-Minimum.md).

## 1. Where the angles add up

On each convex polygon mark two small corners. Count each of these by the negative of its interior angle, and each remaining corner by its exterior turn. The sum is zero, since we have subtracted two straight angles from a full turn. Omit straight sectors. At a junction away from the four frame corners the sum is a multiple of $180^\circ$.

Suppose the two marked angles on each piece have sum at most $60^\circ$. All other angles are then at least $120^\circ$ and contribute at most $60^\circ$ each. The four frame corners each contribute $-90^\circ$. The only positive junction consists of three angles of $120^\circ$, giving $180^\circ$. Each such angle uses the whole available turn on its polygon, which must therefore be a triangle. We need at least two positive junctions and six distinct triangles.

In particular some piece of **any** convex polygonal tiling has its two smallest angles summing to at least $60^\circ$. In the triangular case this gives the first guarantee.

With exactly six pieces at the bound all their small angles lie at the frame corners. Each triple of triangles joins an interior point to three corners, filling half the rectangle. The two halves share a diagonal. In each half use the point from which the three vertices are seen at mutual angles $120^\circ$. This point is unique. Indeed the sum of distances to the three noncollinear vertices is strictly convex and has its minimum in the triangle. Moving inward from an interior point of a side reduces the sum, and the inward angle bisector at a vertex gives directional derivative $1-2\cos(\theta/2)<0$ since $\theta\le90^\circ$. At the interior minimum the three unit vectors sum to zero. Conversely the resulting six triangles attain the bound in every rectangle.

## 2. Five blue tiles

Color equilateral triangles yellow and leave them out of the count. Color all remaining pieces blue. For now allow convex blue polygons, each having two angles of sum at most $30^\circ$. This includes triangles with a largest angle of at least $150^\circ$.

**Five-tile theorem.** At least five blue tiles are necessary. Five are possible exactly in rectangles of rational aspect ratio. For each such rectangle their positions and shapes are unique up to symmetries of the frame. The yellow regions can be subdivided further.

**Counting.** Mark the two small angles on each blue polygon as before. Each is strictly less than $30^\circ$. Every other blue angle is at least $150^\circ$ and the sum of their exterior turns is at most $30^\circ$ on each blue tile. Away from the frame corners the score is now a multiple of $60^\circ$, because the omitted yellow angles are $60^\circ$. At most two large blue angles fit at a point. Thus a positive score requires exactly

$$
150^\circ+150^\circ+60^\circ .
$$

It is $60^\circ$ and both blue pieces are triangles. Each frame corner requires at least $30^\circ$ of small blue angles. There are at least two positive junctions and hence four distinct blue triangles.

Suppose there are at most five blue tiles. The small angles total at most $150^\circ$. Each frame corner uses either $30^\circ$ or $90^\circ$ of them, so all four use $30^\circ$ together with one yellow angle. At most $30^\circ$ remain elsewhere, too little to make any negative score away from the corners. Exactly two points $F,G$ score positively. Every other point off the four corners scores zero.

**No diagonal edge.** If a tile edge were a frame diagonal, repeat the count in each half. The three corners of either half have no large angle and the right corner needs at least $30^\circ$ of small angles. Each half needs a positive junction and at least two blue triangles. One half has precisely two. They meet at the positive junction and each contributes a small angle at the right corner, since a single small angle is less than $30^\circ$. Their two remaining small angles total at most $30^\circ$, so cannot give a negative score on an open side or in the interior. They must lie at the two other corners, one at each to avoid overlap. Both triangles share the segment from the right corner to the positive point. Their two angles at the right corner would therefore fill $90^\circ$, which is impossible.

At least one small corner of the two triangles at $F$ lies outside the four frame corners. Otherwise their longest sides are whole walls. Their common ray from $F$ would reach one and the same frame corner in both triangles, and the two small angles there would fill the right angle. The same holds at $G$. The four frame corners already require at least eight small angles. The two more just found make ten, proving the lower bound.

In equality each pair contributes just one small corner away from the frame corners. Such corners must be balanced by positive exterior turns on the fifth blue tile. Conversely each large corner on the fifth tile needs at least one of these small corners. The fifth tile is therefore a triangle or a quadrilateral, with its two small angles at frame corners.

## 3. Recovering the five pieces

Label the rectangle $A,B,D,C$ in boundary order, $A,B$ below and $C,D$ above. We first exclude the possibility that the fifth tile has small corners at opposite vertices, say $A,D$. By the diagonal argument they cannot be adjacent on that tile. Cut the quadrilateral along $AD$ and take $AB\ge BD$. In either half the new piece uses strictly less than $30^\circ$ at $A,D$ together, so it cannot participate at a positive junction. Each half therefore contains one of $F,G$ and two other blue triangles.

In $ABD$ these two triangles share $BF$, taking the two small angles at $B$. One longest side is $BA$ or $BD$ and the other goes to the large corner $P$ of the cut piece. The two longest sides make $30^\circ$ at $B$, so $P$ is interior to this half. Since $\angle BAD\le45^\circ$, no yellow angle fits between $AD$ and $AB$. The cut piece occupies the sector from $AD$ to $AP$. Thus the other triangle with a side on the frame must occupy $AB$, and $AF,AP$ lie on the same ray. This contradicts $\angle AFP=60^\circ$.

Each pair now has three small angles at frame corners. One triangle of the pair must have both its small angles there, so its longest side is a whole wall. The fifth tile has its two small angles at adjacent frame corners and therefore supplies a third wall by convexity. Relabel so the remaining wall is $AB$. The two upper corners already have both their required small angles. The remaining two longest triangle sides must be $AP,BQ$, where $P,Q$ are large corners of the fifth tile, possibly coincident. From either such corner the wall occupied by the fifth tile subtends at least $150^\circ$, since the two angles at its ends in that triangle sum to at most $30^\circ$. Thus $P,Q$ are interior. A point on another wall would see the occupied wall under at most a right angle.

At $A,B$ the yellow angles lie next to the free wall. Hence $AP,BQ$ make $60^\circ$ with it. The fifth tile cannot occupy $AC$ since then its small angle at $A$ would include $\angle CAP=30^\circ$. The same excludes $BD$. Thus it occupies $CD$.

At $A$ the two triangles with bases $AC,AP$ share a ray. They end at the same large corner on it, since a straight sector at the first large corner would not fit the positive junction. Call that corner $F$, and its counterpart at the right $G$. The order of $P,Q$ from left to right is forced by noncrossing of $AP,BQ$, so $CP,DQ$ are sides of the fifth tile. The gap at $F$ gives $\angle CFP=60^\circ$, and the yellow angle at $C$ gives $\angle FCP=60^\circ$. Thus $CFP$ is equilateral. Equal lengths $CF=PF$, the common side $AF$ and the included angles $150^\circ$ show that $ACF$ and $APF$ are congruent. They divide the $30^\circ$ at $A$ equally. The right end works the same way.

Writing $AB=W, AC=H$ with $A=(0,0)$ gives

$$
AP=BQ=H,\qquad P=(H/2,\sqrt3 H/2),\qquad Q=(W-H/2,\sqrt3 H/2).
$$

Hence $W\ge H$. The fifth tile is the same blue triangle when $W=H$, and otherwise an isosceles trapezoid of bases $W,W-H$ and angles $15^\circ,15^\circ,165^\circ,165^\circ$. This proves uniqueness of the blue part.

## 4. The yellow trapezoid

The two small yellow regions are equilateral. The remaining one, $ABQP$, has bases $W,W-H$. For $W/H=m/n$ in integers, take units of $H/n$ and fill it by $n$ horizontal layers of unit equilateral triangles. Layer $j$ from the bottom has $2(m-j)+1$ triangles, for $n(2m-n)$ in all.

Conversely suppose it has a finite equilateral tiling. Starting at the bottom and passing across common segments shows that every triangle has a horizontal side. Normalize heights to range from 0 to 1. At each vertex at an intermediate height there is an incident horizontal edge. Without one, only an upward and a downward apex could occur, a total of at most $120^\circ$, insufficient even on an open sloping side.

At any intermediate vertex level sum the lengths of horizontal sides of triangles above that line and of triangles below it. The totals agree by cancellation. A side length is $H$ times the absolute difference of the normalized heights of that side and the opposite vertex. Hence the level is the arithmetic mean of the opposite levels, counted with multiplicities. The system has rational coefficients and boundary values 0 and 1. Its solution is unique. A positive maximum of the difference of two solutions would propagate along a strictly increasing chain of levels to the top. Apply the same argument to a negative minimum. All levels are therefore rational, as is every side length in units of $H$. Summing along the bottom proves $W/H\in\mathbb Q$. This completes the five-tile theorem.

## 5. When equilateral triangles may not be chosen

Return to a tiling entirely by triangles. If all non-equilateral triangles have largest angle at least $150^\circ$, the positive junctions force at least four to attain exactly $150^\circ$. There is always a non-equilateral triangle since $60^\circ$ angles alone cannot fill a frame corner. This proves the stated guarantee.

To see sharpness in every rectangle, divide it into parallel strips with long-to-short ratio $r\ge 2+\sqrt3$. On each short side of a strip erect an inward equilateral triangle. Join the strip center to the six vertices of the two triangles. Four blue triangles have a $150^\circ$ angle at a yellow apex. For each of the other two the angle $\theta$ at the center satisfies $\tan(\theta/2)=r$, giving $\theta\ge150^\circ$.

**Eight triangles.** The least possible total over all rectangles at this bound is eight. The aspect ratios admitting eight are exactly

$$
r=1 \qquad\text{or}\qquad r\ge2+\sqrt3 .
$$

At $r=1$ the unique layout up to symmetry is the [five-blue square](Blue-Triangles.md). At $r=2+\sqrt3$ it is the centered strip above. For larger ratios there are two independently movable points.

To prove this, let $a$ count frame corners with a yellow angle. The four corners together have score $-(6-a)60^\circ$, so at least $6-a$ positive junctions are required. With the corners these consume at least six yellow angles. Thus there are at least two yellow triangles and at least five blue. With five blue the fifth must be triangular, forcing a square by Section 3. There are three separate yellow regions. Equality requires one triangle in each.

It remains to consider six blue and two yellow. Then $a\ge3$. At $a=3$ all six large blue angles occur at the three positive points and all small angles occur at frame corners. At each positive point at least one of the two long blue bases must then be a frame diagonal, by the common-ray argument of Section 2. Two diagonals would cross, and a single diagonal can support at most two triangles. This rules out three pairs.

Thus $a=4$. Both yellows occupy full sides, necessarily opposite since two equilateral triangles on adjacent sides overlap. Call those sides $AB,CD$, each of length 1, with $A,C$ below and $B,D$ above. Their apices $U,V$ are the two positive points, so $r=AC>\sqrt3$. The two $150^\circ$ sectors at each force their common ray onto the horizontal midline, directed toward the other apex. Four small angles lie along this midline. The other eight must go two to each frame corner. Thus the four end triangles reach the four respective corners along the yellow sides. The two remaining triangles must have bases $AC,BD$, since crossing diagonals are impossible and the short walls are taken.

Their large vertices $S,T$ must be on the midline to balance the four small angles there. The three lower triangles are $AUS,ACS,CVS$, and the three upper ones are $BUT,BDT,DVT$. In fact at each corner the two blue triangles share a ray reaching the midline, so its endpoint is forced. The choices of $S,T$ need not agree. The endpoints on the midline may be distinct because a side of an end triangle can continue across a T-junction. If $S$ has abscissa $s$ relative to the left wall, the small angles of $ACS$ sum to

$$
f(s)=\arctan\frac1{2s}+\arctan\frac1{2(r-s)}
       \ge2\arctan(1/r).
$$

This follows by strict convexity of $\arctan(1/(2s))$ for $s>0$. We need $f(s)\le30^\circ$, so $r\ge\cot15^\circ=2+\sqrt3$, with the midpoint forced at equality. Conversely any two choices satisfying the inequality lie strictly between $U,V$ and give the required tiling. The possible mismatch along the midline is allowed. $\square$

[Illustrations and numerical checks](../../Code/Examples/extremal_angles.py) · [The unrestricted congruent case](Blue-Minimum.md) · [Record G0027](../../Results/Topics/G0027.md)
