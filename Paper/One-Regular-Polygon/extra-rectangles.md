# One regular polygon with extra rectangles

**You Wu**

[Paper contents](README.md) · [Direction and length lemmas](extra-directions.md) · [Triangles and right angles](extra-triangles.md) · [Five and seven tiles](extra-five-seven.md) · [Four axes](extra-quadrilaterals.md) · [Equal counts](extra-equal-counts.md)

Inside a rectangular frame designate one regular polygon $P$ of **odd** order $p\ge5$ and side one. Fill the rest with $N$ convex target tiles and any finite number of rectangles. These rectangles have arbitrary sizes and orientations and do not count towards $N$. We call $P$ the hole, even when it touches the frame. It is an actual piece of the dissection. All pieces are compact and convex with positive area, and interiors are disjoint. Reflected copies, partial common sides and T-junctions are allowed.

Each piece is polygonal. A pair of pieces has a separating line, and the finitely many contacts together with the frame cover all boundaries. A genuine side is a maximal straight boundary interval. Angles are measured in **right angles** unless a radian measure is displayed. If target tiles are similar, their linear scales are called commensurable when they can be normalized to positive integers. An **odd scale sum** means that such a normalization exists with odd total. This condition need not mean that the number of pieces is odd.

## Results proved here

| Targets | Conclusion |
|---|---|
| Arbitrary convex pieces, even of different shapes | $N\ge p-1$ |
| Congruent convex pieces, $N$ odd, $p$ prime | $N\ge p+2$ |
| Five similar convex pieces and a pentagonal hole | An odd scale sum is impossible |
| Similar triangles, including independent extensions parallel to a chosen side | An odd scale sum is impossible for every odd $p\ge5$ |
| Similar quadrilaterals with at least two right angles | An odd scale sum is impossible for every odd $p\ge5$ |
| Similar quadrilaterals without parallel sides, exactly two adjacent nonobtuse angles and at least one of those acute | If $p\ge7$ is prime and the scales are commensurable, then $N\ge p+3$, with no parity condition |
| The preceding angle type with four axes in arithmetic progression | No tiling for any odd $p\ge7$, even at arbitrary positive real scales |

The prime-order count follows from the geometric lower bound below, the [five- and seven-tile exclusions](extra-five-seven.md) and the [equal-count argument for larger orders](extra-equal-counts.md). The proofs here use no computer enumeration of angle tables. In particular a regular heptagon with an odd number of congruent targets requires at least **nine**. For the indicated four-sided shape it requires at least **eleven**.

## 1. Sending rays from the hole

The first argument works with any convex polygonal hole. For each of its sides $E_j$ oblique to the frame choose a generic relative interior point $x_j$ and follow the outward unit normal $n_j$. Avoid all vertices and collinear seams in the direction of travel. There are just finitely many exceptional starting points.

The ray enters a rectangle across a side parallel to $E_j$ and leaves across the opposite side. This remains true after crossing further rectangles. It cannot return to the convex hole. It cannot end on a frame side, since $E_j$ is oblique. It therefore enters a target at some $y_j=x_j+t_j n_j$, $t_j\ge0$, whose supporting half-plane is $n_j\cdot x\ge n_j\cdot y_j$. Call that target a receiver of $E_j$.

One target cannot receive two different sides. Otherwise, for $i\ne j$,

$$
 n_j\cdot y_i\ge n_j\cdot y_j,\qquad
 n_j\cdot x_i<n_j\cdot x_j,
$$

by strict support at the relative interior point $x_i$ of the other hole side. Subtraction gives $t_j<t_i(n_i\cdot n_j)\le t_i$, and exchanging $i,j$ gives a contradiction. The sets of possible receivers are nonempty and pairwise disjoint. Thus at least as many targets are needed as there are oblique hole sides. Two distinct sides of a regular odd polygon are neither parallel nor perpendicular, so at most one is frame-parallel. This proves $N\ge p-1$.

**Equality.** If the number of targets equals the number of oblique hole sides, each side has a unique receiver. The receiver's supporting line fixes $t_j$ independently of the generic starting point. Taking closures, its receiving side contains the whole translate $E_j+t_jn_j$. The strip in between is filled by rectangles with axes parallel and perpendicular to $E_j$. This conclusion uses limits from generic starting points and does not require deciding which side of a seam a ray follows.

If all $p$ sides are oblique and $N=p$, no two neighboring sides can have positive distances $t_j$. At a hole vertex the only possible target contacts are the receivers for its two incident edges with distance zero. Strict support excludes all others. At least one such contact is necessary since the hole angle $2-4/p$ is nonintegral. Thus at least $(p+1)/2$ sides touch their receiving tiles along their full length. At an endpoint of a positive gap the strip occupies at least a right angle. The other receiver must supply the remaining nonintegral corner, of size $4/p$ or $1+4/p$ after subtracting whole right angles.

If one hole side is frame-parallel and $N=p$, at most one of the remaining $p-1$ sides can have two receivers. Every side with a unique receiver still has the translation property.

**How many targets can meet at a point?** Choose $p-1$ distinct receivers, one per chosen oblique hole side. If any of them contains $X$, its normal satisfies $n_j\cdot(X-O)>0$, where $O$ is the hole center. An open semicircle contains at most $(p+1)/2$ of the equally spaced normals. At a hole vertex only the two incident sides can contribute among the chosen receivers. Thus the total numbers of incident targets are bounded by

$$
 N-(p-1)+(p+1)/2\quad\text{at any point},\qquad
 N-(p-1)+2\quad\text{at a hole vertex}. \tag{1}
$$

## 2. Two kinds of boundary witness

A **base** of a tile is a genuine side with nonobtuse angles at both endpoints.

**Four outward normals.** Every one of the four unit frame normals occurs on a target base. To see this, order pieces from left to right whenever the interiors of their vertical projections intersect. On a common horizontal line through their interiors the left-to-right order cannot change, by convexity and disjoint interiors. This partial comparison has no directed cycle. For a cycle of length three the three open intervals have a common height. In a shortest longer cycle take an interval having the lowest upper endpoint. Its two neighbors overlap just below that endpoint, giving a chord and a shorter directed cycle. Extend the comparisons to a linear order.

All descending sides on the counterclockwise boundary of a piece face the frame or earlier pieces. Inductively all rectangles before the first nonrectangle are frame-parallel. The first nonrectangle therefore has only vertical descending sides, necessarily a single side. This side spans the full vertical projection, so its two angles are nonobtuse. The regular hole has all angles obtuse, so the first nonrectangle must be a target. Rotating the argument gives all four normals. In particular rectangles alone cannot surround this hole.

**Four exposed right angles.** Delete the frame-parallel rectangles and let $U$ be the union of the remaining closed pieces. It is a union of cells of a finite frame-parallel grid. Choose a generic linear functional in each of the four open quadrants of gradients. At a maximizing point of $U$ exactly one frame-parallel quadrant is occupied locally. Indeed all occupied rays lie strictly on the decreasing side, and the grid divides a neighborhood into whole quadrants. These four points are different, since an occupied quadrant permits only one open quadrant of supporting gradients.

An oblique rectangle cannot supply the exposed right angle. It would have to fill it alone and so be frame-parallel. Nor can the hole fit there. Each exposed corner therefore consists of a single target right angle or at least two acute target angles. The argument does not need $U$ to be connected.

On any of the four extreme supporting lines of $U$, choose a nondegenerate maximal interval of contact. At its ends the local region is a quadrant, and in its relative interior it is a half-disk. A piece covering positive length there has a whole side on the interval. We shall also use these four intervals as witnesses.

**Removing adjacent right angles.** If a common prototile has two adjacent right angles, put the intervening side on $x=0$ and its neighbors along horizontal segments to the right of lengths $a,c$. The strip $0\le x\le\min(a,c)$ cuts out a rectangle, by convexity and the horizontal support lines. Unless the tile itself is a rectangle the remainder is convex and has fewer genuine sides. Doing this on every copy preserves its scale and adds only rectangles to the fillers. Thus in a nonexistence proof by minimum side count we can exclude adjacent right angles. This reduction does not bound the side count of the original prototile before cutting.

## 3. An angle budget independent of the rectangular fillers

At a junction remove right angles, straight angles and the exterior sector of the frame. Suppose $k$ acute and $h$ obtuse angles remain, including the hole angle if present. Their sum $m$ is an integer at most four. Define the slack

$$
 \rho=k+\tfrac32h-m.
$$

It is a nonnegative half-integer. For $h=0,1$ use integrality and the strict bounds on the individual angles. For $h=2,k=0$ the sum is strictly below four. Every other case with $h\ge2$ already has capacity $k+3h/2\ge4$.

For a common angle type with $n$ genuine sides and $a$ nonobtuse angles, the sum over all junctions is

$$
 \sum\rho=\frac N2(8-n-a)+4-\frac p2 . \tag{2}
$$

Indeed giving a right angle both capacity and value one has no effect. The angle sum of an $n$-gon is $2n-4$, while the hole contributes $3p/2-(2p-4)$. Thus $N(8-n-a)+8-p\ge0$. By §2 we have $a\ge2$. For a nonrectangle $a\le3$ by the exterior turn sum. With $N\ge p-1$ this gives $n+a\le8$ and $n\le6$, with $n+a\le7$ for $p\ge9$.

At a nonempty zero-slack junction the only possibilities after the deletions are two obtuse angles alone or two obtuse angles together with one acute angle. Indeed $h$ must be even, and $h=0,k>0$ gives positive slack. Writing obtuse angles as $2-d$ in terms of their deficits, the two deficits sum respectively to one or to the acute angle. Such a junction cannot lie in a half-disk.

For $p=7$ the case $n+a=8$ has total slack $1/2$. If adjacent right angles have already been excluded, choose one of the four supporting lines avoiding the unique positive-slack junction. A nonempty zero-slack combination cannot fit in a half-disk, so only right and straight angles occur there. The side along any interval of positive contact must belong to a target, since the remaining rectangles are oblique and a hole angle is obtuse. Both its endpoints must be right, a contradiction. Thus for a minimum-side counterexample at $p=7$ one again has $n+a\le7$.

### An exclusion even without common shape

Suppose all targets are quadrilaterals with three acute angles and one obtuse angle, allowing their angles and lengths to vary. At each point

$$
 h+10\rho-2k\ge0 .
$$

For $\rho=0$ use the list just obtained. For $\rho=1/2$ we have $h\ge1,\ k\le3$. For $\rho\ge1$ use $k\le4+\rho$. At each of the four exposed corners $h=0,m=1,k\ge2$, giving at least six. But the global sum is

$$
 p+N+10\bigl(4+(N-p)/2\bigr)-6N=40-4p<24 ,
$$

a contradiction.

## 4. Tiles with two marked angles

Suppose each target has exactly two nonright angles $A,B$, labeled so that $A$ has the same residue $\alpha$ modulo one on every tile. The residue of $B$ is then $-\alpha$. No other common shape assumption is needed. Let $e$ indicate a hole vertex and let $D$ be the number of $A$ angles minus the number of $B$ angles at a junction. We have

$$
 D\alpha\equiv4e/p\pmod1,\qquad \sum D=0 . \tag{3}
$$

The following bounds hold.

* If $p=7$, then $N\ge9$.
* If $p\ge9$, then $N\ge2p-4$.
* If $p=5$ and the distance between the marked vertices is fixed across the tiles, then $N=5$ is impossible.

For the first two assertions a hole vertex in (3) shows that $\alpha$ has finite order $m$ modulo one with $p\mid m$. Interchange the labels if necessary so the solution class at a hole vertex is $D\equiv r\bmod m$ with $1\le r\le m/2$. If $t$ of these vertices have negative $D$, counting marks gives

$$
 N\ge\max\{r(p-t),(m-r)t\}\ge pr(m-r)/m .
$$

For $r\ge2$ this is at least $2p-4$. For $r=1$ we have $\alpha=4/p\bmod1$, $m=p$. A negative junction must exist since the total is zero and hole vertices have nonzero $D$. A negative hole vertex needs at least $p-1$ marks $B$, each of size at least $1-4/p$. Including the hole angle gives at least $p-3$. Elsewhere a negative junction needs at least $p$ marks $B$, totaling at least $p-4$. Both are impossible for $p\ge9$. For $p=7$ the first option needs six targets at a hole vertex and the second needs seven at some point. By (1) they require $N\ge10$ or $N\ge9$ respectively.

Finally suppose $N=p=5$. At least one mark occurs at every hole vertex. If each has two or more, each has exactly two and they must have the same label, since opposite labels sum to zero modulo one. This contradicts the odd total number of $A$ marks. Some hole vertex has a single mark, so after interchanging labels $D\equiv e\bmod5$. A negative junction $S$ has at least four $B$ marks and is unique. Choose one $A$ at each of four other hole vertices. At least three of the corresponding tiles have $B$ at $S$. By the fixed distance $S$ is equidistant from three hole vertices. It must be the hole center, which cannot be a target vertex.

## 5. Scope and open cases

The results here concern the extra-rectangle model. In particular they do not require that the ring of targets itself be connected. For comparison, [the dissection with no other fillers](odd-orders.md) has a different set of constraints.

For a heptagonal or nonagonal hole, existence with an odd number of congruent targets and arbitrary rectangular fillers remains open. The heptagon's general odd lower bound is nine. Its stronger eleven-tile bound applies only to the four-sided shape in the table. The nonagon is composite and cannot use the prime-order arguments merely by taking $p=9$.

Further exclusions have been reported for an arbitrary odd congruent count around a pentagon, for odd scale sums around every odd order $p\ge11$, and for three-nonobtuse-angle quadrilaterals at odd orders $p\ge7$. Those broader claims involve finite angle or length eliminations that are **not verified here**. No result in these chapters assumes them. Likewise preliminary lists of nine quadrilateral and 43 pentagon orders for the nonagon are candidate lists only. Passing a necessary angle or congruence test gives neither positive side lengths nor a tiling.

[Direction and length lemmas](extra-directions.md) · [Five and seven tiles](extra-five-seven.md) · [Equal counts at larger orders](extra-equal-counts.md)
