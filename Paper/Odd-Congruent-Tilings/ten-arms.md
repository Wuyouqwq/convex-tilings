# Ten copies of an equal-arm quadrilateral

[Contents](README.md) · [Orders through forty](ten-tiles.md) · [The general wall and degree bounds](ten-frames.md#3-equal-arms)

**Theorem.** No ten congruent copies of an equal-arm tile $U_{u,v}$ tile a parallelogram. The proof for oblique frames below uses only the angle, degree and wall bounds and two local geometric contradictions. For rectangles we recall the separate dimension theorem. The [finite test](ten-frames.md) is an alternative for both frame types.

Write the vertices as $A,R,B,S$ with angles $\alpha,90^\circ,180^\circ-\alpha,90^\circ$ in that order. The successive lengths are $a,b,1,1$ with $0<b<1<a$ and $a^2+b^2=2$. Put

$$
L=a+b,\qquad P=a+1,\qquad Q=b+1.
$$

Thus $\sqrt2<L<2$ and $Q<L<2<P$. The [sixty-degree argument](ten-frames.md#the-angle-of-sixty-degrees) forces a multiple of four in both kinds of frame at that angle. Take $\alpha\ne60^\circ$.

## Rectangles

By the [dimension theorem for rectangles](opposite-angles.md#dimensions-and-constructions) the two dimensions are multiples of $L$, whereas the tile area is $L^2/4$. This excludes ten.

Here is the role of the external theorem in this step. Periodically repeat the tiled rectangle into the first quadrant. The quadrant theorem of Laczkovich, in the form cited in the dimension proof, says that every square of the fixed grid of step $L$ consists of four tiles. To see directly why no side of the original rectangle can cut the interior of such a square, note that $L$ exceeds every tile length. All four square walls must therefore contain at least two edges. A tile can contribute at most two and must then occupy one corner. Thus all four tiles in the square stand at corners and every wall has two edges. The only two edge lengths summing to $L$ are $a,b$, since $Q<L<2<P$ and $2b<L<2a$. The other edges are along the two unit arms, strictly inclined to both axes. There is no interior axial segment on the tile boundaries. Hence every side of the given rectangle lies along a grid line, proving the claim.

The separate computation for ten rectangles in the [order table](ten-tiles.md#computation-through-forty) needs no quadrant theorem.

## Oblique frames

By the [equal-arm reduction](ten-frames.md#3-equal-arms), all four corners are single, the acute frame angle is $\alpha$, and the product of adjacent wall lengths is $5L$. The ordinary wall junctions pair two right angles or $A,B$. Every wall has an even number of edges. A wall with exactly two edges runs from a frame $A$ to a frame $B$ through a pair of right angles, and has length in

$$
\mathcal H=\{Q,L,2,P\}.
$$

Conversely its length determines which arm is used at each of the two frame corners. At any internal $AB$ junction on a wall the sum of the two edges incident there belongs to this same set.

There are at most fourteen wall edges altogether. Some wall has just two. Two adjacent walls cannot both have two, since then their product would be at most $P^2<(1+\sqrt2)^2<5\sqrt2<5L$. Take a two-edge wall of length $H$. Each adjacent wall has at least four edges. Its opposite wall therefore has either two or four edges.

### The opposite wall cannot have four edges

Such a wall has a middle $AB$ pair and two terminal edges, one from each frame corner. Hence $H$ is a sum of two members of $\mathcal H$. It must exceed two, giving $H=P$. Since $Q+L=P+2b>P$, the only possibility is $P=2Q$. This implies $a=2b+1$, hence $a=7/5$ and $b=1/5$. The other length would be $5L/P=10/3$, impossible since every wall length is a multiple of $1/5$.

### Two opposite walls of two edges each

The same $H$ occurs on both, with the same choice of arms at the respective acute and obtuse ends. At least one of the two remaining walls has four edges. Its frame corners contribute the unused arms with sum $L+2-H$. Its middle $AB$ pair contributes $X\in\mathcal H$. The area condition is

$$
H(L+2-H+X)=5L. \tag{1}
$$

The four values of $H$ now leave just one solution.

* If $H=Q$, the left side is at most $2PQ<5L$ since $Q<L$ and $P<5/2$.
* If $H=L$, the factor $2+X$ is less than five.
* If $H=P$, we need $P(Q+X)=5L$. For $X\le L$ the ratio of the left side to $L$ is at most $P+1+L/2<5$, using $PQ=L+L^2/2$. For $X=P$ and $X=2$ use the parameter $z=(a-b)/(2+a+b)$ of the [degree bound](ten-frames.md#necessity-of-a-quadratic-field-at-an-exceptional-order). We have

$$
P=\frac{2(1+z)}{1+z^2},\quad Q=\frac{2(1-z)}{1+z^2},\quad L=\frac{2(1-z^2)}{1+z^2}.
$$

After canceling the positive factor $1+z$, the two equations respectively give

$$
5z^3-5z^2+5z-1=0,\qquad 5z^3-3z^2+3z-1=0.
$$

Neither cubic has a rational root, by testing $\pm1,\pm1/5$. Both are irreducible, contradicting the degree bound of two.

* If $H=2$, then $X=3L/2>2$, hence $X=P$. Thus $a+3b=2$ and the only solution in range is $a=7/5$, $b=1/5$.

We are left with adjacent wall lengths $2,4$, the two shorter walls having two edges each, and at least one longer wall having four. Scale the whole configuration by five. From now on the tile lengths are $7,1,5,5$ and the frame lengths are $10,20$. The proof will distinguish the two possible orders on one long wall.

## A segment that cannot be filled

We use the following elementary observation in the scaled picture. Suppose a base segment of length two has one side occupied along its length by an already placed edge. At both ends let perpendicular segments extend into the other side, each a real tile edge or a wall bounding the region to be filled. The sector available along the base at either end is then at most a right angle.

A tile filling the other side at the first endpoint must run an edge along the base and cannot go beyond the other endpoint. Its edge must have length one. The obtuse angle $B$ of this edge cannot start at the first endpoint, so it occurs one unit along the base. There the straight passage of the supporting tile leaves just an $A$ beside this $B$. Its arm continuing along the base has length at least five and would cross the perpendicular at the far endpoint. This proves impossibility. The observation is local and places no restrictions on more distant tiles.

## The four corner tiles

Use Cartesian coordinates and the two orthonormal pairs

$$
u=(4/5,-3/5),\qquad v=(3/5,4/5),\qquad
h=(7/25,-24/25),\qquad n=(24/25,7/25).
$$

The four frame corners are $O=(0,0)$, $D=(10,0)$, $O'=D+20v$, $D'=20v$. Take the left wall $OD'$ to be a four-edge wall, exchanging the two long walls by a half-turn if necessary. Put

$$
V=(5,5),\qquad R_D=D+v=V+7u.
$$

The two short walls each consist of $5+5$. The bottom two tiles are forced, as is seen by reading the arms at the single corner angles.

| Tile | $A$ | $R$ | $B$ | $S$ |
| --- | --- | --- | --- | --- |
| Lower left | $O$ | $7v$ | $V$ | $(5,0)$ |
| Lower right | $V$ | $R_D$ | $D$ | $(5,0)$ |

The upper two tiles are their half-turn images about the center of the frame. The left wall starts with seven and ends with one. Its middle pair of lengths totals twelve and must be seven and five. The right wall starts with one and ends with seven. On this wall the number of edges can be four or six.

### Left wall in order 7, 5, 7, 1

The first middle tile starts at its $S=7v$ and runs along the wall to its $B=12v$. Its other unit arm in the original normalization, now of length five, reaches the acute vertex

$$
W=7v+5u=V+4u.
$$

This lies strictly inside $VR_D$. The lower right tile passes straight through $W$. The remaining angle there is $B$, with an arm towards $R_D$. Only three units remain before the actual right wall, so the arm must have length one. It ends at

$$
T=W+u=V+5u.
$$

From $T$ the length-seven edge of the new tile goes along $+v$. The actual right wall from $R_D$ also goes along $+v$. The segment $TR_D$ is supported by $VR_D$ and has length two, giving the [impossible segment](#a-segment-that-cannot-be-filled).

### Left wall in order 7, 7, 5, 1

The first middle tile has

$$
R=7v,\qquad A=K=14v,\qquad B=V,\qquad S=J=V+5n=K+5h.
$$

The bottom two tiles together make a straight angle at $V$. The new tile supplies $B$, so an $A$ must fill the remaining angle. One arm points towards $R_D$. Length five again leaves the impossible segment from $V+5u$ to $R_D$. Length seven therefore forces the tile

$$
A=V,\qquad R=R_D,\qquad B=Z=D+2v,\qquad S=J.
$$

In particular $Z=K+10h$, with $K,J,Z$ in that order on a line.

The right wall now begins with two consecutive edges of length one. If it had four edges, the middle two would have to be seven and five. Thus it has six. Its four middle edges total twelve and form two $AB$ pairs, each of length at least six. Both are consequently of lengths one and five. At $Z$ the next tile supplies $A$, using five along the wall. Its inward length-seven arm ends at

$$
R_1=Z-7h=K+3h.
$$

Its length-one edge from $R_1$ points along $+n$. Meanwhile the second middle tile of the left wall has $B=K$ and $S=19v$, so its inward length-one arm ends at

$$
R_2=K+h.
$$

Its length-seven edge from $R_2$ points along $+n$. Both points lie strictly within the already placed side $KJ$. The two perpendicular edges bound the same side of $R_2R_1$, whose length is two. This is the [impossible segment](#a-segment-that-cannot-be-filled) once again.

This exhausts the two possible left walls and proves the theorem. $\square$
