# 5. Five tiles with four nonright angles

[Area polynomials](README.md) · [Previous. Contact graphs](04-contacts.md) · [Next. Two axes](06-two-axes.md)

Keep the notation of [Chapter 4](04-contacts.md), with $N=5$, $k=4$. We will show that $r=1,2$ are impossible and $r=0$ implies $E_4$. All angles are in right angles unless degrees are shown. Only the multiple-point table in §5.1 needs a finite enumeration.

## 5.1. The contact table

The radial graph is connected and has no cut vertex. On deleting a point, a component with at most two tiles would leave each of them with at most two mutual marks and one deleted mark. On deleting a center, a singleton tile is impossible. In a component with two tiles each must have two common marks with the other and two with the deleted center. These latter four marks must be distinct, as otherwise the row count would exceed four using only two neighbors. This exhausts the deleted center's marks, separating it from the other tiles even before deletion. Thus every face has a simple boundary.

By (4) of Chapter 4 a point has multiplicity at most four. At a quadruple point each of the four tiles has row sum at most seven, so a second quadruple point is impossible. Each of the four can participate in at most one triple. There can be at most two triples, and their number is even. Two would have to pair off the four tiles, using the fifth tile twice. Each of the four then has row sum seven, with at most five contacts among the four. This would demand eight contacts with the fifth tile, whose row sum is only six. Without a quadruple point the identities

$$
 20=2T_2+3T_3,\qquad \sum m_{ij}=10+3T_3/2\le18
$$

give $T_3=0,2,4$. Here and below a sum over pairs counts unordered pairs.

**Reproducible finite step.** Label the centers $0,1,2,3,4$. A point labelled $023$ carries marks on precisely those three tiles. The [rotation program](../../Code/Area-Polynomials/contacts.py) implements the following exhaustive procedure.

1. Choose the indicated number of distinct triples or one quadruple or neither. For each pair $ij$ fill in zero, one or two ordinary points, keeping $m_{ij}\le2$ after including the higher points and requiring four occurrences per center. These are all the possible incidences. Sort the strings and use the lexicographically least list under the 120 center permutations. Number the resulting lists in increasing order from zero.
2. Create a separate vertex for each point, even for repetitions. At each vertex enumerate the cyclic orders of the neighbors by fixing the first. On arriving along a directed edge take the next edge after its reverse. The cycles of this permutation are the faces of the oriented surface obtained by thickening the graph and capping the boundary curves. The graph is connected, so $V-20+F=2$ is equivalent to a sphere embedding.
3. Require each double pair to have its lens. Choose every possible nonlens outer face. Reject a bounded three-center face with ordinary points and at least two double pairs, by §4.2. For the output only, replace equal point strings by the same name and identify simultaneous reversal of all face boundaries. Keep the canonical center labels fixed.

Of 25 inputs, the following twelve have sphere rotations. The second column precedes step 3 and still counts the two senses and the distinct repeated points. The third sums to 33. Face size counts centers.

| Graph | Sphere rotations | Outer choices after step 3 | Outer sizes |
|---|---:|---:|---|
| 0 | 32 | 1 | 5 |
| 1 | 16 | 4 | 3, 4 |
| 3 | 8 | 4 | 3 |
| 4 | 8 | 3 | 3, 4 |
| 5 | 4 | 3 | 3, 4 |
| 6 | 4 | 1 | 3 |
| 8 | 8 | 5 | 3, 4 |
| 10 | 4 | 1 | 3 |
| 14 | 2 | 4 | 3 |
| 16 | 2 | 2 | 3 |
| 17 | 2 | 1 | 4 |
| 22 | 2 | 4 | 3 |

If there is a multiple point and at least four outer centers, only three rows survive. Number points $p_0,p_1,\ldots$ in the following lists.

* Graph 4 has $01,01,02,023,124,14,23,34,34$.
* Graph 5 has $01,01,02,023,13,14,234,24,34$.
* Graph 17 has $01,012,023,03,124,14,234,34$.

Here $0143\ (0,5,8,3)$ means $0,p_0,1,p_5,4,p_8,3,p_3$ and back to $0$. The table distinguishes the two copies of a repeated ordinary point. The program prints their first index for both. One incidence of each copy is in the lens and one outside it, so the copies can be named as shown.

| Graph | Outer face | Other nonlens faces |
|---|---|---|
| 4 | $0143\ (0,5,8,3)$ | $021\ (2,4,1)$ and $234\ (6,7,4)$ |
| 5 | $0142\ (1,5,7,2)$ | $031\ (3,4,0)$ and $134\ (4,8,5)$ |
| 17 | $0143\ (0,5,7,3)$ | None |

The table supplies necessary conditions only. In particular at a triple where all three pairs share whole sides, the three tile angles fill the turn because all three gaps are lens gaps.

### All points ordinary, by hand

Suppress the point vertices. With $D$ double pairs, the simple graph of single contacts has $10-2D$ edges and all degrees even. The cases $D=0,1,4$ are impossible. They give respectively $K_5$, a simple graph whose complement has degrees $2,2,0,0,0$, and two edges of even degrees throughout. The remaining possibilities are as follows.

* **Graph 0.** $D=5$ gives the doubled five-cycle, with a five-center face on each side apart from its lenses.
* **Graph 1.** $D=3$ gives a four-cycle of singles with an isolated vertex. The latter must be doubled to opposite vertices, and the remaining two vertices doubled to one another. Use doubles $01,02,34$ and singles $13,14,23,24$. After merging doubles, the only triangles $134,234$ are both faces by the sum of face lengths. The other faces are $0132,0142$.
* **Graph 8.** $D=2$ gives two triangles of singles meeting at one vertex, as a single six-cycle is impossible. The four peripheral vertices are matched across triangles. Use doubles $01,34$ and singles $02,03,12,14,23,24$. The simple graph is a wheel with hub $2$, rim $0143$ and triangular faces $012,023,124,234$.

## 5.2. Hexagons with two right angles

Equality holds in (1) of Chapter 4, so all marks are obtuse, all points ordinary, and the two angles at each point sum to three. The right angles are adjacent by the support argument in §4.1. A chain between consecutive marks has zero or two intervening right angles.

No bounded three-center face is possible. Cut away the center ears as in §4.2. A diagonal cannot meet another tile in its interior and an actual side cannot pass through an ordinary point of two marked angles summing to three. Thus the remaining triangle is nondegenerate. A chain with two right angles would put a quadrilateral inside the triangle, on one of its sides. Its two end angles sum to two and cannot fit in two angles of a triangle. With no such chain each positive angle of the triangle is an integer, also impossible.

There are seven faces after suppression, of total length twenty. Hence $20\ge2D+3+4(6-D)$, forcing $D\ge4$ and graph 0. Each point on the inner five-cycle has gap one there, since its other gap is a lens gap. Formula (5) of Chapter 4 would give $5+2t=6$, where $t$ counts the two-right-angle chains on that face.

## 5.3. Quadrilaterals with no right angle

**The acute angles.** For at most five copies the four outer right angles of §4.1 force exactly two acute positions with sum $90^\circ$. Indeed, one acute position supplies at most five copies and we need at least eight. With three acute positions their sum exceeds $180^\circ$, so any two distinct positions sum to more than $90^\circ$ and only one position can contribute to the outer sectors.

For two positions $\alpha,\beta$ with sum greater than $90^\circ$, each sector needs a pure repetition $m\alpha$ or $n\beta$. Four sectors require $\lfloor5/m\rfloor+\lfloor5/n\rfloor\ge4$ with unavailable terms omitted. Thus $m=n=2$, a contradiction. If the sum is less than $90^\circ$, without a $45^\circ$ position at least twelve acute angles are needed. With one, the other angle is at least $27^\circ$ by the total supply. Only two copies of $45^\circ$ or three of $30^\circ$ can make a sector, supplying at most three sectors.

Now take five copies. The two obtuse angles sum to $270^\circ$. For $p$ outer centers, $2p+4=\sum g\le3p$, so $p\ge4$. If $p=4$, every gap is three and each point uses two acute marks. In fact for $\alpha<\beta$ a pure repetition would take at least three copies of $\alpha$ besides at least one at each other point. Equality of the angles also gives two marks per point. Thus these points are ordinary, eliminating graph 4. The four outer sides join acute positions, so the acutes are adjacent on the prototile, as are the obtuses. Call the other two sides the legs. The outer sides form a rectangle, turning through one right angle at each corner.

**Graph 0.** The five positive inner gaps sum to six and the five outer gaps sum to fourteen, each at most three. Each cycle therefore forms a rectangle with a division point on one side. The outer rectangle uses two acute angles at each corner and one acute and one obtuse at the division point. Four normal tiles have outer sides joining acutes. The exceptional tile joins an acute and an obtuse there and also on its inner side. Its two shared sides join the two acutes and the two obtuses respectively.

Along its acute-to-acute shared side, the outer angles are complementary and the inner angles supplementary, since the acute inner angle must be at the inner division point. The two acute angles of the exceptional tile are complementary too. The adjacent normal tile therefore has supplementary angles on this leg, hence on both legs. Our shape is a trapezoid with perpendicular legs.

The normal tiles put the two rectangles on common axes. The exceptional tile puts their divided sides in perpendicular directions. If the outer divided side is horizontal, both inner horizontal sides are whole bases of normal tiles. They are equal and of the same type, forcing equal scales. Their outer bases would be equal, although one covers an entire horizontal side and the other omits a positive part. This excludes graph 0.

**Graphs 1 and 8.** A bounded ordinary triangular face with a double pair is collinear after removing the ears, by §4.2. The third side passes through the double endpoint, where the two marked angles are supplementary. In graph 8 use $012$. The inner endpoint of $01$ has two obtuse angles since both tiles have outer edges joining acutes. They cannot be supplementary.

In graph 1 take outer face $0132$, interchanging $3,4$ if needed. Triangles $134,234$ use the ends of $34$. Tile $3$ joins obtuse angles along $34$, so tile $4$ joins acute angles there. In $134$ put $P=13$, $R=14$, $T=34$. At $P$ two acutes are complementary, at $R$ two obtuses sum to $270^\circ$ by integrality, and at $T$ the angles are supplementary.

Map each acute position to the obtuse one on the same leg by $f$. Write $a,a'$ for the acute positions of tiles $1,3$ at $P$, and $b$ for that of tile $4$ at $T$. The positions at $R$ are $f(a),f(b)$, while tile $3$ uses $f(a')$ at $T$. For unequal acutes and unequal obtuses, $a\ne a'$ and $a\ne b$. Thus $b=a'$, giving supplementary angles **on the same leg**. If either pair is equal, $T$ forces the angles to be $45^\circ,135^\circ$ in pairs, with the same consequence. The prototile is a trapezoid with perpendicular legs.

Here is the required $E_4$ relation for this trapezoid. Each edge belongs to one of two perpendicular pairs of directions, the base axes and the leg axes. At every ordinary mark both gaps are integral and the incident sides of each tile belong to different pairs. The unordered set of two axis pairs thus propagates across the connected graph. Its orthogonal stabilizer consists of rotations $u$ and reflections $uF$ with a fixed reflection $F$ and $u\in\mu_m$, where $m=4$ unless the axes differ by $45^\circ$, when $m=8$.

Let $X\ne0$ be the sum of the oriented base vectors, nonzero since the bases have unequal lengths. The leg sum is $-X$. Sum the boundary vectors on one physical axis pair. Internal edges cancel by subdivision and rectangles contribute zero. Absorbing signs for a swap of pairs or a reversed traversal gives

$$
 X\sum_{i\in I}s_i u_i+F(X)\sum_{j\in J}s_j u_j=0.
$$

For $m=4$ take moduli. For $m=8$, $X$ is parallel to a base and $F(X)/X\in\mu_8$. In the resulting zero sum separate even from odd exponents of $\exp(\pi i/4)$ and take moduli. Both give $E_4$.

**Graph 17.** Eight acutes are used outside. At least two of the four full triple points therefore use only obtuses. Mixing the two obtuse positions, whose sum is $270^\circ$, would force a right angle. Each such point needs three copies of $120^\circ$. Only one position can have that value, giving five copies instead of six.

**Graph 5.** Tiles $2,4$ have obtuse angles at $p_3,p_6$ and $p_6,p_8$ respectively. At $p_6$ tiles $2,3,4$ fill the turn. Unequal acutes on $p_7$ would put unequal obtuse positions on $p_6$ along the common leg $p_6p_7$, forcing a right angle on tile $3$. Thus both acutes are $45^\circ$.

The two obtuses at $p_6$ must be equal, say $\theta$, with other position $\phi=270^\circ-\theta$. Tile $3$ uses $360^\circ-2\theta$, which cannot equal $\phi$. If it equals $\theta$, then $\theta=120^\circ,\phi=150^\circ$. At $p_8$ tile $3$ can use only $45^\circ$ or $150^\circ$, neither compatible with $150^\circ$ on tile $4$. This leaves $\theta=157.5^\circ,\phi=112.5^\circ$. Tile $3$ uses $45^\circ$ at $p_6$, hence $157.5^\circ$ at $p_8$ to make an integral sum and its other $45^\circ$ at $p_3$.

Write $a,c,d$ for the lengths of the acute-to-acute side, the obtuse-to-obtuse side and the leg incident with $157.5^\circ$. Along $p_6p_7,p_3p_6,p_6p_8$ the double contacts give

$$
 s_2=s_4,\qquad s_2 c=s_3 a,\qquad s_3 d=s_4 c.
$$

Hence $a=d$. With the acute side from $(0,0)$ to $(a,0)$ the other vertices in order are $(a-b/\sqrt2,b/\sqrt2)$ and $(d/\sqrt2,d/\sqrt2)$, with $b$ the other leg. Positive consecutive cross products require $a>\sqrt2 d$ and $a>\sqrt2 b$. This contradiction completes the quadrilateral case.

## 5.4. Pentagons with one right angle

**An outer three-center face is impossible.** The four nonright angles sum to five. Any two different positions sum to more than one, any three to more than three. On this outer face

$$
 g_1+g_2+g_3+R=10,\qquad g_i\le3,\quad R\le3.
$$

A gap of three needs repeats of a single small angle $u=1/k$, $k\ge2$. At most one gap can be three, since any two points share a face tile, which has only one such position. Thus the gaps are $3,2,2$ and $R=3$. The two neighbors of the right angle are $u,v$, with $v>1-u\ge1/2$. At the two remaining marks the face tiles use $uv$ and $vv$ respectively. The total nonright sum at each must equal two.

Let $w,z$ be the other two positions. Neither fits at $uv$ by the three-position bound, or at $vv$ since $v+w>3-u$ and likewise for $z$. At $vv$ zero extra marks would force $v=1$, and two extras already exceed two. Thus $3v=2$ or $2v+u=2$. The former forces $u=1/2$ and leaves $5/6$ at $uv$, impossible since $3m+4n=5$ has no nonnegative integer solution.

The latter gives $v=1-u/2$, $w+z=4-u/2$, hence $2-u/2<w,z<2$. Two such large angles sum strictly between $4-u$ and four, leaving no possible completion by marks. A point with $w$ therefore needs only $u,v$ to complete an integer. But $u,v$ and the integers belong to $(u/2)\mathbb Z$, whereas $w$ lies strictly between successive elements. This argument is independent of the number of tiles.

**Graph 0.** Name the prototile $A,B,C,D,R$ in order, with $R$ right. The disjoint shared sides must be $AB,CD$, of lengths $a,c$. Each tile uses one to enter and one to leave the cycle. If $t$ tiles leave by $AB$, multiplying the five length equations cancels the scales and gives $(a/c)^{2t-5}=1$. Hence $a=c$ and all scales are equal. This contradicts [Chapter 2](02-degrees.md), since integer polynomials at five copies of $1/5$ cannot give $1/2$.

**Graph 1.** Take outer face $0132$. On $134,234$ the gaps are zero at $13,14$ and $23,24$ respectively, by §4.2. On the inner four-center face $0142$ every gap is at least one. Indeed $01,02$ are ordinary double endpoints with a lens on the other side and $14,24$ have zero gaps on their triangles. Formula (5) forces $R=0$ on this face. Tile $4$ cannot place its right angle on either triangle as it belongs to the double pair $34$, nor on its lens. It has no position left.

**Graph 8.** The outer face must be $0143$. Faces $012,234$ force zero gaps at $02,12$ and $23,24$ respectively. On $023$ the gaps at $02,23$ must be at least one, forcing $R=0$ and gaps $1,1,0$, impossible by §4.2.

**Graph 4.** On $021$ the ordinary points $p_1,p_2$ are double endpoints, each needing at least one gap unit. On $234$ the same holds for $p_6,p_7$. Both triangles have exhausted their two units. The other two sectors of tile $2$ are in lenses with $0,3$, so its right angle has no position.

**Graph 5.** In $134$ the unique double is $34$. Hence $p_4,p_5$ have zero gap and tile $3$ cannot place its right angle here. Its two lenses are with $2,4$, leaving only $031$. There $p_0$ needs at least one unit, and the right angle of tile $3$ uses another. Thus $p_4$ has zero gap on both sides, impossible for two genuine angles.

**Graph 17.** The hub would need four whole sides with both endpoints marked. The pentagon has only three. This finishes all cases.

**Result references.** [T130229](../../Results/Topics/G0021.md#t130229), [D130160](../../Results/Topics/G0021.md#d130160), [T130230–T130235](../../Results/Topics/G0021.md#t130230), [D130161–D130167](../../Results/Topics/G0021.md#d130161).
