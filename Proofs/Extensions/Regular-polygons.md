# Central dissections of a regular polygon

Let a regular $M$-gon of center $O$ be tiled by $N>1$ mutually similar convex $n$-gons, $n\ge7$. Count genuine sides after merging consecutive collinear segments. Reflections, different positive scales, partial edge contacts and T-junctions are allowed.

**Theorem.** The tiles are congruent. For $N=2$ there is one chord through $O$. The possibilities are $M=2n-4$ with both endpoints in open sides, $M=2n-3$ with a vertex and the opposite side midpoint, and $M=2n-2$ with opposite vertices.

For $N\ge3$ the cuts are rays from $O$ spaced by $2\pi/N$. The complete list is

- $M=(n-3)N$, starting at any point of an open side,
- $M=(n-\tfrac52)N$, with $N$ even and endpoints alternating between vertices and side midpoints,
- $M=(n-2)N$, starting at any vertex.

No arithmetic condition on areas is used. A pentagon example at the end illustrates the role of the side count. The six-sided case requires a separate argument and is outside this proof.

## 1. Finding an arc of consecutive corners

For tile $i$ let $r_i$ count its maximal positive-length boundary arcs on the frame and $e_i$ its sides off the frame. Put $R=\sum r_i$. Isolated contacts do not count as arcs. Write $I$ for the number of interior vertices of the subdivided boundary drawing, $C,S$ for changes of tile at frame vertices and open sides, and $T$ for interior vertices where a tile passes straight through. After suppressing frame vertices without a change of tile put $D=\sum_x(\deg x-3)$. All remaining degrees are at least three. At a boundary change incident with $k$ tiles, $k-2$ are isolated contacts there, precisely its contribution to $D$.

The drawing is connected because the closed tiles cover a connected polygon and can meet only on their boundaries. Convexity prevents a third tile from touching where one tile owns both adjacent boundary segments. Thus $R=C+S$. Euler's formula gives $D=2N-I-R-2$. Before suppression there are $M+S$ boundary segments and $N+I-1$ interior segments. Count interior segments twice, deducting one for every straight passage, to obtain

$$
M-6=(n-6)N+R+C+T+2D,\qquad
\sum_i(6-e_i-2r_i)=6+T+2D.
$$

A tile with $r_i=0$ has $e_i=n$, and one with $r_i\ge2$ has $e_i\ge r_i$. Neither contributes positively to the second identity. Choose a positive contributor as the sample tile. It has one boundary arc and $1\le e\le3$ inner sides. Also $R\ge2$, so $M\ge2n-4\ge10$.

Set $\theta=2\pi/M$, $\alpha=\pi-\theta$. Mark the $q=n-e-1\ge3$ consecutive complete frame corners inside the sample arc. Transfer these labels by a chosen similarity to each tile. Their first and last vertices span an arc of angle $(q-1)\theta<\pi$. From every other sample vertex the chord subtends at least half that angle since the vertex lies in the circumdisk. The tile angle is strictly larger than this lower bound. Equality would require that vertex to be adjacent to both ends of the marked string, whereas its complementary chain contains $e+1\ge2$ vertices. The marked angles themselves satisfy the bound too. In particular all angles exceed $\theta$, and for $q\ge5$ all exceed $2\theta$.

A marked angle $\alpha$ on an open side would leave only $\theta$. At a frame vertex it occupies the entire corner, so its two incident sides follow the frame. Thus each string is either wholly on consecutive frame vertices or wholly inside. Call these tiles outer and inner, in numbers $a,b$. An inner tile may still touch the frame elsewhere. Outer tiles are frame symmetries of the sample, since three corresponding consecutive frame vertices fix the scale and the isometry.

## 2. A bound on the inner contacts

Suppose $b>0$. Let $H$ be the union of the closed inner tiles, with $c$ connected components. Its complement is connected. Each outer interior reaches the exterior across its own open boundary arc, and every other complement point has an open neighborhood reaching such an interior or the exterior. The subdivided drawing of the inner tile boundaries therefore has $b+1$ faces. Euler gives $\sum(\deg_H x-2)=2b-2c$. Every vertex has degree at least two, and a true inner corner meeting another inner tile has degree at least three, even at a point contact.

Call a marked inner corner *single* if no other inner tile contains it. Let $p$ count these points and $d$ count points carrying two marked inner angles. A marked interior point cannot have a straight passage since that would leave $\theta$. At most two marked angles fit there, and two require precisely one angle $2\theta$. Counting the distinct nonsingle marked points gives

$$
qb-p-d\le2b-2c,\qquad p\ge(q-2)b+2c-d. \tag{1}
$$

A fixed corner label among outer tiles can occur at most twice at any $X\ne O$. The stabilizer of $X$ in the frame group consists at most of the identity and reflection in $OX$. If a single point is filled out by two copies of one fixed outer corner label, its marked angle bisector passes through $O$ by this reflection.

We will use the following consequence. If all single points are off $O$ and are supplied by reflected pairs of the same fixed label, then $p\le b$. Indeed the marked string on any inner tile lies on a scaled regular polygon. Two single points on that string, $k$ steps apart, would have bisectors intersecting at its circumcenter, necessarily $O$ since $0<k\theta<\pi$. Their radial separation is $k\theta$. At each point one supplying outer copy preserves orientation. These two copies differ by rotation through $\pm k\theta$, so their strings of $q$ occupied frame corners overlap since $1\le k<q$. This is impossible.

## 3. Samples with one or two inner sides

For $e=1$ we have $q\ge5$, hence $d=0$. Outer tiles have no interior corner to supply a single point. This contradicts (1).

For $e=2$ write the inner chain as $A,U,B$, with frame endpoint angles $\beta,\gamma$ and bend angle $\delta$. Now $q\ge4$ and

$$
\beta+\gamma+\delta=\pi+q\theta.
$$

At most one of these angles is $2\theta$, since otherwise the third is at least $\pi$. We claim $d\le b$. This follows immediately unless $\delta=2\theta$ and $U$ is interior. In that case take $\gamma\ge\beta$. Then $\beta+\gamma=\pi+(q-2)\theta$, so $\gamma>\pi/2$. At each outer $\gamma$ endpoint the remaining positive space is smaller than $\alpha,\beta,\gamma$, and only inner copies can supply $2\theta$ there. These $a$ endpoints are distinct. At least $a$ of the total $a+b$ small angles are thereby spent on the frame, proving the claim.

Now (1) gives $p\ge(q-3)b+2c>b$. Thus $U$ is interior. If a single point were $O$, all outer bends would coincide there and $a\delta=\pi+\theta$. In particular $\delta\ne\alpha$ since $(M+2)/(M-2)$ is strictly between one and two. Each inner tile can then expose at most one side, since the only candidates are $AU,UB$ and exposing both would give $\delta=\alpha$. Write $F$ for their total. The second Euler identity becomes

$$
2a=(q-3)b+F+6+T+2D.
$$

Every outer tile contains $O$, so by convexity the open radial sector of the inner marked angle there must reach a frame arc covered entirely by inner tiles. Each frame side spans only $\theta$, hence $F\ge M/2-1$ and $a\ge M/4+5/2$. Yet $\delta>(q-1)\theta$ since the bend strictly encloses the marked rays. Thus $a<(M+2)/(2(q-1))$, a contradiction. All single points are off $O$, each requiring a reflected pair of the unique outer bend. Section 2 gives $p\le b$, again impossible.

## 4. A sample with three inner sides

Write the chain as $A,U,V,B$, with endpoint angles $\beta,\gamma$ and bend angles $u,v$. Here $q=n-4\ge3$ and

$$
\beta+\gamma+u+v=2\pi+q\theta. \tag{2}
$$

**Small angles.** At most one of the four equals $2\theta$. For $q\ge4$ this follows from (2). For $q=3$ two such angles would leave two angles $x,y$ summing to $2\pi-\theta$, both greater than $\alpha$. Neither could meet the frame, a straight passage, another such angle or an $\alpha$ angle. In the last two cases the remaining positive gap is less than $2\theta$, the smallest available angle. Each of the $2N$ large angles would need at least three small ones, with only $2N$ available.

**The two bends are interior.** If an inner tile has $f$ frame sides in $r$ arcs, all lie on the three-side complementary chain, giving $f-2r\le1$. Its contribution to the second Euler identity is $2-q+f-2r\le3-q$. Each outer tile contributes one, so $a\ge(q-3)b+6+T+2D$. A bend on the frame would be an isolated contact repeated $a$ times, making $D\ge a$. Thus both bends are interior, and neither frame endpoint angle equals $\alpha$.

**Counting all angles equal to $\alpha$.** If $K$ such angles occur inside, and $d_\alpha$ points have two of them, at least $2K-3d_\alpha$ other true angles are needed. A single $\alpha$ needs at least two and a pair needs one $2\theta$. If both bends equal $\alpha$, then $K\ge2a+qb$, only $2b$ other interior angles are available and $d_\alpha\le b$ since any small angle is an endpoint. This is impossible. Thus an inner tile cannot expose all three chain sides, and $f-2r\le0$ improves the bound to $a\ge(q-2)b+6+T+2D$.

If $u=2\theta$, the other three angles sum to $2\pi+(q-2)\theta$. Every pair among them sums to more than $\pi$. At the larger frame endpoint, say $\gamma$, only a small angle can fit in the remaining space. There are $a$ distinct such endpoints and only $b<a$ available inner small angles. The same excludes $v=2\theta$. Hence $d\le d_\alpha\le b$. If just one bend equals $\alpha$, then $K\ge a+qb$. At most $a+3b$ other angles are available inside, fewer than $2a+(2q-3)b$. Thus neither bend equals $\alpha$.

No two adjacent chain sides of an inner tile can now lie on the frame. Summing their numbers as $F$ yields

$$
a=(q-2)b+F+6+T+2D,\qquad qa\le M\le(q+1)a+2b. \tag{3}
$$

Indeed the unchanged frame corners are exactly the $qa$ marked outer corners, and changes at frame vertices use at least two of the $2a+4b$ remaining potentially exposed angles. In particular $a\ge b+6$ and $M\ge21$.

**Endpoint bound.** If $\beta+\gamma>\pi$, take $\gamma\ge\beta$. Each of the $a$ distinct outer $\gamma$ endpoints needs an inner bend angle, so $a\le2b$. The other boundary segment there must belong to an inner tile, giving $a\le2F$. Hence $a\le b+F$, contradicting (3). We have proved

$$
\beta+\gamma\le\pi,\qquad u+v\ge\pi+q\theta.
$$

By (1), $p\ge(q-3)b+2c>0$. A single point at $O$ would give $au=\pi+\theta$ after renaming the bends, and $u>q\theta$ would imply $M+2>2qa$. But (3) gives $M+2\le(q+3)a-10\le2qa-10$. Away from $O$ the gap $\pi+\theta$ cannot use both bend types. Each single point thus uses a reflected pair of one fixed type, say $u=(\pi+\theta)/2$. Section 2 gives $p\le b$. Comparing with (1) eliminates $q\ge4$ and also $q=3$ unless an endpoint equals $2\theta$.

### The last seven-sided case

Now $q=3$ and one endpoint is $2\theta$. By (2) the other endpoint and $v$ sum to $(3\pi+\theta)/2$, so both exceed $u>\pi/2$. At a single point the two reflected outer tiles share an entire edge on their reflection axis, since their incident edges on that ray are reflected copies. A shared edge reaching the frame would force its endpoint angle to be $\alpha/2$ or $\pi/2$. Neither is available since $M\ge21$. They therefore share $UV$.

The other end $V$ lies off $O$, or all $a$ angles $v$ would occur there. At most two outer bends of either type combined can occur at $V$. For unequal radii only one label can occur. For equal radii the images of $UV$ are chords of fixed length on one circle, with at most two choices from a given point. A nondiameter chord cannot be shared by two such images since a centered isometry preserving it fixes its nonzero midpoint and preserves each half-plane of its line. A diameter has only one choice and at most one tile per side. This proves the bound. The two $v$ angles already use the capacity and leave less than $\pi$, so $V$ must meet an inner tile.

For each single point draw a crosscut from an open frame arc of one supplying outer tile to that of its partner via an interior point of their shared $UV$, using straight segments in the two tiles. The crosscuts avoid $H$ and one another since no outer tile supplies two single points. Each $UV$ crosses just its own crosscut, once, and both its ends lie in $H$. Disjoint crosscuts of a disk have a tree of complementary regions, since adding each cut splits one region in two. Each component of $H$ lies in one region. Connecting the components containing the two ends of each $UV$ therefore produces a forest. A cycle would give a closed walk using distinct edges in the region tree. Hence $p\le c-1$, contradicting $p\ge2c$.

This proves $b=0$ in every case.

## 5. Locating the common center

All tiles are now frame symmetries of a single tile with one exposed arc. Their positive-length contact graph is simple and outerplanar. Draw its edges through shared segments and connect every tile through its arc to one additional exterior vertex. Deleting that vertex gives the desired embedding. A finite simple outerplanar graph has a vertex of degree at most two, by triangulating an end block and taking an ear away from its cut vertex. Each inner side needs a distinct neighbor by convexity, so $e\le2$.

If $e=1$, then $I=T=0$ and $N=2(N-1)$, hence $N=2$. Conversely two convex tiles meet along a complete straight chord by separation. A frame symmetry swapping their sides is either reflection in the chord line or a half-turn about its midpoint. Either way the line passes through $O$. The half-turn is available for even $M$ and a reflection axis is required for odd $M$. Counting the frame vertices at the endpoints gives the listed cases.

For $N\ge3$ we have $e=2$, $q=n-3\ge4$. The bends $X_i$ must all be interior, since otherwise $I=T=0$ would give $2N=2(N-1)$. Write successive arc endpoints as $A_i$. At each endpoint only the two adjacent tiles meet, so $A_i,X_{i-1},X_i$ are collinear. All arcs are frame-symmetric images, hence of equal angular span $2\pi/N<\pi$. Put $O=0$, $d_i=A_{i+1}-A_i$ and $w_i=A_i\times A_{i+1}>0$, where $\times$ is the planar determinant. Strict convexity of the endpoint polygon gives $d_i\times d_{i-1}<0$.

Replacing $X_i$ by $O$ gives congruent central sectors, each of the same area as the original tile. The shoelace formula gives $X_i\times d_i=0$, so $X_i=t_i d_i$. Collinearity yields

$$
t_it_{i-1}(d_i\times d_{i-1})+t_iw_i-t_{i-1}w_{i-1}=0.
$$

One zero propagates all around. Otherwise $z_i=1/(t_iw_i)$ satisfies

$$
z_i-z_{i-1}=\frac{d_i\times d_{i-1}}{w_iw_{i-1}}<0,
$$

impossible around a cycle. Thus every $X_i=O$. If each arc has $j$ frame vertices among its endpoints then $M/N=q+j/2$. The options $j=0,2$ give integral rotation steps. For $j=1$ the half-step sends a vertex ray to a side midpoint ray and forces alternation. Successive sectors are interchanged by reflection in their common ray. These constructions verify sufficiency.

## A five-sided example without a common center

In complex coordinates let $\zeta=e^{\mathrm i\pi/3}$, $v_j=\zeta^j$, $c_j=v_j+v_{j+1}$ and $m_j=c_j/2$, with indices modulo six. The regular hexagon with vertices $c_j$ has side $\sqrt3$. Take the convex pentagon $P=(0,m_0,v_1,v_2,m_2)$. Its angles are $120^\circ,90^\circ,120^\circ,120^\circ,90^\circ$. Use the nine copies

$$
P,\quad \zeta^2P,\quad\zeta^4P,\qquad c_j+\zeta^{j+2}P\quad(0\le j<6).
$$

The first three partition the unit regular hexagon $H$ with vertices $v_j$. The other six have vertices $c_j,(c_j+c_{j+1})/2,v_{j+1},v_j,(c_{j-1}+c_j)/2$. Each lies in the large hexagon and in the adjacent honeycomb cell $c_j+H$. Their interiors are disjoint. Each has area $\sqrt3/2$, so the sum is the full area $9\sqrt3/2$. Only the first three contain zero.
