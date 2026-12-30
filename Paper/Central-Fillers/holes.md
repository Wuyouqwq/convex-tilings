# Centrally symmetric holes inside a rectangle

[Main statements](README.md) · [Hexagons](hexagonal-targets.md) · [Pentagons](pentagon-classes.md) · [Two holes in contact](touching.md)

Throughout this part a *hole* is one of the centrally symmetric convex fillers, put back in place when we count angles. The complement of the holes is tiled by an odd number $N$ of congruent convex targets. These are all the pieces. We retain the conventions on reflections and contacts in the [introduction](README.md).

**Theorem D.** Suppose that there are at most six holes. If each has positive distance from the frame boundary and any two have positive distance from one another, the tiling is rigid.

**Theorem E.** Suppose that there are two holes, each at positive distance from the frame boundary. The tiling is rigid even if the holes meet at a point or along a segment.

We give the common reductions first. For D the two remaining cases are [hexagonal targets](hexagonal-targets.md) and [pentagonal targets](pentagon-classes.md). For E only pentagons remain. The [last part](touching.md) handles their two cyclic orders without using the hypothesis of separation between the holes.

## 1. Direction labels and the sides on a wall

Measure angles in right angles unless degrees or radians are indicated. Write $B=\mathbb Z_{(2)}$ for the rationals with odd denominator. The **label** of a directed side is its direction modulo $4B$, the **axis class** its direction modulo $2B$. The opposite label is obtained by adding two. Ordinary [balance](denominators.md#2-two-entries-in-a-direction-label) says that the total lengths at opposite labels are equal on a single target. In particular every axis class occurs on at least two sides. We shall also use the following refinement.

**Balance by length.** If every inner segment matches two whole sides and opposite frame walls have the same multiset of side lengths, the numbers of sides at opposite labels agree separately for each length on the prototile.

Indeed use the indicator of the specified length in place of length in the table of the balance lemma. All the cancellations hold, including those on the holes. More generally it suffices that the sum of the signed tables for whole sides over all targets vanish separately for each length. In particular this remains true if some sides are cut for matching and the changes to the signed tables cancel in pairs across the whole tiling.

Assume from now on that the tiling is nonrigid. The [lower bound on the number of sides](denominators.md) gives $n\ge5$ for the target. At least two axis classes occur. With a single class every target interior angle would be zero modulo $2B$, whereas target angles alone must fill a frame corner.

Call a side **good** if its two ends are nonobtuse. Every wall contains a good side. In a subdivision into $u$ whole sides there could otherwise be at least $u$ obtuse ends, with room for at most one at each of $u-1$ interior division points and none at frame corners.

Every other boundary tangent has nonpositive dot product with the oriented tangent of a good side. Indeed the exterior turns at both its ends are at least a right angle. Two distinct good sides must be adjacent, since four nonobtuse angles would exhaust a full turn. Let their unit tangents be $e,f$ and their lengths $a,b$. Every other side vector has the form $-xe-yf$ with $x,y\ge0$. To see this, solve for its two coefficients using the two nonpositive dot products and $-1<e\cdot f\le0$. Closure gives $\sum x=a,\ \sum y=b$. The remaining sides have total length strictly less than $a+b$, since at least one of their three or more distinct directions has both coefficients nonzero. Unless the good sides have opposite labels, balance requires at least $a+b$ from the remaining sides. Thus **all good sides belong to the same axis class**, and two of them cannot be perpendicular.

## 2. Counting genuine corners

At each junction delete straight sectors. Write $b_v$ for the number of remaining angles and $m_v$ for their sum. We count only junctions with genuine corners. For $m_v=1,2,4$ the respective minima for $b_v$ are $1,2,3$. If the $k$ holes have $p_j$ sides, put $P=\sum_j p_j$. Summing first by pieces gives

$$
 E=\sum_v(4b_v-3m_v)=(12-2n)N+\sum_{j=1}^k(12-2p_j).
 \tag{1}
$$

All contributions are nonnegative. A T-junction costs at least two, and an interior meeting of four genuine angles with no straight sector costs four. Let $f$ count frame corners shared by several targets, and $s$ the interior division points on the four walls. Then

$$
 E\ge4+4f+2s.
 \tag{2}
$$

We record a restriction on a frame corner occupied by a single target. At most three target angles are nonobtuse. If there are three, the exterior turns at all the other corners sum to the sum of the three interior angles minus a straight angle. This is at most the smallest of the three. There are at least two other corners, so the turn at each of these is strictly less than the smallest target angle. None of their obtuse angles can occur on a wall, as the remaining gap there could not be filled. In particular a single right angle at a frame corner would have both neighbors nonobtuse, giving perpendicular good sides. This is impossible. The same contradiction occurs if there is no acute angle, since an obtuse angle on the wall must be supplemented.

Consequently, whenever a frame corner is occupied by a single target, the only nonobtuse corners of the prototile are one right angle $R$ and one acute angle $\alpha$. They are adjacent by existence of a good side. A wall between two such single-target corners must have a division point, since a target has only one $R$. Hence $s\ge4-2f$. When all four corners are shared, (2) gives $E\ge20$. In every case

$$
 E\ge12. \tag{3}
$$

For two holes of any mutual contact type, (1) gives $E\le8$ if $n\ge6$, since $p_j\ge4$. Theorem E thus reduces to pentagons.

For Theorem D use strict separation. Each genuine hole corner at a complete meeting needs at least two target corners there. In the presence of a straight sector it needs at least one target corner and the junction costs at least two. No such charges overlap. Thus

$$
 2P\le nN+E/2.
$$

Substitution from (1), or the identity $2P=2\sum_j(12-2p_j)+6\sum_j(p_j-4)$, gives

$$
 (3n-24)N+\tfrac32 E+6\sum_j(p_j-4)\le0.
 \tag{4}
$$

This implies $n\le7$. For $n=7$ it gives $N\ge E/2\ge6$, while $k\le6$ in (1) gives $E\le24-2N$, hence $N\le6$. This contradicts oddness.

## 3. Extending angle assignments across separated holes

The following lemma is useful even with arbitrarily many strictly separated holes. Here the angle assignments are **interior** angles. The corresponding exterior turn is two minus the assigned number.

**Half-boundary lemma.** Let $F$ be an additive map from a group containing the angle readings and $1$ into $\mathbb R/4\mathbb Z$, with $F(2)=2$. Suppose there are representatives $a_j$ of the images of the genuine target angles $\theta_j$, in cyclic order, such that

$$
 a_j>0,\qquad \sum_j a_j\le 2n-4,\qquad a_j+a_{j+1}\ge2 .
 \tag{5}
$$

They extend to a solution of the [angle equations](denominators.md#1-the-equations-and-a-correction-on-each-side). If all $a_j$ are dyadic rationals, the tiling is rigid.

**Proof.** Give all straight sectors the value two. At a junction let $T$ and $S$ be the sums of the actual and assigned target angles, respectively, including straight sectors. Summation over targets gives $\sum_v(S_v-T_v)\le0$. Away from the holes we have $S>0$ and $S\equiv F(T)\pmod4$. Here $T$ is four, two or one. Since $F(1)$ is one or three, $S\ge T$.

On a hole mark its genuine vertices and all points on its open sides where the adjacent target changes. Call them nodes. At any consecutive string of nodes, including the empty string, we have

$$
 \sum (S-2)>-2.
 \tag{6}
$$

For a string of $h\ge2$ nodes each of the $h-1$ intervals has one supporting target. The two end contributions from that target sum to at least two by (5) or by the presence of a straight sector. The supporting targets at a change are different, also at a hole vertex, since two convex pieces can meet only in a line. Thus no angle at an intermediate node has been counted twice. At each end of the string one further positive target contribution remains. The case of one node follows from positivity.

Take antipodal points $U,V$ on the boundary of the hole. Count nodes on the half-boundary $[U,V)$ in positive order. The actual value $T-2$ is the exterior turn of the hole, zero at an open-side node, since no other hole and no wall is present. Hence

$$
 \sum_{[U,V)}(T-2)=2,\qquad
 \sum_{[U,V)}(S-2)\equiv 2\pmod4 .
$$

By (6) the second sum is at least two. The other half gives the same bound. Thus the sum of $S-T$ on each hole is nonnegative. Equality is forced everywhere in the global sum, including in both halves of every cut and at each junction off the holes.

Starting a cut at a node and removing that node from the string gives $S-2<4$ there by (6). On an open side we therefore have $S=2$ by its residue and positivity. Moving both ends of a cut just past opposite genuine vertices shows that the two values of $S$ agree. Assign $4-S$ to each genuine hole corner. Opposite values coincide and the exterior turns on each half sum to two. All piece and junction equations now hold. No positivity of the new hole angles is required. Dyadic data give a dyadic solution, so [Theorem B](README.md) gives rigidity. $\square$

## 4. A consequence for runs of equal labels

On the target merge maximal cyclic runs of consecutive sides with the same directed label. The four-run list

$$
 A,\ B',\ A+2,\ B'+2
 \tag{7}
$$

with distinct axis classes for $A,B'$ is impossible in a nonrigid strictly separated tiling.

Here is a detail about passage to dyadic angles. In the finite-dimensional rational span of the readings and directions in question take a basis beginning with $1$. Map $1$ to itself and successive other basis vectors to $2^{-M_i}$ with rapidly increasing $M_i$. Include in a finite test list all differences of directions, also after subtracting two. For each nonrational difference, the last nonzero term can be made to have strictly smaller 2-adic valuation than all preceding terms and valuation less than zero. Hence it cannot belong to $4B$ after the map. Rational differences are unchanged. Multiply the resulting values by a common odd multiple of the odd parts of all denominators in the list and the angle data. Reducing modulo four now gives the required additive map on the group generated by the data. It preserves equality of labels and opposition, and its finite list of images has dyadic representatives. In particular $F(2)=2$.

Negate this map if necessary so that the step from $A$ to $B'$ has representative $u\in(0,2)$. The four turns between runs then alternate between $u$ and $2-u$. Give all turns inside a run the value zero. The corresponding interior angles satisfy (5) and are dyadic. The half-boundary lemma proves the assertion. We shall also use (5) directly for one exceptional six-term list.

[Continue with hexagonal targets](hexagonal-targets.md) · [Go to pentagonal targets](pentagon-classes.md)
