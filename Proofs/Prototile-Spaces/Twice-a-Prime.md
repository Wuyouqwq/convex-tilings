# Twice a prime and a test at one corner

A strip bisection divides a square into $m$ equal parallel strips and cuts each by a line through its center, with all $2m$ children congruent. The signs of the slopes may vary. A full-edge contact means equality of two maximal closed tile edges, including both endpoints.

**Theorem.** Let $p$ be an odd prime. The shapes at order $2p$ form exactly the single closed arc of halves of a $1\times(1/p)$ strip. For $p\ge5$ every actual tiling is a strip bisection and has a unique pairing into congruent convex parents. At $p=3$ one shape has sixteen extra tilings, two up to square symmetry. They have full-edge perfect matchings but no pairing into convex parents.

Consequently, for $m\ge3$ and a **prescribed** square corner $O$, the following are equivalent.

1. $m$ is prime.
2. In every $2m$-tile congruent convex tiling some tile containing $O$ has a full-edge partner.
3. In every such tiling each tile has a full-edge partner.
4. In every such tiling the full-edge contact graph has a perfect matching.

For $m\ge4$ these conditions also characterize universal existence of convex pairings, even if the parents need not be congruent, and universal uniqueness of a pairing into congruent convex parents.

**Inputs.** We use the [polygon and triangle classification](../../Paper/Odd-Congruent-Tilings/), the [trapezoid dimension lemma](Prime-Dimensions.md), and the [short-seam rules for the Reid tile](../../Paper/Odd-Congruent-Tilings/opposite-angles.md) recalled below. The composite counterexample and the recovery of each strip tiling from its dimensions are independent of the general trapezoid arithmetic.

## Composite orders fail at a single tile

Write $m=in$ with $i\ge n\ge2$. Take $O$ at the lower left and make $i$ rows and $n$ columns of cells. Set

$$
W=1/n,\qquad h=1/i,\qquad d=\sqrt{W^2-h^2},\qquad
a=(W-d)/2,\qquad b=(W+d)/2.
$$

In every cell join bottom coordinate $a$ to top coordinate $b$ measured from the left. When $i=n$ bisect the cell immediately **above** the corner cell horizontally instead. This preserves congruence since the cells are then squares.

The middle two tiles of the first two bottom cells form a rhombus with lower left vertex $A=(a,0)$ and equal-length sides $u=(W,0),v=(d,h)$. Reflect just these two tiles in the diagonal from $A$ to $A+u+v$. The rhombus is unchanged and the seam within it moves.

The unique corner tile has two edges on the frame. Its edge $[A,A+v]$ now faces two different tiles, because the original rhombus bottom was split strictly inside at $x=W$. Its upper edge of length $b$ also faces two tiles when $i>n$, since the subdivision above is at $0<a<b$. When $i=n$ it faces an edge of length $W$ rather than $W/2$. Thus the corner tile is isolated in the full-edge graph. The other $m-2$ cells and the reflected rhombus give exactly $m-1$ disjoint convex pairs. No one-tile change can alter a tiling, since the closure of the uncovered interior determines the last tile.

Convex union implies full-edge contact. A separating line meets the union in a segment approached from either side inside the convex union, so both closed tiles contain that entire segment. Each tile has interior on its own side, making this a whole edge of each. This proves all the composite exclusions. For the shape-only test take any nonaxial central cut crossing the interiors of the two horizontal sides in every cell. The base sum divided by height is $i/n$, strictly between the two strip values $1/m,m$.

## The prime layers

**Rectangles.** Scale the square side to $2p$. The rectangle test leaves $1\times2p$ and $2\times p$. The former span the frame. For the latter every generic horizontal or vertical line gives $2x+py=2p$, hence $y=0$ or $2$. Each line sees a single orientation. Two differently oriented tiles would give contradictory orientations at the intersection of a generic horizontal line through one and a generic vertical line through the other. Thus the rectangles form the parallel grids.

**Triangles.** For coprime legs $u,v$ the [triangle order formulas](../../Paper/Odd-Congruent-Tilings/square-space.md) give $p=uvk^2$ or $p=uv(u^2+v^2)k^2$. The second is impossible by primality and oddness. Take legs $1,p$ and square side $p$. The hypotenuse exceeds the wall. Every wall is one long leg or $p$ short legs. A long leg forces the adjoining wall at its right-angled end to start with a short leg. Take an all-short wall as bottom. Each of the $p$ bottom tiles lies in its unit column and has a vertical leg reaching the top, at least one in the open top wall. A single long leg occupying the top would use the entire inward neighborhood there. Thus the top also has $p$ short legs. The top and bottom tiles exhaust the count, so each column is split along a diagonal.

**Opposite right angles.** The equal-arm family requires $4k^2$ tiles. For the Reid tile the integer square side $s$ satisfies $s^2=7p$, leaving only $p=s=7$. We spell out the wall obstruction. In the scale with side lengths $3,1,\sqrt2,2\sqrt2$ each wall uses only $3,1$. A one-edge from a right to an obtuse corner must be followed by two three-edges. For this local rule one uses the short-seam fact that the long diagonal of a tile standing on its long axial side faces either an equal diagonal with coincident acute ends, or two short diagonals with obtuse outer ends. The following coordinates give the forced steps, with angles listed acute, right, obtuse, right.

| Tile | Acute | Right | Obtuse | Right |
|---|---|---|---|---|
| 1 | $(0,3)$ | $(0,0)$ | $(1,0)$ | $(2,1)$ |
| 2 | $(1,0)$ | $(4,0)$ | $(4,1)$ | $(3,2)$ |
| 3 | $(0,3)$ | $(3,3)$ | $(3,2)$ | $(2,1)$ |
| 4 | $(6,3)$ | $(3,3)$ | $(3,2)$ | $(4,1)$ |
| 5 | $(7,0)$ | $(4,0)$ | $(4,1)$ | $(5,2)$ |

The first two follow from the complementary wall angles. The first short diagonal along tile 2 forces the second, giving tile 3. At $(3,2)$ the remaining sector is $135^\circ$, at $(4,1)$ it is at most a right angle. The short diagonal between them must face one equal edge giving a right angle at $(4,1)$, hence tile 4. A straight passage across the unit side of tile 2 is now impossible, forcing its mirror partner 5. Every length-seven wall contains a unit side, so the sequence $1,3,3$ fills the wall. The right-angled end of the unit side forces a three-edge on the neighboring wall. At a length-seven wall's right-angled end the same rule requires a one-edge, a contradiction.

## Recovering a trapezoid tiling

Normalize the perpendicular leg to one. Let the bases be $a<b$, $W=a+b$, $d=b-a$, the sloping leg $L=\sqrt{1+d^2}$ and the square side $S$. The [dimension lemma](Prime-Dimensions.md) leaves $(W,S)=(p,p)$ or $(1/p,1)$.

First suppose the acute angle is different from $45^\circ$. An imbalance between acute and obtuse occurrences at a vertex implies somewhere an excess of $j$ obtuse angles, $1\le j\le3$. Then $j$ times the acute angle is a multiple of a right angle. Three $150^\circ$ angles cannot fit, leaving only $60^\circ$ here. Each corner has one right angle. Wall junctions are two right angles, one acute and one obtuse, or three acute angles in the $60^\circ$ case. Score wall-edge endpoints by $+1,-1,0$ for acute, obtuse and right. With $v$ three-acute junctions the excess of long over short bases is $2v$, so

$$
S=mW+j+kL+vd
$$

where $m$ is half the number of bases and $j,k$ count perpendicular and sloping legs. A wall without bases must consist entirely of perpendicular legs by starting at the corner.

If $S=W=p$, any wall containing bases has exactly one long and one short base. At each corner one arm is a base and the other a perpendicular leg. The two opposite all-leg walls exhaust the $2p$ tiles. The two tiles at each matching unit height fill one strip, with opposite base lengths at each end, giving half-turn pairs.

If $S=1,W=1/p$, the slope length exceeds the wall and $d<1/p$ excludes $60^\circ$. The walls alternate between a single perpendicular leg and $2p$ bases. On an all-base wall each nonright endpoint joins an acute to an obtuse angle. The two equal sloping edges leave on the same ray with opposite ends, giving a half-turn pair. These $p$ pairs fill the frame.

**The $45^\circ$ exception.** Here $W=S=p$, $a=(p-1)/2,b=(p+1)/2$. Every edge is axial or diagonal. On the rational span of all vertex coordinates together with $1,\sqrt2$, choose a rational-linear functional killing $1$ and fixing $\sqrt2$. Apply it to both coordinates. Collinear subdivision points still telescope for slopes $0,\infty,\pm1$. Summed signed areas cancel internally. The frame and tiles with axial bases collapse, while those with diagonal bases retain their areas because every edge coordinate is a rational multiple of $\sqrt2$. Thus no tile has diagonal bases. Diagonal seams pair equal sloping edges from one end. Oppositely placed angles give a $p\times1$ strip. Equal angles give an L with arms of length $b$ and width one.

The strips, if present, are parallel. Each remaining band of height $h$ and width $p$ contains exactly $h$ L pieces by area. Their horizontal arms have disjoint vertical projection interiors since $2b>p$, so their unit projections fill the band. All vertical arms meet a generic horizontal line in $(h-b,b)$. This line encounters $h$ vertical arms and one horizontal arm, with a single unit overlap. Thus $p=h+b-1$ and $h=b$. Each vertical arm spans the band, so its horizontal arm is at the top or bottom. Hence $h=b\le2$, forcing $p=3$.

A $3\times2$ band is filled by two L pieces with elbows at opposite corners, in two ways. The remaining $3\times1$ strip lies at any of four walls and has two cut directions, giving sixteen tilings. Fixing the strip at the top leaves a reflection exchanging both choices, giving two symmetry classes. For example take the two L cuts from $(0,0)$ to $(1,1)$ and from $(3,2)$ to $(2,1)$. The bottom tile with vertices $(0,0),(2,0),(2,1),(1,1)$ has only a concave L partner on its diagonal. Across either other free edge the union has an angle of at least $135^\circ+90^\circ$. Thus no convex pairing exists, although every diagonal still has a full-edge partner.

## Pairing uniqueness and the labelled graph

For a stack of strips of width $w$ and height $h$, the lowest unprocessed strip either pairs internally or sends both tiles to the next strip. In the second case the two convex unions bisect the double strip. Their separating line contains both old cuts and both strip centers, so both cuts are vertical. Conversely consecutive vertically bisected strips can pair left to left and right to right. Induction gives all pairings. A maximal run of $r$ vertically bisected strips contributes $F_{r+1}$ choices with $F_1=F_2=1$ and the Fibonacci recurrence. Internal and cross-strip parents have dimensions $w\times h$ and $(w/2)\times2h$, congruent only for $w=2h$. An odd stack with $w/h=p\ge3$ therefore has exactly one pairing into congruent parents. This proves the assertions about convex pairings.

Put $D=2^p$. Turning a central cut between the two axial positions through a diagonal yields the two ordinary arcs. The base sum and difference recover the segment and parameter in the open parts. For one strip orientation the $p$ slope signs determine $D$ paths, disjoint except at the rectangular endpoints. The two orientations are disjoint by uniqueness of congruent pairing. Thus the moving graph consists of two copies of two vertices with $D$ parallel edges. With square symmetries identified, reversal and complementation act on the sign words. The identity fixes $2^p$ words, reversal fixes $2^{(p+1)/2}$, and the other two operations fix none. The quotient has $(2^p+2^{(p+1)/2})/4$ edges between its two vertices. The sixteen exceptions at $p=3$ are isolated since the moving graph is compact.

With distinct labels, the strip orientation and unordered pair in each strip are invariant. At either endpoint there are $D$ internal orderings. For any specified endpoint orders exactly one choice of slope sign per strip connects them. Hence there are $2(2p)!/D$ moving components, each a $K_{D,D}$, and $16\cdot6!$ additional isolated points when $p=3$. Choosing different signs on the two trips exchanges precisely the selected strip pairs, giving loop group $(S_2)^p$.
