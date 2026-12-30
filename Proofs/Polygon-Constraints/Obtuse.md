# A sharp angle threshold for rectangular tilings

**You Wu**

Tile a rectangle by finitely many convex polygons. Merge collinear successive sides and count genuine corners with multiplicity. There is no similarity requirement.

* If every angle lies in $[90^\circ,135^\circ)$, all tiles are frame-parallel rectangles.
* Allow $135^\circ$ but nothing larger. A nonrectangular tiling needs at least **four** angles of $135^\circ$. Four force just two nonrectangular tiles, both pentagons. **Five are impossible. Six allow arbitrarily many pentagons.**

For comparison, a different threshold occurs when acute corners are permitted.

## Counting acute corners

Let $B$ count nonrectangular tiles, $A$ acute corners and $Y$ interior junctions where three genuine corners fill a full turn. Then

$$
B\le A+Y.
$$

At each junction omit any straight sector. Let $k_v$ remaining corners have sum $m_v$ in right angles. For a tile $P$ let $n_P,a_P$ count its sides and acute angles. By the polygon angle sum,

$$
\sum_P(n_P-4)=\sum_v(m_v-k_v)\le Y .
$$

Only a full turn split three ways contributes positively. A triangle has at least two acute angles, a nonrectangular quadrilateral at least one. Thus $\mathbf1_{P\text{ nonrectangular}}\le a_P+n_P-4$ for every tile, proving the bound.

If every angle is less than $120^\circ$, we have $B\le A$. At $120^\circ$ one can have $A=2$ with $B$ arbitrarily large. Draw a left-to-right zigzag of $Y+1$ segments of alternating slopes $\pm30^\circ$ in a tall rectangle, ending on the vertical walls. From each peak go vertically to the top and from each valley to the bottom. Only the two ends give acute angles, and all $Y+2$ tiles are nonrectangles. Dropping extra verticals from the top to distinct interior points of the first segment adds one to both $A$ and $B$ per cut. For $Y=0$ the slope may instead be arbitrarily small and positive.

## Eight supporting directions

Now assume there are no acute angles. Take the graph of all oblique seams, subdivided at intersections and endpoints. Fix one connected component. At each vertex consider the incident rays of the entire tiling. We shall use two kinds of triple points.

1. A leaf has one oblique and two axial rays. The axial rays form a right angle.
2. A point of the second kind has two oblique rays and one axial ray. Count only the two angles next to the axial ray.

Write $l$ for the number of leaves, and $h,g$ for the numbers of angles of the second kind equal to, or greater than, $135^\circ$, respectively. Then

$$
4l+h+2g\ge8. \tag{1}
$$

Tilt each of the four diagonal directions both ways through a sufficiently small generic angle $\epsilon$. In each of these eight directions maximize projection over the component. Choose $\epsilon$ so that all maxima are unique and all strict comparisons with a diagonal persist. Each vertex can win at most four times, since directions come in opposite pairs.

An oblique seam cannot reach a wall without making an acute angle. At a maximizing vertex, no oblique line runs through, and no axial line can run through either, since each of its half-planes would have to contain a straight sector or two right angles. There must therefore be three rays. At least one is axial, since otherwise all three would point strictly backwards and leave a sector larger than a half-turn. These are precisely the two kinds above.

For the second kind suppose the axial ray goes east. It must point forward. The two oblique rays go northwest and southwest, making angles $p,q$ with east. For a northeast normal at $45^\circ\pm\epsilon$ the northwest ray must point back, requiring $p>135^\circ\pm\epsilon$. Thus an angle below, at or above $135^\circ$ accounts for at most zero, one or two wins, respectively. The southeast normals do the same for $q$. Counting the eight maxima proves (1).

At a leaf the two remaining angles total $270^\circ$, so at least one is $135^\circ$ or larger. If all angles are smaller, (1) is impossible. Thus no oblique seam exists, proving the first assertion.

## Four, five and six

Impose the inclusive bound $135^\circ$. Each leaf now has two angles of $135^\circ$ and a diagonal seam. Write $H$ for the number of critical angles in our component. If $l\le1$, (1) gives $H\ge2l+8-4l\ge6$. If $l\ge3$ the leaves alone give six.

Consider two leaves. Unless the component is a straight segment the leaves cannot account for more than six of the eight maxima. Indeed, their inward rays are diagonal. If the rays agree or are perpendicular, the two sets of possible winning directions have union of size at most six. If the rays are opposite, take the two normals perpendicular to them. Near either normal each leaf can win on only one side of it. If the two leaf projections on the normal differ, only the outer leaf can win there, losing at least one direction near each normal. If they agree and the component leaves their line, some other vertex strictly exceeds both in one of the two normal directions, losing both nearby directions. Two more critical angles are required in either case.

A straight component has no interior junction. A T or crossing on it would have a perpendicular branch, itself oblique. Thus it has exactly two leaves. If there are just four critical angles in the entire tiling, there is exactly one such segment, of slope $\pm1$. This also excludes five.

On each side of the segment the adjacent polygon has two angles of $135^\circ$ and otherwise right angles. The exterior turns force three right angles, so both are pentagons. Up to isometry they are

$$
P=[-a,t]\times[-b,t]\cap\{x+y\le t\},\qquad
Q=[0,t+c]\times[0,t+d]\cap\{x+y\ge t\},
$$

where $a,b,c,d,t>0$. Conversely the smallest bounding rectangle needs just two further rectangles, at upper left and lower right. Any larger enclosing axial rectangle can be completed by rectangular strips. Taking all parameters equal to one gives a $3\times3$ square.

Finally take a left-to-right zigzag of $m\ge2$ segments with alternating signs, the first and last at absolute inclination $45^\circ$ and the others at $30^\circ$. Draw the peak and valley verticals as before. Keep both endpoints interior. At each endpoint draw a horizontal ray outwards to the nearer side wall and a vertical ray opposite in vertical sense to the incident oblique ray. Take a sufficiently large frame.

The two endpoints each give $90^\circ,135^\circ,135^\circ$. At a bend with absolute inclinations $p,q$ the three angles are

$$
90^\circ+p,\quad 90^\circ+q,\quad 180^\circ-p-q.
$$

The two end segments supply exactly two more critical angles in total, even when $m=2$. The two end regions are rectangles and the remaining $m+1$ pieces are pentagons.

[Polygon constraints](README.md) · [Record G0230](../../Results/Topics/G0230.md)
