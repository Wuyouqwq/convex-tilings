# Every convex frame for the sixty-degree kite

[Contents](README.md) · [Quadrilaterals in an oblique parallelogram](oblique-frames.md#the-classification)

One member of the three-rotation family admits a much stronger conclusion than the existence of a parallelogram tiling. Fix $r=\sqrt3$ and take the kite

$$
Q=[(0,0),(r,0),(r,1),(r/2,3/2)].
$$

This is $T_{1/2}$ with short side one. Its two long sides meet at $A=60^\circ$, its two short sides at $B=120^\circ$. Write $J$ for either right angle. The area is $r$.

A frame is a compact convex region with interior. We use finitely many congruent copies of $Q$, allowing reflections, arbitrary real translations and rotations, and partial edge contacts. A tiled frame is necessarily a polygon. Its maximal straight boundary segments will be called walls.

## Classification

**Theorem.** Up to isometry the following are all the frames.

1. Any convex union of whole triangles of the equilateral triangular grid of side $2r$. Each triangle uses three kites.
2. A regular hexagon of side two. It uses six kites.
3. The five polygons below, given by their vertices in counterclockwise order.

| Kites | Construction | Vertices |
| ---: | --- | --- |
| 1 | A single kite | $Q$ |
| 2 | Two kites meeting at $A$ | $(0,0),(r,0),(r,1),(0,2),(-r/2,3/2)$ |
| 3 | A fan filling a half turn | $(r,0),(r,1),(0,2),(-r,1),(-r,0)$ |
| 2 | A half turn about the midpoint of a long edge | $(0,0),(r,0),(3r/2,1/2),(3r/2,3/2),(r/2,3/2),(0,1)$ |
| 6 | A three-kite fan and a triangle | $(r,0),(r,1),(0,2),(-r,1),(-r,0),(0,-3)$ |

**Every fixed frame in the list has exactly one tiling** as a set of placed tiles. It is edge-to-edge. The possible tile counts are $1,2$ and all positive multiples of three.

For the triangular grid, join the center of each triangle to the three side midpoints. For the regular hexagon, place six copies of $Q$ around the origin in successive rotations by $60^\circ$. The first two or three of these copies also give the two fans in the table. In the fourth polygon the common long edge joins $(r,0)$ to $(r/2,3/2)$. In the last polygon place the equilateral triangle below the base of the fan.

We prove necessity and uniqueness in three steps. An area argument fixes the directions of all the kites. A lattice argument rules out partial contacts. Finally a run of short walls forces the rest of the boundary.

## Two direction classes and an area invariant

Work first in a bounded polygonal region, possibly with holes. Treat each connected component of its interior separately, taking its closure. No tile interior can straddle two components. Make one boundary segment horizontal. A path between interior points can be chosen to cross tile sides transversely and avoid all vertices. Thus the graph joining tiles with a common segment of positive length is connected in this component.

All edge directions are consequently multiples of $30^\circ$ from the horizontal. There are two classes.

* In class zero the long sides have directions divisible by $60^\circ$ and the short sides have the intervening directions.
* In class one the roles are reversed.

The vectors of **whole** edges in the two classes belong respectively to

$$
M_0=r\mathbb Q\times\mathbb Q,\qquad
M_1=\mathbb Q\times r\mathbb Q,\qquad
M_0\cap M_1=\{0\}.
$$

For instance, the two long vectors of $Q$ from the origin are $(r,0)$ and $(r/2,3/2)$. A rotation by $60^\circ$ preserves each space and a quarter turn interchanges them. We have no information yet on the coordinates of the endpoints of a partial contact.

**Lemma 1.** In a fixed component, the number of tiles of each class is independent of the tiling.

Compare any two tilings. Subdivide their edges at contacts, using the same subdivision on the boundary of the region for both. In $\mathbb R$ take the vector space over $K=\mathbb Q(r)$ spanned by $1$ and all the coordinates now in use. Choose a basis containing $1$. Conjugate the coefficients in this basis by $r\mapsto-r$ to obtain an additive map $S$. In particular $S(ax)=a'S(x)$ for $a\in K$, where the prime denotes conjugation. Define

$$
\Pi(x,y)=\left(\frac{x-S(x)}2,\frac{y+S(y)}2\right).
$$

On differences in $M_0$ this is the identity, and on differences in $M_1$ it vanishes. It also keeps every subdivision of an edge collinear. For a sloping edge $y=mx+b$ we have $m\in\{\pm r,\pm1/r\}$ and $m'=-m$, so

$$
\Pi_y=m\Pi_x+\frac{b+S(b)}2.
$$

Horizontal and vertical lines have the same property of collinearity.

The order of the images on the line can change. This causes no problem for **signed** area. For any three collinear points $U,V,W$ the sum $\det(U,V)+\det(V,W)$ equals $\det(U,W)$ in any order along the line. Thus each projected tile has its usual shoelace area even if its sides were subdivided before projecting. That area is $r$ in class zero and zero in class one, since the four original vertices undergo a common translation or collapse to a point, respectively.

Sum the signed areas, orienting every tile counterclockwise. Each projected interior segment cancels with its reverse. The sum remaining is the same projected boundary expression in the two tilings, with holes counted clockwise. It determines the class-zero count. Ordinary area determines the total count. $\square$

## A corner determines whole tiles

**Lemma 2.** If one tiling of a bounded polygonal region uses a single class in each interior component, it is the only tiling.

By Lemma 1 both tilings must use that same class in the component under consideration. Rotate the axes if needed to make it class zero. Now the direction of any ray tells whether an edge on it is long or short.

Remove tiles common to both tilings. The two remaining unions agree, since each is the closure of the part still to be tiled. If anything remains, maximize a generic linear functional on this union. The maximum is attained at a single vertex. All incident tiles lie in a sector of angle strictly less than $180^\circ$, as there are only finitely many edges. A tile cannot pass straight through the vertex.

Consider any occupied angular sector there, from one boundary ray to the next across the occupied region. Its decomposition into tile angles is forced.

| Angle | Boundary rays | Tile angles |
| --- | --- | --- |
| $60^\circ$ | long, long | $A$ |
| $90^\circ$ | long, short | $J$ |
| $120^\circ$ | long, long | $A,A$ |
| $120^\circ$ | short, short | $B$ |
| $150^\circ$ | long, short | $A,J$ from the long ray |

Indeed the smallest angle is $60^\circ$ and only $J$ changes the edge type. Each prescribed angle and its two rays determine the lengths of its incident edges and then the entire kite. At $A$ and $B$ reflection in the angle bisector gives the same kite. The two pictures must have a common tile here, a contradiction. $\square$

The same argument works for a finite patch of a one-class plane tiling. No such patch can be replaced by a different collection of kites with the same union, even if one allows both classes in the replacement. Every edge-to-edge plane tiling is of one class, since matched whole edges have equal lengths.

## Why a convex boundary forces a single class

Orient the boundary counterclockwise. Each wall is covered by whole tile edges. In fact a supporting line containing a segment of a tile edge contains the whole edge on the boundary. For wall $i$ split its vector as

$$
w_i=w_{0i}+w_{1i},\qquad w_{ji}\in M_j,
$$

by adding separately the edge vectors of each class. Both summands point along the wall when nonzero. Since the sum of the $w_i$ vanishes and the two spaces intersect trivially, each of the two lists closes.

Ignoring zeros, each list is already in cyclic order of direction. Hence it traces the boundary of a convex polygon $P_j$, allowing a segment traversed in both directions or a point. To see convexity, project the successive steps after any edge on its inward normal. The increments are first nonnegative, then nonpositive, with sum zero. Thus the chain stays on the inward side of every edge.

The original frame is a translate of the Minkowski sum $P_0+P_1$, the set of sums of a point from each. Indeed the support face of that sum in any direction is the sum of the two support faces, since their linear maxima add. As the supporting normal rotates the parallel edges therefore add exactly as in the lists above.

Starting both lists at zero, the shoelace areas of $P_0$ and $P_1$ are in $r\mathbb Q$. All cross terms in the area of the sum are rational, by

$$
\det((rx,y),(z,rw))=3xw-yz,\qquad x,y,z,w\in\mathbb Q.
$$

The frame area is $Nr$ for $N$ kites. Hence the cross term

$$
\operatorname{area}(P_0+P_1)-\operatorname{area}(P_0)-\operatorname{area}(P_1)
$$

is zero.

For clarity, translate each $P_j$ so the origin is in its relative interior. At the outward unit normal of wall $i$ let $h_{ji}$ be the support value and $\ell_{ji}$ the length of the corresponding edge, zero if there is no edge. A segment contributes its full length in each of the two perpendicular normal directions. Decomposing area into triangles from the origin and using additivity of the two support values and edge lengths gives the cross term as

$$
\frac12\sum_i(\ell_{0i}h_{1i}+\ell_{1i}h_{0i}).
$$

All terms are nonnegative. If one summand is two-dimensional, all its support values are positive. If both are nontrivial segments, they must be nonparallel to give positive total area, and each has positive support on the normals of the other. Thus the cross term vanishes only when one summand is a point.

Interchange the axes if necessary so every boundary vector is in $M_0$. The projection in Lemma 1 now just translates the polygon of frame vertices. Its projected area equals the full area $Nr$, forcing **all** $N$ tiles into class zero. Lemma 2 already proves uniqueness, without any matching assumption on the edges.

## Partial contacts disappear

Translate a corner of the frame to the origin and change coordinates by

$$
(i,j)=(rx-y,2y),\qquad
\Lambda=\{(i,j)\in\mathbb Z^2:i\equiv j\pmod3\}.
$$

The kite $Q$ becomes $[(0,0),(3,0),(2,2),(0,3)]$. Rotation through $60^\circ$ acts by $(i,j)\mapsto(-j,i+j)$ and reflection in the horizontal axis by $(i,j)\mapsto(i+j,-j)$. Both preserve $\Lambda$. Hence all whole tile edge vectors belong to $\Lambda$, and so do the frame corners by walking along the walls.

Here is the [whole-edge argument](square-space.md#whole-edges-and-two-colors) in this setting. Join the two endpoints of every whole tile edge in an abstract graph, identifying coincident endpoints. A vertex on the open part of somebody else's edge does not subdivide that edge in this graph. Every component contains a frame corner. Otherwise maximize a generic linear functional on the vertices of that component. All tiles having a vertex at the maximum point contribute sectors contained together in a strict half-plane there, because their other vertices belong to the same component. But at a point of an open wall these sectors must fill $180^\circ$. At an interior point they must fill $360^\circ$ or, if a further tile goes straight through, $180^\circ$. Both alternatives contradict the strict half-plane.

Walking along this graph now puts every vertex in $\Lambda$. The two short vectors $(-1,2)$ and $(-2,1)$ are primitive even in $\mathbb Z^2$. The long vectors $(3,0)$ and $(0,3)$ are primitive in $\Lambda$ by the congruence condition. Thus no vertex can lie in the open part of an edge. All contacts of positive length are whole edges.

## Frames with only one kind of wall

A wall is now either long or short according to the type of edges on it. This terminology refers to the individual edges, irrespective of the total wall length. At a corner the possibilities are exactly the five rows of the table in Lemma 2. At an intermediate vertex on a wall the only possibilities are $A,A,A$ or $J,J$. The numerical alternative $A,B$ is impossible, since their common ray would have to be both long and short.

**Only long walls.** The corners use $A$ or $A,A$. Each long edge changes its endpoint type from $A$ to $J$ or vice versa. At an intermediate wall vertex the type of the incoming endpoint agrees with that of the outgoing one. Since the two ends of the wall have type $A$, every wall has even length in long edges.

It follows that the directions are multiples of $60^\circ$ and the lengths positive multiples of $2r$. In the triangular grid with basis

$$
u=(2r,0),\qquad v=(r,3)
$$

based at the first vertex, every step is an integer multiple of $u,v$ or $v-u$. The boundary therefore follows grid edges and encloses whole elementary triangles. The construction above proves the converse. For frame vertices $p_i u+q_i v$, in cyclic order, the number of kites is

$$
N=3\left|\sum_i(p_iq_{i+1}-q_ip_{i+1})\right|,
$$

since $\det(u,v)=6r$. There are three to six walls. For $k$ walls the angle sum gives $6-k$ acute corners.

**Only short walls.** Every corner is $B$. There are six by the angle sum. Leaving a corner, the first edge reaches a $J$ endpoint and the next reaches $B$. No $B$ can lie on an open wall, so every wall has length two. This gives exactly the small regular hexagon.

## A short edge cannot have opposite readings

To handle both kinds of wall together we need one interior restriction. Each short edge runs from $B$ to $J$. Call a shared short edge mismatched if the two tiles have different endpoint types at one end, hence also at the other.

At an interior vertex only $J$ changes the type of successive rays, so the number of right angles is even. Angles $A$ and $B$ cannot touch along a common ray. With no $J$ the vertex therefore consists of six $A$ or three $B$. With two $J$ the remaining $180^\circ$ is either three $A$ or an $A$ and a $B$. In the first case the two $J$ meet along their short ray, as there is no other angle with a short ray. In the second they separate $A$ and $B$. With four $J$ there is no room left. Thus the complete list, up to cyclic order and reversal, is

$$
6A,\qquad 3B,\qquad 4J,\qquad A,A,A,J,J,\qquad A,J,B,J .
$$

A mismatch occurs only in the last case, on exactly the two rays bounding $B$. There is no mismatch at a wall vertex or a corner, by their angle lists.

If mismatches exist, they form a finite embedded graph with degree two at every vertex. Its components are simple cycles, since there are no crossings or partial contacts. Orient one cycle with its inside on the left. At a vertex it turns by $60^\circ$ when the $B$ sector is inside and by $-60^\circ$ when that sector is outside. Along each edge the tile on the inside has $B$ at one end and $J$ at the other. The turns must therefore alternate, giving total turn zero. A simple polygon has total turn $360^\circ$ in this orientation. This proves that no short edge is mismatched.

## A run of short walls determines the whole frame

Suppose both kinds of wall occur. Choose a maximal consecutive run of short walls. At each end the corner between a short and a long wall has angle $90^\circ$ or $150^\circ$. In either case the short side ends there in a $J$.

A short wall starting at a $J$ reaches a $B$ in one edge and must stop there. One starting at a $B$ reaches a $J$ in one edge and, if continued straight, a $B$ in the next. Thus a wall cannot have a $J$ at both ends. There are $j\ge1$ intervening $B$ corners in the run, with wall lengths

$$
1,\ \underbrace{2,\ldots,2}_{j-1},\ 1 .
$$

Each corner $B$ belongs to one kite. At the midpoint of any length-two wall the two $J$ angles have long arms of length $r$ pointing perpendicularly inwards. The arms coincide, so the two adjacent kites have the same $A$ vertex. Induction gives a fan of $j$ kites about one point $G$.

At a $90^\circ$ end of the run the outer radial edge of the fan is on a supporting line of the frame. At a $150^\circ$ end, the fan supplies $J$ and an extra kite supplies $A$ against the long wall. This kite shares the entire radial edge with the fan and contributes $J$ at $G$. If $h$ is the number of $150^\circ$ ends, the angles already occupied at $G$ total

$$
60^\circ j+90^\circ h.
$$

**No extra kite, $h=0$.** Both outer radii are on supporting lines, so $G$ is on the boundary and $j\le3$. For $j=1,2$ the two supporting lines meet at $G$. Extending either edge past $G$ leaves the half-plane of the other line. For $j=3$ the radii form a single straight wall of length $2r$ whose ends already turn into the short walls. In all three cases the fan has its entire boundary on the boundary of the frame. It fills the frame.

**One extra kite, $h=1$.** One outer radius still puts $G$ on the boundary, so $60^\circ j+90^\circ\le180^\circ$ forces $j=1$. At $G$ the occupied angle is $150^\circ$. There is no tile angle small enough to fill the remaining $30^\circ$ up to a straight angle. Thus $G$ is a frame corner.

The extra kite exchanges the endpoints $A,J$ of the common radius and lies on the other side. It is the half-turn image of the first kite about the midpoint of that radius. Starting at $G$, its short arm is on the boundary and leads to another $B$. A $B$ can neither be interior to a wall nor be part of a larger convex corner. The next short arm must therefore follow the boundary too. Its other endpoint is on the long supporting line already fixed at the $150^\circ$ end of the original run. These two supporting lines meet at a right angle there. This accounts for all six sides of the two-kite hexagon.

**Two extra kites, $h=2$.** Now the occupied angle at $G$ exceeds $180^\circ$, making $G$ interior. The remaining sector has angle $(3-j)60^\circ$ and both its bounding rays are short. Thus $j\le3$. For $j=2$ the missing $A$ would need two long rays. For $j=1$ the only possible filling is a $B$, which would give a mismatch against each of the two $J$ angles at $G$.

We are left with $j=3$. The two extra kites have coincident short arms at $G$. The other endpoint of that edge already has two $B$ angles. It is interior, and the vertex list forces a third $B$. These three new kites form an equilateral triangle. Indeed their three short rays from the common $B$ vertex have length one and directions $120^\circ$ apart. The three $A$ vertices on the sector bisectors are at distance two from that vertex, and the three $J$ vertices are the side midpoints. The triangle has base the two opposite radii of the fan. Its remaining sides lie on the two supporting lines fixed at the ends of the run, which meet at the third vertex. The frame is exactly the last polygon of the table.

This finishes the classification. To see all claimed counts, use a strip one elementary triangle high in the triangular grid. A parallelogram with base $s$ grid steps and transverse side one step contains $2s$ elementary triangles. Extending its bottom base by one step gives a trapezoid with $2s+1$ triangles. One triangle handles the remaining positive odd case. Each triangle takes three kites, and the table supplies counts one and two. $\square$

## Consequences for shape and scale

**Parallelograms.** A tiled parallelogram must be in the long-wall family. The only quadrilateral in the mixed list is the kite itself. Hence the acute angle is $60^\circ$, the adjacent sides are $2mr,2nr$ with $m,n$ positive integers, and the count is $6mn$. Conversely all these parallelograms occur. This gives the full set of frames for the [sixfold divisibility example](oblique-frames.md#why-every-uniform-order-is-divisible-by-twelve).

**Regular polygons.** The only regular polygons in the grid have angles $60^\circ$ or $120^\circ$. Their possible side lengths and counts, including the exceptional short-wall hexagon, are

| Frame | Side | Kites |
| --- | --- | ---: |
| Equilateral triangle | $2rm$ | $3m^2$ |
| Regular hexagon | $2rm$ | $18m^2$ |
| Regular hexagon | $2$ | $6$ |

Here $m$ is a positive integer. The counts follow by area, or by dividing the larger hexagon into six triangles.

**Small counts.** At two kites there are the two entries of the mixed list. At three there are the fan and the elementary triangle. At six there are the last mixed polygon, the small regular hexagon and the rhombus of two elementary triangles. Indeed, a convex union of two grid triangles requires a common edge.

**Rescaling the frame while keeping the tile fixed.** Let $P$ be a frame in the theorem and $\lambda>0$. The following tests decide whether $\lambda P$ can be tiled.

* For a nonregular long-wall frame with wall lengths $2r m_i$, the test is $\lambda\gcd_i m_i\in\mathbb Z_{>0}$. The same test applies to the equilateral triangle. In fact the long-wall condition is that every $\lambda m_i$ be a positive integer. Starting at a grid point and accumulating the directed wall vectors then puts the whole boundary on the grid. Bézout's identity gives the stated test.
* For a regular hexagon of side $L$ the possibilities are $\lambda=2/L$ and $\lambda=2rm/L$ for positive integers $m$. In particular the side-two hexagon can grow by a factor of $\sqrt3$ to take eighteen kites. It cannot grow by a factor of two.
* For each mixed frame the only possibility is $\lambda=1$. Every mixed frame has a $90^\circ$ or $150^\circ$ corner, separating it from both pure families. The two pentagons differ in whether their right angles are adjacent. The two hexagons differ in their angle multisets. Thus the five entries are pairwise nonsimilar.

In particular no larger similar copy of the kite admits a tiling by these kites. Every assertion here follows from the finite angle and boundary arguments above.
