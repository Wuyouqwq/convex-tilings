# 8. Equality and the three-tile case

[Contents](README.md) · [Previous — Pentagons](06-pentagons.md) · [Next — The long seam](08-diameter.md)

## 8.1. Three tiles

A pentagon tiling has at least $N$ full-turn triples by Part 3. Each needs three contacting pairs. The common segment of two convex tiles has only two ends, so $3N\le2\binom N2$, impossible for three.

For quadrilaterals, the three pairwise seams are straight and the triple intersection is at most one point. Without an interior triple meeting, two complete chords divide the frame. Otherwise the meeting is a T or a genuine Y. Count the twelve true corners of the tiles. Two chords sharing a wall endpoint yield at most $3+2+2+4=11$. With distinct endpoints, $k$ chord ends at frame corners give $12-k$, hence $k=0$. A T gives $10-k+2$, a Y gives $10-k+3$. Consequently a T has no arm ending at a corner and a Y has exactly one. In the chord and T cases a whole chord cuts off a tile spanning two adjacent corners, a trapezoid. In a Y each central angle is opposite a singly occupied frame corner.

A Y cannot consist of proper trapezoids. Affinely map the frame to the unit square $ABCD$, with one arm from $O$ to $A$, the other two to $E\in BC$ and $G\in CD$. The outer two trapezoids force $AB\parallel EO$ and $OG\parallel DA$, making the middle tile a parallelogram. Cyclic quadrilaterals are also impossible, since the central angles would total $\pi+\angle A<2\pi$. In an oblique frame the three single corners include two distinct supplementary angles, forcing a trapezoid or cyclic quadrilateral. In a rectangle two right positions force the same alternatives. With only one right position, all three central angles equal $120^\circ$. The remaining two positions sum to $150^\circ$, so the split corner uses two equal $45^\circ$ angles. The $105^\circ$ angles at the other two wall endpoints require absent $75^\circ$ supplements.

In the two-chord case the three trapezoids span the same width normal to their common base direction, hence have the same scale. Three signed base differences cannot cancel. In the T case the third arm is parallel to the bases of the whole-chord tile, since otherwise a trapezoid would require the chord parallel to the other wall pair. Normalize the first scale to one. The other two factors $u,v$ sum to one by widths. Their shared base must be of unlike types. Equal types would give $u=v=1/2$, with equal outer lengths but a different middle length, impossible since the separation along the bases between two straight lines varies affinely. For bases $a>b$ the factors are thus $1,a/(a+b),b/(a+b)$ and $R>4$.

For triangles [Part 4](03-triangles.md) gives a half-frame tile. Equality $R=2$ requires two quarters. When the large triangle uses three frame corners, its congruent complement is divided into congruent similar triangles. The two supplementary angles at the division point belong to the same triangle shape, so both are right. The two smaller triangles share a leg and have equal other legs. The half-frame triangle is isosceles right. In the other arrangement all three use a common point on one wall. The adjacent frame corners there are supplementary angles of the same shape, hence right. Equal quarter areas put the point at the midpoint. The central triangle is isosceles and right. Conversely either arrangement with these shares attains equality.

## 8.2. The equality pattern for five or more tiles

Let $m\ge2$, $N=2m+1$ and $L=\sqrt{m^2+1}$. Parts 4–7 gave strict bounds for the exceptional cases. Equality in the odd-count lemma requires $y=m$, no opposite pairs, and $x=L$. The $y$ side has at least $m$ entries and the $x$ side at least $m+1$, exhausting the total. The former concentrates in a single coordinate. The latter has nonnegative counts summing to $m+1$ with squares summing to $m^2+1$, hence $m,1$ by strict convexity. All signs within a coordinate agree. Equality on restoring scales means the first side has scale $L/m$ throughout and the second scale one.

In the three-position exception of Part 2 the two coordinate vectors differ by an odd multiple of $45^\circ$. An axis vector would give equal absolute coordinates on rotation, impossible for $m,1$. Otherwise $AA^*=BB^*$. After constant terms cancel, the phase monomial $z$ of the exceptional small tile relative to the other small tiles satisfies $z+z^{-1}=0$. Thus $z^2=-1$, the free and height exponents agree and the phase difference is a quarter-turn in the recorded group. With reflection symmetry all placements were taken direct, precluding two nonempty sides here.

If a height is occupied by one edge we can retain full torsion in Part 2. With four edges split into height pairs, failure to cancel at a full-torsion frequency would require two equal-length pairs, giving a parallelogram or a reflection symmetry. Thus whenever a height was used we can work with actual phases. In all other cases still requiring a lift, the angles are rational by the full-rank reduction or the discrete pentagon lists.

## 8.3. Recovering odd-order rotations

Let the actual direction group be $\mu_{2Mq}$ with $M$ a power of two and $q$ odd. We have $M\ge2$ since the recorded quarter-turn exists. We first find a unit $k$ modulo $2Mq$ with $F_k=\sum_j\ell_j u_j^k\ne0$. Take $k=1+Mq$. It flips the sign of odd exponents of the generator and fixes even ones. If $F_k=F_1=0$, both parity classes separately close on each tile. Reversal preserves parity and placements only interchange the classes. Both classes occur by generation of the group.

Use affine frame coordinates $X,Y$. Give each directed segment the weight $\Delta X$ if its parity differs from that of the $X$ axis, and zero otherwise. The sum around every tile is zero, so these weights integrate to a vertex potential, constant on the frame. Extend any edge of positive $X$ increment in both directions along paths increasing in lexicographic order $(X,Y)$. At an interior vertex an increasing ray exists, since the incident sectors have angle at most $\pi$ and if no positive $X$ ray exists there must be opposite vertical rays. The same argument works backward. Finiteness forces both ends onto the boundary. Every path weight is nonnegative with total zero, so every nonvertical edge has the parity of the $X$ axis. Interchanging axes gives the corresponding second statement. An edge off both frame axes would force a single parity throughout. Without such an edge all tiles are aligned parallelograms. Both alternatives contradict the assumptions.

Read actual edge directions to power $k$ in (2). After removing common phases within each hand and cancelling the nonzero $F_k$ in the norm equation we get

$$
|U\pm i\xi|^2=(1+m^{-2})|V|^2,
$$

where $U,V$ are sums of $m$ members of $\mu_q$ and $\xi\in\mu_q$. Apply the automorphism fixing $\mu_q$ and reversing $i$, which exists by coprimality. Subtracting and adding give $U/\xi$ real and

$$
|V|^2/m^2=|U|^2+1-|V|^2.
$$

Thus the left side is a nonzero algebraic integer and all its conjugates are in $(0,1]$. Its norm is a positive integer, forcing them all to be one. Both sums have modulus $m$, so all roots within either sum agree. Also $U=m\xi$ since $-1\notin\mu_q$. The power $k$ is invertible and preserves quarter-turn differences up to sign. There are exactly the following actual placements up to translation.

| Placement | Linear factor | Count |
|---|---:|---:|
| $P$ | $1$ | $m$ |
| $JP$ | $1$ | $1$ |
| $B$ | $L/m$ | $m$ |

Here $J$ is a quarter-turn of either sign and $B$ has opposite orientation to $P$.

## 8.4. Supports of the actual edges

Subtract opposite parallel lengths along every axis. Let $f,g$ denote the signed net lists for unit copies of $P,B$. Actual boundary cancellation gives

$$
mf+Jf+Lg=0. \tag{1}
$$

If $f$ has $p$ pairs of perpendicular axes and $s$ axes without perpendicular partners, $mf+Jf$ occupies at least $p+2s$ axes, whereas $g$ uses $2p+s$. Thus $s\le p$.

**No parallel sides.** From each perpendicular pair choose an axis with larger or equal length $x$, oriented so the coefficient for $P$ is $x>0$. Write $y$ for the $JP$ coefficient there. In a tie choose $y=x$, possible since the other ratio is $-x/y$. Each large tile contributes $-x-y/m$. Group all internal edges on each support line and also group each pair of opposite walls. A nonempty group missing $JP$ with $a$ copies of $P$ and $b$ large copies must satisfy

$$
a-b=by/(mx),\qquad 1\le a,b\le m.
$$

For $|y|<x$ the right side is nonzero and smaller than one in absolute value. For $y=x$ it requires $b=m,a=m+1$. Thus all $P$ edges of the chosen type are in the one group containing $JP$. They are on a single line even for opposite walls because all point the same way.

Four or five axes give at least two perpendicular pairs. Two nonparallel support lines determine the translation of each identically oriented $P$, making the $m$ copies coincide. Three axes give one perpendicular pair and a singleton. Exactly one axis of the pair must cancel, necessarily the shorter one. That axis has only $P,JP$ edges, again forcing a single group, and the longer already gave one. The same contradiction follows.

**A proper trapezoid.** Combine the bases to their difference. The three net edges must form a right triangle as above, with leg ratio $1:m$ by cancellation. Write $u$ for the cancelled unit direction, $v=Ju$, $w=(-u-mv)/L$, $z=Jw=(mu-v)/L$. After rescaling, the net records in this order are

$$
P=(1,m,L,0),\quad JP=(-m,1,0,L),\quad
(L/m)B=(0,-L^2/m,-L,-L/m).
$$

The three distinct lengths identify the base difference. If it lies on $v$ or $w$ for $P$, the bases of $JP$ lie on $u$ or $z$ respectively. One of them is the sole edge of its sign on the axis, so the two bases must belong to the same group, necessarily opposite frame walls. Their separation is $1$ or $m/L$, but $P$ has span at least $m$ or $L$ in that direction.

For bases along $u$, write the vertices in $(u,v)$ coordinates as $(0,0),(1+x,0),(1+x,m),(1,m)$ with $x>0$. On $w$ only $P$ and the large tiles have edges, the latter with two right ends. They cannot face on opposite walls. One wall would force a rectangle while the other has an obtuse endpoint. Take the highest end of a maximal connected internal seam along $w$, retaining even common breakpoints inside it. Here $P$ supplies an obtuse corner and a large tile a right one, so the point is interior. The large tile's $-w$ edge is followed by $-z$ by convexity and its bases on $z$. The remaining sector from $u$ to $-z$ is smaller than a straight angle. The next edge leaving along positive $u$ must be a long base of another $P$ by the list. Its other incident edge continues the seam along $-w$, contradicting maximality.

**Pentagons with parallel sides.** In family C outside Q6 and Q8 the orders $abcde,abced$ have no adjacent supplementary angles. Neither does Q12 by its exponents. Two parallel nonadjacent sides of a pentagon would have a single intervening edge on one arc, giving supplementary ends.

* In A the equal-obtuse case was handled by the three-position argument. Otherwise the tile is a rectangle with a corner cut off. The small copies have paired sides on axes $U,V$ and two perpendicular cut directions between the two placements. The large copies have paired axes $U',V'$. An axis supporting paired edges on which all other single edges have one sign must be a frame axis. Choose an outermost paired edge of that sign. A tile beyond it would have to be paired and have a farther edge. If there are no singles either sign works. This applies to all four named axes, so the pairs coincide. A single cut direction of the large copies cannot then cancel both small cut directions.
* In B the edge directions are $0^\circ,120^\circ,180^\circ,360^\circ-u,240^\circ$ with $120^\circ<u<180^\circ$. Horizontal closure makes the first edge longer than the third. The resulting four net axes include three mutually spaced by $60^\circ$ modulo a straight angle, so at most one perpendicular pair is possible, contrary to $s\le p$.
* In Q6 a rectangle requires four distinct right-angle sectors occupied by the unique right corner of a tile. Three placements cannot provide them. An oblique frame has two acute $60^\circ$ corners occupied by the unique acute position $A$. The sectors differ by a half-turn, impossible in one hand among the three placements. Reflection exchanges the two neighbors, so the axes of $AB$ differ by $60^\circ$, where $B$ is the right corner. The two hands have disjoint right-angle axis pairs. For the large acute-corner tile the $B$ end cannot reach the obtuse frame corner since it would leave $30^\circ$. Inside the wall it needs another $B$. The other hand has the wrong axes and the same hand has only identical orientations, which would overlap.

All cases with $m\ge2$ are excluded. Together with Section 8.1 this proves the equality statement of Theorem 2.
