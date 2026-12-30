# Fair tilings of the plane with one exceptional point or one exceptional tile

[Contents](README.md) · [Finite certificates and reproduction guide](../../Code/Fair-Tilings/README.md)

A tiling of the plane is **fair** here if all tiles have the same positive area and the same perimeter and no two are congruent, even after reflection. All polygons are closed, with pairwise disjoint interiors. We count genuine corners only. A T-junction is a point which is a corner of a tile and lies in the relative interior of a side of another. We count the point once, irrespective of the number of incident tiles. In an edge-to-edge tiling two distinct tiles meet only in a full common edge, a common vertex or the empty set.

**Theorem.** There are two fair tilings of the Euclidean plane with the following properties.

1. Every tile is a strictly convex hexagon. The whole plane has exactly one T-junction.
2. The tiling is edge-to-edge. Exactly one tile is a strictly convex heptagon and every other tile is a strictly convex hexagon.

Strict convexity of a polygon means that all its interior angles are strictly smaller than $\pi$. The two examples use the same area and perimeter. They come from different choices of the central tile. We do not prescribe an arbitrary number of exceptional points or tiles.

**Background.** In [preprint WRS-P004951-v1, Theorems 1 and 2](https://worldresearchstate.com/research/papers/WRS-P004951/v/1/), Zixuan He gives fair edge-to-edge tilings by hexagons and by pentagons, including hexagonal examples arbitrarily close to a regular honeycomb. We use the idea of moving vertices in a finite patch under exact area and perimeter constraints. Our starting pattern has seven sectors and a special central patch. The two conclusions here concern a prescribed single exception. For the finiteness problem for irregular vertices and a related sector construction, see [Frettlöh, Glazyrin and Lángi, Theorem 1 and Problem 1](https://arxiv.org/abs/1911.12752).

**Structure of the proof.** A dual construction gives all tiles the right area and every noncentral tile the right perimeter. A certified local perturbation fixes the central perimeter and makes a chosen turn flat. Changing just that last constraint gives the heptagon variant. Three further finite checks allow local motions everywhere outside the central patch. A Baire category argument separates the shapes of all the remaining tiles. The [program](../../Code/Fair-Tilings/verify_hexagons.py) verifies the finite inequalities with integer interval arithmetic. The arguments for the infinite tiling and its coverage are given below.

## 1. Seven sectors and a dual tiling

Set

$$
\theta=\pi/7,\quad c=\cos\theta,\quad s=\sin\theta,\quad
U=(c,-s),\quad V=(c,s).
$$

Write $R$ for rotation through $2\theta$ about the origin and $R_\theta$ for rotation through $\theta$. Then $RU=V$. In sector $k$, where $k$ is read modulo seven, take the sites

$$
R^k(iU+jV),\qquad i,j\ge0\text{ integers}.
$$

The labels $(k,0,j)$ and $(k+1,j,0)$ with $j>0$ name the same site on a ray. Identify all labels for the origin. Divide each unit lattice parallelogram by the diagonal parallel to $V-U$. In the cell based at $iU+jV$, before rotation, the two triangles are the translates of $(0,U,V)$ and $(U+V,V,U)$.

Put

$$
X=\frac{4c}{7},\qquad Y=\sqrt{\frac27-X^2},\qquad
x=(X,Y),\qquad y=U+V-x .
$$

We have $0<Y<4s/7$, which places $x$ inside the first triangle and $y$ inside the second. These strict inequalities are included in the finite verification. Use as dual vertices the points

$$
a_{kij}=R^k(iU+jV+x),\qquad
b_{kij}=R^k(iU+jV+y).
$$

For each site join the dual vertices in its incident triangles in circular order. There are six such vertices at every site except the origin, which has seven.

### 1.1. Why the construction fits across the rays

In one sector the dual vertices of adjacent triangles are symmetric about the midpoint of their common edge. Across the first edge on the ray through $V$ the two dual points are $x,Rx$. Their line has equation

$$
(R_\theta x)\cdot z=c\lVert x\rVert^2.
$$

At $z=V/2$ the left side is $X/2=2c/7$, exactly the right side. The two dual points lie on opposite sides of the ray. The segment thus passes through the midpoint, and translating along the ray and rotating gives every other seam.

To see coverage, join the dual point inside each triangle to its three edge midpoints. Assign the three resulting corner regions to their respective sites. Across an edge the two segments ending at its midpoint continue along one straight segment. Taking the union of the regions assigned to each site gives exactly the proposed polygons, with no overlap of interiors and no gap.

### 1.2. Common area and perimeter away from the origin

Relative to an interior site the six vertices, up to rotation, are

$$
x,\quad V-x,\quad x-U,\quad -x,\quad x-V,\quad U-x.
$$

They form a centrally symmetric hexagon. Taking successive determinants and the lengths of the three pairs of opposite edges gives

$$
A=2cs,\qquad
P=2\bigl(\lVert 2x-U\rVert+\lVert 2x-V\rVert+\lVert 2x-U-V\rVert\bigr).
\tag{1}
$$

At a site on a ray other than the origin, each adjacent sector supplies half of such a hexagon. The cut joins midpoints of opposite edges, so each half has area $A/2$ and contributes $P/2$ along the exterior. The two new joins are straight by Section 1.1. All genuine corners are inherited from the sector pieces. Strict convexity for both the interior and seam shapes is also checked in Section 4.

The origin tile is the regular heptagon with vertices $a_{k00}=R^k x$. Its area is

$$
\frac72\lVert x\rVert^2\sin(2\theta)=A.
$$

Its perimeter need not be $P$. All subsequent changes of the central tile will be confined to a finite patch with fixed boundary.

## 2. A central patch with one flat turn

Define the layer of site $(k,i,j)$ to be $i+j$. Take the origin and the first two layers. This gives $1+7+14=22$ tiles. A vertex can move if all three tiles incident to it lie in the patch. There are 28 movable vertices, four per sector,

$$
a_{k00},\quad b_{k00},\quad a_{k01},\quad a_{k10}.
$$

Indeed a dual vertex belongs to the three sites of its primal triangle. A triangle of the first type has maximum layer $i+j+1$, and one of the second type has maximum layer $i+j+2$. These give just the listed cases. Write $z\in\mathbb R^{56}$ for their coordinates. Take the central vertices in order starting at $a_{000}$, and let $t=a_{400}$ with neighbors $l,r$.

Let $F(z)\in\mathbb R^{44}$ consist, in order, of

* the 21 signed areas of the noncentral tiles minus $A$,
* all 22 perimeters minus $P$, keeping all seven segments in the central perimeter,
* the scalar $\det(t-l,r-t)$.

We can omit the central area. In the sum of the signed areas every internal edge occurs twice with opposite orientations and every outer edge is fixed. The total remains $22A$. At a solution with $(t-l)\cdot(r-t)>0$, the last equation makes $t$ lie strictly inside the segment $lr$. The lengths of the two segments then add to the length of the true side $lr$.

### 2.1. From an approximate configuration to an exact one

The [certificate](../../Code/Fair-Tilings/verify_hexagons.py) specifies 28 pairs of terminating decimals in the array called **CENTER_INPUT**. Treat them as a rational vector $\bar z$. The unchanged boundary vertices still have their exact values from Section 1. The finite verification gives a rational matrix $B$ of size $56\times44$ with the following inequalities. Vector norms are maximum norms and matrix norms are the induced maximum absolute row sums.

$$
\begin{aligned}
\lVert F(\bar z)\rVert_\infty&<10^{-10},&
\lVert B\rVert_\infty&<64,\\
\sup_{\lVert z-\bar z\rVert_\infty\le10^{-7}}
\lVert I-DF(z)B\rVert_\infty&<1/4 .
\end{aligned}
\tag{2}
$$

For $\lVert u\rVert_\infty\le10^{-9}$ put

$$
\Phi(u)=u-F(\bar z+Bu).
$$

Since $64\cdot10^{-9}<10^{-7}$ the derivative bound in (2) applies everywhere on this ball. The map has Lipschitz constant at most $1/4$ and

$$
\lVert\Phi(u)\rVert_\infty
\le\lVert F(\bar z)\rVert_\infty+\tfrac14\lVert u\rVert_\infty
<10^{-9}.
$$

The contraction theorem gives a fixed point $u_*$, hence $F(z_*)=0$ at $z_*=\bar z+Bu_*$. Uniqueness is needed only on this small parameter ball in the specified affine slice.

### 2.2. Geometry and distinctness in the core

For a polygon $Q$ define the congruence invariant

$$
S(Q)=\sum_{\text{genuine sides }e\text{ of }Q}|e|^2 .
$$

A pair of distinct values excludes congruence, including reflected congruence. All of the following checks hold throughout the coordinate box of radius $10^{-7}$ around $\bar z$.

1. The dot product $(t-l)\cdot(r-t)$ is strictly positive.
2. On deleting $t$ from the central polygon, every directed edge of each of the 22 polygons has every other vertex strictly to its left, with determinant greater than $10^{-3}$.
3. The 22 values of $S$, computed with the merged central side, differ pairwise by more than $10^{-4}$. Each differs by more than $10^{-6}$ from all values in the unperturbed exterior.

At $z_*$ the central tile is therefore a strictly convex hexagon. Its two neighbors at $t$ still have genuine corners there. For cancellation of oriented boundary segments we continue to split $lr$ at $t$. Summing the 22 oriented boundaries leaves the unchanged outer boundary of the patch. For any point off the old and new edges, the sum of winding numbers, hence the number of covering tiles, is unchanged. Closedness and finiteness complete coverage at boundary points, and an overlap of interiors would contain a point off all edges. Thus the replacement fits the patch exactly.

### 2.3. The heptagon variant

By (2), $DF(z_*)B$ is invertible. Apply the inverse function theorem to $u\mapsto F(z_*+Bu)$, keeping the first 43 coordinates of its output zero and making the last a sufficiently small positive number. Now $l,t,r$ turn strictly left. At the flat configuration all other vertices of the central tile lay strictly to the left of both directed segments $lt,tr$, and $t$ lay strictly to the left of each nonincident edge. All these inequalities persist. The central tile is a genuine strictly convex heptagon with perimeter $P$ and area $A$. Its neighbors retain their genuine corners, so this patch is edge-to-edge.

All inequalities of distinctness between the 21 other core tiles and between them and the exterior persist by continuity. The heptagon is distinguished from every hexagon by its number of sides. We need no continuity of $S$ across the change from one merged side to two genuine sides. The same cancellation of oriented boundaries proves coverage. For either choice of the core we now freeze it, including its entire boundary.

## 3. Local motions in the exterior

The exterior is still a periodic pattern within each sector with a second type of tile on its seams. The task is to make all its tiles distinguishable while preserving the two exact constraints on every tile.

### 3.1. Three patches cover all cases

Let

$$
D_2=\{(a,b)\in\mathbb Z^2:\max(|a|,|b|,|a+b|)\le2\}.
$$

There are 19 offsets. Use them about a chosen center in one sector. If a center $(h,0)$ has an offset $(a,b)$ with $b<0$, the corresponding site lies in the preceding sector with coordinates $(-b,h+a+b)$. At $b=0$ keep the original sector. This is the continuation of the triangular lattice across the ray at the level of combinatorial labels.

Every exterior site can be written with $i\ge1$, $j\ge0$, $i+j\ge3$. The following table gives a patch containing that site and a congruent representative patch used in the verification.

| Site | Actual center | Representative |
|---|---|---|
| $j\ge3$ | $(i+2,j)$ | $(3,3)$ |
| $j=2$ | $(i+2,2)$ | $(3,2)$ |
| $j=1$ | $(i+1,2)$ | $(3,2)$ |
| $j=0$ | $(i+2,0)$ | $(5,0)$ |

For example the third row uses offset $(-1,-1)$. All actual centers have layer at least five. Each offset lowers the layer by at most two, also after the seam conversion. The patch is therefore disjoint from the core as a set of tiles. The first type lies in the interior, the second just reaches the ray, and the third straddles it. Translation inside a sector or along a ray and rotation by a multiple of $2\theta$ give the indicated congruences.

Each patch has 24 vertices incident only to tiles of the patch. This can be checked by counting primal triangles whose three sites are in the patch. The program reconstructs the cyclic order of every dual face from these triangles. At a vertex on the patch boundary at least one incident tile is absent, so it is fixed.

### 3.2. The constrained tangent calculation

Write the 48 movable coordinates as a vector. The constraints are the 19 areas except the first, followed by the 19 perimeters. Let $J$ be their $37\times48$ derivative matrix, and let $M$ be the $19\times48$ derivative of the vector of $S$ values. Again the omitted area is fixed by boundary cancellation. Each representative admits a rational $48\times37$ matrix $B$ satisfying

$$
\lVert B\rVert_\infty<500,\qquad
\lVert JB-I\rVert_\infty<10^{-8},\qquad
\lVert M\rVert_\infty<100 .
\tag{3}
$$

Thus $J$ has full row rank and $\lVert(JB)^{-1}\rVert_\infty<2$. Choose the integer vector $w$ with entries

$$
w_k=((k^3+7k+11)\bmod53)-26,\qquad 0\le k<48.
$$

For the coordinate order used in the program put

$$
v=w-BJw,\qquad v_*=v-B(JB)^{-1}Jv .
$$

Then $Jv_*=0$ exactly and

$$
\lVert Mv_*-Mv\rVert_\infty\le 10^5\lVert Jv\rVert_\infty .
\tag{4}
$$

The computed intervals for the 19 entries of $Mv$, enlarged in both directions by the upper bound in (4), are separated from each other and from zero by more than $10^{-6}$. In particular every actual component of $Mv_*$ is nonzero and no two are equal.

By the implicit function theorem the exact level set of the constraints, with the boundary fixed, is a smooth manifold near this configuration. A line in a coordinate chart through the point realizes the tangent vector $v_*$ by a curve in that manifold. Consequently a pair of equal $S$ values within this patch can be made different by an arbitrarily small motion. The same holds for a tile of the patch paired with a tile outside it, since the outside tile does not move.

For subsequent use the boundary may already have moved slightly. For fixed $B,w$, the expression for $v_*$ depends continuously on the current local coordinates as long as $JB$ stays invertible. The nonzero and distinct derivative conditions are open, as is full row rank. After carrying each representative's coordinates into its translated or rotated copy, one common tolerance works for all copies of the three patches. In each motion we fix the **current** boundary.


## 4. How to verify the finite inequalities

The [reproduction guide](../../Code/Fair-Tilings/README.md) and [standalone verifier](../../Code/Fair-Tilings/verify_hexagons.py) give the inputs and all operations for (2)–(4). We describe the certification here so that the numerical role of each check is clear.

**Coordinates and incidence.** A dual point has key $(k,i,j,e)$ with $e=0$ for $a_{kij}$ and $e=1$ for $b_{kij}$. Movable keys are ordered lexicographically, first coordinate before second within a key. For an elementary parallelogram name its four sites $p,p+U,p+V,p+U+V$ before rotating the sector. The counterclockwise triangles are

$$
(p,p+U,p+V),\qquad (p+U+V,p+V,p+U).
$$

Identify equal sites on rays before going around each star. In an oriented triangle $(a,b,c)$ the sector at $a$ goes from its ray toward $b$ to its ray toward $c$. Following these successive sectors lists the dual vertices of the tile at $a$. Each edge touching a movable vertex is checked to occur in opposite senses in two listed tiles.

The core lists the origin first and then the sites $(1,0),(2,0),(1,1)$ of each successive sector. Each exterior patch uses the lexicographic order of offsets in $D_2$. The program checks the numbers of faces, free vertices and constraints. It verifies the positivity tests of Section 2.2 on the core box and strict convexity for every exterior representative. The exterior checks of small residuals are consistency checks on the inputs. The exact values of area and perimeter there follow from (1).

**Derivatives.** For a directed edge $u\to v$ set $d=v-u$. Its contributions to the differentials of twice the signed area, the perimeter and the sum of squares are

$$
\det(\dot u,v)+\det(u,\dot v),\qquad
\frac{d\cdot(\dot v-\dot u)}{\lVert d\rVert},\qquad
2d\cdot(\dot v-\dot u).
$$

Sum along the boundary, using zero velocities on fixed vertices. The derivative of the last central constraint is the derivative of twice the signed area of the triangle $(l,t,r)$.

**Rigorous bounds.** Work with closed intervals whose endpoints are integer multiples of $10^{-36}$. The number $c$ is the unique root of $8x^3-4x^2-4x+1$ in $(4/5,1)$, by the multiple-angle identity and positivity of the derivative there. Bisect to neighboring grid points and bound $s=\sqrt{1-c^2}$ by integer square roots. Use outward rounding for products, quotients and square roots, checking positivity of all denominators. This gives enclosures for the coordinates, all residuals and derivatives, including the derivatives over the enlarged core box. Matrix norm bounds sum the maximum absolute endpoint of each entry in a row and take the largest sum.

To obtain a candidate right inverse of an interval matrix $J$, form an integer matrix $D$ by rounding down $10^{12}$ times the midpoint of each entry. Solve

$$
(DD^{\mathsf T})Y=10^{12}D
$$

by fraction-free integer elimination. Round $Y^{\mathsf T}$ to multiples of $10^{-20}$ to get $B$. The proof uses the actual interval products $JB$ and the inequalities on $B$. Accuracy of this choice procedure is immaterial once those inequalities are verified. In (2) we first form $B$ at the specified center, then check it throughout the box. In (4) the entire possible correction is included before the separation test.

These are finite computations on one core and three exterior patches. They prove existence of the required central zero and exterior tangent directions in conjunction with the arguments above. No rounding is used to infer that two areas, two perimeters or two angles are exactly equal.

## 5. Removing all repetitions and retaining coverage

Choose either of the central configurations in Section 2 and fix every vertex incident to the core. Let $\mathcal V$ be the remaining countable set of vertices. Use bounded displacements in $\ell^\infty(\mathcal V,\mathbb R^2)$ with its supremum norm. Requiring every area to be $A$ and every perimeter to be $P$ cuts out a closed set containing the zero displacement, since each constraint uses only finitely many coordinates. The set is complete.

Take a sufficiently small relative open ball $\mathcal U$ about zero in this set. There are only finitely many exterior tile types before displacement and finitely many representative patches. The radius can therefore be chosen uniformly to preserve strict convexity, the rank and derivative conditions of Section 3, and the separation of exterior shapes from all fixed core hexagons. Distinctness from a central heptagon is automatic.

For any distinct exterior tiles $Q_1,Q_2$, the condition $S(Q_1)\ne S(Q_2)$ is relatively open in $\mathcal U$. It is dense there. At an equality choose a patch in the table of Section 3 containing $Q_1$. If $Q_2$ is also in the patch, the two derivatives differ. Otherwise only the first value has a nonzero derivative. In either case the exact local motion, keeping all other vertices fixed, breaks the equality within any prescribed neighborhood. There are countably many pairs, and a nonempty open subset of a complete metric space is a Baire space. The intersection of these dense open sets is thus nonempty. The chosen configuration has no congruent pair.

We finish by justifying that the infinite system of polygons still covers the plane exactly. The following argument applies to every sufficiently small bounded displacement above, including the configuration with a T-junction. The starting tiling is locally finite and has a uniform diameter bound $D$. A displacement bounded by $\rho$ preserves local finiteness since the convex hull of the new vertices of any tile lies within distance $\rho$ of its old convex hull.

Take a point $p$ off every old and new edge. Collect all starting tiles meeting a closed disk about $p$ of radius greater than $D+\rho$. Only finitely many are collected, and no other tile can cover $p$ before or after displacement. Add their counterclockwise boundary walks, retaining the two central subsegments at the flat point if present. Internal segments cancel both before and after displacement. All remaining original edges lie outside the disk, since an uncollected tile lies on their other side. During linear interpolation of their endpoints the edges move by at most $\rho$, so none crosses $p$. The total winding number about $p$ is unchanged. It was one and is now the number of polygon interiors containing $p$.

Such points form a dense set. A locally finite union of closed polygons is closed, so every boundary point is covered as well. An overlap of interiors would give an open set of overlap, which we have ruled out. Each matched whole edge is occupied on both sides in its relative interior, leaving no room for an additional corner. Each original vertex also retains its complete fan of incident angles, by continuity and the matching directions of the shared edges. Thus no extra contact has appeared. The first tiling has exactly the prescribed T-junction at $t$, and the second is edge-to-edge with just one heptagon. $\square$

The last step establishes existence without selecting explicit coordinates for every vertex of the infinite tiling. The approximate core coordinates and the finite certificates have a different purpose. They establish the local hypotheses needed for that existence argument.

[Contents](README.md) · [Finite certificates](../../Code/Fair-Tilings/README.md)
