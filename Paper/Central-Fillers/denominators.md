# Directions, the least denominator and two sweeps

[The statements](README.md) · [Construction in a square](construction.md) · [The angle bound](scan.md)

We prove the necessity of the restrictions in Theorems A and B. The common step is to pair lengths on the target before we know which of its sides, if any, are parallel.

## 1. The equations and a correction on each side

A right angle is the unit. The direction of a directed segment is in $\mathbb R/4\mathbb Z$. We traverse each piece counterclockwise. Let $\alpha$ be the list of genuine exterior turns, one entry for every occurrence of a corner. Write $x$ for the corresponding formal turns. A straight subdivision has turn zero throughout.

Use the following system $Ax=b$.

* The turns on each piece sum to four.
* Corresponding target turns are equal. On a filler with $2r$ sides, turns $r$ positions apart are equal, and each run of $r$ turns has sum two.
* At a junction, omit straight sectors of pieces. If $j$ genuine interior angles remain and their sum is $m$, their $j$ formal exterior turns sum to $2j-m$. Here $m$ is one at a frame corner, two at an open wall or an interior T-junction, and four at an ordinary interior vertex.

The entries of $A,b$ are integers. The actual turns solve the system, so rational elimination gives a rational solution. The possible integer multipliers $k$ for which $Aw=kb$ has an integral solution $w$ form a nonzero subgroup of $\mathbb Z$. Its positive generator

$$
d=\min\{k>0:Aw=kb\ \text{for some integral }w\}
$$

divides every available common denominator. The equations may admit solutions with zero or negative entries.

**Correction lemma.** For every real solution $x$, each undirected elementary segment $e$ can be assigned a real number $D_e$, zero on the frame and constant along any whole side. In counterclockwise traversal the change in $D$ at a corner is $x-\alpha$ at that corner. Opposite sides of each filler have equal $D$.

**Proof.** Inside each piece join the midpoints of successive elementary segments by arcs forming a simple cycle. This includes pairs separated by straight subdivisions. Give each counterclockwise arc increment $x-\alpha$, zero at a subdivision, and give its reverse the negative increment. The bounded faces of the resulting graph surround individual pieces or interior junctions. Each bounding sum is zero by the equations. The graph is connected, as one sees by crossing seams transversely along paths avoiding the vertices. Every closed walk has sum zero by cancellation over enclosed faces and decomposition at repeated vertices. Integrate from a frame midpoint. The junction equations at the boundary make successive frame values equal. We may therefore take them all to be zero. The half-list condition gives zero net change between opposite filler sides. $\square$

## 2. Two entries in a direction label

Let

$$
B=\mathbb Z_{(2)}=\{a/b:a,b\in\mathbb Z,\ b\text{ odd}\},
\qquad [t]=t+4B.
$$

The directed label of a segment with actual direction $\theta$ is

$$
([\theta],D_e)\in (\mathbb R/4B)\times\mathbb R .
$$

Its opposite label differs by $(2,0)$. Forgetting the sense of a direction in the first coordinate gives an **axis class** $t+2B$. Axis classes will be used again in the other proofs.

**Balance lemma.** In every target, the total lengths at any label and its opposite agree, for every fixed real solution $x$.

**Proof.** Put the length at a label minus the length at its opposite into a finitely supported table. When we sum the tables, shared segments cancel and the frame contributes zero. Each filler table vanishes by the correction lemma and equality of opposite lengths.

The target tables are translates of one table $f$ or translates of its image under negation. Indeed, consecutive differences of both entries are prescribed at corresponding corners. Reflection reverses the cyclic order and negates the differences when read in the original order. A half-turn due to reversing traversal can be included in the translation. The resulting relation has the form

$$
\sum_{i=1}^N U_{g_i}f=0,\qquad
g_i(z)=a_i+\epsilon_i z,\quad
\epsilon_i\in\{1,-1\},\quad U_g f=f\circ g^{-1}.
$$

Here $N$ is odd. We recall the [opposite-label argument](../Odd-Congruent-Tilings/odd-rigidity.md#opposite-labels). Multiplication by an odd integer is injective on the label group, since $kt\in4B$ with $k$ odd implies $t\in4B$. If $f\ne0$, the equations on its finite support are a finite integral homogeneous system with a nonzero real solution. Take a primitive integral solution by elimination and scaling, and reduce modulo two to get a nonzero table $u$.

Apply $\sum_i U_{g_i^{-1}}$ to the reduced relation. The terms with opposite signs cancel in pairs because each relative map $z\mapsto a-z$ is its own inverse. There remain an odd number of translations. These commute, so repeated squaring gives

$$
\sum_\nu T_{2^k b_\nu}u=0\qquad(k\ge0),
$$

where $T_b$ translates by $b$. For two translations, the successive doubles of their difference either eventually vanish or never repeat. Indeed, equality at two distinct stages permits cancellation of an odd factor. Once $k$ is large, all nonzero differences of these doubled translations avoid the finite difference set of the support. Thus copies either coincide or have disjoint supports. An odd number cannot cancel modulo two. $\square$

Taking $x=\alpha$ gives **ordinary balance** in the first entry alone. In particular, each axis class represented on a target contains at least two whole sides. The real correction lets us say much more.

**Denominator lemma.** Write $d=2^s n$, $n$ odd. Modulo $360^\circ/n$, the total target side length in each direction class equals that in the opposite direction class. The same conclusion holds with $n$ the odd part of $q$ if only the target angles are multiples of $90^\circ/q$.

**Proof.** Take $x=w/d$ in the balance lemma. Split each side into lengths paired with lengths of the opposite label. Between two paired sides, let $t$ be the sum of the genuine exterior turns in the positive traversal. Their corrections agree, so the formal sum equals $t$. Consequently

$$
t\in 2+4B,\qquad t\in d^{-1}\mathbb Z.
$$

Writing $t-2=4a/b$ in lowest terms with $b$ odd shows that $b\mid n$. Hence

$$
t\in 2+\frac4n\mathbb Z. \tag{1}
$$

If the target alone is on the prescribed grid, take $x=\alpha$. Then $t\in q^{-1}\mathbb Z$ on the target directly. No restriction on any filler angle is needed. $\square$

## 3. Residual sides and the first target in a sweep

Subtract the shorter length from both members of each actual antiparallel pair on a target. Keep only the positive remainders, with their original directions. Call them *residual sides*. This is a calculation on the boundary vectors. The tiling stays in place. The residual vectors sum to zero, have no antiparallel pair and still balance opposite classes in (1).

If there are no residual sides, the target is centrally symmetric. Indeed, its cyclically ordered vectors form two opposite lists of equal corresponding lengths. Whenever every piece is centrally symmetric, the tiling is rigid. For any direction oblique to the frame choose an outermost side in that direction, using one normal to order its parallel lines. A piece across a positive subsegment on the outer side has an opposite parallel side farther out, a contradiction. Thus all sides are frame-parallel, and convexity gives rectangles.

Suppose there are residual sides. Choose a unit vector $u$ perpendicular to no side. Use $u$ as a horizontal axis and its positive quarter-turn as vertical. Order any two pieces with overlapping open horizontal projections by which lies above the other, the upper one first. The order cannot switch within the common projection, by convexity and disjoint interiors. There is no directed cycle. Three pairwise intersecting open intervals have a common point. In a longer shortest cycle, an interval with least right endpoint has two neighbors overlapping just to the left of that endpoint. The comparison between the neighbors gives a shorter cycle. A total order respecting all comparisons therefore exists.

Take the first target in this order. Call its sides with negative scalar product against $u$ *incoming* and the others *outgoing*, using counterclockwise boundary vectors. Every incoming side is parallel to a wall of the original frame. In fact its neighbor above, on any positive inner contact, must be an earlier filler. Passing to that filler's opposite side preserves the direction of the line and allows us to continue to an earlier piece. This finite process ends at the frame. Partial side contacts cause no problem, since we may choose a fresh positive subsegment each time. This assertion also holds for incoming residual sides, of which there is at least one by vector closure.

We now use two choices of $u$. The finite set of directions lets us choose each sufficiently close to the stated limit and still avoid perpendicularities.

* Take $u$ tending to north from the first quadrant. The only possible incoming directions are west and south. All oblique residual sides point upwards. There must be a south side, since otherwise vertical closure and the absence of antiparallel sides would be impossible. The other residual directions lie in the closed upper semicircle. **Two consecutive gaps in the cyclic list of residual directions are therefore at least $90^\circ$ each.** This property is invariant under rotation and reflection, so it holds on every target.
* Take $u$ close to northeast. The first target may be different. Its incoming residual sides point west or south. All outgoing residual directions lie in $[-45^\circ,135^\circ]$. Their span is strictly less than $180^\circ$, since its two endpoints are antiparallel.

## 4. The last projection for odd parts up to seven

Assume $n\in\{1,3,5,7\}$. We first arrange that the outgoing directions in the second sweep are all in $[0^\circ,135^\circ]$.

When both incoming directions occur, suppose the smallest outgoing angle is negative and the largest exceeds $90^\circ$. The two gaps from the outgoing list to its neighboring incoming sides are then both smaller than $90^\circ$. The outgoing list itself spans less than $180^\circ$. This leaves no place for the two consecutive large gaps. If necessary interchange the two axes, reflecting the list by $\theta\mapsto90^\circ-\theta$, to get the claimed interval.

With one incoming direction we may take it to be south. Suppose the smallest outgoing angle is negative. Horizontal closure forces the largest angle $M$ to exceed $90^\circ$. The gap from south to the smallest angle is less than $90^\circ$. As the outgoing span is less than $180^\circ$, the two consecutive large gaps must meet at $M$. All other outgoing directions therefore lie in

$$
[-45^\circ,M-90^\circ]\subseteq[-45^\circ,45^\circ].
$$

Their horizontal components per unit length are at least $1/\sqrt2$, while $|\cos M|\le1/\sqrt2$. Horizontal closure makes the $M$ side longer than the sum of all other outgoing sides. Equality would require $M=135^\circ$ and a $-45^\circ$ side, an antiparallel pair. By opposite-class balance some of the $M$ length must be paired with south. This is impossible because

$$
0<M-90^\circ\le45^\circ<360^\circ/n.
$$

We have obtained the claimed interval in every case. Make a true projection on direction $\psi=52^\circ$ for $n=1,5,7$ and $\psi=61^\circ$ for $n=3$. Also give every direction a formal projection per unit length. In the east and north classes modulo $360^\circ/n$ use the true projections of east and north, in their opposite classes use the negatives, and in all other classes use zero. These four classes are distinct since $n$ is odd. Both weighted projection sums vanish, the first by closure and the second by (1). The two projections agree on the incoming sides.

All true outgoing projections are positive. In the interval under consideration the relevant extremes in degrees are

$$
\begin{array}{c|rrrr}
n&1&3&5&7\\ \hline
\text{largest angle in the east class}&0&120&72&720/7\\
\text{smallest angle in the north class}&90&90&18&90-360/7 .
\end{array}
$$

The largest north-class angle is always $90^\circ$. Every east-class angle is less than $2\psi$ and every north-class angle exceeds $2\psi-90^\circ$. Thus the true projection is at least the formal one on each outgoing side, with equality only for true east and north. Equality of the sums forces every outgoing side to be east or north. This contradicts closure without an antiparallel pair.

There can be no residual sides. The tiling is rigid and the constant turn one gives $d=1$. This proves the rigidity part of Theorem A, and excludes every denominator of odd part at most seven except one in Theorem B.

## 5. Why four sides cannot give a counterexample

Here ordinary balance suffices, with no restriction on the denominator. We give the argument also for later use.

If all target sides belong to one axis class in $\mathbb R/2B$, the same is true separately on each copy, possibly in different classes. Choose the class of one particular copy. Retain the actual vectors of the elementary segments of that class throughout the tiling and give all others vector zero. Every target is kept in full or erased, and each filler keeps entire pairs of opposite sides. Thus each boundary walk closes. By summing around enclosed faces, the vectors integrate to single-valued coordinates on the tiling graph. The signed areas in these coordinates add to the signed area of the new boundary, by seam cancellation in the shoelace formula.

The frame retains at most one of its two axes since $1\notin2B$. Its signed area is zero. Every retained target contributes its original positive area. The selected vectors on a filler occur in their true cyclic order and in opposite pairs, so they bound a convex polygon or retrace a line, with nonnegative signed area. This contradicts the presence of the chosen target.

Hence there are at least two axis classes. Ordinary balance requires two sides in each. With at most four sides, there are exactly two classes of two sides each. Within a pair the lengths are equal and the directed angles differ by $2+4t$ with $t\in B$. If the vector sum of a pair is nonzero its direction modulo a half-turn is the average of the two angles. Its axis class is therefore the original class plus one. The two different classes remain different after this shift, so two nonzero sums cannot cancel. Both pairs are actually antiparallel, and all the pieces are centrally symmetric. This gives rigidity as in §3. $\square$

The [square construction](construction.md) realizes all the remaining denominators with five-sided targets.
