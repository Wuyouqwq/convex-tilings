[Contents](README.md) · [Opposite right angles](opposite-angles.md) · [Quadrilaterals in a rectangle](quadrilaterals.md) · [Verification programs](../../Code/Oblique-Frames/README.md)

# Quadrilaterals in an oblique parallelogram

Among quadrilaterals without parallel sides, the rectangle problem has two kinds of solutions. The equal-arm tiles form a continuous family. The Reid tile stands alone. What happens if the frame can shear while the copies of the tile must remain congruent? The equal-arm family survives, the Reid tile disappears as soon as the frame ceases to be rectangular, and a family obtained by cutting an equilateral triangle takes its place.

Throughout, a frame is a nondegenerate parallelogram. Call it *oblique* if its smaller angle $\phi$ is strictly less than $\pi/2$. A tiling is finite, by closed Euclidean copies with disjoint interiors. Reflections, partial side contacts, T-junctions, point contacts and several tiles at a frame corner are allowed. A side is a true side, with collinear subdivisions suppressed. A wall is a side of the frame. Unless stated otherwise $Q$ is a convex quadrilateral with four true sides and **neither pair of opposite sides parallel**. Descriptions of prototiles are up to similarity. Once $Q$ is chosen, all copies have its size. An affine map taking the frame to a rectangle need not preserve congruence among the copies.

## The classification

Here are the three entries in the list. Brackets give vertices in boundary order.

* **Equal arms.** In Cartesian coordinates put

$$
U_{u,v}=\left[(0,0),(1,0),(1,1),
\left(\frac{u^2-uv}{2},\frac{u^2+uv}{2}\right)\right],
\qquad 0<u<1<v,\qquad u^2+v^2=2.
$$

The sides in this order are $1,1,v,u$. There are two opposite right angles. In the notation $A,R,B,S$ of [Theorem 4](opposite-angles.md), starting at the acute angle and choosing the direction suitably, the side lengths are $a,b,\ell,\ell$ with $a>b>0$ and $a^2+b^2=2\ell^2$. Thus $u=b/\ell$ and $v=a/\ell$.

* **Three rotations.** Take unit vectors $e_1,e_2$ at $60^\circ$ to each other. Put

$$
T_t=\left[0,\ t e_1,\ \frac{e_1+e_2}{3},\ (1-t)e_2\right],
\qquad 0<t<1,\qquad t\notin\{1/3,2/3\}.
$$

The two omitted parameters give trapezoids. Interchanging $t$ and $1-t$ reflects the figure. The angle at the origin is $60^\circ$ and the opposite angle is $120^\circ$ with equal incident sides. The scalar product of the two vectors from $t e_1$ to its neighbors is $t(t-1/2)$. Thus $T_{1/2}$ is the unique member with right angles. Its equal pairs meet at the acute and obtuse vertices.

* **Reid.** In Cartesian coordinates put

$$
Q_3=[(0,0),(3,0),(1,2),(0,1)].
$$

Reflecting in $x=3/2$ and reading the boundary in reverse from the new origin gives the form $[(0,0),(3,0),(3,1),(2,2)]$ used in the rectangle problem.

**Theorem 5 (classification, with finite verification).** A quadrilateral $Q$ as above tiles some frame if and only if it occurs on the list. The possibilities for each kind of frame are exactly the following.

| Frame | Prototiles | Orders supplied by the constructions |
| --- | --- | --- |
| Rectangle | $U_{u,v}$ and $Q_3$ | Four and six, respectively |
| Oblique parallelogram | $U_{u,v}$ and $T_t$ | Four and six, respectively |

**Theorem 6 (uniform order).** Let $\mathcal F$ consist either of all frames or of all oblique frames. Write $S_{\mathcal F}(Q)$ for the set of positive integers $N$ for which $N$ congruent copies of $Q$ tile some member of $\mathcal F$. For either choice,

$$
\bigcap_{Q\,:\, S_{\mathcal F}(Q)\ne\varnothing} S_{\mathcal F}(Q)
=\{12,24,36,\ldots\}.
$$

Each prototile may have its own frame. The intersection says little about the other orders for a particular tile. In particular, the theorem requires no decomposition of an arbitrary tiling into smaller four- or six-tile frames.

The [rectangle case](README.md#twelve-copies-for-a-variable-rectangle) follows from [Theorem B](quadrilaterals.md) and [Theorem 4](opposite-angles.md), since adjacent right angles would give parallel sides. We use those results as they stand. The new necessity proof treats arbitrary orders. It starts with a [rank bound](#a-rank-bound-from-a-smallest-cycle) and uses [marked seams](#marking-short-seams-in-the-noncyclic-case) to eliminate noncyclic tiles. Cyclic tiles split into [those without right angles](#cyclic-tiles-without-right-angles) and [those with two opposite right angles](#opposite-right-angles-in-an-oblique-frame). The [finite checks](#what-the-computations-verify) concern neighborhoods of a corner in an infinite wedge. They place no upper bound on the order of the original tiling. The [constructions](#four-copies-or-six) and [two divisibility arguments](#why-every-uniform-order-is-divisible-by-twelve) are independent of those checks. The [extension to all convex tiles](#extension-to-arbitrary-convex-tiles) also uses a separate result about pentagons.

## Four copies or six

For $U$ put $h=a+b$, $x=(a-b)/2$ and $y=h/2$. The four copies of $[(0,0),(a,0),(y,y),(0,b)]$ obtained by successive quarter-turns about $(y,y)$ make the square of side $h$ from Theorem 4. For the oblique construction place a copy as

$$
[(0,0),(a,0),(a,b),(x,y)].
$$

Here $x^2+y^2=\ell^2$. Rotate it counterclockwise through a right angle about $(x,y)$. The first three vertices go to $(a,b),(a,h),(a-b,h)$, and the two tiles together make the trapezoid $[(0,0),(a,0),(a,h),(a-b,h)]$. Adjoin its half-turn about $(a,h/2)$. The four tiles now fill the parallelogram generated by

$$
(h,0),\qquad (a-b,h).
$$

The strict inequality $a>b$ makes the frame oblique.

For $T_t$ go around the boundary of the unit equilateral triangle $[0,e_1,e_2]$, marking on each directed side the point a fraction $t$ of the way from its start. Join the three marks to the centroid. The three corner pieces are rotations of $T_t$ through multiples of $120^\circ$. Adjoin the half-turn of the triangle about a side midpoint. This gives a six-tile rhombus.

For $Q_3$ use the [six copies in a $7\times3$ rectangle](opposite-angles.md#dimensions-and-constructions). The [coordinate check](../../Code/Oblique-Frames/cyclic_audit.py) uses the transposed frame. It compares the six squared-distance matrices up to permutation, then divides each unit square along both diagonals. The tile boundaries follow the resulting grid. Each of the 84 small triangles belongs to one tile and each tile gets 14.

Translate three copies of a four-tile frame or two copies of a six-tile frame in a row along one generator. This gives twelve copies of the original prototile and preserves obliqueness when required. Further repetition gives every positive multiple of twelve. This proves sufficiency in Theorem 5 and gives the upper bound in Theorem 6 once necessity is established.

## Why every uniform order is divisible by twelve

A tile side meeting a wall in positive length lies wholly on that wall by convexity and support. Thus each wall length is a nonnegative integral combination of the tile lengths. Both examples below admit oblique frames. We prove divisibility for *every* frame they tile, allowing rectangles too. Write $X,Y$ for adjacent wall lengths.

### A tile forcing four

Choose $U$ with $(a,b,\ell,\ell)=(\sqrt3,1,\sqrt2,\sqrt2)$. Its angles are $75^\circ,90^\circ,105^\circ,90^\circ$ and its area is $(1+\sqrt3)^2/4$. The smaller frame angle is $75^\circ$ or $90^\circ$, and each frame corner has just one tile. At an interior vertex of a wall only $75^\circ+105^\circ$ or two right angles can occur.

Expand $XY$ in the rational basis $1,\sqrt2,\sqrt3,\sqrt6$. All coefficients are nonnegative. In a rectangle,

$$
XY=N(1+\sqrt3/2).
$$

If either wall used a $\sqrt2$ edge, the absence of $\sqrt2$ and $\sqrt6$ in the product would force both walls to use only $\sqrt2$ edges. Their product would be rational. Thus only $a,b$ occur. Each such edge has one nonright endpoint, and these endpoints must pair up inside each wall, one acute and one obtuse. Consequently both wall lengths are multiples of $a+b$ and $4\mid N$.

For an oblique frame, $\sin75^\circ=(1+\sqrt3)/(2\sqrt2)$ gives

$$
XY=N(1+\sqrt3)/\sqrt2.
$$

Now the constant and $\sqrt3$ coefficients vanish. One wall uses only $\sqrt2$ edges and the other only $a,b$. On the first wall each edge has one right endpoint, and the two frame corners are nonright. The right endpoints pair up inside the wall. Write $X=2m\sqrt2$ and $Y=n\sqrt3+k$. Comparison of coefficients gives $k=n$ and $N=4mn$.

### A tile forcing six

Scale $T_{1/2}$ to sides $(\sqrt3,1,1,\sqrt3)$. Its angles are $60^\circ,90^\circ,120^\circ,90^\circ$ and its area is $\sqrt3$. The smaller frame angle is $60^\circ$ or $90^\circ$.

In a rectangle $XY=N\sqrt3$. The vanishing constant coefficient forces a wall of unit edges and a wall of $\sqrt3$ edges. The first unit edge from a frame corner ends at $120^\circ$. This endpoint is inside the wall, where the remaining $60^\circ$ must come from a single tile. Both its incident edges have length $\sqrt3$, a contradiction.

For an oblique frame $XY=2N$. Start both walls at the same $60^\circ$ corner. Each begins with a $\sqrt3$ edge, so rationality of the product forces both to use only $\sqrt3$ edges. The $120^\circ$ tile angle has two short arms and cannot stand alone at the obtuse frame corner. Two $60^\circ$ angles must share it. Each long edge has one right endpoint, and those endpoints pair up inside each wall. This argument allows triples of $60^\circ$ at other vertices. Hence $X=2m\sqrt3$, $Y=2n\sqrt3$, and $N=6mn$.

A uniform order must therefore be divisible by both four and six. No classification or search enters this lower bound.

## A rank bound from a smallest cycle

We turn to necessity. It is useful to retain the four corner labels even when two angle values agree. Reflected copies carry their original labels. Write $\theta=(A,B,C,D)$ for the angles in cyclic order, $\mathbf{1}=(1,1,1,1)$ and $z=\theta/\pi$.

Take every true tile vertex as a contact point. A tile whose side passes through the point contributes a straight angle. At most one tile can do this, and none can do so at a true vertex on a wall. Collect the true angles at each point into a row of multiplicities $v$, with one convention for the frame corners. Partition the four corners into two adjacent pairs and combine each pair into a single row. Thus

$$
v\cdot z=m,\qquad w=2v/m,\qquad r=w-\mathbf{1},
$$

where $m=1$ at a combined pair of corners, a wall vertex or an interior T-junction, and $m=2$ at other interior vertices. Call the two kinds of rows half turns and full turns. The vector $w$ is integral in both cases. With $|v|$ the number of true angles in a row, we have

$$
\sum v=N\mathbf{1},\qquad \sum m=2N,\qquad
r\cdot z=0,\qquad \sum mr=0,\qquad
\sum (|v|-2m)=0. \tag{1}
$$

Let $k$ be the rational rank of the differences $r$ that actually occur. If $d$ is the rational dimension of the span of $\pi,A,B,C,D$, then $k\le 4-d$ since $\sum\theta_i=2\pi$.

**Lemma 1.** In every such tiling $k\ge2$, and consequently $d\le2$.

Take a combined corner row $r_0=2v_0-\mathbf{1}$. It has odd coordinates, at least one equal to $-1$ since all four labels together would give a full turn. If $k\le1$, every row difference is an integer multiple of $r_0$. By (1) a negative multiple occurs. As no coordinate can be below $-1$, all positive coordinates of $r_0$ are $1$. The labels selected by $v_0$ and their complement each sum to $\pi$, hence each set has size two. Adjacent supplementary angles would force parallel sides. We obtain

$$
A+C=B+D=\pi,\qquad
\#A=\#C,\qquad \#B=\#D
\tag{2}
$$

in every row. Each frame corner contains a single true angle. The two opposite pairs have disjoint sets of angle values, since a common value would give adjacent supplementary angles. Opposite frame corners are equal, so all four corners use just one pair, say $B,D$. In particular $\#A=\#C$ holds at every *individual* contact.

Draw the directed diagonal $A\to C$ of every tile. The open diagonals are inside their tiles. They cannot cross, coincide or pass through other vertices. The finite directed graph is balanced and nonempty, so it contains a simple directed cycle. Choose one of least enclosed area and call it $\Gamma$. Collinear consecutive edges cause no problem. No other open diagonal lies inside $\Gamma$. Indeed, after deleting the cycle edges, the graph is still balanced. A directed cycle through an interior edge would either be inside or supply an interior directed arc between visits to $\Gamma$. Closing that arc by following $\Gamma$ gives a strictly smaller cycle.

Suppose $\Gamma$ has $n$ edges. Its interior is tiled by the $n$ inward triangular halves of the cycle tiles. Any other tile with interior there would supply an interior open diagonal. No true vertex lies on an open cycle edge and no $A$ or $C$ occurs strictly inside. The latter condition is important here. It rules out such full turns as $AACC$ and $ABCD$ before we count the triangle apices.

There are $j$ interior points of type $BBDD$ and $t$ of type $BD$ with a straight passage. At the cycle vertices count $K$ extra inward apices of type $B$ or $D$ and $p$ inward straight passages. No frame corner can be a cycle vertex. Counting apices, then summing all the triangle angles, gives

$$
n-K=4j+2t,\qquad
n\pi=(n-2)\pi-p\pi+2j\pi+t\pi.
$$

In the second count a straight passage at the cycle takes up part of its interior angle without contributing a triangle vertex. Thus

$$
2j+t=2+p,\qquad n-K=4+2p.
$$

At least $n-K-p=4+p$ cycle vertices have the incoming and outgoing half-tiles directly adjacent along a common inward ray. There are two ways this can happen.

* **Unequal arms.** The shorter ends on the interior of the longer. Its endpoint cannot be a cycle vertex, where the two whole cycle tiles already contribute $A+C=\pi$ in addition to the through angle and the short arm's apex. It must be an interior T-junction. The unique through edge there has only one $A$ or $C$ end, so it identifies the contact that produced it. At most $t$ contacts are of this kind.
* **Equal arms.** The incoming arm is $CB$ or $CD$, the outgoing one $AB$ or $AD$. Different apex labels would give equal opposite sides of a cyclic quadrilateral. The two corresponding boundary arcs are then equal, since the remaining arcs have positive length. The inscribed angles imply that the other pair of sides is parallel. Thus the apices are both $B$ or both $D$. Their common endpoint cannot be on the cycle, where balance would require at least two pairs $B+D$ in addition to $A+C$. Nor can it be a $BD$ point with a straight passage. At a $BBDD$ point the two $B$ sectors can share at most one ray and the two $D$ sectors at most one. Each such ray determines the other end of the equal arms. This gives at most $2j$ contacts.

The inequalities $4+p\le t+2j=2+p$ contradict each other. This proves Lemma 1. The argument extends the [smallest-cycle count for right triangles](opposite-angles.md#a-smallest-cycle-in-a-balanced-tiling) by counting *all* the angles of the inward halves. The two base angles of one such half can now have a variable sum.

## From angle rows to a finite list

Two branches below need the same rational calculation. The first is the noncyclic case. The second arises for a cyclic tile without right angles when the discrepancies in the counts of opposite labels have rank two. We describe the calculation once.

Call a full turn with exactly three true angles a triple. It is the only possible negative term in the last sum of (1). Its labels cannot all be distinct, since that would leave zero for the fourth angle of the prototile.

If $Q$ is noncyclic, two distinct labels cannot be supplementary. Adjacent ones would force parallel sides and opposite ones would give cyclicity. At most one label $R$ is a right angle, and the only half turn of size two is $RR$, when available. At least one boundary row has size greater than two, since otherwise both ends of every wall edge would be $R$. Let $H$ count triples and $F$ count interior T-junctions whose true angles differ from $RR$. Then

$$
H=\sum_{m=1}(|v|-2)+
\sum_{m=2,\ |v|\ge4}(|v|-4)>F .
\tag{3}
$$

In particular a triple exists. In the second branch we will have rank three after adding two opposite row differences with equal weights. These added rows have $|v|=2m$. Without a triple, (1) forces $|v|=2m$ throughout, so every difference is perpendicular to both $\mathbf{1}$ and $z$. Those vectors are independent here, contradicting rank three.

### Generating the rows

Every row satisfies $w\cdot z=2$ with $0<z_i<1$ and $\mathbf{1}\cdot z=2$. Permuting labels, we can start at one of the following triples $t$ with the indicated trial point $z_0$.

| $t$ | $z_0$ |
| --- | --- |
| $(2,1,0,0)$ | $(2,2,1,1)/3$ |
| $(3,0,0,0)$ | $(6,4,4,4)/9$ |

Suppose $z_0$ satisfies the equations chosen so far and the actual row space is larger. Some independent row must satisfy $w\cdot z_0\le2$. Otherwise all the differences outside the chosen span would have strictly positive scalar product with $z_0$, and all the others would have zero product, violating $\sum mr=0$. This gives finite bounds $0\le w_i\le2/(z_0)_i$.

1. Enumerate the bounded nonnegative integer rows with at least three entries counted with multiplicity. Intersect $\mathbf{1}\cdot z=t\cdot z=w\cdot z=2$ with the open unit cube, keeping rank-three systems with nonempty intersection. The closure of each segment has rational endpoints.
2. For rank three of the *differences*, take the midpoint of every candidate segment as a new $z_0$. Repeat the bounded enumeration and keep independent intersections strictly inside the segment. Do this **before** testing the inventory of the segment. Extra relations may appear at one point alone.
3. Identify coordinate permutations and reversals of the endpoints. In the noncyclic branch discard segments forcing a supplementary pair of distinct labels and points with such a pair. In the cyclic branch keep all segments until the point intersections have been formed.

For a point take all integer rows holding there. For a segment take the rows holding at both ends, using the midpoint to bound the search. By (1) the positive cone of the actual differences contains their negatives. Hence the larger list must generate the whole two- or three-dimensional space under nonnegative combinations. In dimension two project onto a nonsingular pair of coordinates and test both sides of each line through a nonzero generator. In dimension three the first three coordinates are injective on $z^\perp$ since $z_4>0$. Test both sides of each plane through two independent generators. A proper full-dimensional polyhedral cone has a supporting facet, so these tests, together with the rank check, suffice.

An all-even $w$ supplies a possible half turn $v=w/2$. Require at least one half turn of size at least three. In the noncyclic case we just proved this is necessary. In the cyclic case taking supplements of the angles in a triple supplies such a half turn arithmetically. Its actual occurrence is unnecessary.

### The noncyclic output

The exact rational enumeration in [angle_rows.py](../../Code/Oblique-Frames/angle_rows.py) gives 15 segments and 49 points, reduced by the inventory tests to one segment and 17 points. In rank two the segment, with labels yet to be ordered around the tile, is

$$
A=x,\qquad R=\pi/2,\qquad C=\pi/2+x,\qquad D=\pi-2x,
\qquad 0<x<\pi/2. \tag{4}
$$

Here $x=\pi/4$ is excluded by the supplementary-pair condition. The 17 rank-three points, in degrees and disregarding order, are as follows.

| Position | Angle multisets |
| --- | --- |
| On (4) | $(45/2,90,225/2,135)$, $(30,90,120,120)$, $(36,72,90,162)$, $(36,90,108,126)$ |
| On (4) | $(45,135/2,90,315/2)$, $(360/7,540/7,90,990/7)$, $(54,72,90,144)$, $(60,60,90,150)$ |
| Off (4) | $(15,90,120,135)$, $(20,80,120,140)$, $(30,45,120,165)$, $(36,48,120,156)$ |
| Off (4) | $(40,60,100,160)$, $(45,60,105,150)$, $(45,90,105,120)$ |
| Fail the wall test | $(60,72,96,132)$, $(60,75,90,135)$ |

For the first of the last two points only the $60^\circ$ label occurs in a half turn, so no edge can lie on a wall. For the second only $60^\circ$ and $90^\circ$ occur. A single tile at a corner would need two wall edges joining these same two labels. Splitting both corners of an adjacent pair would require at least four angles, while the largest possible half turn has size three. The program takes all 17 points through the wall test. In particular the eight points back on (4) retain all their own extra half turns.

## Eliminating the noncyclic segment

For actual rank two on (4) the only half turns are $RR,AAD$. The full turns without a straight passage are

$$
RRRR,\qquad AARRD,\qquad ARCD,\qquad CCD,\qquad AAAADD .
$$

Indeed the multiplicities satisfy $n_A+n_C=2n_D$ and $n_R+n_C+2n_D=4$. We use the identities on the whole segment even if two angle values happen to coincide. In particular $C$ cannot occur on a wall or at a T-junction. Each adjacent pair of frame corners includes a single-tile corner, since together they have at most three true angles. The lone corner must be opposite $C$ on its tile, as neither of its neighbors can be $C$.

There are three orders up to reversal. In each let $a,b,c,d$ denote side lengths starting with the first edge of the displayed order.

**Order $RCAD$.** Only $c=AD$ and $d=DR$ can lie on a wall. The frame corners alternate between $D$ and $AA$. Along a wall each $d$ pairs at its $R$ end with another $d$. Merge them into a double segment with two $D$ ends. Count the excess of $D$ over $A$ among the ends of the segments. The two wall ends contribute zero together. Each remaining junction contributes at most zero, since its two wall labels are $AD$ or $AA$. But each double segment contributes two and each $c$ contributes zero. Thus no $d$ occurs, whereas a lone $D$ at a corner requires one.

**Order $RADC$.** The frame corners are $A$ and $AD$. Only $a=RA$ and $b=AD$ can lie on a wall. Projection gives $d=(b-c)\sin x>0$. Start at a lone $A$ and follow $a$ to $R$. The next tile has $R$ there and must use $a$ on the wall too. Their inward perpendicular arms both have length $d$ and end together at two copies of $C$. The full-turn list forces the third angle $D$. Along the original tile's side $c$ toward the other wall the new tile must use $b$ or $c$. The first crosses the wall and the second puts $C$ on it.

**Order $RACD$.** All four corners are single $R$ corners and only $a=RA,d=DR$ can occur on the walls. Starting at a corner, group wall edges in pairs. Each pair has $AAD$ at its middle and successive pairs meet at $RR$. The possible pairs are $aa,ad,da$. Some pair is mixed, since the corner tile uses both kinds of edge. Closure and the diagonal $AD$ give

$$
a=b\cos x+c\sin 2x,\qquad d=b\sin x-c\cos 2x,
\qquad a^2+d^2=b^2+c^2+2bc\sin x. \tag{5}
$$

In an $aa$ pair the two inward arms have length $b$ and flank a $D$ with arms $c,d$. The adjacent arms $b,c$ both end at $C$. The shorter cannot end in a T-junction, so $b=c$. The other contact gives $b\ge d$ by the same restriction on the $C$ end. Then $0<d/b=\sin x-\cos 2x\le1$ implies $\pi/6<x<\pi/3$, and $a/b=\cos x(1+2\sin x)>1$. In a mixed pair, by contrast, inward arms $b,c$ flank an $A$ with arms $a,b$. Matching $b$ to $b$ forces $c\ge a$, and matching $b$ to $c$ forces $b=c\ge a$. Neither is compatible with the $aa$ pair. All pairs are therefore mixed.

Take one corner tile. Its two wall ends are $P=A$ and $S=D$ and its interior vertex is $C_0$. On the other side of $PC_0$ and $SC_0$ are chains of whole edges of total lengths $b,c$. A wall stops each chain at one end, and no edge can pass through $C_0$.

* If $b\ne c$, both mixed pairs must match $b$ to $b$ and $c$ to $a$. At $C_0$ the chain opposite $PC_0$ gives a second $C$, forcing $CCD$. The chain opposite $SC_0$ begins at $S$ with $a$ and ends at $C_0$ with $c$ or $d$ to supply $D$. The first and last edges are distinct, so the last must be $d$. This yields $c\ge a+d$, contrary to (5).
* If $b=c=L$, the mixed pairs require $a\le L$. The preceding calculation in (5) gives $d>L$. If $C_0$ has type $CCD$, another $C$ fills one entire chain with an arm of length $L$. The last edge on the other chain has to end in $D$ and has length at least $L$. Yet the chain starts with $a$ or $b$ at its middle $A$ on the wall, and neither ends in $D$. Thus $C_0$ has type $ARCD$.

In the latter case neither chain can use $b$ or $c$. The $C$ end could occur neither at a T-junction nor on the wall nor again at $C_0$. Since $d>L$, only $a$ remains. The two chains have equal length, start with the same label $A$ and have identical transitions. At an interior junction the two chain labels are both $R$ or both $A$, by the half-turn list. Hence the chains end in the same label. They supply distinct sectors at $C_0$, where $ARCD$ has no repetition. This finishes the rank-two case.

## Marking short seams in the noncyclic case

It remains to treat rank three. The question is how to determine side lengths from the angles without bounding the number of tiles. The following count keeps the **labels** of sides even when different sides have the same length.

Divide the interior interfaces into straight seams. Continue through a contact only in the direction of a through edge and stop at every wall. Each side of a seam is then a chain of entire tile edges. At a T-junction exactly one chain on the continuing seam has a breakpoint. Any other rays there start or end seams.

* At a triple, mark a seam end whenever the two edges on that ray have different side labels. This marks at least one end. To see it, color the prototile sides alternately red and blue. The three angles bring three arms of each color. Pairing identical labels along every ray would give even counts.
* At an $RR$ T-junction the right angles share a ray perpendicular to the continuing seam. If their perpendicular arms have the same label, their other arms have the same label too. Combine the latter two on the continuing seam into a double block. There is no conflict between such merges since each side has at most one $R$ end.
* If the perpendicular arms differ in label, leave the breakpoint unmerged and mark the start of the perpendicular seam. Count such junctions by $G$.

For each seam let $e\le2$ be its number of marked ends and $b$ its number of unmerged breakpoints on both chains together. With $H,F$ from (3),

$$
\sum e\ \ge H+G> F+G=\sum b .
$$

Some seam has $e>b$. It is either one block against one, with at least one marked end, or one against two, with both ends marked.

Write a directed block as $(i,\lambda,x,y)$ for length $\lambda\ell_i$ and endpoint labels $x,y$. A single edge has $\lambda=1$ and either reading direction. A double block has $\lambda=2$, a side incident with $R$ and two copies of the nonright endpoint. Read both chains in the same direction. At a marked end the two visible side labels must differ. The two visible angles either complete a full turn with one more prototile angle or are both $R$. At the unmerged breakpoint of a two-block chain, the two visible angles must belong together to some half turn, possibly with others. If they are both $R$, the side labels must differ or the blocks would have merged.

Subtract the two block sums to get a primitive integral relation $\rho\cdot\ell=0$, dividing by the common factor and fixing the first nonzero sign. The relation cannot vanish identically. In the one-against-one case the marked end distinguishes the labels. In the one-against-two case it distinguishes the single label from each opposing label at its own end. Positivity of the lengths requires both signs. These are precisely the necessary tests used in [marked_seams.py](../../Code/Oblique-Frames/marked_seams.py).

### Recovering the tile and the frame angle

For a side to lie on a wall, each endpoint label must occur in some half turn. The two half turns may be different. Split every half turn into two nonempty subgroups for the two adjacent frame corners. A lone angle must have two possible wall sides. For a split corner at least two occurrences must have a possible incident wall side, since both outside tiles touch walls. Keep the smaller angle $\phi$ of each surviving split.

For each cyclic ordering of the labels, fix the first unit side direction $u_1$ and obtain the rest by the exterior turns. The three linear equations on $\ell$ are the two coordinates of $\sum\ell_i u_i=0$ and the marked relation. Take the four alternating maximal minors of

$$
\begin{pmatrix}
u_{1x}&u_{2x}&u_{3x}&u_{4x}\\
u_{1y}&u_{2y}&u_{3y}&u_{4y}\\
\rho_1&\rho_2&\rho_3&\rho_4
\end{pmatrix}.
$$

If they all vanish, the calculation must stop for a separate argument. In fact none of the 481 systems is rank deficient. Nonzero minors of one strict sign give lengths up to scale. Identify proportional solutions under the dihedral symmetries preserving the angle order. This yields 205 shapes and 401 pairs of a shape with a candidate $\phi$. The [direct calculation](../../Code/Oblique-Frames/direct_check.py) starts from the angle rows and uses no area test.

Every determinant of two unit directions is the sine of their difference. Let $\Delta=360^\circ/M$ be the greatest common angular unit of the tile angles and $90^\circ$, and let $\zeta=\exp(2\pi i/M)$. Represent $2i\sin(j\Delta)$ by $\zeta^j-\zeta^{-j}$ in the integer polynomial ring modulo the cyclotomic polynomial $\Phi_M$. All lengths then have the same extra factor $2i$. Zeros, equality and proportionality are exact. For signs the [length code](../../Code/Oblique-Frames/finite_count.py) uses rational bounds for $\pi$ from Machin's formula and the alternating arctangent series, followed by alternating sine bounds in the first quadrant. No length sign remained undecided. The geometric predicates below use outward rounded bounds and return to exact cyclotomic equality whenever the bounds fail to decide a sign.

## A finite obstruction in an infinite wedge

The same local principle will be used for the noncyclic list and for two continuous cyclic families. From any frame corner translate the entire tiling by all nonnegative integer combinations of the two outgoing frame vectors. The result tiles the infinite closed wedge of that angle. It is locally finite since a bounded set meets only finitely many translates of the frame. Excluding a tiling of this wedge rules out the original frame, however far away its other two walls might have been.

Here is the branching rule used in [corner_wedge.py](../../Code/Oblique-Frames/corner_wedge.py) and [cyclic_grid.py](../../Code/Oblique-Frames/cyclic_grid.py).

1. Record the placed tiles and their true vertices, starting with the wedge vertex alone. At each recorded point mark the open sectors occupied by placed tiles and by the exterior of the wedge. A tile passing through a point along a side occupies a half turn. When adding a tile, check its effect at every old vertex and check every old tile at its new vertices. This permits arbitrarily many T-junctions along a long edge.
2. Each connected angular gap must be a sum of tile angles and straight angles. Test this necessary condition in integer angular units up to a full turn. If $0<\gamma<\pi$ is a gap, some tile in a completion must have a true vertex there and its first arm on the initial ray of the gap, going counterclockwise. Local finiteness guarantees a tile adjacent to that ray. Neither a straight passage nor an interior point fits in the gap.
3. The vertex, ray, one of four labels and one of two readings of the boundary determine the next tile. Reject a candidate if the angle or remainder fails the sum test, any vertex lies beyond a wall, or its interior intersects an earlier tile interior. For two convex polygons, disjoint interiors are equivalent to one having an edge with all vertices of the other in its closed exterior half-plane. This is the separating-axis criterion, with equality allowed. No edge length has to match an old edge.
4. Choose a gap with as few candidates as possible. The first list is computed to a limit of nine, larger than the absolute maximum of eight. For a competing gap stop counting at the current minimum. A replacement is made only on a strictly smaller count, when its list is complete. Approximate distances used to order the gaps cannot remove a branch.
5. Return exclusion only on failure of a necessary test or when every child is excluded. If no gap smaller than $\pi$ is available or either resource limit is reached, return *unresolved*. Thus any true completion survives at least one branch of every choice made by the search.

Only the placed rays need to belong to the finite direction set. This follows inductively by turning through exterior angles from an old ray. In the noncyclic computation a point $P$ is stored in complex coordinates multiplied by $2i$, with the common length sign chosen positive. To test the left side of direction $j$ through $Q$, take the sign of $-\operatorname{Re}((P-Q)\zeta^{-j})$ in those stored coordinates. If rational bounds do not separate the real part from zero, exact vanishing of the sum of the number and its conjugate must be established. A failed sign check stops the calculation.

The [noncyclic table](../../Code/Oblique-Frames/noncyclic-wedges.tsv) records an angle order, a representative marked relation, the smaller frame angle, the angle tested, the node count, the greatest number of placed tiles and the verdict. The first two fields recover the shape by the minors above.

| Stage | Count |
| --- | ---: |
| Rank-three points | 17 |
| Boundary orders modulo rotation and reversal | 49 |
| Orders admitting a candidate frame angle | 40 |
| Primitive marked relations summed over orders | 481 |
| Rank defects or undetermined length signs | 0 |
| Positive shapes up to similarity | 205 |
| Shape and angle pairs | 401 |
| Searches | 401 |
| Nodes in all searches | 50,249 |
| Largest single tree | 5,284 |
| Maximum depth | 17 |
| Unresolved | 0 |

The limits were depth 32 and 25,000 nodes per search. Every pair was excluded at the smaller frame angle, so the supplementary angle was never needed. Together with the segment argument this proves the following conclusion for arbitrary finite orders.

**Lemma 2 (finite verification).** Every $Q$ under consideration that tiles a parallelogram is cyclic.

## Cyclic tiles without right angles

Label the vertices in order by

$$
A=\alpha,\qquad B=\beta,\qquad C=\pi-\alpha,\qquad D=\pi-\beta,
\qquad 0<\alpha<\beta<\pi/2.
$$

The acute angles differ since equal ones would force parallel sides. For each row of true angles put

$$
(u,v)=(\#A-\#C,\#B-\#D),\qquad
u\alpha+v\beta=h\pi,\qquad h=m-\#C-\#D .
$$

The discrepancies $(u,v)$ sum to zero. If all vanished, every row difference would lie on the line through $(1,-1,1,-1)$, contrary to Lemma 1. We split according to the dimension of the span of the *actual* discrepancies.

### One direction of discrepancy

All triples $(u,v,h)$ are integer multiples of a primitive triple $(f,g,h_0)$, with both signs occurring. Write $s_+=\max(s,0)$. For one positive unit and one negative unit, respectively, put in just the necessary labels, with no supplementary pair. The minimum angle sums in units of $\pi$ are

$$
L_+=h_0+(-f)_++(-g)_+,\qquad L_-=-h_0+f_++g_+.
$$

Both are positive integers at most two. Adding a supplementary pair costs one further unit. Thus $|f|+|g|=L_++L_-\le4$. Norm two would require a supplementary pair already canceled or a right angle. At norm three one of the two triples sums to $\pi$. It has three acute labels, or two $A$ and a $D$. At norm four both sides sum to $2\pi$. Two acute and two obtuse angles with no complementary cancellation would require equal acute angles. Three acute angles and one obtuse permit only $3B+C$ or the complementary choice on reversing signs. This gives the full list.

| Relation | Possible extra half turn besides $AC,BD$ |
| --- | --- |
| $3\alpha=\pi$ | $AAA$ |
| $3\beta=\pi$ | $BBB$ |
| $2\alpha+\beta=\pi$ | $AAB$ |
| $\alpha+2\beta=\pi$ | $ABB$ |
| $2\alpha=\beta$ | $AAD$ |
| $3\beta-\alpha=\pi$ | None |

Splitting any of these half turns between adjacent frame corners gives $\phi=\alpha$ or $\beta$. This argument does not require either angle to be irrational. An accidental additional relation between their values need not be used by the tiling.

### Two directions of discrepancy

Adjoin the two formal half turns $AC,BD$ to the rows. Their differences are opposite and nonzero, so (1) persists. Projection to the two discrepancies has rank two and these differences lie in its kernel. The augmented rank is three. The [rational enumeration above](#generating-the-rows) now gives five points. For $(\alpha,\beta)=(54^\circ,72^\circ)$ sort the angles as $54,72,108,126$. The solutions of $3w_1+4w_2+6w_3+7w_4=20$ give only

$$
(w_1-w_4,w_2-w_3)\in\{(0,0),\ \pm(2,1),\ (4,2),\ (0,5)\}.
$$

Twice the second coordinate minus the first is nonnegative and would have to vanish for every actual row. This contradicts two-dimensional discrepancy. Splitting all arithmetic half turns for the other four points gives the following table, in degrees.

| $\alpha,\beta$ | Possible $\phi$ |
| --- | --- |
| $30,60$ | $30,60,90$ |
| $36,72$ | $36,72$ |
| $360/7,540/7$ | $360/7,540/7$ |
| $60,80$ | $60,80$ |

The six relations themselves have a direct check. The supplements of a triple form a half turn of size three and give one of the first five relations. If there is no triple, (1) forces $|v|=2m$ in each row. A nonzero discrepancy then requires the last relation. The finite calculation adds the restrictions on frame angles in the two-dimensional case.

## When the smallest tile angle opens the frame

Read the boundary as $A,E,C,F$, where $(E,F)$ is either $(B,D)$ or $(D,B)$. Denote the lengths by

$$
p=AE,\qquad q=EC,\qquad r=CF,\qquad y=FA.
$$

For the original order write $a=AB,b=BC,c=CD,d=DA$. Projecting the closure equation onto two side normals gives

$$
b=\frac{a\sin\alpha-c\sin\beta}{\sin(\alpha+\beta)},\qquad
d=\frac{a\sin\beta-c\sin\alpha}{\sin(\alpha+\beta)} . \tag{6}
$$

Positivity of $b$ gives $a>c$, and subtraction gives $d>b$. In either reading $p>r$ and $y>q$.

Suppose $\phi=\alpha$. We give the local argument in full, following the corner method in [Laczkovich, *Quadrilateral reptiles*, Section 2](https://arxiv.org/pdf/2205.11068#page=5). The hypothesis here concerns a parallelogram tiling. No self-replication hypothesis will be used.

Choose the reading with $p\ge y$, and write $\epsilon,\eta$ for the values at $E,F$. Both lie strictly between $\alpha$ and $\pi-\alpha$. We shall use

$$
r\ge y\quad\Longrightarrow\quad \epsilon<2\alpha .
$$

Indeed, the consecutive arcs $CF,FA$ together have measure less than a full turn, so their ordering agrees with that of their chords. Hence $\angle CEF\ge\angle FEA$, while $\angle CEF=\angle CAF<\alpha$.

The wedge vertex admits a single $A$. On this tile $E,F$ lie on the two walls and $C$ lies inside. Say that an inward side continues beyond $C$ if there is any positive length of tile interface along its forward extension. Several angles may meet at the point of continuation.

**Neither inward side continues.** If $FC$ continued, the remaining angle between that continuation and $CE$ would be $\alpha$. The required $A$ would need at least $y>q$ along $CE$, across the wall. If $EC$ continued, an $A$ along $CF$ would have to use $y\le r$ since $p>r$. Thus $\epsilon<2\alpha$. Follow the other side of $CF$ from $C$ to the wall at $F$. Its first edge of length $y$ ends in the label $F$. If this occurs before the wall, the missing $\epsilon<2\alpha$ takes a single $E$. Only $q$ fits from there, ending at $C$, followed again by $A$ using $y$. Thus at the wall we get $C$ or $F$. The former exceeds a half turn with the original $F$. Two copies of $F$ cannot make a half turn, and $2\eta+\alpha>\pi$ rules out any additional angle. The inequality follows from $\eta>\max(\alpha,\pi-2\alpha)$.

There is no through edge at $C$, for then only one $A$ could accompany the original $C$, yielding a continuation. Both inward sides therefore face chains of whole edges.

**The side $EC$ has a single opposite edge.** Since $p\ge y>q$, a chain of more than one edge would have to consist entirely of sides $CF$ with $r<q$. The wall at $E$ cannot take $C$, so the last edge gives $F$ on the wall and $C$ at the previous break. The preceding $C$ or $F$ there would exceed a half turn with that $C$. Thus one edge spans $EC$. It gives another $C$ at the interior end and either $E$ or $F$ on the wall, the latter only if $q=r$.

**The angle left by two copies of $C$ is $2\alpha$.** Two copies of $A$ would make a straight angle next to $C$, continuing $EC$. There is just one remaining angle.

* If $E=2\alpha$, the chord comparison gives $r<y$. Only $q$ can start along $CF$, ending in $C$. At the wall this is too large, and before the wall the required $A$ would cross it.
* If $F=2\alpha$, then $\alpha<\pi/3$. For $r<y$ the only fitting arm at $F$ goes the full distance $r$ and puts $C$ on the wall. For $r\ge y$ we have $q<r$, forcing two copies of $E$ at the other wall. But $\epsilon=\pi-2\alpha\ne\pi/2$ and $2\epsilon+\alpha>\pi$.
* If $C=2\alpha$, then $\alpha=\pi/3$. Two copies of $E$ on the wall are again impossible since $\epsilon\ne\pi/2$ and $2\epsilon+\alpha>\pi$. We must have $F$ there, so $q=r$.

This last outcome identifies the tile. Whenever a $60^\circ$ angle faces a $120^\circ$ angle with equal arms, scale the two sides at $60^\circ$ to have sum one and put their endpoints at $t e_1,(1-t)e_2$. On the side of their chord away from the origin there is a unique isosceles apex with angle $120^\circ$. Using $e_1\cdot e_2=1/2$ puts it at $(e_1+e_2)/3$. This is $T_t$, and here the frame angle is $60^\circ$.

## Opening at the larger acute angle

We now suppose $\phi=\beta$. The two pairs $(30^\circ,60^\circ)$ and $(36^\circ,72^\circ)$ in the two-dimensional case will be handled separately over their complete parameter intervals. In the one-dimensional case we must keep track of the half turns actually allowed by the chosen direction of discrepancy.

For clarity, the possible splits of two adjacent corners are listed below. The right-hand column describes two complete frame corners.

| Relation | Adjacent corners, in either order |
| --- | --- |
| $3\beta-\alpha=\pi$ or $3\alpha=\pi$ | $B$ and $D$ |
| $3\beta=\pi$ | $B$ and either $D$ or $BB$ |
| $\alpha+2\beta=\pi$ | $B$ and either $D$ or $AB$ |
| $2\alpha+\beta=\pi$ | $B$ and either $D$ or $AA$ |
| $2\alpha=\beta$ | $D$ and either $B$ or $AA$ |

This follows by splitting the allowed half turns at the prescribed frame angles. In each row any pairing of successive corners still gives an allowed half turn. Under translation to the infinite wedge, a straight passage on one side of a common wall leaves a half turn on the other. Two sets of vertices give two half turns together, as do four coincident frame corners. Thus the discrepancy restrictions used below persist in the wedge.

### The first two seams at a single corner

Use $A,E,C,F$ and $p,q,r,y$ as before. Suppose a single $E$ occupies the wedge vertex and the only permitted half turn containing $F$ is $EF$. Call the first tile $Q$. A subscript on a label will indicate its tile. The points $A_Q,C_Q$ are on the walls. A tile $G$ must put $A$ at $C_Q$ and extend along $C_QF_Q$ by $p$ or $y$, with its other arm on the wall.

**Lemma 3.** If $p>y$, then $r=y$ and $F_G=F_Q$. If $p=y$, two copies of $A$ occur together on a wall.

Suppose $p>y$. If an edge passes through $F_Q$ along $C_QF_Q$, only $E$ can fill the angle left at $F_Q$. Toward $A_Q$ its arm of length $p$ crosses the wall, while its arm of length $q<y$ would end in $C$ and require an $A$ with at least $y$ still to go. This rules out passage through $F_Q$.

If $G$ stops short of $F_Q$, it uses $y<r$ since $p>r$. Its endpoint $F_G$ needs $E$ on a tile $H$. Along the original line $H$ cannot use $p$ since that would pass $F_Q$. If it uses $q$, its other arm of length $p$ runs along $F_GC_G$ and crosses $C_G$ since $p>r$. The missing $A$ at $C_G$ would have only $q<y$ to reach the wall along $C_GE_G$. This too is impossible. Thus $G$ reaches $F_Q$ exactly and $r=y$.

If $p=y$, both choices from $C_Q$ pass $F_Q$. In the preceding passage argument $q$ is still impossible, while $p=y$ puts another $A$ at $A_Q$. This proves Lemma 3.

We record the endpoint argument needed when $p>y=r>q$. Write

$$
Z=F_Q=F_G,\qquad U=A_Q,\qquad V=C_G,\qquad ZU=ZV=y.
$$

The point $U$ is on the wall and $VE_G=q$ leads to the other wall. Suppose the half turns are $AC,EF$ with possibly $AAA$. Suppose also that no full turn consists of exactly three $F$ and none contains at least four $F$. Then this configuration is impossible.

Indeed, no half turn contains two $F$, so there is no through edge at $Z$. On $ZU$ an $E$ fails by the passage argument. An $A$ can only use $y$ and would put $F$ next to $A$ on the wall. A $C$ using $r=y$ does the same, while $q$ ends at $E$ and the required $F$ has both arms of length $y$. Thus this side must start with $F$.

On $ZV$ no edge can pass $V$, since the $A$ then needed at $V$ would cross the wall along $VE_G$. Stopping short requires $q$, and the next $A$ or $F$ would pass $V$. Hence an edge reaches $V$ exactly. If there is no straight passage there, the next edge along $VE_G$ must be $q$. It puts either $C$ or another $E$ at the wall point $E_G$. Both are impossible. A straight passage at $V$ leaves just $A$ besides $C_G$, so the edge reaching $V$ starts at $F$ as well. The two starts give exactly three $F$ if they belong to one tile, or at least four otherwise. Both were excluded.

### Four of the six relations

**The relation $3\beta-\alpha=\pi$.** Each frame corner is a lone $B$ or $D$. The only unbalanced full turns are $3B+C$ and $3D+A$. Choose $E=B$ if $a>d$ and $E=D$ if $d>a$. In either strict case Lemma 3 and the endpoint argument give a contradiction. Equality $a=d$ would put $AA$ on the wall, impossible with just $AC,BD$ available.

**The relation $3\alpha=\pi$.** The extra half turn is $AAA$ and every actual row has equal numbers of $B,D$. The same endpoint argument in the two readings forces $a=d$. This equality also follows for the two-dimensional pair $(60^\circ,80^\circ)$. Its half turns are $AC,BD,AAA$, and the full-turn equation

$$
3n_A+4n_B+6n_C+5n_D=18
$$

permits neither three $B$ or three $D$ alone nor four or more of either. The two equality cases are treated below by different arguments.

**The relation $3\beta=\pi$.** Now $\alpha<\pi/3$ and $\sin(\alpha+\beta)>\sin\beta$. Equation (6) gives $a>d$. The acute corner is a single $B$, with $BBB$ the only extra half turn. Taking $E=B$ in Lemma 3 gives $c=d$. The $120^\circ$ angle at $D$ has equal arms. We obtain $T_t$ and $\phi=60^\circ$.

**The relation $\alpha+2\beta=\pi$.** We have $\beta>\pi/3$ and $\sin(\alpha+\beta)=\sin\beta$, so again $a>d$. The extra half turn is $ABB$. Lemma 3 at a lone $B$ gives $p=a>y=c=d>q=b$ and two $D$ at $Z$. The only full turns containing two $D$ are $2D+2B$ and $2D+C$. Indeed the negative unit discrepancy uses $2D+C$ already, and a positive unit $ABB$ can add at most one complementary pair. In the balanced case $B$ would have to start on $ZU$, which is impossible by the passage argument. A single $C$ remains. Its $c$ arm cannot go to $U$, where $A+D$ is forbidden, so it uses $c$ toward $V$, placing $D$ there.

At $V$ we already have $C_G+D>\pi$, ruling out a straight passage. Only $b$ fits along $VE_G$ and it must go the full way. Its wall end cannot be $C$ next to $B$, so it places yet another $C$ at $V$. This gives $2C+D=\pi+3\beta>2\pi$, a contradiction.

### Equal sides at a sixty-degree angle

Return to $3\alpha=\pi$ with $\phi=\beta$ and $a=d=1$. The triangle $ABD$ is equilateral. Putting $\delta=\beta-\pi/3$ gives

$$
b=\cos\delta-\frac{\sin\delta}{\sqrt3},\qquad
c=\frac{2\sin\delta}{\sqrt3},\qquad
b^2+bc+c^2=1,\qquad 1>b>c>0,\quad b+c>1.
\tag{7}
$$

First assume one-dimensional discrepancy. Start with a tile $Q$ at a lone $B$ corner and write $U=A_Q$, $X=C_Q$, $V=D_Q$. At the wall point $X$ the missing $A$ extends a unit arm along $XV$ past $V$. A tile $H$ must supply $B$ at $V$. If it uses $b$ toward $U$, its $C$ endpoint requires a unit arm across the wall. Hence $A_H=U$ and $W=C_H$ is on the extension of $XV$, with $VW=b$. Put $Y=D_H$, so $UY=1$ and $YW=c$.

An edge passing through $W$ along $YW$ is impossible. It would force $A$ along $WV$ for unit length, crossing $V$. There the original through edge and the angles $D,B$ already fill a full turn. The new unit side cannot be that same through edge since $XW=b+c>1$.

At $U$ the two $A$ require a third tile $J$ with $A$ there. It shares the whole unit side $UY$ with $H$ and uses its other arm on the wall. The point $Y$ is interior. Indeed, take the wedge vertex as origin and $U=(1,0)$. The two equilateral triangles give $V=(1/2,\sqrt3/2)$ and $Y=(3/2,\sqrt3/2)$, with polar angle $30^\circ<\beta$.

* If $J$ contributes $D$ at $Y$, the two $D$ there rule out a straight passage. Equality of the counts of $B,D$ forces two more $B$ and no other angles. The $B$ next to $YW$ needs at least $b>c$, passing $W$.
* If $J$ contributes $B$, put $M=D_J$ on the wall and $L=C_J$. Since $D+B=\pi$, the points $L,Y,W$ are collinear in that order, with $LY=b$ and $YW=c$. At $M$ only $B$ can be added. Its arm of length at least $b$ passes $L$ along $ML$. This forces $A$ at $L$ with a unit arm along $LY$, ending at $Z$ inside $YW$ since $0<1-b<c$. At $Z$ the unit arm ends in $B$ or $D$ while $H$ passes through. The supplementary label requires at least $c$ along $ZW$, whose length is $b+c-1<c$. Again an edge passes $W$.

For two-dimensional discrepancy with $(\alpha,\beta)=(60^\circ,80^\circ)$ use a length argument instead. The area formula gives $XY=N(b+c)/2$ for adjacent wall lengths $X,Y$. Each wall starts and ends at $B$ or $D$. Every edge has exactly one $A$ or $C$ end, paired on the wall by $AC$ or by the two outside $A$ in $AAA$. Hence the wall lengths are nonnegative integer combinations of $2,1+b,1+c$.

Set $u=2\cos20^\circ$. Its irreducible equation is $u^3-3u-1=0$ by the triple-angle identity and the rational root test. From (7),

$$
3b=2+2u-u^2,\qquad 3c=-4-u+2u^2.
$$

The rational linear functional $f(x_0+x_1u+x_2u^2)=x_0+2x_2$ kills $b+c$. Applied to the pairwise products of $3,3(1+b),3(1+c)$ it gives

$$
\begin{pmatrix}9&9&9\\9&15&6\\9&6&15\end{pmatrix}.
$$

Thus $f(XY)>0$ while $f(N(b+c)/2)=0$. This excludes the second case.

## Two relations with a common side calculation

For $2\alpha+\beta=\pi$ take $E=B,F=D$. For $2\alpha=\beta$ take $E=D,F=B$. In both cases

$$
E=\pi-2\alpha,\quad F=2\alpha,\quad 0<\alpha<\pi/3,\qquad
\text{half turns } AC,\ EF,\ AAE.
$$

The $E$ corner is single and the $F$ corner uses either $F$ or $AA$. Put $s=2\cos\alpha$. Closure in this reading gives

$$
q=p-sr,\qquad y=sp-r,\qquad 1<s<2,\qquad 0<r<p/s.
\tag{8}
$$

For example, with $z=\exp(i\alpha)$ and the first edge on the real axis, closure reads $p+qz^2+rz^3-yz=0$. Use $z^2=sz-1$.

If $p>y$, Lemma 3 gives $r=y$ and two $F$ at $Z$. In the one-dimensional case the only full turn containing two $F$ is $2F+2E$. The negative unit of discrepancy already uses $CCF$, and the positive unit $AAE$ can add at most one complementary pair. A start by $E$ on $ZU$ was ruled out in Lemma 3. Hence $p\le y$.

The same inequality holds for the exceptional pair $(360^\circ/7,540^\circ/7)$, with $E=B,F=D$. Its complete half-turn list is $AC,EF,AAE$. In the endpoint argument after Lemma 3 the alternatives $A+F$ and $EE$ are still forbidden. Where an edge of length $q$ ends at $E$, the additional way to fill the supplement is $AA$, each arm at least $y$. It fails by the same length test as $F$. Three $F$ alone fall short of a full turn, while four exceed one. This excludes $p>y$ here too.

### A chain of length at most two edges

Suppose $p<y$. At the single $E$ corner let $Q$ be the corner tile. The tile starting at $C_Q$ with $A$ must pass $F_Q$ since both $p,y$ exceed $r$. An $E$ starts the opposite chain along $F_QA_Q$ toward the wall. Both ends of this chain are fixed, one by a through edge and one by the wall. We have

$$
y<2p,\qquad y-p-q=(s-2)p+(s-1)r<r.
$$

* A first edge $q$ ends at $C$, forcing $A$. The next edge must be $p$ since $y$ is too long. If the chain still falls short, the endpoint $E$ needs $F$ or two $A$, requiring at least $r$ more.
* A first edge $p$ ends at $A$, leaving less than $p$. The supplement is $C$ or $AE$, so the next edge is $q$ or $r$. For $q$ the endpoint $C$ or $E$ cannot be followed within the remaining length, as above. For $r$ one must go from $C$ to $F$. Reaching the wall gives the forbidden $A+F$. Stopping short forces $E$, requiring at least $q$, whereas $y-p-r<q$.

Consequently $y=p$ or $y=p+q$. Solving (8) up to scale gives the two rows below, with $\tau=(1+\sqrt5)/2$. The last column follows by cutting along $AC$ and using $\sin E=\sin F=\sin\phi$.

| Case | $(p,q,r,y)$ | Range | $2\,\mathrm{area}(Q)/\sin\phi=pq+ry$ |
| --- | --- | --- | --- |
| I | $(1,1+s-s^2,s-1,1)$ | $1<s<\tau$ | $s(2-s)$ |
| II | $(s-1,s^2-s-1,2-s,s^2-2)$ | $\tau<s<2$ | $2s-3$ |

For $(360^\circ/7,540^\circ/7)$ we have $s=2\cos(2\pi/7)<\sqrt2$, so only case I occurs. Each $C$ end on a wall must pair with an $A$ end and the two ends belong to distinct edges. A frame corner cannot contain $C$. Hence each wall length is a nonnegative integer combination of $1,1+q,1+r$. Summing the seventh roots of unity gives the irreducible equation $s^3+s^2-2s-1=0$. Define $f(x_0+x_1s+x_2s^2)=2x_0+x_1+2x_2$. Then $f(s(2-s))=0$, but its values on products of the three wall generators are

$$
\begin{pmatrix}2&3&1\\3&5&2\\1&2&2\end{pmatrix}.
$$

This contradicts $2XY=Ns(2-s)$. The remaining arguments in this section concern one-dimensional discrepancy.

### Excluding case I

In both rows $p>q+r$. Indeed $q+r=1-(s-1)^2$ in I and $p-q-r=(s-1)(2-s)$ in II. As above, a tile $G$ starts with $A$ at $C_Q$ and passes $F_Q$. A tile $H$ must place $E$ at $F_Q$, with one arm toward $A_Q$ and the other on the extension of $C_QF_Q$.

Whenever $H$ uses $p$ toward $A_Q$, its vertex $C_H$ lies on that extension at distance $r+q<p$ from $C_Q$. Thus $G$ passes through $C_H$. The missing $A$ runs along $C_HF_H$ for at least $p>r$ and passes $F_H$. The same demand for an $E$ now occurs at $F_H$.

In case I, $F_QA_Q$ has length one. Choosing $q$ from $F_Q$ toward $A_Q$ ends at $C$ and forces a unit arm across the wall. Hence $H$ must use $p=1$ and $A_H=A_Q$. At $F_H$ the choice $q$ fails identically, and the choice one puts a third $A$ at the wall point $A_Q$. The half-turn list excludes $AAA$.

### Excluding case II

Here $y=p+q$. We will also need the two-edge chain for a tile $W$ whose $A_W$ lies on a transverse through edge. Assume an edge passes through $F_W$ along $C_WF_W$, and that the wall or through edge at $A_W$ is transverse to $F_WA_W$. These are genuine stops at both ends of the chain opposite $F_WA_W$.

The chain starts at $F_W$ with $E$. A first $q$ forces $p$ from $A$, arriving with $E$. A first $p$ leaves length $q$ after the label $A$. The next edge can only be $q$ or $r$. The latter goes from $C$ to $F$. If $r<q$ the required $E$ cannot fit in $q-r$, if $r=q$ we get the forbidden $A+F$, and if $r>q$ the edge passes the stop. Thus there is one edge of each label $p,q$, arriving at $A_W$ with $E$ or $C$. This distinction of labels still applies when $q=r$.

**First choice $p$ at $F_Q$.** Now $X=A_H$ lies inside $F_QA_Q$, a distance $q$ from the wall. By the preceding passage argument the chain rule applies to $H$, with $Q$ passing transversely through $X$. Arrival at $X$ with $E$ leaves a missing $A$ with at least $p>q$ to go toward the wall. Arrival with $C$ is by a last edge $q$, so its other arm $r$ runs toward the wall. For $r>q$ it crosses, for $r=q$ it gives $A+F$, and for $r<q$ the terminal $F$ needs an $E$ whose shortest arm is $q$. All three are impossible.

**First choice $q$ at $F_Q$.** Now $X=C_H$ is inside $F_QA_Q$. The required $A$ on a tile $I$ uses $p$ along $XA_Q$, with $E_I=A_Q$. The other arm $XF_I$ of length $y$ runs along $C_HF_H$ past $F_H$, forcing an $E$ there. At the wall $A_Q$ the two labels $A,E$ require another $A$. Its arm along $E_IC_I$ has length at least $p>q$, passing $C_I$. This forces an $A$ along $C_IF_I$ of length at least $p>r$, passing $F_I$. Another $E$ is needed at $F_I$.

The points $X,F_H,F_I$ lie in that order on one side of $I$. The two new $E$ angles lie on the same side of the segment $F_HF_I$, with arms directed toward each other. They belong to different tiles, and the segment length satisfies

$$
q<L=y-r=p+q-r<p+q<2p.
$$

If either uses $q$, its endpoint $C$ inside the segment needs an $A$ with at least $p$ to go, but only $p-r$ remains before the occupied end. If both use $p$, their interiors overlap. This finishes case II.

## The two remaining continuous families

It remains to exclude the pairs $(30^\circ,60^\circ)$ and $(36^\circ,72^\circ)$ from the two-dimensional list. We check the entire real parameter interval for each, so no field restriction on individual lengths is needed. In both cases choose $E=D,F=B$ and normalize $p=1$. By (8),

$$
(p,q,r,y)=(1,1-sr,r,s-r),\qquad 0<r<1/s,\qquad s=2\cos\alpha.
$$

At the two endpoints a side vanishes. Taking $\alpha$ as one unit of angle gives the following data.

| $\alpha$ | $s$ | Units in a full turn | Angles in order | Smaller frame angles tested |
| --- | --- | ---: | --- | --- |
| $30^\circ$ | $\sqrt3$ | 12 | $1,4,5,2$ | $30^\circ,60^\circ,90^\circ$ |
| $36^\circ$ | $(1+\sqrt5)/2$ | 10 | $1,3,4,2$ | $36^\circ,72^\circ$ |

This repeats the smallest-angle test and includes the possible rectangle. The [wedge search](#a-finite-obstruction-in-an-infinite-wedge) applies unchanged. What needs proof is coverage of an open interval by finitely many searches.

### Exact predicates on open intervals

Write $s^2=A_0+B_0s$, with $(A_0,B_0)=(3,0)$ or $(1,1)$. In the basis $(1,\exp(i\alpha))$ one Euclidean rotation through $\alpha$ takes

$$
(x,y)\longmapsto(-y,x+sy).
$$

All vertex coordinates and all signed side tests therefore have the form

$$
u+vs+(w+xs)r,\qquad u,v,w,x\in\mathbb Z.
$$

To test a side, rotate the displacement back through the direction of the side and read its second coordinate. This is the determinant against a *unit* direction divided by $\sin\alpha>0$, so no product of two variable lengths occurs. The sign of $u+vs$ is the sign of $2u+B_0v+v\sqrt{B_0^2+4A_0}$, determined by integer comparisons and squaring for opposite signs.

Start at the right-hand limit of the current left endpoint $l$. For each affine expression queried by the search, use its sign at $l$ or, if that vanishes, the sign of its slope. An identically zero expression has sign zero. Whenever the slope and nonzero endpoint value have opposite signs, compute the unique root to the right in $\mathbb Q(s)$. Shrink the right endpoint $h$ to the minimum of all such roots encountered and $1/s$. A triple $(i,j,k)$ in the table denotes $(i+js)/k$ with $k>0$.

When two formally different vertices are added, test separation on at least one of two independent projections. This puts any possible isolated coincidence among the breakpoints. Thus every geometric decision in the finite tree used for $(l,h)$ is constant throughout that open interval. A fixed approximate ordering of gaps in this tree is harmless since any ordering is valid.

At each interior breakpoint $h$ run a separate search at the exact value, clearing the common denominator of the lengths and rebuilding the points in $\mathbb Z[s]$. This admits coincidences, collinearities and equalities specific to the breakpoint. Continue from the right-hand limit there. The proof of coverage is the finite chain actually obtained, with strictly increasing interval ends and final endpoint exactly $1/s$.

### The interval table

The [cell table](../../Code/Oblique-Frames/cyclic-cells.tsv) alternates open intervals and individual interior points. The limits were depth 36 and 4,000 nodes per search. No case was unresolved.

| $\alpha$ | $\phi$ | Open intervals | Interior points | Total nodes | Largest tree | Maximum depth |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| $30^\circ$ | $30^\circ$ | 7 | 6 | 82 | 7 | 2 |
| $30^\circ$ | $60^\circ$ | 50 | 49 | 10,643 | 156 | 8 |
| $30^\circ$ | $90^\circ$ | 85 | 84 | 71,958 | 786 | 15 |
| $36^\circ$ | $36^\circ$ | 5 | 4 | 63 | 7 | 2 |
| $36^\circ$ | $72^\circ$ | 17 | 16 | 4,371 | 156 | 8 |
| **Total** | | **164** | **159** | **87,117** | **786** | **15** |

This finishes the cyclic case without right angles. The only surviving tiles are $T_t$ with $t\ne1/2$ and the smaller frame angle is $60^\circ$.

## What the computations verify

The [verification package](../../Code/Oblique-Frames/README.md) gives the runnable programs and tables. The principal computations use the Python standard library with assertions enabled. The following commands are run from the directory containing the scripts.

~~~sh
python -B -X utf8 angle_rows.py
python -B -X utf8 direct_check.py
python -B -X utf8 cyclic_grid.py
python -B -X utf8 cyclic_audit.py
~~~

The angle inventory and the two main searches were rerun for this account. Regenerating the noncyclic table and the cyclic cells reproduced all 401 and 323 records respectively. The tables are summaries from which the searches can be repeated. Their node counts alone would give no exclusion proof.

The [endpoint audit](../../Code/Oblique-Frames/cyclic_audit.py) reads the interval table directly. For each queried affine expression it evaluates both ends, clears denominators and computes the sign of $a+b\sqrt D$ by integer square root. Opposite signs fail the audit. A zero at one end gives the sign of the other inside the interval, and two zeros imply identical vanishing. A point cell needs just its actual value. This bypasses both the root calculation and the original quadratic-field sign test. The audit reproduced the node count and depth in every cell. It shares the geometric routines with the generator.

Three further checks help delimit the evidence.

* A different order of gap selection in the cyclic search gave 401 cells, maximum depth 22 and at most 2,603 nodes per tree, all excluded. These 401 cells are unrelated to the 401 noncyclic pairs.
* In an auxiliary calculation a larger initial list of 731 shapes was reduced by marked relations to 186. An area test reduced these to 48 shapes and 93 angle pairs, all excluded by the same noncyclic wedge routines. The [separate cone test](../../Code/Oblique-Frames/independent_cone.py) checked 375 area systems, finding 282 separating certificates and 93 nonnegative solutions. The direct proof above bypasses this auxiliary list and its area test.
* The [noncyclic geometry controls](../../Code/Oblique-Frames/wedge_controls.py) retained 48 known positive cases. The cyclic audit retained 80, using a square, three rhombi and $T_{1/2}$ with all cyclic starts, both readings and two gap orders. These controls detect some forms of false exclusion. Surviving to a depth limit by itself establishes no tiling.

These checks share geometric routines. The package contains a computer-assisted proof of the finite steps in Lemma 2 and the interval table. It does not provide a second independent implementation of the entire search or a formal verification. The next argument for opposite right angles uses local geometry alone.

## Opposite right angles in an oblique frame

By cyclicity, a right angle brings an opposite right angle. We now return to the notation of [Theorem 4](opposite-angles.md), with corners $A,R,B,S$ in order, angles $\alpha,\pi/2,\pi-\alpha,\pi/2$ and sides $a,b,c,d$. Write $J$ for either right angle. Cutting along $AB$ gives

$$
a^2+b^2=c^2+d^2,\qquad
d=a\cos\alpha+b\sin\alpha,\qquad
c=a\sin\alpha-b\cos\alpha .
\tag{9}
$$

We need only the oblique case. Its acute angle has the form $\phi=j\alpha$ since only $A$ can occur there. If $j>1$, then $\alpha<45^\circ$. At a wall or interior point a negative excess $\#A-\#B=-h$ would require $h\alpha$ to be a multiple of $90^\circ$. Here $1\le h\le3$, and three obtuse angles already exceed a full turn at these values of $\alpha$. Thus no negative excess is possible. Neither obtuse frame corner can contain $B$, since $\pi-j\alpha<\pi-\alpha$. Both acute corners have positive excess, contradicting total excess zero. Hence $\phi=\alpha$.

Repeat the frame to obtain the acute wedge. Reverse the reading if needed to make $a\ge d$, whence $c\ge b$ by (9). We also have $a>c$ and $d>b$ by projection in the two readings. Its initial tile has $A$ at the apex, $R,S$ on the walls and $B$ inside.

### The first two inward sides

The interface $SB$ cannot continue past $B$. That would require $A$ along $BR$ for at least $d>b$, across a wall. If neither $RB$ nor $SB$ continues, $B$ admits no straight passage, since only $A$ could accompany it in the remaining half turn and would force continuation. Opposite the shortest edge $RB$ lies one whole edge of length $b$. Its wall end must be a right angle and it puts another $B$ at the interior end. Of the remaining $2\alpha$, two copies of $A$ would again force continuation. A single $J$ gives $\alpha=45^\circ$ and a single $B$ gives $\alpha=60^\circ$. At $45^\circ$, equation (9) gives $d=c+\sqrt2 b>c$. The required right angle along $BS$ cannot use $c$, which puts $B$ beside the existing wall right angle. Using $b$ would require an $A$ at its end with too little room. The other arms exceed $c$.

Leave $60^\circ$ aside for the moment. We are left with a continuation of $RB$, forcing an $A$ along $BS$. It must use $d\le c$. Equality is the desired equal-arm case. Otherwise

$$
a>c>d>b,\qquad 45^\circ<\alpha<90^\circ .
$$

The angle inequality follows from (9). Since $\alpha\ne60^\circ$, a half turn consists only of $JJ$ or $AB$.

Place $S=(0,0)$, $B=(c,0)$, the wall on $x=0$ and the initial tile above the segment. Write $C=\cos\alpha$ and $T=\sin\alpha$ for this paragraph. Follow the chain below $SB$ from $S$. It starts with a right angle. An arm $a$ is too long and an arm $c$ would bring $B$ to the place requiring $A$. The other two possibilities have the following exact positions.

* **The first edge ends in $A$.** Its end is $F=(d,0)$. The obtuse vertex of this tile is $H=(0,-c)$ and its other right angle is
  $G=F+a(-C,-T)=H+b(T,-C)$. The next tile starts with $B$ at $F$, uses $b$ horizontally and has its other right angle at $K=F+c(-C,-T)$. At the wall point $H$ the required $A$ sends an arm in direction $(T,-C)$ past $G$. The edge from $K$ in the same direction and this extension bound an opening with perpendicular ends and base $GK$ of length $a-c<d$, since $a<\sqrt{c^2+d^2}<c+d$. Only $b$ could fit. Its obtuse end fits neither a right endpoint nor a junction with another $b$ against the straight base.
* **The first edge ends in $B$.** Now $F=(b,0)$, $H=(0,-a)$ and $G=F+c(C,-T)=H+d(T,C)$. The next tile starts with $A$, uses $d$ horizontally and extends to $K=F+a(C,-T)$ past $G$. Along $HG$, of length $d$, the wall at $H$ requires $B$ and the passage at $G$ leaves a right angle. A single $d$ has no $B$ end. A chain of shorter edges can use only $b$. The first ends with a right angle, the second with $B$ either at $G$ or too early for the required $A$ to fit.

In both openings actual edges or walls stop the chain at its endpoints. This proves the claim outside the $60^\circ$ case.

## The sixty-degree wedge with opposite right angles

We give the local proof for the remaining angle. It will matter whether a supporting edge stops *at* a named point or continues *past* it. All the supporting segments in what follows are actual tile boundaries or wedge walls.

Scale so $b=1$, $c\ge1$, and put $r=\sqrt3$. Equation (9) becomes

$$
a=(2c+1)/r,\qquad d=(c+2)/r.
$$

If $c=1$ we get the kite $T_{1/2}$. If $c=d$, equivalently $c=1+r$, we get an equal-arm tile. Assume from here on $c>1$ and $c\ne d$. We shall use

$$
a>d>1,\quad a>c,\quad a,c<2d,\quad a,d<2c,\quad
a-d=(c-1)/r<\min(c,d),\quad d-c<1 .
\tag{10}
$$

In order, openings of $60^\circ,90^\circ,120^\circ,150^\circ$ require $A$, $J$, $B$ or $AA$, and $AJ$ or $JA$. An opening of $30^\circ$ is impossible.

### Two local rules

**A short opening.** Suppose a straight base is backed by tiles on one side and at both ends perpendicular edges or walls project into the other side. A base of length strictly between $0$ and $d$ cannot be filled. Indeed $a,d$ are too long. A first edge $b$ or $c$ from a right angle ends in $B$, too large for the far end. If it stops earlier, the straight base forces an $A$ needing at least $d$ more.

**Reflection across the short arm.** Suppose the $a,d$ sides of a tile have support on their other sides continuing strictly beyond $R,S$, respectively. An $A$ cannot start at $B$ along $BS$. An arm longer than $c$ would run into the support beyond $S$, and $d<c$ would leave a short opening of length $c-d<d$. At $R$ the remaining right angle must use a side along the continuation of $a$. The choices $b,c,d$ would send respectively $a,d,c$ along $RB$, each longer than $b=1$, forcing the forbidden $A$ at $B$. Only $a$ along the support and $b$ along $RB$ remain. This is the reflected copy across $RB$.

At the common $B$ the remaining $120^\circ$ cannot split as $AA$, by the same obstruction along $BS$. A third $B$ is forced. If it uses $b$ toward the original $S$, it leaves a base of length $c-1$ with two perpendicular ends. Since $c-1<a,c,2d$, only $b,d$ can occur. Starting at a right end and grouping up to the next right end, the possibilities are $b+d$ or $2d$. Indeed an interior $B$ needs $A$, and an interior $A$ needs $B$ or two $A$. Thus the only possible length is $c-1=1+d$. We conclude that **unless $c=d+2$**, the third $B$ uses $c$ toward $S$. The reflection itself is forced even at that exceptional value.

### The three tiles at the first obtuse vertex

Use an orthonormal basis $u,v$ in physical directions $30^\circ,120^\circ$, with the first obtuse point $B_0$ as origin. The walls are $x+ry=-2$ and $x-ry=-2c$, the wedge lying on the greater side of each equation. Call them the lower and upper walls, respectively. Applying the reflection rule with the two walls as supports gives the following three copies in the usual orientation of the third $B$.

| Tile | $A$ | $R$ | $B$ | $S$ |
| --- | --- | --- | --- | --- |
| $Q_0$ | $(-c-1,(c-1)/r)$ | $(-1/2,-r/2)$ | $(0,0)$ | $(-c/2,rc/2)$ |
| $Q_R$ | $P_R=(c,-d)$ | $(-1/2,-r/2)$ | $(0,0)$ | $U=(c,0)$ |
| $Q_S$ | $P_L=(1,a)$ | $T=(1,0)$ | $(0,0)$ | $(-c/2,rc/2)$ |

We check the other orientation at $c=d+2$. Here

$$
c=4+2r,\qquad d=2+2r,\qquad a=4+3r,\qquad a-c=r<d.
$$

Put $w=(-1/2,r/2)$ and $g=(r/2,1/2)$. The reversed third tile has $R=C=w$, $S=U$ and $A=C+ag=(c,d)$. From $C$ to the original $S_0=cw$ the remaining length is $L=d+1$. It has perpendicular supports given by the new $a$ edge and the upper wall. The preceding count permits only $b,d$ or $d,b$.

For this check alone take $C$ as origin and $w,g$ as horizontal and vertical unit vectors. The wall is $x=L$ and the reversed tile has its $a$ edge from $(0,0)$ to $(0,a)$, lying to the left. The placements in the two orders are forced.

| Order | Tile | $A$ | $R$ | $B$ | $S$ |
| --- | --- | --- | --- | --- | --- |
| $b,d$ | $D$ | $(0,a)$ | $(0,0)$ | $(1,0)$ | $W=(1+c/2,rc/2)$ |
| $b,d$ | $F$ | $(1,0)$ | $J=(1+a/2,ra/2)$ | $K=(L,c)$ | $(L,0)$ |
| $d,b$ | $D$ | $(d,0)$ | $J=(d-a/2,ra/2)$ | $H=(0,c)$ | $(0,0)$ |
| $d,b$ | $F$ | $(L,a)$ | $(L,0)$ | $(d,0)$ | $W=(d-c/2,rc/2)$ |

For $b,d$ the wall point $K$ needs $A$ along $KJ$ past $J$, since $KJ=1$. The base $WJ$ has length $a-c=r<d$ and is backed by $F$. The $d$ edge of $D$ at $W$ and the extension at $J$ both project in direction $(-r/2,1/2)$ on its free side. This is a forbidden short opening. For $d,b$, $H$ lies inside the reversed tile's $a$ edge. The straight passage and $B$ require $A$ along $HJ$ past $J$. Again $WJ$ has length $r$, now backed by $D$ with end supports in direction $(r/2,1/2)$. Thus the displayed three-tile arrangement is forced for all the parameters still under consideration.

### Two restrictions at the far end of a supported segment

Return to the $u,v$ coordinates. We first obtain conditional obstructions. Suppose the tiling already contains the following tile.

| Tile | $A$ | $R$ | $B$ | $S$ |
| --- | --- | --- | --- | --- |
| $Q_U$ | $P_R$ | $Z=(2c+1/2,-r/2)$ | $Y=(2c,0)$ | $U$ |

The $c$ edges of $Q_R,Q_U$ back the entire horizontal segment $B_0Y$. Set $g=(r/2,1/2)$ and $h=(1/2,-r/2)$ in this basis. Then $Z=P_R+ag$ and $Y=Z-h$. The lower wall at $P_R$ already has two copies of $A$, so there must be a third.

**Restriction 1.** No tile with $A$ at $Y$ can have an arm along $+h$.

If the third wall tile at $P_R$ uses $a$ on the wall, its inward $d$ arm ends at $C=P_R+dg$ and its $c$ edge points along $+h$. An arm from $A$ at $Y$ in direction $+h$ goes past $Z$ since $d>1$, leaving a short opening of length $a-d<d$ between $C,Z$. Thus the third wall tile must use $d$ on the wall. Its $a$ arm reaches $Z$ and the two consecutive $b$ edges form a supported segment $YZY'$ of length two.

Let $L$ be the length of the proposed arm from $Y$. If $L>2$ it passes $Y'$. If $1<L<2$ its right end lies inside the old $b$ edge. The next right angle must extend by at least one, again past $Y'$. In either case the old $B$ and the passage at $Y'$ require $A$ along the old $c$ edge toward the lower wall. A longer arm crosses the wall and a shorter one leaves the forbidden opening $c-d<d$.

If $L=2$ then $d\le2$ and $d-c=2-(r-1)d\ge4-2r>0$. The new right angle at $Y'$ leaves $150^\circ$ with the old $B$. On the ray toward the wall along the old $c$ edge, an $A$ has both arms too long. A right angle using $a$ or $d$ also crosses. Using $c$ puts $B$ beside the old wall right angle, and using $b$ forces an $A$ before the wall with insufficient length. This proves Restriction 1. In particular an edge cannot pass through $Y$ on the upper side of the horizontal segment, since that would force just such an $A$.

**Restriction 2.** If $c>2$, there can be no right angle at $Y$ with arms along $-u,+v$.

Together with $B$ of $Q_U$ this would leave $150^\circ$. By Restriction 1 the tile against $+h$ must start with a right angle. Since $a,c,d>2$, any of those lengths passes $Z$ and leads to the short opening or the contradiction at $Y'$ just proved. The edge is therefore $b=1$, giving $B$ at $Z$. The old $R$ and new $B$ there occupy $210^\circ$, ruling out any passage through $Z$.

If the third wall tile at $P_R$ uses $a$ on the wall, then $CZ$ has length $\delta=a-d<\min(c,d)$. At $C$ the remaining right angle can use only $b$ without passing $Z$. For $\delta<1$ even this passes $Z$. For $\delta=1$ it adds $B$ at $Z$, leaving $30^\circ$. For $\delta>1$ it forces $A$ inside the segment, with an arm longer than $\delta-1$. Thus the third wall tile uses $d$ on the wall and gives a further right angle at $Z$. The missing $A$ there sends an arm along $+h$ past $Y'$, again impossible. This proves Restriction 2.

### Four tiles that cannot be completed

In addition to $Q_R,Q_U$, suppose the following two tiles occur.

| Tile | $A$ | $R$ | $B$ | $S$ |
| --- | --- | --- | --- | --- |
| $Q_T$ | $P_L$ | $T$ | $E=(2,0)$ | $V=(c/2+2,rc/2)$ |
| $Q_F$ | $P_L$ | $R_F=(c+3/2,3a/2)$ | $B_F=(c+2,rc)$ | $V$ |

The point $E$ lies inside the backed segment $B_0Y$. When $c=2$ it is $U$, where the two right angles of $Q_R,Q_U$ together supply the half turn. Otherwise one edge passes through. In both cases $B$ of $Q_T$ requires $A$ at $E$. Its arms point along $+u$ and $e=(1/2,r/2)$, the physical vertical. Let the horizontal length be $L$.

If $2+L>2c$ it passes $Y$, violating Restriction 1. If $2+L=2c$, its right end at $Y$ has the other side along $+v$. Necessarily $c>2$, since for $c\le2$ we have

$$
d-(2c-2)=\frac{(1-2r)c+2+2r}{r}\ge\frac{4-2r}{r}>0 .
$$

Restriction 2 excludes this endpoint.

Thus $2+L<2c$. The horizontal arm now has support strictly past its end. The other arm is at most $a<2c$ and has support strictly past its end on the consecutive $c$ edges of $Q_T,Q_F$ along $EB_F$. The reflection rule applies. If $a$ is horizontal the second $a$ reaches $2+2a>2c$ and passes $Y$. If $a$ is vertical it reaches distance $2a>2c$ from $E$ and passes $B_F$. At $B_F$ the required $A$ must follow the unit edge to the upper wall point $R_F$, but its length is at least $d>1$. This proves the four-tile obstruction.

### Forcing the four tiles

We still have to force $Q_U,Q_T,Q_F$. The order matters at the equalities $d=2$, $a=d+2$ and $c=d+2$.

**From the lower wall.** First assume $c\ne d+2$. At $P_R$ the tile $Q_R$ contributes $A$ and the wall requires either $B$ or $AA$. Suppose it takes $B$.

* With $b$ on the wall the inward $c$ arm along $P_RU$ either passes $U$ or leaves length $d-c<1$. In the latter case the next right angle must pass $U$.
* With $c$ on the wall the inward $b$ arm goes one unit. Each of $a,c,d$ exceeds the remainder $d-1$. A second $b$ ending before $U$ would force $A$ to extend past it. The only exact arrival is $d=2$ with the second $B$ at $U$.

Apart from this exact arrival, the $d$ edge of $Q_R$ has support strictly beyond $U$, while the $a$ edge has the lower wall. Applying the reflection rule to $Q_R$ now requires the third $B$ at $B_0$ to use $c$ toward $U$. The tile $Q_S$ already uses $b$ in that direction. The same contradiction occurs if the wall takes $AA$ and the arm next to $P_RU$ is $a>d$. Hence this arm must be $d$, forcing $Q_U$.

For $d=2$ this conclusion follows as soon as $Q_T$ is available. Indeed $c=2r-2$ lies between one and two, so $U$ is strictly inside the edge $TE$ of $Q_T$. At $U$ the proposed exact arrival gives $120^\circ+90^\circ+180^\circ>360^\circ$.

**From the point $T$.** The right angle left at $T$ has a ray along $TP_L$ of length $a$ ending on the upper wall. A first edge $a$ gives $Q_T$. A first edge $c$ ends in $B$ and requires at least $d$ more, while $a-c<d$.

If the first edge is $b$, the next has to be $d$ from an $A$. If the first edge is $d$, the $A$ end needs $B$ using $b$, since $a-d<\min(c,d)$ rules out two more $A$ or the $c$ arm. Neither pair may stop with its right end at $P_L$, where the old $A$ would leave $30^\circ$. At the new right angle only $b$ can fit. A further $A$ after its $B$ end would cross the wall since $a<2d$. Thus the only alternatives are exactly $b,d,b$ and $d,b,b$, requiring $a=d+2$.

This equality gives $c=1+2r$, $d=2+r$, $a=4+r$. Neither lower-wall exception applies, so $Q_U$ has already been forced and Restriction 1 is available.

* Starting with $d$ puts $S$ at $T$, $A=(1,d)$ and $B=H=(1+c,0)$ inside the $c$ edge of $Q_U$. The required $A$ sends an arm along $+u$ past $Y$ since $HY=c-1=2r<d$.
* Starting with $b$ puts $R$ at $T$, $B=(1,1)$ and $A=H=(1+a,0)$, again inside that $c$ edge. Here $L=HY=3r-3$ satisfies $2<L<3$ and $L<d$. The $120^\circ$ left at $H$ cannot take $AA$ since a long arm would pass $Y$. A single $B$ must therefore use $b$ along $+u$. At the next right angle $1<L-1<2$ leaves room only for another $b$. Its $B$ end forces $A$ with less than one unit left before $Y$.

Both alternatives violate Restriction 1. Thus $Q_T$ is forced in all cases, including $d=2$ and $c=d+2$.

**Closing at the upper wall.** If $c\ne d+2$, we now have $Q_U,Q_T$ and the required $A$ at $E$. The upper wall at $P_L$ already has the two $A$ of $Q_S,Q_T$ and needs a third. If it uses $d$ on the wall, its inward $a$ arm continues past $V$ along $P_LV$. The arm from $E$ along $e$ either crosses that extension or, for $d<c$, leaves a short opening of length $c-d$. The wall arm must therefore be $a$, forcing $Q_F$. The four-tile obstruction applies.

**The last equality $c=d+2$.** We already have $Q_T$ and $c=4+2r>2$. Hence $E$ lies strictly inside the actual $c$ edge of $Q_R$ and $A$ at $E$ is forced even before $Q_U$ is available. The upper-wall argument just given forces $Q_F$. We now have the full support along $EB_F$.

If the arm at $E$ along $e$ is $a$ and the horizontal arm $d$, its $S$ end is exactly $U$ since $2+d=c$. Its $R$ end, say $R_1$, is a distance $a$ along $EB_F$. Since $c<a<2c$, this is inside the $c$ edge of $Q_F$ and leaves a right angle. The distance to $B_F$ is

$$
L=2c-a=4+r,\qquad d<L<d+1,\qquad L-d=2-r.
$$

No edge may pass $B_F$, by the unit-edge argument at the upper wall. Both $a,c$ exceed $L$. A first $b$ forces an $A$ with $1+d>L$. A first $d$ ends in $A$ with less than one unit left, so either $B$ or $AA$ passes $B_F$. All choices fail.

The only remaining placement at $E$ has $d$ along $e$ and $a$ horizontal. The latter passes $U$, since $2<c<2+a$. At $U$ the old right angle of $Q_R$ and the passage leave a right angle, with one ray along $UP_R$ toward the lower wall at distance $d$. The choices $a,c$ cross the wall. The choice $b$ forces an $A$ across it as well. Only the full $d$ fits, forcing $Q_U$. This again gives the four-tile obstruction and finishes the sixty-degree proof.

Thus an oblique frame tiled by a quadrilateral with opposite right angles requires an equal-arm tile or the kite $T_{1/2}$. This argument only uses the wedge obtained by repeating the frame. Sufficiency was given by explicit finite constructions.

## Conclusion of the classification

For rectangles, Theorems B and 4 give the equal-arm and Reid cases. In an oblique frame Lemma 2 first forces cyclicity. With no right angle the only possibility is the three-rotation construction, and the frame angle is $60^\circ$. With a right angle there is an opposite one, and the last two sections give either an equal-arm tile or the missing member $T_{1/2}$. The constructions prove both directions of Theorem 5. The repetition argument and the two divisibility examples now prove Theorem 6. $\square$

In particular a tile in this quadrilateral class that admits both a rectangular and an oblique frame is exactly an equal-arm tile. The classification is an existence result. Determining all achievable orders for one member of a family requires further information.

## Extension to arbitrary convex tiles

**Corollary.** For either choice of frames in Theorem 6, the intersection of attainable orders stays $\{12,24,36,\ldots\}$ when the prototiles range over all compact convex sets with nonempty interior admitting such a tiling.

Here an additional theorem on pentagons enters. First, the [supporting-line argument](odd-rigidity.md#preliminaries) applies unchanged. A boundary point of a tile inside the frame belongs to another tile, and any two tiles meet only on a common separating line. The finitely many such lines and the four frame lines contain the entire boundary. Taking the endpoints of the intersections with the lines shows that each tile is a polygon.

Let it have $n$ true sides. Pair adjacent frame corners and count true angles in units of $\pi$, as in (1). A row of sum $m=1$ contains at least two true angles and a row of sum $m=2$ at least three. Therefore $2|v|\ge3m$, strictly for the combined corner rows. Summing gives

$$
2nN>3(n-2)N,\qquad n\le5.
$$

[Theorem C](pentagons.md) excludes pentagons in rectangles and [Theorem P](oblique-pentagons.md) excludes them in oblique frames. The latter is the additional input needed to pass from Theorem 6 to this corollary.

A triangle and its half-turn about a side midpoint make a parallelogram. Choose the side opposite a nonright angle to obtain an oblique one. A trapezoid with just one parallel pair has a leg inclined to the bases at a nonright angle. Keep that leg on the outside and adjoin a half-turn about the midpoint of the other leg. This again gives an oblique frame with two tiles. A parallelogram is itself a one-tile frame. A rectangle cannot tile an oblique frame because no tile angle fits the acute corner.

All these one- and two-tile units can be repeated to reach twelve whenever the prototile is eligible. Theorem 6 takes care of quadrilaterals without parallel sides, and the same two quadrilaterals still force divisibility by four and by six. This proves the corollary. $\square$

For the orders of each of the three quadrilateral families, see [Ten copies and the spectrum through forty](ten-tiles.md).
