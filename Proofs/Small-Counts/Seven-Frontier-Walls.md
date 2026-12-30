# Entire walls in the seven-copy problem

[Common reduction and direction tests](Seven-Frontier.md) · [Axes and labels](Seven-Frontier-Labels.md)

We start from the four lists in the [angle reduction](Seven-Angles.md). An **entire wall** is one supplied by a single genuine edge. We first eliminate the three- and five-angle lists. For the four-angle list we show that even one entire wall would force two, with five oblique unit segments satisfying strong intersection constraints. Their elimination will be completed in [Axes and labels](Seven-Frontier-Labels.md).

Write $r=\sqrt3/2$. A line is in a **grid direction** when its angle with the horizontal is a multiple of $30^\circ$. A grid placement has rotation angle, or reflection phase in the complex notation of the [moment test](Seven-Frontier.md), in the same grid. As before, $h$ counts entire walls.

## 1. Unit segments in the square

We will use three elementary geometric facts.

**Perpendicular segments.** Two perpendicular oblique unit segments inside the unit square meet in the relative interiors of both. Write the absolute coordinates of the direction of the first as $c,s>0$, with $c^2+s^2=1$. In coordinates centered at the square center its midpoint lies within $(1-c)/2$ of the vertical midline and $(1-s)/2$ of the horizontal midline. Interchange $c,s$ for the other segment. The difference of their midpoints has projection of absolute value at most

$$
\frac{(c+s)(2-c-s)}2<\frac12
$$

onto either direction. These two projections give the distances along the segments to the intersection of the lines. Genuine edges of tiles cannot cross in this manner, even on the same tile.

**A second possible wall edge.** Place a tile $P$ along the bottom wall with base $AB$ directed from $(0,0)$ to $(1,0)$. No other unit edge of $P$ is axis parallel. A vertical one would give opposite square corners, and a second horizontal one would complete a rectangle by connected wall contact. A simple polygon containing the resulting rectangular boundary, with all four sides on its own boundary, would be that rectangle.

A unit segment of a tile spanning horizontally from wall to wall is a supporting edge. The tile interior is connected, cannot cross the segment and cannot go around its ends. Moreover the tile projects along the segment into the interval between its endpoints. These two properties still hold when that edge is pulled back to $P$. After a possible left-right reflection, write a different such edge as $(x,y)+t(c,s)$ for $0\le t\le1$, with $c,s>0$. The projection of $A$ onto its direction requires $cx+sy\le0$. Hence $x=y=0$. The two edges share an acute endpoint. The same argument applies to the preimage of any entire wall, in any direction.

**Corners and sources.** A prototype vertex placed at a corner of a rectangular band uses at least a right angle of the exterior turning of the convex hull. There are at most three such sources for a nonrectangle whenever the bands in question are themselves tiled rectangles. Indeed, the [connected contact argument](Foundations.md) applies on each side of each band. Four sources force a rectangular hull, and placing each source at its corner fills both adjacent hull sides by connected contact. This argument also works when the four putative sources come from different bands of the same dissection.

## 2. Three or five uncancelled angles

For each of these lists the earlier reduction gives $h=2$ and $E=k+t-4+h=3$. Every interior unit edge is matched to a whole unit edge on the other side. A cut unit edge would use a fixed term in its subdivision row, as would an uncut one contained strictly in a longer opposite edge, contradicting $E-\nu\ge3$.

### Adjacent walls

Suppose the two walls are bottom and left, meeting at $O$. If the same prototype edge supplies both, the standard projection interchanges axes between those copies. The weights of the two adjacent walls cannot cancel, contrary to whole matching and the [weight relation](Seven-Frontier.md).

Otherwise the two prototype edges share an acute endpoint by Section 1. The angle there is visible in a wall placement, hence is $30^\circ$ or $60^\circ$. Each wall tile has a second unit edge directed into the square. If the shared endpoint is at $O$ in exactly one of the two placements, the two inward segments are perpendicular and cross. If it is at $O$ in neither, the two inward segments start at $(1,0),(0,1)$ with directions $(-c,s),(s,-c)$, where $\{c,s\}=\{r,1/2\}$. They meet at parameter $1/(c+s)$ on both.

If both shared endpoints are at $O$, the angle must be $30^\circ$ to fit twice in a corner. The inward segments run from $O$ to

$$
e_1=(r,1/2),\qquad e_2=(1/2,r).
$$

The two original edges have already used three distinct corner sources. At the opposite corner $(1,1)$ take a tile supplying a positive part of one wall there. It cannot use the shared source, since both arms at that source are unit edges and this would supply another entire wall. At either other source one arm has length one. It cannot run along a wall, so its visible direction into the square is $-e_1$ or $-e_2$. The identity

$$
(1,1)=(\sqrt3-1)(e_1+e_2)
$$

gives a crossing with the other segment out of $O$.

### Opposite walls force a second unit edge

Let the walls be bottom and top, and retain $P,AB$ from Section 1. Repeat the layer closure argument of [the direction lemma](Seven-Frontier.md) **using only unit edges**, each of length one. It applies because the interior unit edges are matched whole and the two exterior unit edges cancel in layer zero. The base contributes $+1$ in that layer. There must be a term $-1$, with $j=2,6$ or $10$ modulo twelve. The value six would require a second horizontal unit edge of $P$. Thus a genuine unit edge $F$ has directed angle $60^\circ$ or $-60^\circ$ in counterclockwise boundary order.

Every horizontal unit edge anywhere in the tiling must come from $AB$. Otherwise its preimage, after the reflection used in Section 1, is $AC_0$ with $C_0=(c,s)$ and inclination $30^\circ$ or $60^\circ$. The entire tile satisfies

$$
cy\le sx,\qquad cx+sy\le1 .
$$

Hence the height is at most $s$, attained only at $C_0$. The height difference $r$ along $F$ forces $s=r$, so $c=1/2$. The other endpoint of $F$ is at height zero and at horizontal distance $1/2$ from $C_0$, hence is $A$ or $B$. The edge $AC_0$ would be traversed from $C_0$ to $A$ since $AB$ starts at $A$. That direction is neither of the allowed directed angles. An edge joining $C_0$ to $B$ would close the boundary into an equilateral triangle of side one, of the wrong area.

The two exterior copies of $AB$ differ by a half turn about the square center or reflection in the horizontal midline. In the reflection case the interior of the bottom tile cannot cross the midline, since an interior point on it would overlap its mirror. The vertical span of $F$ rules this out.

### A forbidden interval of directions

By reflecting the figure if needed, make $F$ rise to the right at $60^\circ$. Its two half-turn copies have midpoints on opposite sides of the vertical midline, possibly on it. A unit segment at $-60^\circ$ has its midpoint, like theirs, in

$$
[1/4,3/4]\times[r/2,1-r/2].
$$

Choose the copy of $F$ on the same side of the midline as that midpoint. The difference of the two midpoints has projection on either unit normal at most

$$
r/4+(1-r)/2<r/2
$$

in absolute value. Dividing by the sine $r$ of the angle between the lines shows that they cross in both interiors. A unit segment at $-30^\circ$ is prohibited by perpendicularity to $F$. A vertical unit edge would meet the interior of an occupied horizontal wall or supply a third entire wall.

Thus in a grid placement the undirected inclinations of $AB,F$ can only be $0^\circ,30^\circ,60^\circ$. They differ by $60^\circ$ as lines, and $F$ cannot be horizontal. Hence the base is horizontal and $F$ is parallel to its original position. Such a placement is direct. Conversely every direct placement is a grid placement by the direction lemma. A horizontal base also forces a grid placement, regardless of handedness.

The interior horizontal bases are matched in opposite directions and the two exterior ones cancel. Hence $U_3=0$ in the notation of the moment test. The odd number of remaining tiles are reflected and off the grid. Their layer shift is nonzero, so we may choose the two-layer projection with an axis interchange. The Gaussian norm table in [Section 3 of the common reduction](Seven-Frontier.md) excludes a zero norm in the direct group. This rules out both opposite walls and completes the exclusion of all three- and five-angle lists.

## 3. One entire wall in the four-angle case

The remaining list is $A,R,R,C$, with $A=60^\circ$, $R=90^\circ$ and $C=120^\circ$. All four corners are single. Assume a bottom wall $AB$ is entire. The arms adjacent to $AB$ are vertical and have positive length. By the second fact of Section 1 there is no other prototype edge capable of spanning a horizontal line. A vertical unit edge is impossible since it would meet the open bottom edge or supply an adjacent entire wall.

**Band lemma.** In the whole square or a full-width horizontal band tiled by at least two copies, assume the corners are single. If the lower wall is entire, so is the upper wall.

Suppose the top corners belong to different tiles. The base of either top tile cannot be vertical. Nor can it be horizontal. A horizontal base would either supply the upper wall or cut off a band containing that tile between its base and the top. In the latter case the tile contains a diagonal of this smaller band. All other tiles in the band would then have to contain a diagonal by equality of diameters. But the two corners at the base are occupied by its right endpoints, and the other top tile has nowhere to put such a diagonal.

Thus both top corners come from sources other than the two ends of $AB$. By the three-source bound they are images of the same source. With equal handedness the two corner placements differ by a quarter turn in direction, forcing a perpendicular crossing of their oblique bases. With opposite handedness they are reflections about the vertical midline. Their interiors stay in their respective half-bands. One has the handedness of the lower tile, so its base has grid inclination by the direction lemma. Its horizontal projection has length at least $1/2$. The two positive perpendicular arms at the ends of this oblique base extend to the same side of it. One strictly increases the horizontal span beyond the projection of the base. This is impossible in a half-band, proving the lemma.

Applied to the square, the lemma gives two entire walls. Their tiles are related by a half turn about the center or reflection in the horizontal midline.

### Excluding an additional horizontal base

Cut along all horizontal unit edges if there is an interior one. Each band has at least two tiles since a singleton would be a rectangle. Its height is therefore at most $5/7$, by area of the other bands. Each band corner is single, since all visible convex sectors are at least $60^\circ$. In a band with an entire edge on one side the opposite side is entire by the band lemma, used in either direction. In particular the outermost bands have such pairs. The number of horizontal bases is even and at least four. Just one or three bases remain oblique.

If the reflection phase is off the grid, all horizontal bases are direct and their third harmonics cancel by pairs. Choose a two-layer projection with axis interchange. The one or three remaining terms cannot give $|\Delta_3|=7$. Three Gaussian units in one group have squared norm $1,5$ or $9$, and splitting them between groups gives absolute difference one or three.

Otherwise use the actual grid exponents in the projection, choosing the layer correction of [Section 3](Seven-Frontier.md) if necessary. Since $5/7<r$, the slanted bases can have inclination only $\pm30^\circ$. There is an axis interchange. The real parts of $U_3,V_3$ agree. Indeed the number of direct lower bases minus direct upper bases equals the number of reflected upper bases minus reflected lower bases, because there are equally many lower and upper bases. The imaginary parts come from one or three terms $\pm\mathrm i$ distributed between the two groups. The absolute difference of their squares can only be one, three or nine, again impossible.

There are consequently **five oblique bases**.


## 4. Five oblique bases and the third harmonic

Write the two exterior placements as a **half-turn pair** or a **mirror pair**. In the first case the direct group contains exponents $0,6$. In the second, the exterior base records are in layer zero, forcing $b_*=0$. Both groups then have an exponent zero. When the reflection phase is on the grid absorb it into the actual exponents.

Suppose the standard projection or one of the two-layer variants has an axis interchange. The norm table gives $|\Delta_3|=7$. By the triple-angle congruence in the [moment test](Seven-Frontier.md), $\Delta_1\ne0$. If $\Delta_2\ne0$ also, the actual placements are all on the grid and $U_4=\overline{V_4}$. The two horizontal terms have real part one at order four. The five oblique terms each have real part $-1/2$, since vertical bases are excluded. Their combined real part $-1/2$ cannot be divided equally between two half-integers. We have proved

$$
\Delta_2=0,\qquad 3\mid\Delta_6 . \tag{1}
$$

### Half-turn pair

The exterior terms cancel at order three. The five remaining Gaussian units must have squared norms differing by seven. A single nonempty group cannot have squared norm seven. For group sizes one and four the norms must be $1,8$, and for two and three they must be $2,9$.

In the latter case one of the two terms is real and the other imaginary. All three terms in the other group agree. Thus in each group the excess of even exponents over odd exponents among the oblique copies is zero modulo three. Restoring the two exterior terms adds two to this excess in the direct group. At order six these excesses are the actual sums, apart from an irrelevant common phase in the reflected group. Their squared difference is nonzero modulo three, contrary to (1).

In the former case the four terms at order three split into two real and two imaginary ones. At order two an even exponent gives a cube root of unity, and an odd one the negative of a cube root. The two sets of underlying roots cannot intersect, since equal underlying roots with opposite signs mean perpendicular bases in the same handedness class. With $\omega=e^{2\pi\mathrm i/3}$ the squared norm of the four-term sum is thus either

$$
|2-2\omega|^2=12
\quad\text{or}\quad
|2-\omega-\omega^2|^2=9.
$$

If the four copies are reflected, the single direct oblique term is a sixth root other than one. Adding the two direct exterior terms gives squared norm at most seven. If the four copies are direct, the underlying root one is excluded for either parity, since it would give a horizontal or vertical base. Thus the two parity classes each use a single root, one $\omega$ and the other $\omega^2$. Adding two to this four-term sum gives a squared norm divisible by four, whereas the reflected singleton has squared norm one. Both cases violate $\Delta_2=0$.

### Mirror pair

An interchange requires at least one odd exponent. Reflection of the entire dissection about the horizontal midline exchanges the two exterior tiles and the handedness classes while preserving the bottom tile as a set in its original position. We may therefore assume that $p\ge3$ of the five oblique bases are direct.

If both parities occur among the five, every oblique slope has the same sign. Otherwise an inclination of $30^\circ$ and one of $-60^\circ$, or the reflected pair, would give a perpendicular crossing. Consequently $|\operatorname{Im}U_2|=pr$. If all five exponents are odd, then $\operatorname{Re}U_2=1+p/2$. In either case $|U_2|^2$ is an integer at least seven. The reflected group has the horizontal term and at most two oblique terms, so $|V_2|^2\le7$. Equality requires two equal oblique terms of odd exponent. This follows by expanding the squared norm, since every oblique term has real part at most $1/2$.

Thus $p=3$. At order three the reflected group has squared norm one or five, from the horizontal term and two imaginary units. For group sizes four and three the norm table now forces the direct squared norm to be eight. Of the three direct oblique bases, two therefore have odd exponent and one even. Both parities occur, so the order-two imaginary parts have the same sign. This gives

$$
|U_2|^2=(3/2)^2+27/4=9 ,
$$

a contradiction.

We conclude that neither the standard projection nor a two-layer variant can have an axis interchange in the presence of an entire wall. In particular $b_*=0$, since otherwise a shift of one layer could force an interchange. All actual exponents are even. Each oblique base has inclination $60^\circ$ or $-60^\circ$.

## 5. The five distinct junctions

We need the following consequence before ruling out projections that preserve the axes.

**Long edges in grid directions.** Under the entire-wall assumption, the base is the only genuine edge of grid direction and length at least one.

In the mirror case the bottom tile lies in the closed lower half of the square. An oblique grid edge of length at least one has vertical span at least $1/2$. It must then touch the bottom, which is impossible in the open base by simplicity and at its endpoints because the two arms there are vertical. A different horizontal or vertical unit edge has already been excluded.

In the half-turn case suppose first that within each handedness class the oblique bases are parallel. At order one the two direct outer terms cancel. Each remaining group consists of a unit direction with signs. Its squared norm has the parity of its size. At orders two and four the exterior direct terms sum to two, and the oblique terms of each group are identical within that group. Adding the two exterior terms changes the squared norm by an even integer, because the cross term is a multiple of $4\cos(jl\pi/6)$ for $j=2,4$ and an oblique direct exponent $l$. This expression is even. At all three orders the two squared norms thus have different parities, contradicting $\Delta_1\Delta_2\Delta_4=0$.

There are therefore two nonparallel oblique bases in the same handedness class. Pulling the coordinate axes back through those two placements gives two pairs of lines in the prototype, together covering all four oblique grid inclinations $\pm30^\circ,\pm60^\circ$. Any further long edge in one of those directions would be horizontal or vertical in one of the placements. A segment longer than one cannot fit, and an axis-parallel unit edge could only be the base. This proves the claim.

**Counting junctions.** Take one of the five interior bases. If no T-junction lies in its relative interior, a single opposite genuine edge covers the whole segment. Pulled back to the prototype it is a grid edge of length at least one since every actual placement is on the grid. Hence the two bases are matched whole.

For each matched pair take its two ends. For each other base take one T-junction in its relative interior. At a matched end the two adjacent right angles occupy a half-plane bounded by an oblique line, so the point is interior to the square. The remaining half-plane contains a straight sector or only convex sectors.

All five chosen points are distinct. A T-junction has only one straight sector, so it cannot be interior to two different unpaired bases. If two matched pairs shared an end, each matched ray would bisect the half-plane occupied by its two right angles. The half-planes would be complementary and the resulting opposite unit rays would exceed the diameter of the square. A base passing through a matched end would have to follow the straight boundary of the two right angles, perpendicular to the matched ray. That too is impossible.

If $m=3$, then $k+t=6$ and $k\ge2$, so at most four of these points can be T-junctions. At least one convex full turn therefore contains two adjacent right angles.

For later use the conclusions under the entire-wall assumption are now as follows.

* There are two opposite entire walls with the same prototype base. The five other bases are oblique and at least one is cut, since the uncut ones pair off.
* The standard projection preserves the axes. All actual placements have grid directions for the base.
* If $m=3$ there is a convex full turn with two adjacent right angles.

The [axis argument](Seven-Frontier-Labels.md) will contradict these conditions, and will also work when the dissection has no entire wall.
