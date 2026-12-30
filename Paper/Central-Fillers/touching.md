# Two interior holes that may meet

**You Wu**

[Interior holes](holes.md) · [Pentagon arithmetic](pentagon-classes.md) · [Contact with the frame](contact-winding.md) · [Main statements](README.md)

**Theorem E.** Tile a rectangle of arbitrary aspect ratio by an odd number of congruent convex targets and two centrally symmetric convex holes, counted as pieces of the tiling. Each hole is at positive distance from the frame boundary. Their mutual intersection may be empty, a point or a segment. Then every piece, including each hole, is a rectangle parallel to the frame.

The [usual conventions](README.md#conventions) allow reflections and partial side contacts. We count the corners of the holes when measuring angles. At a point common to both holes, angles of *both* may enter the same sum. This is why the half-boundary argument for separated holes would need a new justification here. We use only counts and projections made on the whole tiling.

## Reduction to two cyclic orders

Measure angles in right angles except in the geometric inequalities, where we use radians. Put $B=\mathbb Z_{(2)}$, the rationals with odd denominator. The label of a directed segment is its direction modulo $4B$ and its axis class is that direction modulo $2B$. These are additive quotients. In particular the two directed labels of one class differ by two. Use the [balance lemma](denominators.md#2-two-entries-in-a-direction-label) with the actual turns. On the target, the total side length at any directed label equals the total at its opposite.

Suppose the tiling is nonrigid. The [four-side argument](denominators.md#5-why-four-sides-cannot-give-a-counterexample) gives at least five target sides. For the other bound there is a short count which even allows contact with the frame. Let $n$ be the target side count, $N$ the number of targets and $p,q$ the two hole side counts. At each junction omit straight sectors and let the remaining $b_v$ angles sum to $m_v$. Counting by pieces gives

$$
\sum_v(4b_v-3m_v)=N(12-2n)+(12-2p)+(12-2q)>8.
$$

Indeed the minimum values of $b_v$ for $m_v=1,2,4$ are $1,2,3$, respectively. The frame corners cost at least four altogether. Each shared frame corner costs at least four extra and each open-wall division at least two. A total at most eight would give at most two changes of piece on the whole frame boundary. One piece would contain the boundary, or two pieces would contain the convex hulls of two complementary boundary arcs. Those hulls cover the frame, by cutting along the chord joining the changes. Neither case leaves room for a third piece. Since $p,q\ge4$, this proves $n\le5$.

Each axis class on a target must occur at least twice by balance. A single class is impossible since target angles alone fill a frame corner. Thus the pentagon has classes of multiplicities two and three. Up to cyclic order and reversal the two occurrences of the first class are adjacent or separated. We treat these orders in turn.

We will use one consequence of the [angle equations](denominators.md#1-the-equations-and-a-correction-on-each-side). **An integral solution implies rigidity.** To see just this case, pass between formal interior and exterior angles by subtracting from two. Use the correction and balance lemmas with the solution. Lengths on a target can be paired at opposite directed labels with the same correction. Between such sides the sum of the true turns equals the sum of the assigned turns, hence is integral. Its label is two, so this sum is two modulo four. The paired sides are actually antiparallel. Each target is therefore centrally symmetric. For any oblique direction take the outermost side parallel to it in the whole picture, using a fixed normal. Its neighbor across an open segment would have a parallel opposite side still farther out. Consequently every side is parallel to the frame, proving the claim. No positivity of the assigned values is needed.

## 1. Consecutive classes require at least six acute hole corners

**Acute-corner lemma.** Suppose the targets are an odd number of congruent convex pentagons with the two classes in consecutive runs. Allow *any finite number* of centrally symmetric convex holes, mutually touching if desired, all at positive distance from the frame. At least three holes must each supply a pair of acute corners.

Use the [consecutive pattern](pentagon-classes.md#2-the-pattern-with-two-consecutive-runs) and its [boundary restrictions](pentagon-classes.md#3-the-surviving-position-and-all-boundary-angles). Recall the vertex order $L,C,D,R,T$, the lengths $TL=TR=h,\ LC=x=y+z,\ CD=y,\ DR=z$ with $h<y<x$, and the base angle $\alpha$ of $LTR$. Put $t=2\alpha<L$. The frame sides are built from $LC,CD$, the frame corners use only $L,C$ and each contains at least one $L$. The positions $T,R$ are obtuse and cannot occur in a half-turn of targets alone. Also $T,C$ have label zero, $L$ has nonzero class, and $D$ is obtuse.

These restrictions use the two classes on the **prototile**, target-only sectors on the frame and the possible half-turns of target angles. They require no propagation of directions through a region cut apart by holes. In particular we invoke a restriction on a target-only half-turn in the interior only after accounting for any hole sectors at that point.

Suppose a side of length $h$ starts against a longer side of another target. If its short end is $T$ or $R$, the straight sector of the longer target there leaves a half-turn containing this obtuse angle. The other angles cannot all be target angles. At least one is therefore an acute hole corner, even if several holes are present.

At a frame corner $P$ consider each occurrence of $L$. Its side $PT$ goes strictly into the frame, because $LT$ is forbidden on a wall. The angle next to it across this side is an $L$ or $C$, so the side meeting it has length $h,x$ or $y$. If two occurrences give the same segment, count the segment once. Write $u$ for the direction from $P$ to $T$ and take the turn into the selected $L$ as positive.

* If the adjacent side is longer, $T$ forces an acute hole corner. The ray $TR$ has direction $u+t$. The gap for the hole lies from $u$ to $u+t$, strictly in the inward open quadrant at $P$ since $t<L$.
* If the two sides of length $h$ end together, they come from two $L$'s and both end at $T$. Thus $2L\le\pi/2$. The two angles $T$ leave a sector of width $2t<\pi/2$ from $u-t$ to $u+t$, again strictly in the inward quadrant. If a hole is present it supplies an acute corner. Otherwise only copies of $C$ can fill the sector. The obtuse angles do not fit, at most one $L$ fits since $L>t$, and one $L$ has a nonzero label which cannot be canceled by copies of $C$ in this full turn. Now each of the two sides $TR$ starts against a side from $C$ of length $x$ or $y$. At the two distinct ends $R$ we obtain two acute hole corners.

**Recovering the original segment.** The points obtained from distinct segments $PT$ are distinct, even for segments from the same frame corner. At a short end with a straight sector the continuing side is unique and the remaining half-turn has only one obtuse angle. At $T$ follow $TL$ back to $P$. At $R$ follow $RT$ back to the two adjacent $T$'s and their common side to $P$. When two $T$'s directly adjoin a hole there is no straight sector and the two large angles are unique since the remaining gap is acute. Here target positions have been fixed by a congruence for each copy, so equal numerical angle values cause no ambiguity. On a single segment giving two $R$ ends, the two rays out of $T$ differ by $2t>0$ and give distinct points too.

**Counting the pairs.** Number the frame corners cyclically. Let $r_i$ count the segments from corner $i$ giving a hole corner directly at $T$, and $s_i$ those giving two at $R$. Put $r=\sum r_i$, $s=\sum s_i$. Choose just one acute hole corner at each point found. Acute corners of a centrally symmetric polygon occur in opposite pairs, at most one pair per polygon by the total exterior turn. Thus the number of holes with acute corners is at least $\lceil(r+2s)/2\rceil$.

Among the $r$ direct choices, two belonging to one hole must come from opposite frame corners, since the two acute sectors are opposite and each lies strictly in the specified inward quadrant. Such pairings cannot occur on *both* diagonals. For each of two proposed pairs on different diagonals join the corresponding frame corners by their segments $PT$ and the chord between the two opposite corners of the hole. The open chord passes through the center and lies strictly inside that hole. Each open segment $PT$ already has a target on each side, with no junction inside it. Transverse intersections are therefore impossible. Collinear overlap would put a short end inside another open segment, since the four starting corners are different and the four short ends are distinct. That would again give a junction there. Hence the two arcs are disjoint even if the holes touch. This contradicts planar separation, since their endpoints alternate on the boundary.

We obtain the more precise lower bound

$$
\max\left\{\left\lceil\frac{r+2s}{2}\right\rceil,\quad r-\max\{\min(r_1,r_3),\min(r_2,r_4)\}\right\}
$$

on the number of holes with acute corners. Indeed the inner maximum bounds the number of direct pairs using just one hole each. Since $r_i+s_i\ge1$ for all four corners, the first bound is at least three unless $s=0$ and all four $r_i=1$. In that case the second bound is three. This proves the lemma and excludes the consecutive pattern in Theorem E.

## 2. Alternating classes and the available excess

Return to two holes $P,Q$. Use the [alternating vertex list and labels](alternating.md#1-two-possibilities-for-the-roof). In counterclockwise order the vertices are $L,R,D,E,C$. The base $LR$ has length $z$, the legs $LC,RD$ have length $h$ and the roof steps $CE,ED$ have lengths $c,d$. We keep both $z=c+d$ and $c=z+d$. With the directed base east, let $j$ be the label of $RD$ and $\Delta$ its axis class. In the projected walk using both classes of the target, the roof steps add to the opposite of the base. The two legs are also opposite, so the walk is a rectangle with a possible retraced portion of the roof.

**Propagation at contact.** Reading through the angles of one frame corner gives $k\Delta=1$ modulo $2B$ for some integer $k$. Thus $\Delta$ has finite order, necessarily a power of two since odd factors cancel in this quotient. All axes in the picture belong to $\langle\Delta\rangle$. Indeed a point inside a target sees each closed hole under an angle strictly less than $\pi$ by strict separation of a point from a compact convex set. The two together leave an open set of directions for a ray to reach a wall without meeting a hole. Avoid junctions and tangencies, then propagate the class membership back from the wall through the target sides. Finally, at least one of every pair of opposite hole sides has a positive-length contact with a target. The other hole cannot meet both sides in segments, since the intersection of two convex pieces with disjoint interiors lies on a line.

Color each class by the parity of its coefficient of $\Delta$. On a target just the four corners other than $E$ change color. The [two-color count](area-rank.md#1-two-colors-and-a-count-at-each-junction) applies to the holes $P,Q$ with no restriction on mutual contacts. Thus

$$
 \sum_v\epsilon_v=8-t_P-t_Q,
 \qquad t_P,t_Q\in4\mathbb Z_{\ge0}.
 \tag{1}
$$

Here $t_i$ counts the changes around hole $i$. Opposite sides have the same class, so each half-boundary has an even number of changes. Each changing corner has provisional interior value one and every other genuine corner two. Write $\epsilon_v$ for the excess over the actual sum $m_v$ at a junction, after deleting straight sectors. A junction is normal if this is zero. Off the frame corners, changes occur in even numbers around the junction and the excess is even and nonnegative. For a half-turn there are at least two genuine angles. For a full turn there are at least three, and if there are three at most two can change color. On each target the provisional and actual sums are both six. A hole contributes $4-t_i$ to their difference, proving (1).

For each axis class $a$ choose one directed label as positive. An elementary segment adds its signed length to $X_a$ and changes no other coordinate. Fix a common origin at the lower left frame corner. By balance, every piece closes in these coordinates, including the holes by symmetry. Integration along the edges is single-valued since the face circuits generate all cycles. In each projection onto a pair of coordinates the [formal walks](area-rank.md#2-formal-coordinates-area-and-winding-number) have additive winding numbers off their image edges, by cancellation of the two traversals of each internal segment. The actual frame dimensions are $W,H$.

We use a simple geometric bound. A closed walk whose steps change at most one of two coordinates has total absolute step length at least twice the sum of its two spans. Under a projection keeping two axis classes the absolute step length is at most the actual perimeter. Each convex hole lies in an axis-aligned rectangle of width $W'<W$ and height $H'<H$, so

$$
 \operatorname{per}(\text{hole})\le2(W'+H')<2(W+H).
 \tag{2}
$$

Indeed on a convex polygon the total variations of its ordinary Cartesian coordinates are twice the respective spans, and each Euclidean side length is at most the sum of the absolute changes of its two coordinates. In particular no projected bounding rectangle of a single hole can contain a rectangle of dimensions $W,H$.

## 3. The frame classes have the same color

Suppose $\Delta\ne1$. Its order is $2m$ with $m$ even, since the only nonzero class of order two is $1$. The two frame classes $0$ and $m\Delta=1$ have the same color. Each frame corner consequently has an even number of changes, hence positive odd excess. By (1), $t_P+t_Q\le4$ and at most one hole is bichromatic.

Fix a pair of classes occurring on a target. Choose positive labels on them and project onto their two signed length coordinates, suppressing all other classes. Each target using the pair gives a nondegenerate rectangle up to retracing, with winding number of the same sign for all those targets. To check this explicitly, use the interior sector at $C$, read from the outgoing ray to the reverse of the incoming ray counterclockwise. Its class increment is the class of $2-j$ for either roof. As twice this increment is nonzero, the unordered pair uniquely specifies the order of the two classes in that sector. The two possible choices of the first directed label reverse both rays simultaneously. The walk from $C$ follows the first leg and the base, or, after reflection and reversal of traversal, the net roof step and the other leg. In either case its sign is the orientation of the two projected rays in this fixed order.

All other targets project onto lines. The frame and monochromatic holes use at most one of the two selected classes since these have opposite colors. Thus one bichromatic hole $P$ must exist, and every target rectangle in this projection lies in the bounding rectangle of the projected $P$. Otherwise an open part of one rectangle would lie outside that bound. At a point there off all image edges, nonzero winding numbers of targets have the same sign and cannot sum to zero. The same hole $P$ must work for every selected pair.

We now have $t_P=4,t_Q=0$ and the four frame corners consume the entire excess. Every open-wall division is normal, hence consists of two changing angles. At a frame corner the excess is one, so the provisional sum is two. No target angle is a genuine right angle, by the label table since $\Delta\ne1$ and $\Delta\ne0$. Thus there must again be two changing angles. Every wall side changes color at both ends. In its projection onto its target's two axes it is a whole side of the reduced rectangle, since only the roof junction can be merged or retraced and that junction does not change color.

On the bottom wall choose east as positive for the horizontal frame class in every projection containing that class. Its coordinate $X_0$ is the same function independent of the second axis chosen. It runs from zero to $W$ along this wall. The bounding-rectangle conclusion for each successive target pair implies that the span of $P$ in $X_0$ is at least $W$. The other frame class with north positive similarly gives span at least $H$. These are two different axis coordinates, so the joint projection of $P$ contradicts (2).

## 4. The frame classes have different colors

Now $\Delta=1$. All directed labels are integers modulo $4B$ and all axes are frame classes. Take east and north as positive. At a frame corner the number of changes is odd, so even there the excess is even and nonnegative. The possible values of $j$ are one and three. With the model base east the signed rectangle has sign $\sigma=+1$ or $-1$ respectively. On any copy the action on the four labels is a quarter-turn multiple or a reflection followed by such a rotation. A reflected copy must also be read in reverse cyclic order. Thus $\sigma$ is the same for every copy.

**Both holes change color.** Equation (1) forces $t_P=t_Q=4$ and every junction normal. The provisional interior values solve all [angle equations](denominators.md#1-the-equations-and-a-correction-on-each-side). Indeed each target has sum six, each hole has sum $2p_i-4$ for its side count $p_i$, and opposite corners of a hole have equal assignments with exactly two changes in each half. The correspondence of the target angles is preserved. The solution is integral, giving rigidity by the reduction above.

**Both holes are monochromatic.** Their cross areas vanish. Let $A,B_0$ count the targets with horizontal and vertical base class, respectively. Both counts are positive. Every wall has a good side, and all good sides of the prototile have the same class by [the good-side argument](holes.md#1-direction-labels-and-the-sides-on-a-wall). Thus the copies furnishing horizontal and vertical good sides place the base in opposite classes. Area additivity in the rational length spaces gives

$$
 W\otimes H=\sigma(Az\otimes h+B_0 h\otimes z),
$$

where $\sigma$ is the common rectangle sign. The two lengths $z,h$ are rationally independent by Section 1 of [the pentagon arithmetic](pentagon-classes.md), even with the unfolded roof. In fact that lemma separates $h$ from the rational span of all three lengths in the base class. Taking $z,h$ as the first two basis elements, the corresponding minor of the right side has determinant $-AB_0\ne0$. The left side has rank one, impossible.

**Exactly one hole changes color.** Write $t_Q=0$ and $t_P=4$ or $8$. In the frame coordinates take a point inside the ordinary frame, outside the projected bounding rectangle of $P$ and off all image edges. Such a point exists by (2). The frame has winding number one there, both holes give zero, so at least one target rectangle has positive sign. All have that sign, giving $j=1$.

### The case $z=c+d$

All target angle labels are their provisional values. Call a genuine hole corner discrepant if its label differs from its provisional value. The difference is then two modulo four. Such corners occur in opposite pairs. A half-boundary of a hole with $p$ sides and $t$ changes has provisional angle sum $p-t/2$, whereas the actual sum is $p-2$. Thus $Q$ has an odd number of discrepant pairs and, for $t_P=4$, $P$ has an even number.

In this argument a congruence between integers modulo $4B$ is an ordinary congruence modulo four. At any junction with just one discrepant corner the excess is two modulo four, hence at least two. At least one end of each opposite pair on one hole is free of the other hole, since otherwise a chord crossing the interior of the first would lie in the second. Apply this first to $Q$. It rules out $t_P=8$, which leaves zero excess. If $t_P=4$ and $P$ had any discrepant pair, it would have at least two, giving along with $Q$ at least three distinct free ends and excess at least six. This exceeds four.

Therefore $P$ has none. Every discrepant corner of $Q$ now costs at least two, even at a contact with $P$. Thus $Q$ has exactly one pair. Both ends of that pair have excess two, and every other point is normal. Change the provisional interior value at those two corners of $Q$ from two to zero. This repairs the two junctions and removes two units from each half-boundary sum of $Q$. We again have an integral solution, which gives rigidity.

### The folded case $c=z+d$

Write $a,b,\beta,\gamma,\alpha$ for the actual angles at $L,R,D,E,C$ in radians. Their labels are $1,1,3,0,1$. At a normal frame corner there is one changing right angle. At a normal division there are two supplementary changing angles. Thus $E$ is absent from normal boundary points. So is $D$, for it could only be supplemented there by another $D$ by the label sum. That would make $D$ an actual right angle with label three.

A wall side with both endpoints normal must consequently be $LR$ or $LC$. At $L$ there is no supplement $R$ or $C$, by $a+b>\pi$ and $\phi\ne0$ from [the folded-roof geometry](alternating.md#1-two-possibilities-for-the-roof). Thus $a=\pi/2$, whether $L$ is alone or paired with another $L$. Both $R,C$ are now nonright. The other endpoint of that wall side therefore forces $b+\alpha=\pi$. Then $CE$ has direction $\alpha-\pi/2$ and $RD$ direction $\alpha$. The latter is the left normal to $CE$, while $D$ is strictly to the right of the directed line $CE$ by convexity. Hence $\angle RDC$ is obtuse. The two triangles with diagonal $RC$ give

$$
 z^2+h^2=RC^2>h^2+CD^2>h^2+z^2,
$$

where the first equality uses $a=\pi/2$ and the last inequality uses $CD>z$. This proves that no wall segment has both ends normal.

Finally (1) leaves at most four excess units. Since all excesses are even, there are at most two abnormal boundary points. The cycle of wall segments has at least four vertices, and each edge must meet one of these two points. It must therefore have exactly four vertices, the frame corners, with the normal ones opposite. The single target at each normal corner contains both entire adjacent walls. By convexity the two targets contain the two triangles cut off by the diagonal between the other corners, leaving no area for holes. This completes the contact argument. $\square$

### Which parts admit changes of scale?

Sections 2–4 also exclude alternating pentagons with positive integer linear scales $s_i$ of odd sum. The [weighted balance argument](contact-winding.md#1-balance-at-integer-scales) gives the same initial reduction and the same integral-solution test. The two color counts concern the actual corners, once per copy. Signs and the supporting rectangles are unchanged except for their sizes. In the area formula replace $A,B_0$ by sums of $s_i^2$ over the two groups. Both remain positive. In contrast, Section 1 compares the length $h$ in one copy with $x,y$ in another, and there we have used congruence.

For two fillers that may also touch the frame, see the [positive winding criterion](contact-winding.md). The [perimeter bound](contact-perimeters.md) settles that more general problem in a square, even with the indicated changes of scale.

[Return to the main statements](README.md)
