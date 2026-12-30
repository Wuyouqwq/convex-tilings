# Equilateral fillers and four interior holes

[Odd area and rotational symmetry](README.md) asks what an odd area sum forces on a tiling of a rectangle. An equilateral triangle has rotational symmetry of order three. What changes if we admit such fillers? Can we even keep them away from the boundary and away from one another?

**Construction theorem.** Put $r=\sqrt3$. There is a convex quadrilateral of area $6-r$ with the following properties.

* Nine congruent copies and two equilateral triangles tile a rectangle of height $6$ and width either $4r$ or $6+2r$. One triangle touches the frame. The other lies strictly inside.
* Twenty-one congruent copies tile a rectangle of width $6+2r$ and height $12$ with four equilateral holes. One hole has side $6$ and the other three have side $6-2r$. The minimum distance between any two closed holes or between a closed hole and the boundary is exactly $2r-3$.
* The construction with four holes gives sixteen distinct tilings up to similarity, allowing reflection. Stacking gives an odd number of copies with any prescribed even number of holes at least four.

Two arrangements of the same three tiles do all the work. The first closes off an end of a rectangle. The second fits into an equilateral triangle and leaves a smaller triangle in its interior. In a nine-tile picture the edge of the large filler lies on the wall. By turning this wall into a seam we can move the entire filler into the interior.

## 1. Which pieces count?

We use $N$ for the number of congruent copies of a convex tile and $h$ for the number of equilateral fillers. Their side lengths can differ. A *strict* hole is an equilateral filler whose closed triangle has positive distance from the frame boundary and from every other closed filler. Removing the interiors of the fillers gives a tiling of the punctured rectangle. We allow reflections, partial edge contacts and any number of pieces meeting at a point. All pieces are compact, have positive area and have disjoint interiors. The tiling is finite. Two different convex pieces intersect in at most a segment, so finitely many lines cover all the boundaries. We may work with polygons.

Here are the examples proved below. No auxiliary rectangles are used. Each target tile counts as one unit in the odd area condition of the main paper.

| $N$ | $h$ | Total pieces | Shape of the target | Contact with the boundary |
|---:|---:|---:|---|---|
| 3 | 3 | 6 | Obtuse isosceles triangle | All three fillers touch the frame |
| 9 | 2 | 11 | Quadrilateral | One filler touches the frame |
| 21 | 4 | 25 | The same quadrilateral | All holes are strict |
| 6 | 2 | 8 | Pentagon | Both holes are strict |

The even example illustrates the role of parity. The construction theorem and the counts **within the construction** have direct proofs. The last section describes the scope of the separate searches for smaller examples.

## 2. The six-piece fan

In the rectangle $[0,r]\times[0,2]$ take the following points in order along the boundary.

$$
A=(0,0),\quad B=(r,0),\quad C=(r,1),\quad
D=(r,2),\quad E=(0,2),\quad F=(0,1).
$$

Join them to $U=(r/2,1/2)$. We have $UA=UB=UC=UF=1$ and $UD=UE=r$. Thus $UAB,UCD,UEF$ are congruent, with sides $1,1,r$ and angles $30^\circ,30^\circ,120^\circ$. The alternating sectors $UBC,UDE,UFA$ are equilateral with sides $1,r,1$. The three fillers meet at $U$ and each has a whole side on the frame. In units of $r/4$ the targets contribute $1+1+1$ and the fillers contribute $1+3+1$.

**One target is impossible.** This remains true with any positive number of equilateral fillers and any number of additional rectangles. The argument is useful because it treats arbitrary contacts and an arbitrary convex target.

Subdivide the edges at all junctions. Group directions modulo $60^\circ$. For each face $P$, read the boundary counterclockwise and set

$$
M_P(c)=\sum_{\substack{e\text{ on }\partial P\\ \arg e\equiv c\pmod{60^\circ}}}\vec e.
$$

In a rectangle the parallel opposite edges cancel separately. In an equilateral triangle all edges belong to one class and their vectors sum to zero. Summing over all faces cancels the two copies of every internal segment and gives the table of the frame, which vanishes. Hence if there were just one target its entire table would vanish too.

Keep the vectors in the class of one chosen equilateral filler and replace all other vectors by zero. Every face still closes. Every simple cycle also closes, by summing around the faces it encloses. We can therefore give all vertices new coordinates by integrating the new vectors along paths from a fixed vertex. The signed areas still add to the signed area of the new frame, by cancellation in the shoelace formula. This does not require the new drawing to be embedded.

Every face has nonnegative signed area in the new coordinates. Indeed, its surviving vectors are still in circular order. Starting with any surviving vector, project the successive vectors onto its left normal. These projections are first nonnegative and then nonpositive, with sum zero, so all vertices lie to the left of that directed edge or on its line. The walk bounds a convex polygon or degenerates to a segment or a point. The chosen triangle survives with positive area, but the horizontal and vertical classes differ, so the frame has collapsed to a segment or a point. This contradicts additivity.

Consequently three is the least possible odd **target count** when the number of fillers is unrestricted and contacts are allowed. Minimizing the number of *all* pieces would require a further argument.

## 3. One quadrilateral in two arrangements

Use throughout

$$
a=3,\qquad b=2r-3,\qquad x=4-r,\qquad y=2+r,\qquad d=a-b=6-2r.
$$

The identities behind both arrangements are

$$
r(a+b)=2a=x+y=6,\qquad
2x=y+rb,\qquad 2a=ry-b.
$$

Write $J$ for counterclockwise rotation through $90^\circ$. Given an acute vertex $U$ and a unit vector $e$, set $f=(e+rJe)/2$, the unit vector $60^\circ$ counterclockwise from $e$. Our tile has the following vertices in order.

$$
U,\quad U+xe,\quad U+xe+aJe=U+yf-bJf,\quad U+yf.
$$

The displayed equality follows from the last two identities. The sides have lengths $x,a,b,y$ and the angles in order are $60^\circ,90^\circ,120^\circ,90^\circ$. Reflection gives the other orientation. The diagonal from the acute to the obtuse vertex cuts off two right triangles, so the area is

$$
K=\frac{xa+yb}{2}=6-r.
$$

### Three tiles at the end of a strip

In a horizontal strip of height six draw the pentagon $OPTQB$ with

$$
O=(0,0),\qquad P=(a,0),\qquad T=(a+b,rb),\qquad Q=(b,6),\qquad B=(0,6).
$$

Mark $U=(0,x)$ on $OB$ and the midpoints $M=(P+T)/2$ and $L=(T+Q)/2$. The three tiles, in boundary order for each, are

$$
UOPM,\qquad UMTL,\qquad ULQB.
$$

Indeed, the vectors from $U$ to $O,M,L,B$ are respectively

$$
(0,-x),\quad (ry/2,-y/2),\quad (rx/2,x/2),\quad (0,y).
$$

They turn through $60^\circ$ at each step, alternating lengths $x,y,x,y$. Moreover $PT$ has vector $(b,rb)$ and $TQ$ has vector $(-a,ra)$. Thus $UM$ bisects $PT$ perpendicularly and $UL$ bisects $TQ$ perpendicularly. The halves of $PT$ have length $b$ and the halves of $TQ$ have length $a$. This verifies the three congruences, including the reversed order of the arms in the middle tile. The three sectors partition the pentagon. We call this pentagon with its division an *end cap*.

### Three tiles around a hole

Let $V_0,V_1,V_2$ be the vertices of an equilateral triangle of side six in counterclockwise order. Read subscripts modulo three. For each side put

$$
e_i=\frac{V_{i+1}-V_i}{6},\qquad n_i=Je_i,\qquad
P_i=V_i+xe_i,\qquad Z_i=P_i+a n_i.
$$

Then the three tiles are

$$
V_i P_i Z_i P_{i-1}\qquad (i=0,1,2).
$$

To check this, the two arms at $V_i$ have directions $e_i$ and $-e_{i-1}$ and lengths $x$ and $6-x=y$. The vertex formula gives

$$
Z_i=P_{i-1}+b n_{i-1},\qquad Z_{i+1}=P_i+b n_i.
$$

At $P_i$ the adjacent tiles therefore share a perpendicular of length $b$. Its continuation from $Z_{i+1}$ to $Z_i$ has length $a-b=d$. The three segments of length $d$ form the sides of the equilateral hole $Z_0Z_1Z_2$. Rotation through $120^\circ$ about the center of the original triangle permutes these vertices, so the two triangles have the same centroid.

For a direct coverage check, traverse the three quadrilaterals and the central triangle counterclockwise. Along the ray from $P_i$ the two quadrilateral boundaries leave the directed segment from $Z_{i+1}$ to $Z_i$ after cancellation. The central triangle cancels precisely this segment. What remains is one traversal of the original triangle. Taking winding numbers at any point off the edges gives multiplicity one inside and zero outside. The closed pieces thus cover exactly the triangle, with no interior overlap.

The other choice replaces $x$ by $y$ and $a$ by $b$ in the definitions of $P_i$ and $Z_i$, interchanging the two arm lengths and the two perpendicular lengths. Equivalently, reflect the entire arrangement in any altitude. We call either arrangement a *ring*. For a side running from $(0,0)$ to $(6,0)$ with the triangle above it, the unique nearest vertex of the hole is $(x,b)$ in one choice and $(y,b)$ in the other. Thus the hole itself distinguishes the choices.

**Clearance.** The distances of $Z_i$ to the three supporting lines of the large triangle are $a,b,3r-a-b=r$ in some order. Indeed, two distances follow from the perpendiculars and the three signed distances sum to the altitude $3r$, by adding the three triangles with apex $Z_i$ and bases on the three sides. All are positive. Each inward signed distance is affine, so throughout the closed small triangle all three are at least $b$. Every point outside the open large triangle is therefore at least $b$ from the small hole. As a check,

$$
\frac{rd^2}{4}=12r-18,\qquad 3K+\frac{rd^2}{4}=9r.
$$

## 4. Two ways to use nine tiles

Use coordinates $(u,v)$, with $0\le v\le6$ and $0\le u\le W$. Start with the given left cap. Each transformation below applies to **all** its vertices, including the division points. The remaining two triangles will each contribute one filler, since inserting a ring replaces a large triangular opening by a smaller one.

![Nine congruent quadrilaterals in each of two rectangles. A reflection leaves a small triangle on the wall and a half-turn leaves a large one.](../../Figures/triangular-holes-nine.svg)

*Figure 1.* Both frames have height six and use the same scale. The dashed interval is the side of the filler on the wall. Its length changes from $2b$ to $6$ when the right cap is turned instead of reflected.

### Width $4r$

Set $W=2(a+b)=4r$. Reflect the cap by $(u,v)\mapsto(W-u,v)$. Both copies of $T$ coincide. Between the caps the two triangles are

$$
\begin{aligned}
&(a,0),\ (W-a,0),\ T,\\
&(b,6),\ (W-b,6),\ T.
\end{aligned}
$$

The lower base has length $2b$ and its altitude is $rb$. The upper base has length $2a=6$ and its altitude is $ra$. Their sloping sides are just the sides of the caps. Leave the lower triangle as a filler and put a ring into the upper one. The reflection in the vertical midline exchanges the two choices for the ring. We obtain nine tiles with one filler of side $2b$ on the bottom wall and one interior filler of side $d$.

### Width $6+2r$

Set $W=3a+b=6+2r$. This time use the half-turn $(u,v)\mapsto(W-u,6-v)$ for the right cap. Denote images by primes. The openings are

$$
\begin{aligned}
\Delta_0&=\operatorname{conv}\{(3,0),(9,0),(6,3r)\},\\
\Delta_1&=\operatorname{conv}\{(b,6),(6+b,6),(3+b,rb)\}.
\end{aligned}
$$

Both are equilateral of side six. To check the fit, $P,T,T',P'$ occur in this order on a line of slope $r$. The lower triangle uses $PT'$ and the upper one uses $TP'$. They lie on opposite sides of this line and meet along $TT'$. Their other sloping sides are $T'Q'$ and $TQ$, respectively. The bottom and top boundaries are now complete.

Leave $\Delta_0$ as a filler and put a ring in $\Delta_1$. This again gives three tiles in each cap and three in the ring. The area check is

$$
9K+9r+(12r-18)=6(6+2r).
$$

The large filler touches the bottom wall with gaps of lengths $3$ and $b$ at its ends. These unequal distances rule out any nonidentity symmetry of the frame that could preserve the filler. The two ring choices therefore give two different tilings up to similarity. Together with the narrower rectangle we have three examples with two equilateral fillers. Their construction requires no search.

## 5. Moving the large triangle off the wall

![Twenty-one tiles around four separated triangular holes, with the labelled end cap and ring shown separately.](../../Figures/triangular-holes-21.svg)

*Figure 2.* The dashed line is now a seam. The large hole lies above it. Below it a third ring closes the facing opening. Panels B and C show the two arrangements of three congruent tiles from Section 3.

Use the wider rectangle. Retain $W=6+2r$ and take the frame to be $[0,W]\times[-6,6]$. The following instructions specify every tile by its vertices.

1. Place the two caps and the two empty triangles of the wide rectangle above the line $v=0$. Obtain the lower row by $(u,v)\mapsto(u,-v)$.
2. In either row independently, optionally replace every point $(u,v)$ by $(W-u,v)$. Each row still fills its own width. No matching of subdivision points on the common line is required.
3. Put rings in the two triangles with bases on $v=6$ and $v=-6$. Of the two triangles with bases on $v=0$, put a ring in exactly one. The other is the large hole. Choose either orientation of each ring independently. For the coordinate formula in Section 3, order the three vertices counterclockwise after the reflections.

There are four caps and three rings, hence $4\cdot3+3\cdot3=21$ tiles. Equivalently, start with two nine-tile rows and add one ring on the seam. All interiors in different rows are disjoint. The total area is

$$
21(6-r)+9r+3(12r-18)=12(6+2r).
$$

Each small hole is protected by the clearance calculation in Section 3. Every other hole and the frame boundary are outside its open parent triangle. The base of the large hole is either $[3,9]\times\{0\}$ or $[b,6+b]\times\{0\}$. Its least distance to a vertical wall is $b$, attained at one base endpoint, and its distance to either horizontal wall is at least $6-3r>b$. This proves strict separation, including at the common line of the two rows, and proves that the stated minimum distance is exact.

### Counting the drawings

There are two choices of reflection in each row, two choices for which side of the seam contains the large hole and two choices of orientation for each of three rings. Thus the recipe has $2^6=64$ settings in this fixed frame.

The holes recover all six choices. The large hole identifies its side of the seam. In each row the hole nearest the outside horizontal wall has centroid at height $6-r$ or $-(6-r)$, with horizontal coordinate $3+b$ or $6$. This determines the reflection of that row. The two caps and both parent triangles in each row are now known. At any chosen side of a parent triangle the position of the nearest small vertex determines the orientation of its ring.

The non-square frame has four symmetries and the recipe is closed under all four. The large centroid has coordinates $(6,\pm r)$ or $(3+b,\pm r)$, off both axes of symmetry. No nonidentity symmetry can fix it. Hence the 64 drawings give precisely $64/4=16$ similarity classes **in this family**. This proves existence of sixteen classes without any assumption about other possible tilings.

The [exact construction checks](../../Code/Constructive-Tilings/README.md) generate both widths in Figure 1 and all 64 settings of Figure 2. They verify congruence, coverage, clearance and the action of the four frame symmetries in $\mathbb Q(\sqrt3)$.

## 6. More rows and a lower bound for this method

Stack $k\ge2$ wide rows, all in the orientation of Section 4. First put rings in both openings of each row. At $e$ distinct internal seams, remove the ring immediately above the seam whose base lies on that seam. This replaces one small hole by one large hole. The large holes are separated vertically by at least $6-3r$ and the small holes retain their clearance $b$. Thus

$$
0\le e\le k-1,\qquad N=12k-3e,\qquad h=2k.
$$

Taking $e=1$ proves the assertion about every even $h\ge4$.

Within this rule of assembly the bound on $e$ is forced even if the rows can be reflected separately and either side of a seam can be chosen. Indeed, both openings at the two outside walls must receive rings. Along any internal seam the two possible intervals for the base are $[3,9]$ and $[b,6+b]$. They overlap in positive length. Leaving both facing openings empty would make the two closed holes touch. Consequently at most one ring can be omitted per seam and

$$
N\ge12k-3(k-1)=9k+3.
$$

A single row with strict holes has twelve tiles. For two rows the first odd possibility is twenty-one, attained exactly by the choices in Section 5. For three or more rows the bound is at least thirty. This is a lower bound for stacks of the specified caps and rings. It leaves open the possibility of other assemblies.

### Why a tile cannot simply be enlarged and subdivided

There is a further obstruction for this particular quadrilateral. No larger similar copy of it can be tiled by congruent copies of the original. This fact concerns the tile itself, independently of any holes.

Let $\lambda>1$ be the enlargement factor. By area, $\lambda^2$ is an integer. Along each boundary side of the enlarged convex copy we have a sum of whole tile edges, since a supporting line cuts a convex polygon in a face. In particular $3\lambda$ is a sum of lengths from $a,b,x,y$. Thus $\lambda\in\mathbb Q(r)$. On squaring $u+vr$ with $u,v$ rational we get $2uv=0$ from the coefficient of $r$. It follows that $\lambda=k$ or $\lambda=kr$ for some positive integer $k$. In the second case the square of the reduced denominator of $v$ divides $3$, so it must be one.

On the additive group $\mathbb Q(r)$ consider the map $u+vr\mapsto u+4v$. Its values on $a,b,x,y$ are respectively $3,5,0,6$. Yet $krb=k(6-3r)$ has image $-6k$. Thus $\lambda=kr$ is impossible along the side of length $\lambda b$.

For $\lambda=k$ use $u+vr\mapsto2u+3v$, with values $6,0,5,7$. Only edges of length $b$ can occur on the enlarged side of length $kb$. Start at the right-angled end of that side. Each $b$-edge has one $90^\circ$ and one $120^\circ$ endpoint, so the first edge must start with the right angle. At the first join we would need at least $120^\circ+90^\circ$ in a half-plane. This excludes every $k\ge2$.

## 7. Two equal strict holes with six tiles

For comparison, drop the oddness condition and take a rectangle $[0,4]\times[0,2r]$. Choose any $0<g<1$ and put $t=(1-g)/r$. Use the following coordinates.

$$
\begin{aligned}
L&=(0,0),& M&=(2,0),& R&=(4,0),\\
P&=(0,r),& Q&=(4,r),& A&=(2,t),\\
B&=(2-g/2,t+rg/2),& C&=(2+g/2,t+rg/2),\\
X&=(5/2,r/2),& Y&=(3/2,3r/2).
\end{aligned}
$$

Keep $ABC$ as a hole and place the pentagons $PLMAB$, $QRMAC$ and $PYXCB$. Add the images of all four pieces under the half-turn $(u,v)\mapsto(4-u,2r-v)$.

The triangle is equilateral of side $g$. The segments $PB$ and $CQ$ make angles $-30^\circ$ and $30^\circ$ with the positive horizontal direction. They both have length $r+t$. Also $X$ is on $CQ$ with $CX=t$ and $Y$ is its half-turn image. Hence $PY$ is the image of $QX$ and has length $r$. The segment $YX$ has vector $(1,-r)$ of length two. These data give the same list of angles and following edge lengths for all three pentagons in the orders displayed,

$$
(60^\circ,90^\circ,90^\circ,150^\circ,150^\circ),\qquad (r,2,t,g,r+t).
$$

The first two pentagons and the hole fill the part below the broken line $PBCQ$. Their images fill the part above its half-turn image. The segment $XY$ divides the intervening region into the third pentagon and its image. The highest point of the lower hole is at height $t+rg/2=(2+g)/(2r)<r$. Its lowest point has height $t>0$. Both holes are therefore strict. The ratio of a hole side to the tile edge between the two right angles is $g/2$, distinguishing the different values of $g$ up to similarity.

## 8. Restrictions that do not require a search

### Counting contacts for strict holes

Restore the triangular faces. Use a graph with one vertex per tile and join two tiles when they have a contact of positive length. Draw each edge by joining interior points of the two tiles to the midpoint of the contact. This gives a simple plane graph. It is connected, since a path through the interior of the punctured rectangle can be perturbed to avoid the finitely many junctions and cross edges transversely.

Each strict hole requires at least three different neighbors on its sides. Indeed, a convex tile intersects a closed triangular face in at most one segment or point. Following the contact graph around the hole gives a bounded face. To see this, first include the triangular face as a graph vertex. Deleting it merges the sectors at successive junctions around its boundary. A tile with a segment of contact occurs once after the two ends of that segment are combined. A tile meeting only a vertex of the triangle still occurs in the walk around the hole. No tile can occur twice, by convexity. Distinct strict holes give different faces since the sectors at a junction can involve at most one of them. The outside walk, in contrast, may repeat a tile or traverse a bridge twice.

With $E$ edges the graph thus has $f=E-N+1$ bounded faces and

$$
h\le f\le 2N-5,
$$

by the planar edge bound. In particular $N\ge3$. A useful bound on the number $s$ of sides of the target comes from putting back the hole vertices and adjoining one vertex for each wall. Connect consecutive walls, join each wall to the tiles touching it in positive length, and add an exterior vertex adjacent to all four walls. This is a simple graph on the sphere with $N+h+5$ vertices. Each tile has degree at least $s$, each hole has degree at least three, the wall vertices each have degree at least four and the exterior vertex has degree four. Thus

$$
Ns+3h+20\le6(N+h+5)-12,\qquad Ns\le6N+3f-2.
$$

In particular for $N\le7$ only $3\le s\le9$ need be considered.

### A sharper count for the angles of our quadrilateral

For any quadrilateral with angles $60^\circ,90^\circ,120^\circ,90^\circ$ in order, every frame corner belongs to a single right angle. Every tile edge has one right and one nonright endpoint. Each wall is covered by complete edges. At a join on the wall, the angles can only be two right angles, $60^\circ+120^\circ$, or three $60^\circ$ angles. This includes a tile that merely touches the wall at a vertex. Thus the two wall edges at a join have either two right endpoints or two nonright endpoints there. Starting and ending at a right endpoint forces each wall to have an even number of edges.

Write $2P$ for their total over the four walls. There are $P$ joins of the nonright kind, each consuming $180^\circ$ of nonright angles. At each of the $3h$ hole vertices the available tile angles sum to $300^\circ$. Straight and right angles contribute a multiple of $90^\circ$. The nonright angles contribute a multiple of $60^\circ$, necessarily at least $120^\circ$. Since the total nonright contribution per tile is $180^\circ$, we get

$$
N\ge P+2h\ge4+2h.
$$

This works for any side lengths with the indicated cyclic angle order. It does not require that the tiles be grouped in threes.

## 9. What the small-count searches cover

The following are **reported search results**. The tables describe the cases tested and the last geometric checks. They do not supply certificates of the exhaustive steps. The explicit constructions, the count of sixteen classes within the family and the lower bounds proved above are independent of these searches. No unrestricted minimum or uniqueness assertion will be inferred here from the tabulations.

### Exactly two fillers, contacts permitted

For odd $N\le7$, a separate calculation allowed both equilateral fillers to touch the frame or one another, with no other fillers. Its reported conclusion is exclusion for all these counts. This is the smaller-count test relevant to the nine-tile examples. It is different from testing an arbitrary number of strict holes.

For a target with $s$ corners, a junction record counts the occurrences of each corner position, the triangular corners and the frame corners. Summed over the drawing the required counts are $(N,\ldots,N,6,4)$. Equal angles in different positions keep different labels. Starting at a frame corner, a search can list the sectors in cyclic order, including straight angles where an edge continues through a junction. At the far end of an elementary segment at least one whole edge ends. One then knows its next corner label. Both readings of every tile boundary must be tried. Once all segments are paired, the actual angle equations and the lengths on both sides of each straight seam must hold.

Of 14,833 reported complete records, 13,521 forced a nonzero nonnegative combination of positive lengths to vanish. The reported triangular cases left over violated the triangle inequality or the correspondence between angles and opposite sides. The remaining quadrilateral cases illustrate why angles alone do not suffice.

* In 72 five-tile records the angles at $A,B$ of a cyclically labelled quadrilateral $ABCD$ are both $30^\circ$ and $AB=BC=DA$. The rays $AD$ and $BC$ meet at distance $AB/r$ from both $A$ and $B$, before either edge can end.
* In 272 seven-tile records both pairs of opposite sides are equal but the opposite angles differ. A convex quadrilateral with the first property is a parallelogram.
* In 40 seven-tile records the angles are $60^\circ,90^\circ,120^\circ,90^\circ$ with at least three equal sides. The two right triangles on the common diagonal have the same hypotenuse. By Pythagoras the fourth side is equal to the other three. Again the opposite angles would have to agree.

### Arbitrarily many strict holes, through seven tiles

Here the initial objects are the plane graphs of Section 8 with choices of wall contacts, hole faces and corner positions. Reinstating the frame and holes must restore all sectors, including point contacts and straight angles. A useful test for each resulting record takes **whole edges** as vertices and joins two when they overlap in positive length on opposite sides of a seam. Split a straight seam whenever both sides change edges at once. In each component a sweep starts with two edges in contact, and each subsequent overlap introduces one new whole edge. The component is a tree. The entire remaining length of a leaf must go to its unique remaining contact. Subtract it at the neighbor and delete the leaf. Each contact must receive positive length and the last balance must vanish.

The first column after $N$ counts initial records after preliminary tests. Later columns count labellings, which can include symmetric repetitions.

| $N$ | Initial records | Angle test | Whole seams | Positive segments |
|---:|---:|---:|---:|---:|
| 3 | 6 | 0 | 0 | 0 |
| 4 | 274 | 24 | 4 | 0 |
| 5 | 10,290 | 202 | 0 | 0 |
| 6 | 628,877 | 2,519 | 24 | 14 |
| 7 | 42,047,178 | 30,939 | 0 | 0 |

The fourteen remaining labellings at six tiles reduce to the following data. Variables in this table are local, with $g$ denoting the side of a hole. In the two-hole rows the two lengths agree by the reported seam equations. Angles are in degrees and each length follows the corresponding angle.

| Multiplicity | Holes | Angles | Lengths |
|---:|---:|---|---|
| 8 | 1 | $60,90,90,120$ | $c+g/2,2c+g,c,g$ |
| 2 | 2 | $150,15,45,150$ | $c,b,c,g$ |
| 1 | 2 | $120,90,90,90,150$ | $(t-g)/2,(t-g)/2,c,t,g$ |
| 1 | 2 | $150,60,30,150,150$ | $g/2,g,g/2,g/2,g$ |
| 1 | 2 | $150,30,60,150,150$ | $g/2,g,g/2,g,g/2$ |
| 1 | 2 | $150,60,90,90,150$ | $b+t,b,c,t,g$ |

We can verify the last step directly. Start the first edge horizontally to the right and turn left by each exterior angle. In the first row the rise $2c+g$ exceeds the possible descent $g$. The second row has directions $0,165,300,330$ degrees. Projecting onto the direction $75^\circ$ gives

$$
c(\cos75^\circ+\cos225^\circ)+g\cos255^\circ<0.
$$

In the third row the vertical component is $(t-g)/2-t-rg/2<0$. In the fourth and fifth rows the horizontal components are $(1/4+r/2)g$ and $(1-r/4)g$, both positive. The last row has directions $0,120,210,300,330$ degrees, so closure requires

$$
b+3t-rc+rg=0,\qquad rb-c-rt-g=0.
$$

Solving gives $b=3t+rg$ and $c=2rt+2g$. Normalize $c=2$. Then $b=r$ and $t=(1-g)/r$, with $0<g<1$. Starting the list at its second angle gives precisely the pentagon of Section 7.

### Larger odd counts with strict holes

The next computation starts from the frame and extends the list of sectors inward. The table gives the reported figures for the quadrilateral and pentagon branches. Each triple records the number of active angle tables, the number of boundary records tried and the number left for a final check. Boundary records measure work and can include repetitions. The nine-tile hexagon branch separately reports $(26,2820,0)$.

| $N$ | Quadrilaterals | Pentagons |
|---:|---:|---:|
| 9 | $(34,200052,40)$ | $(166,146476,0)$ |
| 11 | $(46,77208,26)$ | $(206,134786,0)$ |
| 13 | $(101,1596082,27)$ | $(292,376196,0)$ |
| 15 | $(54,2454400,0)$ | $(318,4922027,0)$ |
| 17 | $(60,934604,288)$ | $(110,1376183,0)$ |
| 19 | $(55,929626,0)$ | $(8,588245,0)$ |

The entries at fifteen and seventeen incorporate replacement runs. An earlier check could carry restrictions on the ordering of side lengths from one cyclic order to the next when some angles were outside the multiples of $15^\circ$. For instance, at fifteen the quadrilateral total uses 30 unaffected tables and 24 from a fresh scan, with $2448681+5719=2454400$ boundary records. Adding the fresh scan to the entire earlier run would retain the faulty branch.

Here are the final contradictions for the quadrilateral records in the table.

* **Nine.** Eight records give angles $15,45,150,150$ degrees and lengths $g,t,g,t$, forcing a parallelogram with unequal opposite angles. Two groups of sixteen have angles $60,90,120,90$ degrees and lengths $(2g,g,g,g)$ or $(g,g,g,2g)$. With directions $0,90,150,240$ degrees, the horizontal sums are $(3-r)g/2$ and $-rg/2$. Neither vanishes.
* **Eleven and thirteen.** All remaining records have four equal sides with the first two angles summing to $60^\circ$. Adjacent angles of a rhombus must be supplementary.
* **Seventeen.** All 288 records give consecutive angles $30^\circ,30^\circ,300^\circ-D,D$. The side ratios are $1:1:1:1$ in 96 records and $1:1:2:1$ in 192. Again the two inclined edges of length $AB$ would cross after only $AB/r$.

The special reductions for triangles, for higher numbers of sides and for families whose angles still have free parameters would also be needed for a proof covering all convex targets. The table alone does not establish that coverage.

### The fixed quadrilateral at twenty-one

One further search fixed precisely the tile in Section 3 and allowed varying rectangular frames and varying sizes and numbers of strict holes. It reported no smaller odd count. At twenty-one the figures were 3,997 frame parameter records, 1,462 passing an area test, 1,129,496 search nodes and 64 drawings. The first three numbers concern the exhaustive search. The last number can also be obtained for the displayed construction by the six independent choices in Section 5. Agreement of the counts is a useful check, but it cannot by itself rule out a missed arrangement or a different prototile.

For the change to the rotational hypothesis of the main theorem, existence suffices. Even when all the equilateral fillers are isolated from one another and from the walls, the twenty-one congruent targets have odd total area in units of one tile and none is a rectangle.
