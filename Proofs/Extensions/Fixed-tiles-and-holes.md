# Fixed convex tiles, rectangular fillers and holes

Merge consecutive collinear sides before counting vertices. All tilings below are finite, with disjoint interiors, and may use reflections and partial edge contacts. We distinguish two ways of leaving space around a prescribed polygon.

## Two copies with rectangular fillers

**Proposition.** A convex nonrectangular polygon $P$ can occur exactly twice, up to congruence, in a square whose other tiles are arbitrary rectangles if and only if $P$ is a right triangle, a nonrectangular right trapezoid, or a rectangle with one corner cut off by a line through the interiors of adjacent sides. The size of the square is free. Every positive even number of copies is then attainable. No nonrectangular parallelogram can occur in any positive number of congruent copies with rectangular fillers.

**Proof.** Every filler in the two-copy case connects by positive-length filler contacts to the frame. In fact from any point outside the two closed targets each target subtends an angular interval strictly shorter than $\pi$ by strict separation. Some open arc of rays misses both. Choose such a ray avoiding vertices and parallelisms. Thus all fillers have frame axes. A target must have a nonaxial edge, and every such edge must face the other target across its entire length. Two interior-disjoint convex polygons share at most one line of positive-length contact by separation. Consequently each has just one oblique side. The remaining sides use at most the four directed coordinate directions, each at most once by convexity. With two, three or four remaining sides the shapes are respectively the three listed.

Conversely a half-turn about the oblique edge midpoint puts a congruent copy on its other side. The union has rectilinear boundary and can be completed to a square by extending the coordinate lines through its vertices. Repeat the pair in disjoint squares and complete the gaps in the same way.

For the parallelogram assertion every tile, including every filler, has a parallel opposite side for each side. If any nonaxial direction occurs, take a side of that direction at maximum normal height. Either its own opposite side is higher, or the tile across a positive-length portion of it has a higher opposite side. Both contradict maximality.

## The corner count for holes

The rest of this note allows **no fillers**. The region has connected interior, a simple orthogonal outer boundary and $h$ pairwise disjoint simple orthogonal hole boundaries, all with common axes. The polygons in the next identity need not be similar.

**Identity.** Split the drawing at all genuine tile and boundary corners. Let $T$ count interior vertices with a straight tile angle, $W$ changes of tile along straight boundary portions, and $F$ reflex boundary corners with a straight tile angle. For a vertex let $t$ count genuine tile angles there and $S$ sum them in right-angle units. Write $E$ for the sum of $t-t_{\min}$ over all vertices, using the least possible $t$ given $S$. Then

$$
\sum_i(n_i-6)+T+W+F+2E=2(h-1).
$$

Indeed, each true angle is strictly less than two. For $S=4,3,2,1$ the minima are $3,2,2,1$, giving $4t_{\min}-3S=0,-1,2,1$ respectively. Ordinary interior vertices have $S=4$. A straight tile angle at an interior vertex and a straight wall change both give $S=2$. Convex boundary corners give $S=1$, and reflex ones give $S=3$ unless a straight tile angle lowers this to one. The convex minus reflex boundary count is $4-4h$. Thus the total of $4t-3S$ is $4-4h+2(T+W+F)+4E$. Summing by tiles gives $2\sum_i(6-n_i)$, as claimed.

In particular a simply connected region must have a tile with at most five sides. With one hole and every tile having at least six sides, every tile is a hexagon. There are no T-junctions or straight wall changes. Every convex boundary corner belongs to one tile, every reflex one to two, and every interior vertex to three.

## A fixed hexagon around one hole

**Theorem.** Let $P$ be a convex polygon with at least six sides. Some one-hole region as above admits a tiling by congruent copies of $P$ precisely under the following conditions.

- $P$ is a hexagon with two adjacent right angles and four obtuse angles. Call the side between the right angles the base and its incident sides the legs.
- Of the remaining three sides the middle one is parallel to the base. The other two, called slopes, either both incline at $45^\circ$ to the base or have equal lengths and complementary inclinations.

Every tiling of this kind has a multiple of four tiles. Allowing the shape and the region to vary, **every** positive multiple of four occurs.

### The angles and exposed edges

The outer boundary has consecutive convex corners since it has four more convex than reflex corners. The intervening side is a whole tile side by the identity. Thus each tile has at least two right angles. Call an angle small if it is at most a right angle. At a vertex with $l$ small and $k$ obtuse angles,

$$
S\le l+\tfrac32 k.
$$

For $k=1,2$ use integrality and $S<l+2k$. For $k\ge3$ the bound exceeds four. If each hexagon has $r$ small angles, summing gives $8\le r+3(6-r)/2$, hence $r\le2$. Equality holds everywhere. The small angles are precisely the two right angles already found. At a vertex containing an obtuse angle there are exactly two obtuse angles summing to $270^\circ$, possibly with a right angle at an interior vertex.

Whenever a right angle lies on the boundary, the base and both legs are exposed as a single chain $C$. Indeed the base's other end is a boundary right angle too, and each leg runs to a reflex boundary corner. Every remaining exposed part is a single edge $S'$ between obtuse vertices. At a reflex boundary corner two exposed parts meet with one whole common seam between their tiles. On the outer boundary, if there are $m$ chains $C$, there are $2m-4$ reflex corners and hence $m-4$ single edges. In particular some consecutive parts are both chains.

Write the side lengths in cyclic order as $B,A,u,v,w,D$ for base, leg, slope, middle, slope, leg. Choose the reversed base as positive horizontal direction and denote the three successive roof directions by $\alpha<\beta<\delta$, all strictly between $-\pi/2$ and $\pi/2$, with $\alpha<0<\delta$. This follows from the two parallel legs, convexity and the obtuse roof angles. In particular a slope is oblique to both base and legs.

### Why two consecutive chains force an exposed middle

The associated tiles $P_1,P_2$ share a slope. Suppose its far endpoint is interior. There the two middle edges must match the base and one leg of a third tile $X$, so $v=B$. This rules out $\beta=0$ by horizontal projection. Both bases are perpendicular, as are both middle edges. The two copies must have the same handedness since otherwise $2\beta=0$ modulo $\pi$. Traversing the outer boundary consequently matches opposite slope types. Thus $u=w$ and $\delta-\alpha=\pi/2$. Horizontal projection gives

$$
B=u(\cos\alpha+\cos\delta)+v\cos\beta>u=w.
$$

Follow the middle edge matching a leg of $X$ to its other end. The two angles there are obtuse. It cannot be a boundary point, since the next slope of the chain tile would then be exposed despite being oblique to the frame. At this interior vertex two slopes must therefore match the base and a leg of another tile. Neither slope is long enough for the base. This contradiction shows that the far endpoint is on the boundary. Both middle edges are exposed, forcing $\beta=0$.

The same argument applies to every adjacent pair of chains on either boundary. To see that it propagates, across both boundaries there are equally many $C$ and $S'$ parts, since the total convex and reflex counts agree. Pair a chain with its own middle edge whenever both are exposed. Each unpaired chain has only unpaired single edges as neighbors. It cannot touch another chain by the preceding argument. If it touched a paired single edge, their common seam would be a slope with both ends on the boundary, exposing its own middle as well. Equal counts now force both neighbors of each unpaired single edge to be unpaired chains. Hence paired and unpaired parts never meet on a boundary. There is a paired tile on the outer boundary. Its only internal edges are its slopes and each neighbor along them is paired by the boundary argument. Connectivity through positive-length contacts proves the claim for every tile.

### The cycle and its count

The slope adjacency graph is a connected simple graph of degree two. It is a single cycle since two convex tiles cannot share two noncollinear edges. Each boundary follows this cycle in one direction. There are $2N$ exposed parts overall and both boundary components are present, so each visits every tile once.

Number the tiles along the counterclockwise outer boundary. Set $s_j=1$ if tile $j$ exposes its chain there and $s_j=-1$ if it exposes its middle there. The convex minus reflex count gives $\sum_j s_j=4$. At a seam between equal signs the slope inclinations are complementary. At opposite signs they are equal. Indeed a slope of inclination $r$ has exterior turns $\pi/2-r$ and $r$ at its leg and middle endpoints, and the two turns at a reflex boundary point sum to $\pi/2$.

If an inclination lacks a complement among the two types, that slope must always pair across opposite signs. When the inclinations differ, each tile then has exactly one such slope and the two signs occur equally often. When the inclinations agree without being $45^\circ$, all signs alternate. Both contradict the sum four. Thus the inclinations are complementary. Some seam has equal signs and hence if the inclinations differ, it pairs different types, forcing equal lengths.

For the stronger divisibility, identify the plane with $\mathbb C$. Write $M_j,\ell_j,d_j$ for the midpoint, length and unit direction from hole to exterior of the seam after tile $j$. Let $e_j$ be the unit direction of the outer base or middle and $r_j$ the incoming slope inclination. Resolving the incoming seam along and perpendicular to $e_j$ gives

$$
d_{j-1}=(-s_j\cos r_j-\mathrm i\sin r_j)e_j,\qquad
d_j=\mathrm i^{s_j}d_{j-1},\qquad
e_j=\omega\,\mathrm i(d_{j-1}+d_j)/\sqrt2.
$$

Here $\omega=\exp(\mathrm i s_j(\pi/4-r_j))$ is constant, because across equal signs the next incoming inclination is unchanged and across opposite signs it is complementary. The middle side joins the endpoints $M-s_j\ell d/2$ on the two seams. Therefore

$$
M_j-M_{j-1}
=v e_j+\tfrac{\mathrm i}{2}(\ell_j d_{j-1}+\ell_{j-1}d_j).
$$

The seam lengths are constant or alternate, since each tile uses one of each slope. Summing and using $\ell_{j+1}=\ell_{j-1}$ gives

$$
\sum_j(\sqrt2\,v\omega+\ell_{j-1})d_j=0.
$$

In the constant case the common coefficient is nonzero. In the alternating case $\omega=1$ and the positive coefficients are constant on each parity. Even and odd directions lie on perpendicular lines, so in each parity the two opposite directions occur equally often. Thus $4\mid N$.

### Realizations

For any admissible prototype take a square of side $v$ as hole and put a middle side against each edge on the outside. For equal perpendicular slopes use successive quarter turns. For two $45^\circ$ slopes use successive reflections in corner diagonals, pairing like slopes. Adjacent tiles meet exactly along a slope because their supporting half-planes are opposite there. Opposite tiles are separated by the hole's parallel supporting lines. The exposed bases and legs make a simple orthogonal outer boundary.

To obtain $4m$ tiles for each $m\ge1$, traverse a $10(2m-1)\times10$ rectangle counterclockwise in steps of ten. On each side alternate signs beginning and ending with $+1$. For a step from $P$ with unit tangent $e$ and left normal $n$, map $(x,y)$ to $P+xe+s_jyn$ on the hexagon

$$
(-1,-3),\ (11,-3),\ (11,-1),\ (9,1),\ (1,1),\ (-1,-1).
$$

Straight continuations use opposite signs and corners use two positive signs. Substitution gives a whole shared slope in either case, with the tiles on opposite sides. Nonadjacent steps are at least ten apart and each tile is within $\sqrt{10}$ of its step. Thus no other contacts occur, and the exposed chains and middle sides form exactly two orthogonal boundary cycles.
