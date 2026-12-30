# The closure of the shapes that tile a square

**You Wu**

[Contents](README.md) · [The square at fixed order](square-space.md) · [Opposite right angles](opposite-angles.md) · [The seven-unit strip](reid.md)

Two copies of a right triangle with legs $1,\sqrt2$ make a rectangle. No number of congruent copies tiles a square, by the [triangle classification](square-space.md#triangle-orders). Yet the triangle is a limit of shapes that do tile squares. Replace $\sqrt2$ by positive rational numbers tending to it, pair each triangle with a half-turn copy, and arrange the resulting rectangles in a grid.

This example changes the order of the tiling as the shape varies. What space do we obtain by allowing all orders and taking limits? Can one sequence of orders approximate all its points at once?

**Closure theorem.** Up to similarity, the closure of the convex shapes that tile a square by congruent copies consists of a two-sphere, an arc attached to the sphere at two distinct points, and one isolated point.

- The sphere consists of the proper right trapezoids, the rectangles, the right triangles and a single degenerate shape, the segment.
- The arc joins the square to the isosceles right triangle. Its interior consists of quadrilaterals with two opposite right angles and equal arms at one of them.
- The isolated point is Reid's quadrilateral. It is also the only isolated point before taking the closure.

Every point of positive area in the closure tiles some rectangle. There are exactly two maximal limits of entire fixed-order spaces. One omits the isolated point, and the other omits the interior of the attached arc. We give explicit sequences for both.

## Which space is being completed?

For a nonempty compact convex set $K$ of positive diameter, write $[K]$ for the congruence class of $K/\operatorname{diam}K$. Reflections are allowed. We compare diameter-one representatives by

$$
d([K],[L])=\min_g d_{\mathrm H}(K,gL),
$$

where $g$ runs over Euclidean isometries and $d_{\mathrm H}$ is Hausdorff distance. We work in the space of all such diameter-one classes, including the unit segment $\sigma$. The only sets of area zero in this space are segments, all representing $\sigma$.

Write $P_N$ for the result of applying this normalization to the order-$N$ prototile space $\mathcal P_N$ of the unit square, and set

$$
U=\bigcup_{N\ge1}P_N,\qquad X=\overline U.
$$

In each tiling the tiles have interior, are mutually congruent and have pairwise disjoint interiors. Partial contacts and T-junctions are allowed. A point of $P_N$ records just the shape of one tile. Normalization loses no information within a fixed order, since the inverse rescales the area to $1/N$. Both operations are continuous by continuity of area and diameter for compact convex sets. Every $P_N$ is compact by [the fixed-order theorem](square-space.md).

## A sphere made from right trapezoids

For $r>0$ and $0\le z\le1$, set

$$
a=\frac{r(1+z)}2,\qquad b=\frac{r(1-z)}2,\qquad
\mathcal T(r,z)=\left[\operatorname{conv}\{(0,0),(a,0),(b,1),(0,1)\}\right].
$$

The unscaled diameter is $\sqrt{1+a^2}$, realized between $(a,0)$ and $(0,1)$. For $0<z<1$ the two parallel sides and their common perpendicular recover both parameters. In any scale, $r$ is the sum of the bases divided by height, and $z$ is the difference of the bases divided by their sum. On the boundary the two sides of a rectangle or the two legs of a right triangle may be interchanged. This gives precisely the identifications

$$
\mathcal T(r,0)=\mathcal T(4/r,0),\qquad
\mathcal T(r,1)=\mathcal T(1/r,1).
$$

Both ends $r\to0$ and $r\to\infty$ converge to $\sigma$ uniformly in $z$. To see this, use a diameter of the normalized tile as a unit segment inside it. Every point projects onto that segment, since projecting beyond an endpoint would put the point more than one unit from the opposite endpoint. The triangle formed with the diameter lies in the tile. Thus the distance to the diameter is at most twice the area of the tile, giving

$$
d(\mathcal T(r,z),\sigma)\le\frac{r}{1+a^2}\le\min\{r,4/r\}.
$$

Define $\mathcal S$ to be the image of this family together with $\sigma$.

**Two disks.** To see the topology directly, take $\theta=\arctan a$ and $\lambda=b/a$. The four normalized points are

$$
(0,0),\quad(\sin\theta,0),\quad
(\lambda\sin\theta,\cos\theta),\quad (0,\cos\theta).
$$

These formulas extend continuously to the closed parameter rectangle $[0,\pi/2]\times[0,1]$. Indeed, moving finitely many points by at most $\delta$ moves their convex hull by at most $\delta$, by using the same convex combinations. Both vertical sides collapse to the same point $\sigma$. On each horizontal side separately we identify $\theta$ with $\pi/2-\theta$.

Cut the parameter rectangle along $\theta=\pi/4$. Collapsing the outer vertical edge of either half to a point gives a closed disk. For instance the left half maps onto a closed triangle by $(\theta,\lambda)\mapsto(\theta,\theta\lambda)$, with precisely that edge collapsed. The two disks now have their entire boundaries paired, along the common cut and the two reflected horizontal edges. Their interiors have no identifications. Gluing two disks along their boundary gives $S^2$. The resulting continuous bijection to $\mathcal S$ is a homeomorphism by compactness. The two ends of the common cut represent the isosceles right triangle and the square.

**A complex coordinate.** There is also a direct map to the Riemann sphere. Put $x=\log_2 r-1+z$. Both boundary identifications become $x\sim-x$, and

$$
\mathcal T(r,z)\longmapsto\cosh\bigl(\pi(x+iz)\bigr),
\qquad \sigma\longmapsto\infty
$$

is a homeomorphism. Indeed $w=\exp(\pi(x+iz))$ ranges over the nonzero closed upper half-plane. The roots of $w+w^{-1}=2\xi$ are reciprocal. If nonreal, precisely one lies in the upper half-plane. If real, the two lie on the same boundary ray and represent the same shape. The modulus of the image tends uniformly to infinity as $|x|\to\infty$. These facts give a continuous bijection from the same compact quotient.

## The extra arc and the isolated point

Let $J$ denote the image of

$$
J(z)=\left[\operatorname{conv}\left\{
(0,0),\left(\frac{1+z}{2},0\right),
\left(\frac12,\frac12\right),\left(0,\frac{1-z}{2}\right)
\right\}\right],\qquad 0\le z\le1,
$$

and put $J^\circ=J((0,1))$. Let

$$
H=\left[\operatorname{conv}\{(0,0),(3,0),(3,1),(2,2)\}\right].
$$

In the interior of $J$ the right angle at $(1/2,1/2)$ has equal arms. The other right angle, at the origin, has arms in ratio $(1+z)/(1-z)$, so it recovers $z$. Conversely, in a quadrilateral with opposite right angles and one equal pair of arms, normalize the other pair to sum to one and place that right angle at the origin as above. The diagonal joining its two neighbors is the hypotenuse of an isosceles right triangle on the far side. Its third vertex is $(1/2,1/2)$. This recovers the displayed model.

Thus $J$ is an embedded arc and its only intersections with $\mathcal S$ are

$$
J(0)=\mathcal T(2,0),\qquad J(1)=\mathcal T(1,1).
$$

Both right angles of $H$ have unequal arms, respectively $3,1$ and $\sqrt2,2\sqrt2$. Hence $H$ is outside the compact set $\mathcal S\cup J$ and has positive distance from it.

**Necessity.** The [classification for a variable rectangle](README.md#twelve-copies-for-a-variable-rectangle) applies in particular to a square. Its inputs are the [polygon bound](odd-rigidity.md#preliminaries), the [triangle theorem](square-space.md#triangle-orders), the [restriction to two right angles](quadrilaterals.md), the [exclusion of pentagons](pentagons.md) and the [classification with opposite right angles](opposite-angles.md). Adjacent right angles give the rectangular and proper trapezoid cases. Opposite right angles give exactly $J^\circ$ and $H$ for nonrectangular quadrilaterals. It follows that

$$
U\subseteq\mathcal S\cup J\cup\{H\}.
$$

The right side is compact, so it contains $X$ as well. This is the step where the classification across all orders matters. Finiteness of the isolated exceptions at each fixed order by itself would allow new accumulation points as $N$ grows.

**Sufficiency.** For $r=i/j$ with $i,j$ positive integers, divide a square into $i$ rows and $j$ columns. In each cell of height $1/i$ and width $1/j$, cut from the point at fraction $(1+z)/2$ on the bottom edge to the point at fraction $(1-z)/2$ on the top edge, both measured from the left. The two pieces are half-turn images. Hence

$$
\mathcal T(i/j,[0,1])\subseteq P_{2ij}.
$$

Density of the rational ratios and the segment limit give $\mathcal S\subseteq X$. For $J(z)$, use the displayed unscaled coordinates. Rotate the tile by successive quarter turns about $(1/2,1/2)$. The four boundary division points have equal cyclic offsets, so the four copies partition a unit square. This proves $J\subseteq P_4$, including both endpoints.

Finally, [Reid's six-tile construction](opposite-angles.md#dimensions-and-constructions) fills a $7\times3$ rectangle. Three columns and seven rows of these rectangles fill a square of side 21, so $H\in P_{126}$. For minimality see [the seven-unit strip](reid.md).

We have proved

$$
\boxed{X=(\mathcal S\cup J)\sqcup\{H\}.}
$$

Every point on $J$ is approached by other points on $J$. Every point of $\mathcal S$ is approached by distinct points on the rational-parameter arcs just constructed. Thus $H$ is the only isolated point of $X$ and of $U$. Applying the variable-rectangle classification in the reverse direction, the positive-area part of $X$ is precisely the set of shapes tiling some rectangle. The closure statement leaves open which individual proper right trapezoids tile a square.

The connected part $\mathcal S\cup J$ has homotopy type $S^2\vee S^1$. For example, collapse the common cut of the two disks to one point. It is a contractible subcomplex of a finite triangulation, so its collapse is a homotopy equivalence. The sphere remains a sphere and $J$ becomes a circle. In the original space its two endpoints are distinct.

## Two maximal limits of entire layers

For positive squarefree $d$, write

$$
X_d=\overline{\bigcup_{m\ge1}P_{dm^2}}.
$$

Thus $d$ records the squarefree part of the tile count. In the next limit the Hausdorff distance is between compact *sets of shapes*, using $d(\cdot,\cdot)$ on individual shapes.

**Layer theorem.** As $n\to\infty$,

$$
P_{4d\,15^{2n}}\ \longrightarrow\ X_d=
\begin{cases}
\mathcal S\cup J & d=1,\\
\mathcal S\cup\{H\} & d=14,\\
\mathcal S & \text{otherwise}.
\end{cases}
$$

**Proof.** The [frame dimensions for equal arms](opposite-angles.md#dimensions-and-constructions) show that an interior point of $J$ is possible only for $N=4m^2$. Repeating the four-tile construction in an $m\times m$ grid proves sufficiency. In the units of the displayed Reid quadrilateral, a tiled square has integral side $s$ by the [integral wall argument](opposite-angles.md#dimensions-and-constructions). Thus

$$
2s^2=7N,\qquad s=7k,\qquad N=14k^2.
$$

Only necessity is used for this last family. For example, $k=1,2$ are excluded by [strip removal](reid.md#peeling-a-strip). The two exceptional sets $J^\circ$ and $\{H\}$ therefore require different square classes. This proves each upper inclusion.

To approximate the sphere at a common order, take integers $|h|,|k|\le n$ and set

$$
i=2d\,3^{n+h}5^{n+k},\qquad
j=3^{n-h}5^{n-k}.
$$

The order $2ij=4d\,15^{2n}$ is independent of $h,k$, while

$$
\log(i/j)=\log(2d)+2h\log3+2k\log5.
$$

These values are dense on the real line as the parameter windows grow. Indeed $\log3/\log5$ is irrational by unique factorization. Pigeonholing the fractional parts of its multiples gives arbitrarily small nonzero integer combinations of the two logarithms. Integer multiples of any such combination approximate every real number to within its absolute value. Each available ratio gives the whole arc in $z$, so the ordinary arcs in these layers have union dense in $\mathcal S$, including the segment in its closure.

For $d=1$ the entire extra arc is present. For $d=14$, once $n\ge1$ the order divided by $126$ equals $(2\cdot15^n/3)^2$, so the Reid example can be replicated in a square array. This proves the lower inclusions.

Replicating any square tiling in a $15\times15$ array makes these layers nested. For any positive tolerance, approximate the points of a finite net of the claimed limit to within half the tolerance, taking the net itself of that same radius. The largest of the finitely many indices works for the whole limit and every later index. This proves Hausdorff convergence. $\square$

**Maximality.** Each full layer is contained in one of the two closed sets $\mathcal S\cup J$ and $\mathcal S\cup\{H\}$. For any convergent sequence of layers, infinitely many of its terms lie in one of the two. Its limit must then lie there too. Since both sets occur as limits and neither contains the other, they are precisely the inclusion-maximal limits. Smaller limits can occur.

**Simultaneous approximation.** For an arbitrary nonempty $K\subseteq X$ there exists one sequence $N_j\to\infty$ such that

$$
\sup_{Q\in K}\operatorname{dist}(Q,P_{N_j})\longrightarrow0
$$

if and only if $K$ does not contain both $H$ and a point of $J^\circ$. Each target may use its own tiling at order $N_j$. Sufficiency follows from the layer theorem. Conversely, fix $J(z)$ with $0<z<1$. Its distance from $\mathcal S\cup\{H\}$ and the distance of $H$ from $\mathcal S\cup J$ are both positive. No one layer can approximate both targets more closely than the smaller of those distances. Even pointwise convergence along a common sequence fails for that pair.

For this incompatibility alone one can dispense with the integral wall argument. Summing sides on a Reid wall gives $s=x+y\sqrt2$ with $x,y$ nonnegative integers. Rationality of $s^2$ forces $xy=0$, giving $N=14k^2$ or $28k^2$. Neither is a square. Integrality removes the second possibility when identifying $X_d$.

**Keeping a prescribed seed.** The same construction describes the limit of $P_{N_0\,15^{2n}}$ for every seed $N_0$. It equals the closure of the union of $P_{N_0L^2}$ over odd $L$. If $N_0$ is odd, [odd rigidity](odd-rigidity.md) leaves only rectangles. Grids of $i$ rows and $j$ columns with

$$
i=N_0\,3^{n+h}5^{n+k},\qquad j=3^{n-h}5^{n-k}
$$

give dense rectangular ratios. The limit is the closed interval of rectangles together with $\sigma$. For even $N_0$ replace the initial factor $2d$ in the trapezoid construction by $N_0/2$. The limit contains $\mathcal S$. Add $J$ for square $N_0$, and $H$ for $N_0=14v^2$, since $3\mid15^n$ for $n\ge1$. In all other even cases the sphere is the entire limit. The upper bounds apply to every odd $L$, and the nested sequences reach the indicated closures.

## How far apart are the exceptional shapes?

Here are explicit margins in the diameter-one metric. Set $M=1+2/\sin(\pi/8)$. Then

$$
\operatorname{dist}(H,\mathcal S\cup J)\ge\frac1{8M\sqrt{20}},
\qquad
\frac{z(1-z)}{150}\le
\operatorname{dist}(J(z),\mathcal S)\le\min(z,1-z).
$$

**Matching vertices.** Let $K$ be a quadrilateral whose angles are at most $135^\circ$ and whose distinct vertices are at distance at least $\ell$ from one another. Align a convex polygon $L$ of at most four vertices, possibly a segment, at Hausdorff distance $\delta$. At a vertex $v$ of $K$ choose the unit bisector $n$ of the outer normal cone. For every $x\in K$,

$$
n\cdot(v-x)\ge\sin(\pi/8)\,|v-x|.
$$

Choose a vertex $w$ maximizing $n\cdot w$ on $L$ and $x\in K$ within $\delta$ of $w$. The support values differ by at most $\delta$, so $n\cdot(v-x)\le2\delta$. Hence $|v-w|\le M\delta$. If $2M\delta<\ell$, the four matches are distinct and in cyclic order, since the supporting directions occur in that order around the boundary. In particular $L$ must have four vertices. Corresponding edge vectors then differ by at most $2M\delta$. Normalizing them changes unit directions by at most $4M\delta/\ell$, so corresponding interior angle cosines differ by at most $8M\delta/\ell$.

**The Reid point.** For $H$, take $\ell=1/\sqrt{10}$. When the matching holds, at least one of the adjacent right angles of any ordinary quadrilateral must correspond to a $45^\circ$ or $135^\circ$ angle of $H$. The cosine difference $1/\sqrt2$ gives the stated bound. Failure of matching gives the stronger bound $\ell/(2M)$.

Every quadrilateral on $J$ has two sides of length $1/\sqrt2$. The normalized Reid lengths are

$$
\frac1{\sqrt{10}},\quad \frac1{\sqrt5},\quad
\frac2{\sqrt5},\quad \frac3{\sqrt{10}}.
$$

The smallest discrepancy from $1/\sqrt2$ is $2/\sqrt5-1/\sqrt2$. Under matching this is at most $2M\delta$, again giving more than the required lower bound.

**The arc.** Write $q=\sqrt{1+z^2}$. For $0<z<1$ the unscaled diameter of $J(z)$ is $q/\sqrt2$, joining the points on the two coordinate axes other than the origin. Its normalized minimum vertex separation is $(1-z)/(\sqrt2q)$ and the two nonright angles have cosines $\pm z/q$. Applying the matching argument with $K=J(z)$ and $L$ ordinary gives

$$
\delta\ge \frac{z(1-z)}{8\sqrt2 M(1+z^2)}
\ge \frac{z(1-z)}{150}.
$$

Failure of matching gives at least as much. For the upper bound, place the normalized diameter at $(0,0),(1,0)$ and the equal-arm vertex at $(1/2,1/2)$. With $\theta=\arctan z$ the remaining point has coordinates

$$
\left(\frac{1+\sin(2\theta)}2,-\frac{\cos(2\theta)}2\right).
$$

It travels on a quarter circle of radius $1/2$. Comparing the same convex combinations at parameters $z,t$ gives

$$
d(J(z),J(t))\le \frac{|z-t|}{\sqrt{1+z^2}\sqrt{1+t^2}}.
$$

Taking $t=0,1$ proves the upper bound and the quarter circle also bounds the arc length by $\pi/4$.

For example, fix an odd $v$ and consider $N_e=63v^2\,2^e$. The odd exponents $e=2j+1$ give $N_e=126(v2^j)^2$, so their layers contain $H$. Even exponents give a different square class. The Hausdorff distance between any odd-exponent layer and any even-exponent layer is therefore at least $1/(8M\sqrt{20})$.

## Before taking the closure

In $U$ we may vary the order as we move. Continuity concerns only the shape. No continuous choice of actual tilings is required.

**Component theorem.** Every nonsingleton connected component of $U$ is homeomorphic to $\mathbb R$. Each pair of coprime positive odd integers $p<q$ gives two such lines, and $p=q=1$ gives one. Adding $\sigma$ completes each line to a circle. The singleton components are $H$ and precisely those proper right trapezoids in $U$ whose base sum divided by height is irrational, if any exist.

**Proof.** Now put $x=\log_2 r$ without the shift used in the complex coordinate. At the triangle end of an ordinary arc we may change $x$ to $-x$ and at the rectangle end to $2-x$. Composing the reflections generates the orbit

$$
\{2j\pm x:j\in\mathbb Z\}.
$$

This describes how to concatenate arcs. To show that these chains are whole components, we must rule out connections through nearby chains that approach them arbitrarily closely.

The [fixed-order theorem and its arc construction](square-space.md#two-kinds-of-arcs) imply that each $P_N$ meets only finitely many ordinary parameter values $r$, counting both descriptions of each endpoint. Indeed each ordinary segment has a single rational $r$, and the remaining ordinary shapes occur among finitely many exceptions and arc endpoints. Moreover every actual rectangular or triangular endpoint has rational $r$, by the [rectangle and triangle criteria](square-space.md). Thus the set of actual $x$ is countable, and for an irrational $r$ the actual points on $\mathcal T(r,[0,1])$ are themselves at most countable.

The function

$$
\Lambda(\mathcal T(r,z))=\exp\bigl(i\pi\cos(\pi x)\bigr),
\qquad \Lambda|_J=-1
$$

is continuous on $U\setminus\{H\}$. The two endpoint changes preserve its value and $J$ joins the values at $x=0,1$, both giving $-1$. A convergent sequence with nondegenerate ordinary limit must have $x$ bounded, since a subsequence escaping to infinity would converge to $\sigma$. On every bounded closed parameter window continuity follows from the compact quotient, and the definitions agree at the two attachments. The image is countable. Any connected subset of a countable metric space is a point, as seen by taking distances from one of its points. Each component therefore lies in one fiber.

For a value different from $-1$, the fiber has just one orbit of $x$ values. Its ratios $r$ are either all irrational or all rational. In the irrational case the fiber is countable and has only singleton components. In the rational case every arc in the orbit is present. At each endpoint exactly one other arc is available. The two reflections alternate and their product translates by two, so the chain extends in both directions without repetition. Along either tail $|x|\to\infty$ and the whole arc tends uniformly to $\sigma$. Parametrize the successive arcs by unit intervals on the real line. Extending to the one-point compactification by sending infinity to $\sigma$ gives a continuous bijection from a circle onto the chain together with $\sigma$, hence a homeomorphism.

The fiber at $-1$ contains the integer $x$ values and $J$. The even integers give a ray ending at the fixed triangle endpoint $x=0$ and the odd integers give a ray ending at the fixed square endpoint $x=1$. The extra arc joins these endpoints. The result is again a line, with both tails tending to $\sigma$.

Finally write $r=2^j p/q$ with $p,q$ coprime and odd. The unordered pair $\{p,q\}$ and the parity of $j$ determine the orbit and are preserved by both reflections. The two orbits for $p=q=1$ join via $J$. This gives the claimed indexing. An actual irrational-ratio trapezoid would be a singleton component, yet rational arcs approach it. The Reid tile alone is isolated. $\square$

The distinction is visible already at order 20. The right triangle with leg ratio $1:2$ is [isolated at that order](square-space.md#examples), yet in $U$ it is an endpoint of ordinary arcs and lies on a real line.

## Adding just the segment

Put $Y=(U\setminus\{H\})\cup\{\sigma\}$. The circles of the component theorem share exactly $\sigma$, and their union is path connected and dense in $Y$. Hence $Y$ is connected. If a path meets one of the possible irrational-ratio singleton components, on a small time interval around that visit it avoids $\sigma$. The component theorem forces it to be constant there. The inverse image of that singleton is both open and closed, so the whole path is constant. Thus the union of the circles is precisely the path component of $\sigma$.

There is a further difference between adding just the segment and taking the full closure.

**Loop theorem.** The group $\pi_1(Y,\sigma)$ is free on the countably many completed circles. Under inclusion in $X\setminus\{H\}$ all ordinary circles contract, while the circle traversing $J$ represents a generator of $\mathbb Z$.

**Proof.** The circles accumulate on one another, so two facts need proof. Every loop gives a finite word, and no nonempty reduced finite word becomes trivial.

Let $\gamma$ be a loop based at $\sigma$. The complementary intervals of $\gamma^{-1}(\sigma)$ are at most countable. On each such interval the path stays on one of the lines. Including the two ends gives a loop in its completed circle. Every circle has a point in the compact set

$$
K=J\cup\{\mathcal T(2^x,z):|x|\le2,\ 0\le z\le1\},
$$

which is a positive distance from $\sigma$. By uniform continuity, only finitely many excursions can meet $K$. For each other excursion choose a point of its circle in $K$ and delete it. The remaining circle minus a point is a real line, with coordinate zero at $\sigma$. Contract the excursion linearly to zero in that coordinate. Its image during contraction stays inside its original image because the latter is connected and contains zero. These contractions are continuous even when performed simultaneously. Along any sequence of distinct excursion intervals their lengths tend to zero, so the diameters of their images tend to zero as well. The finitely many remaining excursions give a finite word by their integer winding numbers.

For independence, choose finitely many of the circles. Each ordinary one has a distinct parameter

$$
s=\pi^{-1}\arccos(\cos\pi x)\in(0,1).
$$

Around their parameters choose pairwise disjoint open intervals with closures in $(0,1)$ and endpoints outside the countable set of actual readings. For a selected parameter $s_0$, map every ordinary arc in its interval to the chosen circle by

$$
x=2j\pm s\longmapsto 2j\pm s_0,
$$

preserving $z$. Send everything outside that interval to $\sigma$. This is compatible with both endpoint reflections and fixes the selected circle. There are no actual points at the interval boundaries. Continuity at $\sigma$ holds because the change in $x$ is bounded and any ordinary sequence approaching $\sigma$ must have $|x|\to\infty$.

If the special circle is also chosen, use the additional map to $J/\partial J$ which collapses the entire ordinary part and identifies the endpoints of $J$. This has degree one on the special circle after choosing its orientation. Take the product of the finitely many maps. At most one coordinate is away from its basepoint, so the image lies in a finite wedge of circles. Each selected generator maps to its own standard generator. The free fundamental group of that finite wedge detects every nonempty reduced word on the selected circles.

Finally, the ordinary circles lie on $\mathcal S$ and contract there. The special one passes through the open arc $J^\circ$ once. Collapsing the sphere to a point maps it with degree one onto $J/\partial J$. Since $\mathcal S\cup J$ has homotopy type $S^2\vee S^1$, this makes its class a generator. $\square$

The closure and layer theorems use the convex classification and the wall restrictions cited above. The component and loop theorems additionally use the finite exceptional set at each fixed order. None of these arguments requires exhaustive searches for Reid rectangles, a classification of all their square orders, or a decision on the existence of square tilings by proper trapezoids with irrational base-sum-to-height ratio.
