# Two interior holes that may meet

[Interior holes](holes.md) · [Pentagon arithmetic](pentagon-classes.md) · [Main statements](README.md)

**Theorem E, proposed extension.** The two centrally symmetric convex holes must each be at positive distance from the frame boundary. Their mutual intersection may be empty, a point or a segment. The conclusion is rigidity for any rectangular frame and any odd number of congruent convex targets.

The contact argument below awaits independent verification. The proof of Theorem D does not rely on it.

The [common corner count](holes.md#2-counting-genuine-corners) reduces a nonrigid example to pentagons. The two axis classes, their propagation from the frame and the [independence lemma](pentagon-classes.md#1-a-test-for-independence-of-three-lengths) hold also in this setting. We avoid extending angle assignments around a single hole by the half-boundary lemma, since another hole may now occupy part of a sector.

## 1. Consecutive classes require at least six acute hole corners

Use the [consecutive pattern](pentagon-classes.md#2-the-pattern-with-two-consecutive-runs) and its [boundary restrictions](pentagon-classes.md#3-the-surviving-position-and-all-boundary-angles). Recall the vertex order $L,C,D,R,T$, the lengths $TL=TR=h,\ LC=x=y+z,\ CD=y,\ DR=z$ with $h<y<x$, and the base angle $\alpha$ of $LTR$. Put $t=2\alpha<L$. The frame sides are built from $LC,CD$, the frame corners use only $L,C$ and each contains at least one $L$. The positions $T,R$ are obtuse and cannot occur in a half-turn of targets alone. Also $T,C$ have label zero, $L$ has nonzero class, and $D$ is obtuse.

Suppose a side of length $h$ starts against a longer side of another target. If its short end is $T$ or $R$, the straight sector of the longer target there leaves a half-turn containing this obtuse angle. The other angles cannot all be target angles. At least one is therefore an acute hole corner, even if both holes are present.

At a frame corner $P$ select one occurrence of $L$. Its side $PT$ goes strictly into the frame. The angle next to it is an $L$ or $C$, so the side meeting it has length $h,x$ or $y$. Write $u$ for the direction from $P$ to $T$ and take the turn into the selected $L$ as positive.

* If the adjacent side is longer, $T$ forces an acute hole corner. The ray $TR$ has direction $u+t$. The gap for the hole lies from $u$ to $u+t$, strictly in the inward open quadrant at $P$ since $t<L$.
* If the two sides of length $h$ end together, they come from two $L$'s and both end at $T$. Thus $2L\le\pi/2$. The two angles $T$ leave a sector of width $2t<\pi/2$ from $u-t$ to $u+t$, again strictly in the inward quadrant. If a hole is present it supplies an acute corner. Otherwise only copies of $C$ can fill the sector. The obtuse angles do not fit, at most one $L$ fits since $L>t$, and one $L$ has a nonzero label which cannot be canceled by copies of $C$ in this full turn. Now each of the two sides $TR$ starts against a side from $C$ of length $x$ or $y$. At the two distinct ends $R$ we obtain two acute hole corners.

The positions just found for different frame corners are distinct. At a short end with a straight sector the continuing side is unique and the remaining half-turn has only one obtuse angle. At $T$ follow $TL$ back to $P$. At $R$ follow $RT$ back to the two adjacent $T$'s and their common side to $P$. When two $T$'s directly adjoin a hole there is no straight sector and the two large angles are unique since the remaining gap is acute. Here target positions have been fixed by a congruence for each copy, so equal numerical angle values cause no ambiguity.

Acute corners of a centrally symmetric polygon occur in opposite pairs, at most one pair per polygon by the total exterior turn. If at most four acute hole corners are available, each frame corner uses exactly one and the case giving two $R$ ends cannot occur. Each chosen acute sector therefore lies in its corresponding inward quadrant. The two opposite acute corners of one hole must belong to opposite frame corners. For each resulting pair join the frame corners by the two segments $PT$ and the chord of the hole between its opposite acute corners. The two arcs must cross because their endpoints alternate on the rectangle. Their open seam segments already have a target on each side and contain no other junction. The open chords pass through their respective centers and lie strictly inside their holes. The four short ends are distinct. Thus the arcs are disjoint even if the holes touch, a contradiction.

In fact this reasoning with the boundary restrictions forces at least six acute hole corners whenever the consecutive pattern occurs and the holes avoid the frame. Two holes supply at most four.

## 2. Alternating classes and the available excess

Use the [alternating vertex list and labels](alternating.md#1-two-possibilities-for-the-roof). We keep both $z=c+d$ and $c=z+d$. The two classes of the prototile differ by $\Delta$. The [two-color count](area-rank.md#1-two-colors-and-a-count-at-each-junction) applies to the holes $P,Q$ with no restriction on mutual contacts. Thus

$$
 \sum_v\epsilon_v=8-t_P-t_Q,
 \qquad t_P,t_Q\in4\mathbb Z_{\ge0}.
 \tag{1}
$$

Recall that each changing corner has provisional value one and every other genuine corner two, and $\epsilon_v$ is the excess over the true sum after deleting straight sectors. At noncorner points it is even and nonnegative. In each projection onto a pair of axis coordinates the [formal walks](area-rank.md#2-formal-coordinates-area-and-winding-number) have additive winding numbers. The actual frame dimensions are $W,H$.

We use a simple geometric bound. A closed walk whose steps change at most one of two coordinates has total absolute step length at least twice the sum of its two spans. Under a projection keeping two axis classes the absolute step length is at most the actual perimeter. Each convex hole lies in an axis-aligned rectangle of width $W'<W$ and height $H'<H$, so

$$
 \operatorname{per}(\text{hole})\le2(W'+H')<2(W+H).
 \tag{2}
$$

Indeed on a convex polygon the total variations of its ordinary Cartesian coordinates are twice the respective spans, and each Euclidean side length is at most the sum of the absolute changes of its two coordinates. In particular no projected bounding rectangle of a single hole can contain a rectangle of dimensions $W,H$.

## 3. The frame classes have the same color

Suppose $\Delta\ne1$. Its order is a power of two at least four, so each frame corner has positive odd excess. By (1), $t_P+t_Q\le4$ and at most one hole is bichromatic.

Fix a pair of classes occurring on a target. Choose positive labels on them and project onto their two signed length coordinates, suppressing all other classes. Each target using the pair gives a nondegenerate rectangle up to retracing, with winding number of the same sign for all those targets. To check this explicitly, use the interior sector at $C$, read from the outgoing ray to the reverse of the incoming ray counterclockwise. Its class increment is the class of $2-j$ for either roof. As twice this increment is nonzero, the unordered pair uniquely specifies the order of the two classes in that sector. The two possible choices of the first directed label reverse both rays simultaneously. The walk from $C$ follows the first leg and the base, or, after reflection and reversal of traversal, the net roof step and the other leg. In either case its sign is the orientation of the two projected rays in this fixed order.

All other targets project onto lines. The frame and monochromatic holes use at most one of the two selected classes since these have opposite colors. Thus one bichromatic hole $P$ must exist, and every target rectangle in this projection lies in the bounding rectangle of the projected $P$. Otherwise an open part of one rectangle would lie outside that bound. At a point there off all image edges, nonzero winding numbers of targets have the same sign and cannot sum to zero. The same hole $P$ must work for every selected pair.

We now have $t_P=4,t_Q=0$ and the four frame corners consume the entire excess. Every open-wall division is normal, hence consists of two changing angles. At a frame corner the excess is one, so the provisional sum is two. No target angle is a genuine right angle, by the label table since $\Delta\ne1$ and $\Delta\ne0$. Thus there must again be two changing angles. Every wall side changes color at both ends. In its projection onto its target's two axes it is a whole side of the reduced rectangle, since only the roof junction can be merged or retraced and that junction does not change color.

On the bottom wall choose east as positive for the horizontal frame class in every projection containing that class. Its coordinate $X_0$ is the same function independent of the second axis chosen. It runs from zero to $W$ along this wall. The bounding-rectangle conclusion for each successive target pair implies that the span of $P$ in $X_0$ is at least $W$. The other frame class with north positive similarly gives span at least $H$. These are two different axis coordinates, so the joint projection of $P$ contradicts (2).

## 4. The frame classes have different colors

Now $\Delta=1$. All directed labels are integers and all axes are frame classes. The possible values of $j$ are one and three.

**Both holes change color.** Equation (1) forces $t_P=t_Q=4$ and every junction normal. The provisional interior values solve all [angle equations](denominators.md#1-the-equations-and-a-correction-on-each-side). Indeed each target has sum six, each hole has sum $2p_i-4$, and opposite corners of a hole have equal assignments with exactly two changes in each half. The correspondence of the target angles is preserved. The solution is integral, so [Theorem B](README.md) gives rigidity.

**Both holes are monochromatic.** Their cross areas vanish. Let $A,B_0$ count the targets with horizontal and vertical base class, respectively. Both counts are positive. Every wall has a good side, and all good sides of the prototile have the same class by [the good-side argument](holes.md#1-direction-labels-and-the-sides-on-a-wall). Thus the copies furnishing horizontal and vertical good sides place the base in opposite classes. Area additivity in the rational length spaces gives

$$
 W\otimes H=\sigma(Az\otimes h+B_0 h\otimes z),
$$

where $\sigma$ is the common rectangle sign. The two lengths $z,h$ are rationally independent by Section 1 of [the pentagon arithmetic](pentagon-classes.md), even with the unfolded roof. The right side has rank two and the left side rank one, impossible.

**Exactly one hole changes color.** Write $t_Q=0$ and $t_P=4$ or $8$. In the frame coordinates take a point inside the ordinary frame, outside the projected bounding rectangle of $P$ and off all image edges. Such a point exists by (2). The frame has winding number one there, both holes give zero, so at least one target rectangle has positive sign. All have that sign, giving $j=1$.

### The case $z=c+d$

All target angle labels are their provisional values. Call a genuine hole corner discrepant if its label differs from its provisional value. The difference is then two modulo four. Such corners occur in opposite pairs. A half-boundary of a hole with $p$ sides and $t$ changes has provisional angle sum $p-t/2$, whereas the actual sum is $p-2$. Thus $Q$ has an odd number of discrepant pairs and, for $t_P=4$, $P$ has an even number.

At any junction with just one discrepant corner the excess is two modulo four, hence at least two. At least one end of each opposite pair on one hole is free of the other hole, since otherwise a chord crossing the interior of the first would lie in the second. Apply this first to $Q$. It rules out $t_P=8$, which leaves zero excess. If $t_P=4$ and $P$ had any discrepant pair, it would have at least two, giving along with $Q$ at least three distinct free ends and excess at least six. This exceeds four.

Therefore $P$ has none, and $Q$ has exactly one pair. Both ends of that pair now have excess two, and every other point is normal. Change the provisional interior value at those two corners of $Q$ from two to zero. This repairs the two junctions and removes two units from each half-boundary sum of $Q$. We again have an integral solution, excluded by Theorem B.

### The folded case $c=z+d$

The labels at $L,R,D,E,C$ are now $1,1,3,0,1$. At a normal frame corner there is one changing right angle. At a normal division there are two supplementary changing angles. Thus $E$ is absent from normal boundary points. So is $D$, for it could only be supplemented there by another $D$ by the label sum. That would make $D$ an actual right angle with label three.

A wall side with both endpoints normal must consequently be $LR$ or $LC$. At $L$ there is no supplement $R$ or $C$, by $a+b>\pi$ and $\phi\ne0$ from [the folded-roof geometry](alternating.md#1-two-possibilities-for-the-roof). Thus $a=\pi/2$, whether $L$ is alone or paired with another $L$. Both $R,C$ are now nonright. The other endpoint of that wall side therefore forces $b+\alpha=\pi$. Then $CE$ has direction $\alpha-\pi/2$ and $RD$ direction $\alpha$. The latter is the left normal to $CE$, while $D$ is strictly to the right of the directed line $CE$ by convexity. Hence $\angle RDC$ is obtuse. The two triangles with diagonal $RC$ give

$$
 z^2+h^2=RC^2>h^2+CD^2>h^2+z^2,
$$

where the first equality uses $a=\pi/2$ and the last inequality uses $CD>z$. This proves that no wall segment has both ends normal.

Finally (1) leaves at most four excess units. Since all excesses are even, there are at most two abnormal boundary points. The cycle of wall segments has at least four vertices, and each edge must meet one of these two points. It must therefore have exactly four vertices, the frame corners, with the normal ones opposite. The single target at each normal corner contains both entire adjacent walls. By convexity the two targets contain the two triangles cut off by the diagonal between the other corners, leaving no area for holes. This completes the contact argument. $\square$

[Return to the main statements](README.md)
