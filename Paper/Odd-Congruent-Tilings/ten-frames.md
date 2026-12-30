# A finite test at every exceptional order

[Contents](README.md) · [Orders through forty](ten-tiles.md) · [Three rotations by hand](ten-rotation.md) · [Equal arms by hand](ten-arms.md) · [Verification programs](../../Code/Ten-Tiles/README.md)

Fix a positive integer $N$. A frame is a rectangle or an oblique parallelogram. The copies are congruent, possibly reflected, and may meet along partial sides. A wall is an entire frame side. Let $X,Y$ be adjacent wall lengths.

The [small constructions](oblique-frames.md#four-copies-or-six) work at every multiple of six for $T$, and every multiple of four for $U$. Call all other orders for the respective family *exceptional*. The issue is that the problems at a single order still start with a continuum of shapes and a continuum of frames.

**Proposition.** At any exceptional order for either family, the normalized parameters and the wall lengths must belong to one common real field of degree at most two over $\mathbb Q$. A finite list of integer polynomials of degree at most four gives every possible choice. For each surviving choice, a finite search in exact coordinates decides existence.

Here a field is chosen separately for each candidate. There is no uniform bound on its discriminant in the argument. The proof in this chapter does not assume a bound on $N$, the general classification of prototiles, or any pairing of tiles across internal edges.

## 1. A deformation lemma for contacts along partial sides

We will use two one-parameter families with side lengths in the rational span of $1,a,b$. Take a tiling at a parameter for which these three numbers are linearly independent over $\mathbb Q$. Suppose that on varying the parameter a little,

* every sum of tile angles at an interior vertex stays $2\pi$, counting a straight passage as $\pi$,
* ordinary wall junctions stay straight and the four frame corners retain the two pairs of opposite equal angles, adjacent angles supplementary.

Allow the frame angles themselves to vary. Then the **area equation is an identity on an interval**, with each wall length calculated by adding the same list of whole tile edges as in the original tiling.

To prove this, subdivide the boundaries at all contacts. Along an interior straight seam read the two lists of whole tile edges in the same direction. Start and stop where both lists have endpoints simultaneously. Such runs suffice. If an edge passes straight through a vertex on one side, the tiles on the other side must continue along its supporting line, so the lists continue together until they both end. There are finitely many edges. A wall has just one list, all its edges whole by convexity and support.

The equality of two run lengths, every coincidence of partial sums and the equality of opposite wall lengths are rational linear relations on $1,a,b$. They hold identically by independence, since the coefficients attached to edge types are fixed. All strict comparisons between partial sums persist on a small common interval. This gives the same subdivisions of the same abstract disk by the varied Euclidean tiles. In particular all paired subsegments have the same length, even at a T-junction that moves along a longer side.

For clarity about development in the plane, triangulate each varied tile from an interior point to all its subdivided boundary segments. Place a first triangle, then unfold across paired segments, preserving the orientation of the disk. The product of the placement changes around each interior vertex is the identity. It fixes that vertex and the angles make one full turn. These circuits generate closed walks up to conjugacy and cancellation in the dual graph. Indeed the dual cells about interior vertices fill the interior of the disk up to a boundary collar. Thus every triangle has a well-defined placement. The boundary chains are straight and form the indicated parallelogram. Add the signed areas of the triangles. Internal directed segments cancel in the area formula, while every triangle has positive orientation. This proves the assertion without having to assume that the varied development is injective.

## 2. Three rotations

Use the [coordinates and angle notation](ten-rotation.md#1-angles-and-frame-types)

$$
A=(0,0),\quad B=(a,0),\quad C=(1/3,1/3),\quad D=(0,d)
$$

in the unit $60^\circ$ basis. By reflection $0<a\le1/2$ and $a\ne1/3$. Write

$$
d=1-a,\quad b^2=a^2-a+1/3,\quad b>0,\quad P=a+b,\quad Q=d+b.
$$

Suppose $6\nmid N$. The [angle and wall arguments](ten-rotation.md#2-why-the-other-frame-angle-fails) apply to any order. They exclude the midpoint $a=1/2$, force the frame angle $60^\circ$ and give

$$
XY=N/6,\qquad X=n+iP+jQ,\qquad Y=m+IP+JQ. \tag{1}
$$

Here all six coefficients are nonnegative integers, and $X$ contains $2h$ whole edges where $h=n+i+j$. The number of edges of lengths $a,b,d$ on this wall is $(h-j,i+j,h-i)$. Similarly $Y$ has $2k$ edges where $k=m+I+J$. In particular, if $b\notin\mathbb Q(a)$, the coefficient of $b$ in the product must vanish. The two constant parts $n+ia+jd$ and $m+Ia+Jd$ are positive, so $i+j=I+J=0$, giving $6\mid N$. This already rules out that field case.

### The angle of one hundred degrees

Let $\beta$ be the angle at $B$. The straight-group count in the [angle argument](ten-rotation.md#1-angles-and-frame-types) gives equal numbers of $B,D$ at **all** interior vertices except possibly when $\beta=100^\circ$. We dispose of that exception algebraically. Put $\eta=180^\circ-\beta=80^\circ$. Substitution of

$$
\tan\eta=\frac1{\sqrt3(1-2a)},\qquad \tan(3\eta)=\sqrt3
$$

into the triple-angle formula gives $9a^3-9a^2+1=0$. This cubic has no rational root. Squaring and reducing by it gives $b=2a-3a^2$, with the sign fixed by positivity. Thus $1,P,Q$ form a basis over $\mathbb Q$ and direct reduction gives

$$
P^2=\frac{1-P+Q}{2},\qquad PQ=\frac{3P+3Q-1}{6},\qquad
Q^2=\frac{1+P+3Q}{6}.
$$

The coefficient of $Q$ in $XY$ is

$$
nJ+jm+\tfrac12(i+j)(I+J).
$$

Its vanishing forces one wall length to be integral, and then the other is rational. By the basis property it too is integral. Again $6\mid N$.

### The degree bound and the parameter

At every other angle the balance of $B,D$ preserves each angle sum in §1. The frame corners use only $A,C$, whose sizes stay fixed. Suppose $1,a,b$ were independent. Equation (1) would hold on an interval. Introduce the parameter

$$
z=12(P-1/2),\qquad P=\frac12+\frac z{12},\qquad Q=\frac12+\frac1z.
$$

These formulas use $(P-1/2)(Q-1/2)=1/12$. The function $P$ is strictly increasing, so $z$ varies on an interval. Each wall length is a Laurent polynomial in $z$ with a positive constant term and all coefficients nonnegative. Their product cannot be constant unless both have only constant terms. That gives $6\mid N$ once more.

We conclude that $1,a,b$ are dependent. If $a$ is rational the formula for $b^2$ suffices. Otherwise $b$ is rational affine in $a$ and substitution in $b^2=a^2-a+1/3$ gives a nonzero polynomial of degree at most two, since the right side is no square of a linear polynomial. The degree bound follows for $a,b,z,X,Y$ together.

For the computation the inverse formulas and the wall numerator are

$$
a=\frac{12+z}{24}-\frac1{2z},\quad b=\frac z{24}+\frac1{2z},\quad
12zX=12j+(12h-6i-6j)z+iz^2. \tag{2}
$$

Take $0<z<4$ and retain precisely the allowed $0<a<1/2$, $a\ne1/3$. The initial bound follows from $1/\sqrt3<P<(3+\sqrt3)/6$.

## 3. Equal arms

Use $a=v>1$, $b=u<1$, with $a^2+b^2=2$ and $b>0$ in the notation of the [classification](oblique-frames.md#the-classification). In this section $a,b$ refer to the unequal arms of $U$. Put

$$
L=a+b,\qquad c=(a-b)/2,\qquad s=L/2.
$$

The Cartesian vertices are

$$
A=(0,0),\quad R=(a,0),\quad B=(a,b),\quad S=(c,s).
$$

The sides in order have lengths $a,b,1,1$, the area is $L^2/4$, and the angles are $\alpha,90^\circ,180^\circ-\alpha,90^\circ$, where $\cos\alpha=c$, $\sin\alpha=s$ and $45^\circ<\alpha<90^\circ$.

### The angles and a wall formula

Use straight and full groups as in the [three-rotation count](ten-rotation.md#1-angles-and-frame-types), including the two pairs of adjacent supplementary frame corners. Write $\beta=180^\circ-\alpha$. If any group has $j>0$ more $B$ than $A$, then $j\beta$ is a multiple of $90^\circ$. We have $j\le3$ and $90^\circ<\beta<135^\circ$, giving just $j=3,\ \beta=120^\circ$. Therefore for $\alpha\ne60^\circ$ the equality of the total counts forces equal counts of $A,B$ in every group. Every straight group consists of $AB$ or two rights. Each frame corner is single, and the frame is either a rectangle or has smaller angle $\alpha$.

Each edge joins a right to a nonright angle. On a wall the two angles at every junction belong to the same class, and the wall endpoints are of the same class too. Hence there are $2h$ edges for some $h\ge1$. There are $2h$ nonright ends among them, with exactly $h$ of each type $A,B$, since the nonright pairs are complementary. Each $A$ end supplies an edge $a$ or $1$, and each $B$ end supplies $b$ or $1$. In particular

$$
X=ia+jb+2h-i-j,\qquad 0\le i,j\le h. \tag{3}
$$

This is only a count of endpoints. It is valid even if the two unit edges of a tile participate in different internal seams. Use capitals $I,J$ and $k$ in place of $i,j,h$ for $Y$. The area equation is

$$
2XY=NL\quad\text{in an oblique frame},\qquad
4XY=NL^2\quad\text{in a rectangle}. \tag{4}
$$

### The angle of sixty degrees

Here $a=(\sqrt3+1)/2$ and $b=(\sqrt3-1)/2$. The straight words are $AB$, two rights, and $AAA$. The frame possibilities remain the same, allowing the obtuse corner to split into two acute angles. The wall still has an even edge count by the class argument. Among its nonright ends there are at least as many $A$ as $B$, since a triple gives two $A$ ends on the wall and an oblique wall has one acute frame endpoint. If the counts of $a,b,1$ are $i,j,w$, then $w+i\ge j$ and

$$
X=H+K\sqrt3,\qquad 2H=2w+i-j\ge w,\qquad 2K=i+j\ge0.
$$

Thus $K=0$ means a wall of length $2m$ made of unit edges, and $H=0$ means a wall of length $n\sqrt3$ with $w=0$ and $i=j=n$. In a rectangle $XY=3N/4$ is rational, so both walls must be pure of the same kind. Either $3N=16mm'$ or $N=4nn'$. In an oblique frame $XY=N\sqrt3/2$ has zero rational part, so one wall of each kind occurs, giving $N=4mn$. In all cases $4\mid N$.

### Necessity of a quadratic field at an exceptional order

Now $\alpha\ne60^\circ$. If $1,a,b$ are independent, the balance of the angle groups just proved gives the deformation of §1. In particular (4) holds along an open arc of $a^2+b^2=2$. For a polynomial of degree at most two, vanishing along such an arc implies divisibility by $a^2+b^2-2$. For example, reduce modulo the circle equation to $f(b)+ag(b)$. Squaring gives $f(b)^2=(2-b^2)g(b)^2$ identically. The simple root at $b=\sqrt2$ rules this out unless $f=g=0$.

Write $X=ia+jb+w$, $Y=Ia+Jb+W$ as in (3). For an oblique frame reduce $2XY-NL$ by $b^2=2-a^2$. The constant term, the $a^2$ term and the $ab$ term give

$$
wW+2jJ=0,\qquad iI=jJ,\qquad iJ+jI=0.
$$

All summands are nonnegative. One wall consists of unit edges and the other contains none. Take $X=2h$. The linear terms give $I=J$ and $N=4hI$. In a rectangle the linear terms give

$$
wI+iW=wJ+jW=0,
$$

and the nonzero $ab$ coefficient of $NL^2$ requires $iJ+jI>0$. Hence $w=W=0$. Each wall has equal counts of the two remaining lengths by (3), so $X=hL$, $Y=kL$ and $N=4hk$.

Consequently $4\nmid N$ forces $1,a,b$ dependent. Intersecting a rational line with the circle gives the common degree bound. A convenient parameter and inverse are

$$
z=\frac{a-b}{2+a+b},\qquad
a=\frac{1+2z-z^2}{1+z^2},\qquad b=\frac{1-2z-z^2}{1+z^2}.
$$

Thus $0<z<1$ and we keep $0<b<1<a$ with $a-b\ne1$. Formula (3) becomes

$$
(1+z^2)X=2h+2(i-j)z+(2h-2i-2j)z^2. \tag{5}
$$

## 4. Forming and solving the finite list

For both families, at most $N+4$ whole tile edges lie on the walls in total. For $T$ this was shown in the [edge count](ten-rotation.md#3-counting-complete-edges-on-a-wall). For $U$ the lines of opposite sides meet at the smaller angle $90^\circ-\alpha<45^\circ$, so they cannot lie on two walls of the frame. Two wall edges of one tile must be adjacent and occupy the common corner singly. There are at most four such tiles.

From each pair of opposite walls take one with the smaller edge count. The two chosen walls are adjacent and have the same lengths $X,Y$ as before. Their half-counts satisfy

$$
h,k\ge1,\qquad h+k\le\left\lfloor\frac{N+4}4\right\rfloor. \tag{6}
$$

Generate unordered pairs of wall descriptions satisfying (6), using $0\le i,j,\ i+j\le h$ in (2) and $0\le i,j\le h$ in (5). Multiply the two quadratic numerators and subtract the indicated target.

| Family and frame | Wall numerator | Target |
| --- | --- | --- |
| Three rotations, $60^\circ$ | (2) | $24Nz^2$ |
| Equal arms, oblique | (5) | $N(1-z^4)$ |
| Equal arms, rectangular | (5) | $N(1-z^2)^2$ |

Each resulting polynomial is nonzero at the level of formal polynomials. An identity would give exactly the constant-product or circle identity already seen to force divisibility. Retain the real roots of degree at most two passing the shape tests of §§2–3. Recover $X,Y$ from their actual lists of lengths and check the area equation again. Sort $X,Y$ by size since a reflection interchanges them. Merge repeated copies of the same frame for the same parameter and the same type of frame. This proves the finite parameter assertion.

### Recovering the low-degree factors

The [arithmetic program](../../Code/Ten-Tiles/exact.py) uses only integer operations. Strip off zero roots and work with a primitive polynomial having positive leading coefficient. Test the rational root candidates by exact multiplication after trial division, and recurse on a successful quotient. A cubic without a rational root has no root of degree at most two.

For a quartic with no rational root, any factorization over $\mathbb Q$ is, by Gauss's lemma, of the form

$$
\sum_{i=0}^4 c_i z^i=(v+uz+wz^2)(r+sz+tz^2)
$$

with integer coefficients and $w,t>0$. Try all signed divisors $v$ of $c_0$ and all positive divisors $w$ of $c_4$. These give $r,t$. The system $ru+vs=c_1,\ tu+ws=c_3$ usually determines $u,s$. In the singular case the middle coefficient gives

$$
r u^2-c_1 u+v(c_2-vt-wr)=0.
$$

Try its integral roots and recover $s$ from the first linear equation. In either case check the full product. Remaining linear or quadratic factors are solved directly. A real number in one search has the canonical form $(p+q\sqrt D)/r$ with coprime integers, $r>0$, and squarefree $D>1$ for $q\ne0$. Signs reduce to comparisons of integers by squaring opposing terms. No tolerance enters a root, a length comparison, or a geometric predicate.

## 5. Completing a fixed frame

The last step is a geometric decision procedure for each frame, implemented in [corners.py](../../Code/Ten-Tiles/corners.py). It generates placements as needed, without a finite orientation group or a prescribed vertex lattice.

### Exact placement

Use the unit basis $1,\omega$ in the complex plane, with $\omega=e^{i\theta}$ for the frame angle $\theta\le\pi/2$. Coordinates in this basis identify the frame with $[0,X]\times[0,Y]$. Use **Euclidean** multiplication and conjugation by the rules

$$
\omega^2=2\cos\theta\,\omega-1,\qquad \bar\omega=2\cos\theta-\omega.
$$

The doubled cosine is $1$ for $T$, $a-b$ for oblique $U$, and zero for rectangular $U$. Both coordinates therefore stay in the parameter field. For oblique $U$, a Cartesian point $(x,y)$ has coordinates $(x-cy/s,y/s)$ in this basis. Every directed area determinant acquires the same positive factor $\sin\theta$ on passing to the Cartesian plane. In particular the signs of turns are the ordinary determinant signs in the chosen coordinates.

Prepare eight oriented templates. Choose one of the four vertices as origin and either incident side as the first side. Rotate its vector $v$ onto the positive real axis by multiplication by $\bar v/|v|$, using the known side length. If the chosen boundary order was negative, conjugate the resulting template so that it is positive. Every incident side in a template has a known unit direction. The implementation checks these directions, strict convexity, alignment of the first side and the area of every template. Moving the origin to a point $p$ and multiplying the template by a unit ray $u$ gives the eight possible placements starting along $u$ with interior on its left.

### Where to place the next tile

Orient the frame counterclockwise and the placed tile boundaries clockwise. The free region is on the left after cancellation. At each frame or tile vertex record outgoing unit rays and reversed incoming unit rays. If another edge goes straight through this point, include its two rays as well. Cancel any ray occurring in both lists. Equal rays in one list require no multiplicity. Two distinct placed tiles on the same side of a common open segment would overlap in their interiors, and a tile along a wall has orientation opposite to that wall.

For an uncanceled outgoing ray, the next reversed incoming ray counterclockwise bounds a sector of the free region. One way to see this is to intersect the picture with a sufficiently small circle about the vertex. The remaining rays mark precisely the changes between free arcs and occupied or exterior arcs. Keep only sectors strictly between zero and $\pi$. Their terminal ray is the first reversed incoming ray with positive determinant from the initial ray, if such a ray exists. These candidates all lie in an open semicircle, so determinant comparisons alone order them.

At any incomplete stage there is such a sector. The positive residual area contains an open polygonal region. Minimize a generic linear functional on the closure of all open free components. The supporting line meets this closure at a unique vertex, and the incident free sectors there have size strictly below $\pi$, since no incident segment is parallel to the supporting line. All such vertices occur in the lists. An interior crossing of two sides without an endpoint there would contradict disjoint interiors or containment in the frame. Failure to find a sector before $N$ placements is treated as a program error.

In any completion, the first tile of the sector must have a genuine vertex at its apex and an edge along its initial ray. Finiteness gives a tile along a small open part of that ray, and an edge passing straight through the apex would need at least $\pi$ of free angle. Thus one of the eight templates must occur. No requirement is made that the new edge and its neighbor end at the same point.

To restrict this choice, precompute all sums of tile angles strictly below $\pi$. Represent an angle by a unit complex number and add angles by multiplication. Starting from zero angle, add one template angle at a time, retaining a new sum only if its second coordinate is positive. Each attempted sum is strictly below $2\pi$, so this test is exact. The list is finite because the least angle is positive. Record which template could be the last summand of each sum. By commutativity it could equally well be the first. In a completion the angles of the whole free sector must add up this way.

### Testing a placement

Containment needs just the coordinate inequalities at the four vertices. For disjoint interiors of two convex polygons test their supporting lines in both orders. Disjoint interiors are equivalent to having a side of one polygon with the other polygon entirely in its closed outer half-plane. For instance the edges of the convex difference polygon come from edges of one summand or the other, and the origin lies outside its interior precisely when some such supporting inequality is non-strict in the separating direction. A quick bounding-box test can certify strict separation first. Equality on a separating line is allowed.

On such a line the program records vertices in the relative interior of a side of the other tile, checking both directions. The order of collinear points can be read lexicographically. One separating line suffices, since any separator through a point interior to a side must contain the whole side line. The same incidence test against the four walls is immediate from the coordinate bounds. These records supply the through rays used above, including those caused by partial matches.

Test the possible placements at each available sector. An empty list proves the patch impossible. Otherwise choose a sector with a shortest list and recurse over **every** placement in its list. Counting alternatives for a different sector may stop as soon as it reaches the best count already available. A branch that reaches $N$ tiles has the right area and disjoint interiors inside the frame. The tiles are closed and finite in number, so any missing point of the frame would imply positive missing area. This proves both correctness and termination, with at most eight children and depth at most $N$.

## 6. Two optional reductions

The [verification driver](../../Code/Ten-Tiles/verify.py) can turn off both of the following reductions together.

**Positions on the wall.** On each wall of known length, enumerate all representations by (2) or (5) with $2h\le N-2$. This bound follows by reserving two edges for each of the other three walls in the total $N+4$. Include every sum from a submultiset of the edge counts of each representation. A tile vertex on a wall must be an endpoint in the wall subdivision, even when the tile touches the wall only at that point. The interior of a whole wall edge would already have its entire inward half-disk occupied locally. Hence the distance of such a vertex from a wall endpoint is a prefix sum and must lie in the computed set. Opposite walls need not use the same representation.

**Reuse of failed states.** Record the number of placed tiles and the uncanceled oriented boundary rays at their positions. Omit positions with no rays, and those with just one outgoing and one opposite reversed incoming ray. This determines the free region up to its boundary. Indeed along any supporting line the signed multiplicity of boundary segments starts at zero outside a bounded interval. Its changes are read from the rays at the recorded points. The omitted points entail no change. Thus the oriented boundary chains coincide up to subdivision, so their winding numbers, which are the free-region indicators away from the chains, agree. The same future tiles fit either patch since containment and disjointness of interiors do not depend on extra subdivisions. Only a state already proved to admit no completion is reused.

Together §§1–6 prove the proposition. The finite search has a fixed input order. A bound on which orders must be searched to settle an unrestricted spectrum would require a further argument.
