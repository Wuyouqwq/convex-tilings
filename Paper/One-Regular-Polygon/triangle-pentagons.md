# Which pentagons can accompany one equilateral triangle?

[Main theorem](triangle-case.md) · [The two-angle reduction](triangle-two-angles.md) · [Following the arms](triangle-arms.md)

**Classification.** Allow the rectangle, the size of the equilateral triangle and the positive number of congruent pentagons to be chosen. A convex pentagon with five genuine sides occurs precisely when it is a rectangle with a $30^\circ,60^\circ,90^\circ$ triangle cut off at one corner. In every such tiling the number $N$ of pentagons is even. Every shape in the classification can occur with two copies.

This is a hand proof without a preliminary restriction on $N$. The triangle may touch the frame. All angles in numerical sums and tables are in degrees. Write $H$ for a corner of the equilateral triangle, of measure 60. At each junction omit straight sectors, leaving a frame corner, half-turn or full turn. Half-turns include interior T-junctions.

By the [wall count](triangle-case.md#1-the-number-of-sides) some tile side has two nonobtuse ends. There are at most three nonobtuse angles since four of them and one genuine angle would sum to less than 540. The case of exactly two will be excluded by the [angle argument](triangle-two-angles.md) and the [side comparisons](triangle-arms.md). We first classify tiles having three.

## 1. Three nonobtuse angles

Order the five angles as

$$
 A\le B\le C\le90<D\le E,\qquad d=180-D,\quad e=180-E .
$$

Then $0<e\le d$ and $d+e=A+B+C-180\le A$.

**$A\le60$ and $B<90$.** Here $d+e<A$. Each $E$ must occur at a full turn with no other obtuse angle. Indeed neither the deficit $e$ of a half-turn nor the gap after adding an obtuse angle at a full turn can accommodate even the smallest angle, including the filler. Each of the $N$ copies of $E$ needs at least three further nonobtuse angles since $360-E>180$. The frame corners need at least four additional angles. There are only $3N+3$ nonobtuse angles in all.

**$A\le60$ and $B=C=90$.** Now $d+e=A$, both deficits are below $A$, and neither obtuse angle occurs on the frame. Call $A,H$ small. If $d>e$, two $E$'s cannot meet, and each $E$ requires a small angle. With a $D$ it leaves $A$, and alone its deficit to 360 is $180+e$, which cannot be filled by right angles. If $d=e$, at most two obtuse angles meet, and one or two of them still need at least one small angle. Thus at least $N$ small angles are consumed off the frame and at most three remain for the frame.

A frame corner occupied by one right angle has to produce an $A$ along at least one wall, since the other right angle occupies at most one neighboring position. With four single corners this needs four $A$'s. A split corner uses at least two small angles, so there can be at most one. Among the other three frame corners at least one sends its $A$ to an open wall division, since only two walls meet the split corner. This half-turn needs at least two small angles, again too many.

**$60<A<90$.** Each frame corner is a single right angle and leads along one wall to a nonright angle. A half-turn without $H$ can contain only two right angles. Indeed all angles exceed 60, and neither obtuse deficit reaches $A$. A half-turn with $H$ requires exactly one angle of 120. Thus four different filler corners are needed. In this and the previous count the same nonright angle on an open wall cannot be reached by both incident sides from frame corners. Its two noncollinear sides would both have to lie on the frame.

If $A=B=C=90$ but the three right angles are not consecutive, each frame corner again leads along a wall to an obtuse angle that requires $H$. This too would require four filler corners. Only three consecutive right angles remain.

## 2. The cut at a corner

Four consecutive sides turn successively through right angles. Extend the first and last to complete the rectangle. The fifth side has cut off a right triangle. If the smaller acute angle of this triangle is $\alpha$, the two obtuse tile angles are

$$
 D=90+\alpha,\qquad E=180-\alpha,\qquad 0<\alpha\le45 .
$$

For $\alpha=45$ all tile angles are multiples of 45 and no junction can accommodate $H$. Assume $\alpha<45$ and $\alpha\ne30$. An $E$ cannot occur at a half-turn. Two $E$'s at a full turn would leave $2\alpha<90$, which could only equal 60, also excluded. With one $E$ and no $D$ we would need to make $180+\alpha$ from right angles and at most one $H$, impossible in this interval. Thus each $E$ meets a $D$. They occupy 270 and require a right angle. Since there are equally many $E$ and $D$, they are all used, with no place left for $H$. Therefore $\alpha=30$.

## 3. One coordinate proves parity

Let $\ell$ be the short leg of the cut-off triangle and $h$ the equilateral triangle side. The frame is axis-aligned. All directions lie on the $30^\circ$ grid by propagation across positive-length contacts. For each oriented side of length $L$ and direction $\theta$ take the complex number $Le^{3i\theta}$ in counterclockwise traversal. Inner segments cancel and the frame contributes zero. Each pentagon contributes the negative of the sum for the triangle that would restore its rectangle.

For directions $0^\circ,150^\circ,270^\circ$ the right triangle has lengths $\sqrt3\ell,2\ell,\ell$. Its sum is

$$
 \ell(\sqrt3+3i).
$$

The allowed rotations, reflections and change of sign act by signed permutations of the two coordinates. The equilateral triangle contributes $\pm3h$ along one coordinate axis, since its three directions have the same cube. In the other coordinate we therefore have

$$
 m\sqrt3\,\ell+3n\ell=0
$$

for the signed count differences $m,n$ of the two types. Irrationality forces $m=n=0$. Both types have even counts, hence $N$ is even. In the first coordinate the totals from each type are consequently even multiples of the respective component, giving the additional necessary condition

$$
 3h=2\ell\,|p\sqrt3+3q|,\qquad
 p,q\in\mathbb Z,\qquad |p|+|q|\le N/2 .
$$

## 4. A two-copy construction for every permitted shape

Take the frame $[0,4]\times[0,2]$ and the left pentagon with successive vertices

$$
 (0,0),\ (2,0),\ (2,2-\sqrt3),\ (1,2),\ (0,2).
$$

Reflect across $x=2$ for the other pentagon. The remaining triangle has vertices $(1,2),(3,2),(2,2-\sqrt3)$, all side lengths two. The bound on $|p|+|q|$ is attained with $p=0,q=1$.

Replace each square by a rectangle of width $w>1$ and height $h_0>\sqrt3$. Cut off matching right triangles of legs $1,\sqrt3$ at the two adjacent upper corners of the rectangles. The same equilateral gap remains. Rotation, reflection and uniform scaling now give every possible shape with a genuine cut. The filler touches the frame in this construction. The classification leaves separate existence questions for prescribed dimensions, strict interior placement or a prescribed even count.

It remains to justify the elimination of the two-nonobtuse-angle case. The [next part](triangle-two-angles.md) bounds the numerical possibilities by hand, and [following the arms](triangle-arms.md) eliminates them.
