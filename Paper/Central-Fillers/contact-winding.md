# Two fillers in contact with the frame

**You Wu**

[Two interior holes](touching.md) · [Perimeter criteria](contact-perimeters.md) · [Main statements](README.md)

Tile a $W\times H$ rectangle by finitely many similar convex **targets** and centrally symmetric convex **fillers**. The linear scales of the targets relative to a common model are positive integers $s_i$ with odd sum. No scale restriction is imposed on the fillers. Any pieces may touch one another or the frame. Reflections, T-junctions and partial edge contacts are allowed. We retain the [conventions](README.md#conventions) on interiors and whole sides. Rigidity means that **all** pieces are rectangles parallel to the frame.

Use the right angle as unit, with east at zero. Set $B=\mathbb Z_{(2)}$, the rationals of odd denominator. Take directed labels modulo $4B$ and axis classes modulo $2B$. A filler uses **one axis class** if the difference between any two of its directions is a rational multiple of $\pi$ with odd denominator in lowest terms. The class may vary from filler to filler. A regular hexagon has this property. A rectangle does not.

The **frame projection** replaces a directed segment of label $0,1,2,3$ by a step of the same length to the east, north, west or south respectively. All other labels give a zero step. This depends on the true direction modulo $4B$. For example, a segment whose direction differs from east by $2\pi/3$ gives an eastward step. We prove below that the steps give consistent vertex coordinates. Read the boundary of each piece counterclockwise before projecting.

**Theorem 1.** Suppose every filler uses one axis class. With any number of these fillers, rigidity follows if the targets have at most five sides. The side bound can be omitted when the numbers $m_i$ of sides of the fillers satisfy

$$
\sum_i (6-m_i)\le4.
$$

In particular any number of such fillers with six or more sides and at most two such parallelograms are allowed. Since a rectangle uses two classes, the theorem excludes an actual tiling with any of the indicated fillers present.

**Theorem 2.** Suppose there are exactly two fillers, with no side or direction restrictions. If the frame projection of some target has positive winding number at a point off its image edges, the tiling is rigid.

One way to satisfy this test is for the projected bounding rectangles of the fillers to leave part of the frame uncovered. In particular it suffices that *one* filler use just one axis class. The [perimeter criteria](contact-perimeters.md) give tests in terms of the original picture, including an unconditional conclusion for a square. For arbitrary rectangular frames the general case of two fillers touching the frame is left open here.

## 1. Balance at integer scales

The [correction and balance lemmas](denominators.md#1-the-equations-and-a-correction-on-each-side) hold in the following form. For any real solution of the angle equations the elementary segments have real corrections $D_e$. They vanish on the frame, are constant on a whole side and agree on opposite filler sides. At a corner in counterclockwise order the change of the correction equals the formal exterior turn minus the actual one. This construction uses only angles and incidence, so it applies without change at unequal scales.

Give each directed segment the pair consisting of its directed label and $D_e$. The opposite pair adds two to the label and leaves the correction unchanged. At every such pair tabulate length minus length at the opposite pair. Internal segments cancel in the sum of the piece tables. The frame and each filler also have zero table. The targets give translated or reflected copies of a model table $f$, multiplied by $s_i$. Indeed the consecutive changes in both entries of the pair are prescribed on corresponding sides, with a reversal of signs when a reflection is read in the original cyclic order. We obtain

$$
\sum_i s_i U_{g_i} f=0,\qquad
g_i(u)=a_i\pm u,\qquad U_gf=f\circ g^{-1}
$$

on the additive group $(\mathbb R/4B)\times\mathbb R$. Repeating the $i$th summand $s_i$ times gives an odd number of terms. This repetition concerns the table alone.

Here is the cancellation argument. Multiplication by an odd integer on this group is injective. If $f$ were nonzero, regarding its finitely many support values as unknowns would give an integral homogeneous linear system with a nonzero real solution. It would have a primitive integral solution too, giving a nonzero table modulo two. Apply the sum of the inverse operators to its relation. The mixed terms, using a translation and a map of the form $u\mapsto a-u$, cancel in pairs, since each mixed relative map equals its inverse. An odd number of translations remain. Their sum still annihilates the table. Repeated squaring in characteristic two multiplies all displacement vectors by $2^k$. For any two displacements, their doubled differences eventually vanish or never repeat, since a repeat allows cancellation of an odd factor. For large $k$ the nonzero differences avoid the finite difference set of the support. Thus the translated tables either coincide or have disjoint supports. An odd number of them cannot sum to zero.

Consequently each target has equal total lengths at opposite pairs. We use two consequences.

1. Taking the actual turns gives zero corrections and ordinary balance of lengths at opposite labels. In particular every occupied class occurs at least twice. The frame projection closes on targets by balance, and on the fillers and frame by symmetry. With the lower left frame vertex fixed at the origin, integrate the steps along the subdivided graph. All cycles are sums of face circuits, so these are single-valued coordinates. Signed areas and winding numbers add by cancellation of opposite traversals. The projected frame is the original rectangle. A filler using one class projects into a line or to a point.
2. An integral solution of the angle equations implies rigidity. Between any paired sides at opposite labels with the same correction, the sum of the actual turns equals the corresponding formal sum. It is an integer congruent to two modulo $4B$, hence two modulo four. Thus the sides are truly antiparallel. Balance now gives equal lengths on opposite sides and each target is centrally symmetric. Any oblique side in this picture would have an outermost parallel copy, in a fixed normal direction. The neighbor on that outer side would have an opposite parallel side farther out. Hence all sides are parallel to the frame.

The same ordinary balance gives the [four-side bound](denominators.md#5-why-four-sides-cannot-give-a-counterexample). Its proof uses no equality of scales. Alternatively, in the cases below a positive winding already gives two distinct axis classes. With just four sides they occur in two equal-length pairs, and the projected alternation forces the equal sides to be opposite in cyclic order. A convex quadrilateral with both pairs of opposite sides equal is a parallelogram.

## 2. What positive winding forces

Let $n$ be the target side count, $N$ the number of actual targets and $m_i$ the filler side counts. With at least three pieces the [count at genuine corners](touching.md#reduction-to-two-cyclic-orders) gives

$$
N(12-2n)+2\sum_i(6-m_i)>8 .
$$

Indeed a total at most eight allows at most two piece changes along the frame boundary, leaving no room for a third piece. This gives $n\le5$ under the numerical hypothesis of Theorem 1 or with exactly two fillers. For one target and one filler, the two pieces are separated by a straight cut and have at most four sides each. With at most two pieces and no fillers the same bound is immediate.

In Theorem 1 a target with positive winding exists, since all fillers have zero winding and the sum is one at every interior point of the frame off the image edges. In Theorem 2 we start with such a target by hypothesis. In either case the point can be perturbed slightly to miss all image edges and all horizontal lines through image vertices, since winding is locally constant off the chosen walk.

From this point, rays to the left and right both cross vertical steps of the target. We thus have vertical steps at two different abscissas. Both arcs of the closed walk between them contain a horizontal step. These four steps belong to four distinct whole sides in alternating order. Any side outside the two frame classes would require another such side by balance. Since $n\le5$, *all* sides of this target have frame labels. Differences between directed labels within every target are therefore integral, even on rotated or reflected copies.

We next propagate the four frame labels to the entire tiling.

* In Theorem 1, differences within every filler are integral too. Cross positive-length seams along paths from the frame avoiding all junctions. On entering each piece, a single known label determines membership in the four frame labels for all its sides.
* In Theorem 2, from a point inside any target each closed convex filler blocks a closed interval of directions of length strictly less than $\pi$. A ray can avoid both fillers and all junctions on its way to the frame. Use that ray in reverse to propagate through targets. Of each pair of opposite sides of a filler, at least one meets a target or the frame along a positive segment. Otherwise the other filler would contain both sides, hence their two-dimensional convex hull. This proves propagation to the fillers.

The four-side case was settled in Section 1. For a pentagon the two axis classes now alternate except at a single corner, as already seen on the positive walk. Use the [alternating pentagon notation](alternating.md#1-two-possibilities-for-the-roof). Its counterclockwise list is $L,R,D,E,C$, the base $LR$ has length $z$ and the two legs $LC,RD$ length $h$. Write $CE=c$ and $ED=d$. By balance, renaming left and right if necessary, either $z=c+d$ or $c=z+d$. The latter is called the folded case. Merging the two formal roof steps gives a rectangle of dimensions $z,h$, with the retraced portion of a folded roof contributing no winding.

With the base east, the directed label of $RD$ is one or three. In the first case the rectangle is positive and in the second negative. Rotation of a copy acts on the four labels by a quarter-turn multiple. Reflection also reverses traversal order, so all copies have the same sign. The positive winding therefore gives label one. In the two cases the labels of the interior angles are

| Length relation | $L$ | $R$ | $D$ | $E$ | $C$ |
|---|---|---|---|---|---|
| $z=c+d$ | 1 | 1 | 1 | 2 | 1 |
| $c=z+d$ | 1 | 1 | 3 | 0 | 1 |

## 3. Proof of Theorem 1

We give a rank argument followed by two sweeps. The point of the sweeps is to find the required target sides even when fillers occupy the entire frame boundary.

### Independence and rank

The lengths $z,h$ are linearly independent over the rationals by the [independence lemma](pentagon-classes.md#1-a-test-for-independence-of-three-lengths). That computation applies since Section 2 already gave the four frame labels. Here is a shorter verification for precisely these labels. Put $\sigma=1$ for $c=z+d$ and $\sigma=-1$ for $z=c+d$, so $c=z+\sigma d$. Rotate the model to put $LR$ east. In the complex plane the unit directions of $RD,LC,CE,DE$ are respectively $iu,iv,t,\sigma w$, where $u,v,t,w$ are all $q$th roots of unity for some odd $q$. This follows by subtracting the label from the direction in right angles. Closure reads

$$
z(1-t)+\sigma d(w-t)+ih(u-v)=0 .
$$

We have $u\ne v$, since otherwise $CD=z$, violating the strict triangle inequalities for $CED$ in either case. Also $w\ne t$, since $E$ is a genuine corner. The vectors $w-t$ and $i(u-v)$ cannot be parallel. Dividing each by its conjugate would give $-wt=uv$, impossible for odd-order roots. Hence the equation with its conjugate determines $d/z$ and $ih/z$ in $K=\mathbb Q(\zeta_q)$. For the conjugate equation use $\overline{ih/z}=-ih/z$. Since $[\mathbb Q(\zeta_{4q}):K]=2$ and $K(i)=\mathbb Q(\zeta_{4q})$, we have $i\notin K$. In particular $h\notin\mathbb Qz+\mathbb Qd$.

Let $A,B_0$ be the sums of $s_i^2$ over targets whose bases belong to the horizontal and vertical classes respectively. On the rational span of the finitely many lengths and projected coordinates choose real-valued rational-linear maps $f,g$. Apply them separately to the two frame coordinates. A projected filler still lies in a line, and a retraced portion still cancels in signed area. With unequal scales the two transformed side lengths of a projected rectangle each carry the factor $s_i$. Summing the signed areas gives

$$
f(W)g(H)=A f(z)g(h)+B_0 f(h)g(z).
$$

Use two choices of $f$ taking the values $(1,0),(0,1)$ on $(z,h)$ and the same two choices independently for $g$. The left matrix has rank at most one, whereas the determinant on the right is $-AB_0$. Consequently $AB_0=0$. The legs of *all* targets belong to one common class, and their bases and roofs belong to the other.

### Obtaining a good side in each frame direction

A side is good if both its end angles are nonobtuse. We recall the [sweep order](denominators.md#3-residual-sides-and-the-first-target-in-a-sweep). Take a vector $u$ perpendicular to no side as a new horizontal direction and its positive quarter-turn as the new vertical. Pieces whose open horizontal projections overlap have an unambiguous order from top to bottom by convexity and disjoint interiors. These comparisons are acyclic. Three pairwise overlapping open intervals share a point. In a longer shortest cycle, an interval with least right endpoint has neighbors overlapping just to the left of this endpoint, giving a chord and a shorter cycle. Extend the comparisons to a total order.

On the first target in this order, every counterclockwise side vector having negative dot product with $u$ belongs to the upper chain. Across an open segment of it is either the frame or an earlier filler. Cross that filler to its opposite parallel side and continue upwards in the ordering, choosing a fresh open segment if needed. There are finitely many pieces and no earlier targets. Thus the side must be parallel to a frame wall.

Take $u=(\varepsilon,1)$ for sufficiently small $\varepsilon>0$. On the first target every vector with negative original vertical component has negative dot product with $u$ and hence points due south. There is at least one such vector by closure and only one by convexity with straight corners suppressed. Its neighbors have nonnegative vertical component. Both exterior turns next to the south side are therefore at least right angles. This gives a good vertical side. Exchanging the roles of the axes gives a good horizontal side, possibly on a different target.

Under the common class assignment forced by rank, these two sides correspond to good sides in *different* classes of the prototile. To see why this is impossible, recall the [good-side argument](holes.md#1-direction-labels-and-the-sides-on-a-wall). Any two good sides of a convex pentagon must be adjacent, since four nonobtuse angles exhaust the exterior turn. Let their oriented unit directions be $e,f$ and their lengths $a,b$. Every other side vector has nonpositive dot product with both, since both turns at a good side are at least a right angle. As $-1<e\cdot f\le0$, solving the two scalar equations expresses each other vector as $-xe-yf$ with $x,y\ge0$. Closure gives $\sum x=a$, $\sum y=b$. At least one of these three other directions has both coefficients positive, so the total length of the three is strictly less than $a+b$. In different classes, opposite-label balance would require at least $a+b$. This proves Theorem 1. $\square$

## 4. Two fillers and the count of changes

We now prove Theorem 2. All pieces have the four frame labels by Section 2. At any genuine corner assign provisional interior value one if its two sides change axis class and two otherwise. For each junction $v$ remove straight sectors, and let $\epsilon_v$ be the provisional sum minus the sum of the real angles remaining, in right angles. Call the point normal if $\epsilon_v=0$ and exceptional otherwise. The number of changes is even except at a frame corner, where it is odd. Thus $\epsilon_v$ is even everywhere. It is nonnegative since a remaining half-turn has at least two genuine angles, and at a full turn with three genuine angles at most two can change class.

For a filler $F$ let $t_F$ count changes around it. Opposite sides have the same class, so a half-boundary has an even number of changes and $4\mid t_F$. A pentagon has four changes and its provisional sum is six, equal to its actual sum. On a filler of $p$ sides the provisional sum is $2p-t_F$. For the two fillers $P,Q$ we obtain

$$
\sum_v\epsilon_v=8-t_P-t_Q. \tag{1}
$$

If $t_P,t_Q$ are both positive, both are four and every junction is normal. The provisional values solve the angle equations. Indeed they correspond on all targets, they agree at opposite filler corners and they give the correct sums, including each half-boundary of each filler. Section 1 gives rigidity. If both vanish, Theorem 1 applies.

We are left with $t_Q=0$ and $t_P=4$ or $8$. In particular $Q$ uses just one axis class. With $t_P=8$ the provisional values fit at the junctions, but the sums on the two fillers are in error by opposite amounts. We must examine the individual corners.

### A roof without retracing

Suppose $z=c+d$. Each target label agrees with the provisional interior value by the first row of the table. Mark a filler corner if its interior label differs from the provisional value. These two integers then differ by two modulo four. Marks come in opposite pairs. On a half-boundary of a $p$-sided filler with $t$ changes the provisional sum is $p-t/2$, while the actual sum is $p-2$. Reduction modulo four shows that $Q$ has an odd number of marked pairs and, for $t_P=4$, $P$ has an even number.

At any junction with exactly one mark the excess is two modulo four. On each marked pair at least one end is free of the other filler. Indeed the segment between opposite corners passes through the interior of its own filler and cannot lie in the other convex filler. There is at least one such free end on $Q$, so (1) rules out $t_P=8$. If $t_P=4$ and $P$ had a marked pair, it would have at least two. Together with one pair of $Q$ this would give three distinct free ends costing at least six, more than the available four. Thus $P$ has no marks. Each marked end on $Q$ now costs at least two, whether it meets $P$ or not. There is exactly one pair, each end costs two, and all other junctions are normal. Replace the provisional value two by zero at these two ends. Both junctions and both half-boundary sums are now correct. This gives an integral solution as in Section 1.

## 5. A folded roof and the arcs of the frame

Let $c=z+d$. Write $a,b,\beta,\gamma,\alpha$ for the angles at $L,R,D,E,C$ in radians. Their respective labels are $1,1,3,0,1$. With $LR$ east, write

$$
\phi=a+\alpha-\pi,\qquad \psi=\pi-b-\beta
$$

for the directions of $CE,ED$. We use the [folded-roof relations](alternating.md#1-two-possibilities-for-the-roof)

$$
CD>z,\qquad a+b>\pi,\qquad
-\pi<\psi<\phi<\pi,\qquad
\operatorname{sgn}(\beta-\alpha)=\operatorname{sgn}\phi,\qquad \phi\ne0 .
\tag{2}
$$

These facts concern a single pentagon. The strict triangle inequality gives $CD>c-d=z$. If $a+b=\pi$, the equal legs would give $CD=z$. If $a+b<\pi$, their rays meet beyond both endpoints, and the distance between points moving equal distances along the two rays is convex up to the first arrival at the intersection. It starts at $z$ and ends at a difference of lengths strictly less than $z$, again impossible. The two expressions for the vector $CD$ give

$$
z+2h\sin\frac{a+b-\pi}{2}\,e^{i(a-b)/2}
=c e^{i\phi}+d e^{i\psi}.
$$

Taking imaginary parts after multiplication by $e^{-i(\phi+\psi)/2}$ gives

$$
h\sin\frac{a+b-\pi}{2}\sin\frac{\beta-\alpha}{2}
=z\sin\frac{\phi}{2}\cos\frac{\psi}{2}.
$$

This proves the sign relation. The angle labels of $D,C$ differ, so $\beta\ne\alpha$ and $\phi\ne0$. Also $\phi-\psi=\pi-\gamma$ by the pentagon angle sum.

### No segment with two normal ends away from $P$

Subdivide the frame at all its corners and all wall divisions. At a normal frame corner a single genuine right angle changes class. At a normal division two supplementary genuine angles both change class. Thus neither a corner of $Q$ nor a target angle $E$ occurs there. Away from $P$, a target angle $D$ cannot occur there either. Its label three excludes a right angle, and its only possible supplement among changing target angles is another $D$, which would force a right angle.

Suppose that one of the frame segments has both ends normal and outside $P$. It must be a whole target side, since a convex piece occupying a wall segment has its whole supporting side there. Its type is $LR$ or $LC$. At the $L$ end neither $R$ nor $C$ can supplement $L$ by (2). Thus $a=\pi/2$, whether that end is a frame corner or a division with another $L$. Neither $R$ nor $C$ is now a right angle, and the other end forces $b+\alpha=\pi$.

It follows that $CE$ has direction $\alpha-\pi/2$ and $RD$ direction $\alpha$. But $D$ is strictly to the right of the directed line $CE$ while $RD$ is its left normal. Hence $\angle RDC$ is obtuse. Applying the cosine rule and (2) yields

$$
z^2+h^2=RC^2>h^2+CD^2>h^2+z^2 ,
$$

which excludes the segment.

### At least four units of excess must lie on the frame

Suppose the total excess there is at most two. There is at most one exceptional frame point. If $P$ misses the frame, some segment has both ends normal, contrary to the preceding argument. Suppose then that $P$ meets the frame. The complement of $P$ in the frame boundary consists of relatively open arcs. Each such arc contains a frame corner. Otherwise its endpoints would lie on a single wall and their connecting segment would belong to $P$.

Every arc must contain an exceptional point in its relative interior. Indeed if all its subdivision points were normal, it could have at most one, since consecutive ones would bound a forbidden segment. This sole point would have to be a frame corner occupied by one target. That target then contains the entire arc and its endpoints by closedness. The endpoints are distinct and lie on the two walls incident to the corner. Their joining chord belongs to $P$. The target contains the triangular hull of the arc and cannot cross the chord, since the two convex pieces meet along it and have disjoint interiors. The target would be that triangle.

There is therefore exactly one complementary arc. In particular the part of the frame boundary in $P$ is connected. If $P$ contains two adjacent frame corners, it contains a whole wall and by central symmetry its opposite side has the same span. Containment in the frame then makes $P$ a rectangular strip across it. On deleting the strip, the remaining rectangle has all the targets and the single filler $Q$. Theorem 1 applies and contradicts the pentagonal shape. Thus $P$ contains no adjacent frame corners. Connectedness now implies that it contains at most one frame corner.

At least three frame corners are inside the complementary arc. Consecutive normal subdivision points there are forbidden, and at most one point is exceptional. Hence there are exactly three subdivision points in the arc, all frame corners, in the order normal, exceptional, normal.

The targets along the two walls incident to the middle corner have right angles at the neighboring corners. At the middle one they supply two positive angles $x,y$ with $x+y\le\pi/2$. These must be the same prototile position. Otherwise the two distinct positions together with a right angle and the other two angles would have sum strictly less than $3\pi$. The two equal labels cannot alone give the label one, since the sum is even. Thus there are at least three corners here. The allowance of two excess units permits exactly three, all changing class. The third belongs neither to $Q$, which never changes class, nor to $P$, which is absent from the arc. Comparing it to either of the first two as above shows it is the same position. All three angles must equal $\pi/6$, of label three since $1/3-3\in4B$. This position can only be $D$.

Its neighboring right angle can only be $R$, since $E$ has label zero. Hence $\beta=\pi/6,\ b=\pi/2$ and $\psi=\pi/3$. Now $\phi>\psi$ implies $\beta>\alpha$ by (2), whereas $\alpha>\phi>\pi/3$. This contradiction proves that the boundary excess is at least four.

## 6. The last four changes

By (1) we now have $t_P=4$. All four excess units are on the frame, and at most two frame points are exceptional.

Use the representative of each interior angle label in $\{0,1,2,3\}$ as a second assignment. The target representatives sum to six. On $Q$ a switch between the two directed labels of its one axis gives interior representative zero, and keeping the directed label gives two. At least two switches are needed since both directions occur. Thus the sum on $Q$ is at most its actual angle sum.

At each junction the sum of representatives is congruent modulo four to the actual sum after straight sectors have been removed. As the representatives are nonnegative, falling below the actual sum is possible only at a full turn with every representative zero. But such a vertex has at least three corners, all staying in their class. Its provisional excess would be at least two, impossible off the frame. Therefore the sum of representatives at every junction is at least the actual sum.

If the sum on $P$ is at most the actual sum too, summing by pieces and junctions forces equality everywhere. Representatives coincide on corresponding target corners and on opposite filler corners. The correct total on each filler therefore gives the correct sum on every half-boundary. We would have an integral solution, already excluded.

The sum on $P$ must then exceed the actual sum. Let $B_3$ count its changing corners with representative three and let $r_0$ count its nonchanging corners with representative zero. Both counts are even by symmetry. Relative to the provisional values, which already give the correct total on $P$, the difference is $2(B_3-r_0)>0$. If $B_3=2$, we must have $r_0=0$. Each run of a class would then have constant directed label, with the opposite run having opposite label. The four successive directions would be $u,v,-u,-v$ in the projected plane, forcing the four changes to turn in the same sense. All four interior representatives would agree. This excludes $B_3=2$. Thus $B_3=4$.

A normal frame corner is now occupied by a target, since $Q$ cannot change class and every changing corner of $P$ has label three. Consider its two neighbors in the cyclic list of subdivision points on the frame.

* If both neighbors are exceptional, retain this information.
* If one neighbor is normal, it must belong to $P$ by Section 5. It is an open-wall division, since a normal frame corner cannot belong to $P$. The corner of $P$ there has label three. Its supplementary target angle must have label three too, hence is $D$. The same target can have a right angle adjacent to $D$ only at $R$. The other neighbor of the original frame corner therefore receives $L$, which is obtuse by $a+b>\pi$. This neighbor lies inside an open wall. It is exceptional, since a normal neighbor would again have to belong to $P$ and receive $D$.

If all frame corners are normal, each needs at least one exceptional neighbor. The at most two exceptional points must each be adjacent to two frame corners, and every frame corner must have just one exceptional neighbor. By the second case above, each exceptional point would receive two obtuse angles. If one frame corner is exceptional, each of the other three requires an exceptional neighbor in an open wall. The single remaining exceptional point can serve at most two of them. Finally, with two exceptional frame corners there is no exceptional point left in an open wall. The normal frame corners must have both neighbors exceptional. Thus the four corners alternate and there are no further divisions. The target at each normal corner contains both adjacent walls. The two triangles they span fill the rectangle, leaving no area for the fillers.

This proves Theorem 2. $\square$

### A direct way to find a positive winding

If the two closed bounding rectangles of the projected fillers fail to cover the frame, choose an interior point of the frame outside both rectangles and off all projected edges. The filler windings vanish there. Since the total winding is one, some target has positive winding at that point.

If a projected filler has spans $u,v$, the total length of its steps is at least $2(u+v)$ and at most the true perimeter. Every proper compact convex subset of the frame has strictly smaller perimeter than the frame. For polygons this follows by integrating the projection width over directions in a half-circle. Indeed in each direction the total variation of the projected boundary is twice the width, and the integral of the absolute projection of a single side is twice its length. A proper subset has strictly smaller width in an open interval of directions, by strict separation of a missing point. Thus one filler alone cannot have a projected bounding rectangle containing the frame. If the other filler uses only one axis class, its projection lies in a line and cannot supply the missing open set. This proves the single-class corollary stated at the start.

[Continue with perimeter criteria](contact-perimeters.md) · [Two interior holes](touching.md) · [Main statements](README.md)
