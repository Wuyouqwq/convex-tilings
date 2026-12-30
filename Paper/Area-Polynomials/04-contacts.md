# 4. What four or five targets can meet

[Area polynomials](README.md) · [Previous. Sharp examples](03-examples.md) · [Next. Five tiles with four marked corners](05-five.md)

For the uniform problem we need a necessary condition at **every** realization, even if several independent relations hold among the areas. Let $s_i$ be any common normalization of the linear scales. Write $\mu_m$ for the $m$th roots of unity. The condition $E_m$ means that one may partition all the indices into two groups, choose $u_i\in\mu_m$ and obtain

$$
 \left|\sum_{i\in I}u_i s_i\right|=\left|\sum_{j\in J}u_j s_j\right|.
$$

The groups can be chosen afresh. A zero sum in one group alone can be put in this form by moving one term across. We prove the following conclusions in Chapters 4–6.

* For five targets, $E_8$ is necessary.
* For four targets, $E_8$ is necessary with one restriction. We may omit witnesses that split into pairs with an odd multiple of $45^\circ$ between the two directions **in each pair**.

When $E_4$ holds, the restriction is automatic. In particular equal scales for four targets suffice.

## 4.1. The graph of nonright corners

Mark every nonright corner. Let $k$ be their number per target and $r$ the number of right corners. By [Chapter 1](01-directions.md), $k+r\le6$. Angle sums are measured in right angles except where degrees are indicated. A marked point $v$ is a position occupied by at least one mark. Since all other sectors there are integral, the marked angles sum to an integer. Thus their number $d_v$ is at least two. Write $T_j$ for the number of points with $d_v=j$, calling those with $d_v=2$ ordinary. Per target the marked angles sum to $2k+r-4$. At a point their sum is at most $3d_v/2$, with equality only at an ordinary point with two obtuse angles summing to three. Thus

$$
 k+2r\le8. \tag{1}
$$

If all marked angles are obtuse, each point has two summing to three or three summing to four. Then

$$
 2T_2+3T_3=kN,\qquad 3T_2+4T_3=(2k+r-4)N. \tag{2}
$$

For a pair of tiles let $m_{ij}$ count their common marked points. It is at most two by convexity. Two common marks give a whole side shared by both, called a double contact. Three tiles cannot share two points since a common segment has only two sides. Thus

$$
 k+\sum_{v\text{ marked on }i}(d_v-2)=\sum_{j\ne i}m_{ij}\le2(N-1),
 \qquad \sum_{i<j}m_{ij}=\sum_d\binom d2 T_d. \tag{3}
$$

At a $d$-fold point only two of the $d-1$ other tiles can share a whole side incident there with a given tile. Its row in (3) therefore gives

$$
 k+d-2\le(d-1)+2+2(N-d),\qquad k+2d\le2N+3. \tag{4}
$$

For $k\ge3$ choose a center inside the convex hull of the marks of each tile and draw radii to all its marks. This gives a simple plane bipartite graph. Each component needs at least three tiles by (3), so for $N\le5$ it is connected. If all points are ordinary or triple we can contract ordinary points to edges and expand triple points to triangles in small disks, following the radii on either side. The resulting planar multigraph has multiplicities $m_{ij}$. On five centers its total edge count is at most eighteen by the simple planar bound.

**Outer right angles.** Add an axial rectangular collar to the frame. In each connected component of the open complement of the targets all exposed segments follow a single perpendicular pair of axes. Indeed a path between filler interiors can avoid vertices and cross only positive-length contacts, propagating the axes. In the unbounded component use the collar. At the top and bottom horizontal supports of the targets there are nontrivial exposed segments, since an isolated extreme would expose an oblique side. The ends of one maximal segment on each support supply four distinct exterior right-angle sectors occupied by targets. If all target angles are at least right, the first side at the top left must start with a right angle. At its other end it either finishes the segment or shares the upper support with a second tile. In both cases it ends with another right angle. Thus in this case the prototile has consecutive right angles.

## 4.2. A face identity and two local exclusions

For a face with a simple boundary visiting $p$ centers, consider at each center the chain of tile sides between its two marks on the face, with $R_i$ intervening right angles. At a mark let $g$ be the angular gap on the face between the incident tile sectors. It is a nonnegative integer since no further marked sector lies between consecutive radii. The gaps incident to a mark sum to four minus the sum of its marked angles. Put $R=\sum R_i$. Then

$$
 \sum g+R=
 \begin{cases}
  2p-4&\text{bounded face},\\
  2p+4&\text{outer face}.
 \end{cases} \tag{5}
$$

Indeed, the center angle and the two end angles of the polygon between two radii and their tile chain sum to $2+R_i$. Subtract the contributions at the centers from the face angle sum $4p-4$ or $4p+4$. The identity uses the radial face before any geometric contraction.

Each double contact forms a bounded four-step face, called a lens. The two triangles between its side and the centers lie in the tiles and leave no room for another center or mark. Further radii at the endpoints lie outside the lens. In particular both lens gaps vanish.

**A bounded three-center face with ordinary marks cannot contain two double-contact pairs.** Cut off the three ears at the centers by joining consecutive marks with chords. Each ear lies in its tile, so the chords cannot cross. If the three marks are collinear, the two longer overlapping sides at each extreme belong to two tiles sharing a segment. At least one extreme corresponds to a double-contact pair. Its whole common edge cannot extend in the reverse direction, since the endpoint is extreme, or in a different direction, by convexity. Along the same ray it would have to be both of the unequal segments to the other two marks. More explicitly, its other endpoint cannot precede the nearer mark, which is already common to both tiles, and cannot lie beyond that mark, a genuine corner of one of them. At the nearer mark the third tile then gives a third mark, contrary to ordinariness. In the nondegenerate triangle the gap at a double contact lies entirely on the side away from its lens and is at least one, since the two genuine angles sum to less than four. Two such gaps exhaust the triangle angle sum with no room for the third angle.

We also need the following refinement for a quadrilateral with no right angles or a pentagon with one right angle. In a bounded ordinary three-center face $ABD$ with exactly one double pair $AB$, put $x=AB,y=AD,z=BD$ for the chosen marks. Each chord is a side or cuts off a triangle with the unique right angle, called a cap. No other tile center can send a part of its tile into the face. A segment to that center, slightly perturbed, would cross a radius interior to another tile. In the triangle left after cutting the center ears the only intrusions by the three tiles are the caps.

* For a nondegenerate triangle the gap at $x$ costs at least one and any cap uses one in total at its two ends. With no cap the three positive gaps would all be integers, impossible. A cap of $A$ or $B$ would share endpoint $x$, exhausting two units before the third angle. Thus only $D$ can supply a cap. Its two end angles must equal the angles at $y,z$, so it fills the triangle and has its right angle at $x$. Here $g_x=1,R=1$.
* In the collinear case only $x$ can be the middle point, by the extreme-point argument above. All three chords are actual sides, as another tile cannot meet the interior of a diagonal. The side $yz$ of $D$ passes through $x$, giving $g_x=2,R=0$.

In either case $g_y=g_z=0$. Without a cap a bounded ordinary three-center face, even with no double pair, has gaps $2,0,0$ in some order. A genuine triangle would need three positive integral angles.

## 4.3. Three marked corners are impossible for $N\le5$

First there must be an ordinary point when $k=3$. If all points have degree at least three, their number $J$ is at most $N$. The bipartite bound $3N\le2(N+J)-4$ leaves $N=4,5$, $J=N$, with all degrees three. For $N=4$ the six faces would all have length four, impossible for the outer face since four-cycles bound lenses. For $N=5$ the complement in $K_{5,5}$ is 2-regular, hence a ten-cycle or a four-cycle and a six-cycle. Neither gives a planar graph.

To check this last assertion label the two sides $0,\ldots,4$ and $5,\ldots,9$. For the ten-cycle omit $i$ joined to $5+i$ and $5+((i+1)\bmod5)$. Use branch sets $\{2,3,4\},\{5,6,7\}$ for a subdivision of $K_{3,3}$, replacing two missing edges by $2,9,0,7$ and $4,8,1,5$. For the other complement omit the four edges between $\{0,1\}$ and $\{5,6\}$ and the cycle $2,7,4,9,3,8,2$. Use $\{2,3,4\},\{5,6,9\}$ with paths $3,7,1,9$ and $4,8,0,9$. All other required edges are present.

By (1) there are three possible shapes.

**Triangle.** An ordinary pair must repeat one position, since otherwise the remaining angle would be an integral multiple of a right angle. Hence there is a $45^\circ$ or $135^\circ$ corner. The latter leaves only $45^\circ$ of acute angles per tile for the four outer right angles, too little. With $45^\circ$ write the other two as $\alpha\le\beta$, $\alpha+\beta=135^\circ$. If $\alpha>45^\circ$ each outer sector needs two copies of $45^\circ$, requiring eight. Equality makes a right triangle. If $\alpha<45^\circ$ then $\beta$ is obtuse and $5(45^\circ+\alpha)\ge360^\circ$ gives $\alpha\ge27^\circ$. The only ways to make a right angle are two $45^\circ$ or, when available, three $30^\circ$. At most $\lfloor5/2\rfloor+\lfloor5/3\rfloor=3$ sectors can be supplied.

**Quadrilateral.** The marked angles sum to $270^\circ$. An ordinary point must repeat a position of $45^\circ$ or $135^\circ$, and there is at most one such position. Thus $2T_2\le N$, giving $J\le N+T_2/3$ and hence $J\le N$. There are $F=2N-J+2$ faces. Four-step faces are simple cycles by minimum degree two. If there are $C$ of them, then $6N\ge4C+6(F-C)$, giving $C\ge3N-3J+6\ge6$. Yet each is a lens, and each tile has only two sides with both ends marked. Thus $C\le N$, impossible.

**Pentagon.** The marked angles sum to $360^\circ$. If all are obtuse, (2) gives $T_2=0$. Otherwise write $\alpha<90^\circ<\beta\le\gamma$. Then $\gamma>135^\circ$ and $180^\circ<\alpha+\gamma<270^\circ$. A $\gamma$ with a $\beta$ needs precisely one $\alpha$. Two copies of $\gamma$ exceed $270^\circ$ and adding $\alpha$ reaches or exceeds $360^\circ$, with equality only if $\beta=\gamma$. A lone $\gamma$ without $\beta$ needs at least two copies of $\alpha$. When $\beta<\gamma$, the equal supplies of $\alpha,\gamma$ force one of each angle at every point. When $\beta=\gamma$, each point needs at least half as many acute as obtuse angles, with equality only at a full turn of three. The total numbers force equality throughout. Again no ordinary point exists.

## 4.4. Four tiles with at least four marks each

Let $K$ be the union of the four targets. Suppose first it has no bounded complementary component. All exposed edges then follow the frame axes. Each tile has at least two off-axis sides since otherwise it has at most two marks. Such sides are fully covered by seams with other targets, and different sides need different neighbors. The graph of positive-length contacts is therefore connected and has $4\le p\le6$ edges.

Use all corners, seam endpoints and point contacts as subdivision vertices. Write $r_v$ for the number of incident targets and $e_v$ for the number of seams ending at $v$. At each of the $d$ interior junctions $e_v=r_v\ge3$. At boundary points $e_v\le r_v-1$. Counting the Euler characteristic of the union by subtracting repeated vertices and correcting repeated open seams gives

$$
 1=4-\sum_v(r_v-1)+p,\qquad 3+p\ge2p-d.
$$

This count uses each pair's maximal seam. Its open segment has both sides occupied and admits no further contact. Each mark is incident with an off-axis side. A boundary point has at most $2e_v$ marks and an interior point at most $e_v$. Hence

$$
 4k\le4p-\sum_{v\ {\rm interior}}e_v\le4p-3d\le p+9\le15,
$$

a contradiction.

Take a bounded complementary component in its own axes. From a point whose two coordinates avoid all vertices, four axial rays first hit four distinct tiles, by the supporting-line argument in [§3.2](03-examples.md). The assignment of the four tiles is constant. Indeed at any interior point $z$ take a limit along generic points with constant assignment. The bottom support of the upper tile is at least $\operatorname{dist}(z,K)$ above $z$, and its horizontal projection contains $z_x$. It cannot have any other role in a limiting assignment. The four roles are therefore locally constant and the component is connected.

The four supports bound an open rectangle containing the component and missing $K$, so it is the component. Each tile contains its full wall by taking limits. Opposite tiles are strictly separated. Adjacent ones meet at a corner of the rectangle and their intersection is that point or a segment issuing from it. Thus the only possible common marks lie at the ends of four intersections. Since $4k\le4\cdot2\cdot2$, equality holds. All four seams are whole shared sides with both ends marked. On each tile these sides and the wall are consecutive, say $AB,BC,CD$.

The two angles at each hole corner sum to three and are therefore both obtuse. If there are right angles, the wall is uniquely the middle edge of the four consecutive marked positions. Otherwise the four outer endpoints together have angle sum four, so each uses exactly one. Hence $BC$ is uniquely the side between obtuse angles. Opposite wall lengths give $s_1=s_3,s_2=s_4$ cyclically. Counting all seams from the two alternating pairs gives

$$
 (s_1+s_3)(AB+CD)=(s_2+s_4)(AB+CD)
$$

in prototile lengths. The four scales are equal and the hole is a square. It is the only hole, since the four adjacent intersections and no others give Euler characteristic $4-4=0$ for the connected union.

**The corresponding shape criterion.** Write $A,B,C,D$ also for the four consecutive nonright angles. Summing the four hole angles gives $B+C=3$, and the angle sum gives $A+D=r+1$. If $AB\ne CD$, seams can match only like sides since scales agree. Thus $2B=2C=3$, and $2A,2D$ are integral. In degrees this gives $B=C=135^\circ$ and $A,D\in\{45^\circ,135^\circ\}$.

Conversely, suppose the two angle sums hold and either $AB=CD$ or the preceding special-angle conditions hold. Put $BC$ on the top wall of a square hole, directed to the right with the tile above it. For equal lengths the ray $BA$ has angle $B$ and the ray $CD$ has angle $2-C=B-1$, in right-angle units from the horizontal. Successive clockwise quarter turns about the hole center therefore match $BA$ to $CD$. For the special angles the shared sides follow the extended diagonals of the square. Use the two diagonal reflections and their composition to place the three other copies. In both cases adjacent tiles lie on opposite sides of their common supporting lines and opposite tiles are strictly separated. The remaining outer chains on the copies follow a single pair of perpendicular axes. For the quarter turns this follows by rotation, and for diagonal reflections the special angles make the outer chains horizontal and vertical. Fill the hole and complete the exterior on its own grid after a common rescaling.

## 4.5. Five tiles have at most four marks each

By Chapter 1 only $k=5,6$ need exclusion. Write $D,S$ for the numbers of pairs with multiplicities two and one. For $k=6$, (4) excludes multiplicity four at a point. The bound $2D+S\le18$ gives either two triple points or none. With two triples the eighteen edges force nine double pairs, giving $K_5$ minus one edge. Its three degree-four vertices need both triples by (3) and the other two need neither. The same three tiles cannot meet twice.

With no triples $2D+S=15$, $D+S\le9$. All single degrees are even, so $D=6,S=3$ and the singles form a triangle. The doubles are exactly $K_{2,3}$ between this triangle and the other two centers. On suppressing ordinary points we have twelve faces. Besides the six lenses the other six faces have total length eighteen, hence are triangles. A bounded one containing either of the two other centers violates §4.2.

For $k=5$, (4) excludes a fivefold point. A fourfold point exhausts the row bound seven on each participating tile, so none of these four tiles can have another multiple point. The remaining $25-4$ marks cannot pair. Hence with $T$ triples we have

$$
 T_2=(25-3T)/2,\qquad 2D+S=(25+3T)/2\le18.
$$

Thus $T=1$ or $3$.

If $T=3$ there are eight doubles and one single $uv$. The triple counts at $u,v$ are even and those elsewhere odd by (3). They sum to nine and each is at most three. Counts $3,3,3,0,0$ repeat a triple and $3,3,2,1,0$ repeat a pair three times. This leaves $w$ three times, $u,v$ twice and $a,b$ once each. The triples are $wau,wuv,wvb$ up to names. The double graph is $K_5$ minus $uv,ab$. Each of $wa,ua,vb,wb$ still has an ordinary point, and $ub,va$ each have two. These give six internally disjoint paths between $\{w,u,v\}$ and $\{a,b\}$. The point $wuv$ provides the third opposite branch vertex, giving a subdivision of $K_{3,3}$.

Finally let the sole triple be $V=abc$, with remaining tiles $d,e$. Then $2D+S=14$ and $D+S\le9$. Single degrees are even at $a,b,c$ and odd at $d,e$, so $S=2$ or $4$. Two singles must form the path $d,c,e$. Four can form a spanning path, a triangle and disjoint edge, or a triangle with a pendant edge. The triangle and edge would require each of $a,b,c$ to have double contacts with both $d,e$, exceeding capacity. For a path $d,a,b,c,e$ the doubles are $ac,ae,cd,bd,be$. After suppressing ordinary points the two triples of vertices $\{d,e,V\},\{a,b,c\}$ give $K_{3,3}$. Filling the required degrees in the other two cases gives

| Doubles | Singles | All triangles after merging parallel edges |
|---|---|---|
| $ab,ac,bc,ad,be,de$ | $cd,ce$ | $abc,acd,bce,cde,Vab,Vac,Vbc$ |
| $ac,bc,ae,be,cd$ | $ab,ad,bd,de$ | $aed,bed,acd,bcd,Vac,Vbc$ |

In each row retain $V$ and suppress ordinary points. After merging parallel edges the graph has six vertices and eleven edges, hence six triangular faces and one quadrilateral by the sum of face lengths. Restoring parallel edges only restores bounded lenses. In the first row at least two of $abc,acd,bce$ are faces. In the second row $acd,bcd$ are both faces. At least one is bounded in either case and has three ordinary points and two double pairs, contradicting §4.2.

**Result references.** [T130215–T130216](../../Results/Topics/G0021.md#t130215), [T130221–T130228](../../Results/Topics/G0021.md#t130221), [D130156](../../Results/Topics/G0021.md#d130156).
