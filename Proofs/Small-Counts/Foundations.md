# Geometry, formal lengths and angle cancellation

Throughout, a corner angle of a square has measure one. A tile is a polygonal disk as in the [index](README.md). Fix the isometries from the prototype to all copies. Correspondence of edges and vertices always refers to these isometries.

## Boundary geometry

Two boundary points of a tile can be joined by a simple polygonal arc open in its interior, by entering both interior sectors and connecting inside the disk. We repeatedly use the fact that arcs joining alternating points on the boundary of a rectangle must meet.

**Wall contact is connected.** Otherwise join the endpoints of a gap by such an arc. The pocket between the arc and the wall lies in the tile's convex hull, strictly below its maximum height measured from the wall. Another tile enters the pocket through the gap and cannot cross the arc. Its entire hull lies in the first hull truncated strictly below the top, which loses positive area. Congruence forbids this.

**For more than four tiles no tile contains opposite square corners.** If one does, diameter forces all to do so. Alternating arcs exclude the two different diagonals, so all use the same pair. Choose a tile also containing a third corner as prototype. The ordered diagonal has two possible images, and the third corner at distance one from both ends has two choices. Three noncollinear points determine a placement.

A **source** is a prototype vertex used at a square corner. Each consumes at least one unit of exterior turning of the convex hull. Four distinct sources force a rectangular hull. Placing a source at a square corner puts both incident hull sides on walls, and connected contact fills both. Four sources thus give a rectangular tile. A nonrectangle has at most three sources.

**Rectangular tiles.** The positive-length adjacency graph is connected, by a path between interior points transverse to edges and avoiding vertices. Thus rectangles align with the square. For either side length $s$ let $f$ be the indicator of $s\mathbb Z$. The weight

$$
(f(b)-f(a))(f(d)-f(c))
$$

of $[a,b]\times[c,d]$ is additive by common grid refinement. Every tile has weight zero, so the unit square does too, giving $1/s\in\mathbb Z$. The two reciprocals multiply to the number of copies. At prime count one side spans the square, and perpendicular spanning strips would overlap.

## Two consequences of odd multiplicity

Subdivide at every genuine vertex, drawing each seam once. A vertex in the interior of a tile edge is an interior T-junction with just one straight sector. In particular an open wall edge cannot contain a subdivision vertex of another tile.

**Parity lemma.** Let $f$ be a finitely supported function to $\mathbb F_2$ on a product of real lines and cyclic groups of orders powers of two. Let an odd number $N$ of bijections $g_i$ act successively on coordinates by $u\mapsto\pm u+b$, with sign and shift depending only on earlier coordinates. Then $\sum_i f(g_i x)=0$ everywhere implies $f=0$.

Suppose the table is nonzero. For a real last coordinate keep only the support and its inverse images under the maps. In each prefix fibre preserve coincidences, distinctness and the affine equations on this list, with a common shift for each map on that fibre. The listed last coordinates and the finitely many shifts generate a free abelian group of finite rank. Send its basis to integers so that no nonzero difference on the list maps to zero. For example, assign successive powers of an integer larger than twice the largest absolute coefficient in those differences. Reduction modulo a sufficiently large power of two still separates the list. Extend unspecified shifts arbitrarily. Every possible nonzero term occurs at a listed inverse image, so the equations persist. Now pair residues differing by half the modulus. If any pair differs take all pair sums, otherwise take the common values. This gives a nonzero table on half the modulus satisfying the same kind of equation, since signed shifts preserve the pairs. Repetition eliminates all coordinates and contradicts oddness.

**Direction records.** Give corresponding genuine angles $\theta$ the same replacement $u$, preserving the sum at every vertex, with straight and exterior sectors fixed. This real-solvable rational linear system has a rational solution. Summing the changes over all vertices shows that the prototype angle sum is unchanged. Choose $L\equiv1\pmod4$ divisible by every odd denominator part. Record angles by

$$
[\theta]=(Lu\bmod 4,\theta-u),\qquad R=(1,0).
$$

The first coordinate belongs to a cyclic group of order $4q$ for a power of two $q$, in units $1/q$. Around each vertex the sum is zero, and around each tile the turns $2R-[\theta]$ sum to zero.

At $v$ label its rays locally by $b_v$, with successive counterclockwise differences equal to the intervening records. The increment $b_v(vw)+2R-b_w(wv)$ reverses sign on reversing an elementary edge and sums to zero around a tile by the turn calculation. Every simple circuit is the sum of its enclosed face boundaries. Thus the increments integrate to differences $c_w-c_v$, and $b_v+c_v$ are consistent global directions. Normalize the bottom wall to direction zero eastwards. The wall directions are then $jR$. Comparison of turns shows that each placement acts by $d\mapsto a_i+\epsilon_i d$, with $\epsilon_i$ its orientation sign.

**Length obstruction.** Give each elementary segment one formal length, require each edge to sum to the corresponding prototype length, and each square wall to sum to one. For every rational solution with common denominator $D$,

$$
N\mid 2D^2.
$$

There is no positivity requirement. Scale by $D$ and use only the first direction coordinate. Represent a step of integer length $l$ in direction $j$ by $le_j$, with $e_0,\ldots,e_{2q-1}$ orthonormal and $e_{j+2q}=-e_j$. Placements give signed permutations $B_i e_j=e_{a_i+\epsilon_i j}$ in these units. The counterclockwise prototype sum $v$ satisfies $\sum_i\epsilon_i B_i v=0$ by seam cancellation and square closure. If nonzero, divide out its common power of two and reduce modulo two. The parity lemma on indices modulo $2q$ gives a contradiction.

The closed face walks therefore integrate to integer vertex coordinates. Set $Je_j=e_{j+q}$ and sum $(Jx)\cdot y$ over successive vertices of each counterclockwise walk. This alternating form is unchanged in a closed sum by translation or subdivision of a straight step. Since $JB_i=\epsilon_i B_iJ$, reflection and reversed traversal cancel signs. All tiles give the same integer $S$. Cancellation leaves $NS=2D^2$.

**Dyadic angle obstruction.** If the replacement angles can all be dyadic rationals, the prototype is orthogonal. Take $L=1$ so adding record coordinates modulo four gives the actual direction. At each endpoint of each prototype edge of direction $d$, record the four labels $h=d+jR$ for $0\le j<4$, together with the point's coordinates in the positively oriented frame with first axis the actual direction read from $h$. Use a common origin. Under a placement the frame label becomes $a_i+\epsilon_i h$, and point coordinates become $(x+s(h),\epsilon_i y+t(h))$. These are triangular maps in the parity lemma. Subdivision adds pairs of identical entries, seams cancel in pairs, and the four labels agree on incident square walls. Thus the prototype table vanishes modulo two. At the same label distinct vertices have distinct coordinates. The two edges at each vertex must therefore agree modulo a quarter-turn, as required.

## Short equations and angle counts for five and seven

Let $h$ count entire walls supplied by a single edge, $k$ the wall subdivision points, $t$ the T-junctions, and $n=k+t$. A subdivision equation is one edge equated to the sum of its elementary pieces. After fixing entire walls, count terms beyond two in each equation, including the parent edge. The sum is $E=n-4+h$. Let $\nu$ count subdivision equations containing an actual length one. Fixing unit lengths reduces this budget by $\nu$, since an edge has length at most $\sqrt2$.

Eliminate one- and two-term equations by components, writing variables as constants or $\pm x+c$. Cycles require at most division by two. With remaining budget at most two we have at most a four-term row or two three-term rows. Rank one needs a pivot at most four. A nonzero two-row minor containing a zero entry is a product of integers of absolute value at most three. Otherwise each row has norm at most $\sqrt5$ in the two chosen columns. A minor prime to $N$ would allow elimination with denominators prime to $N$, contradicting the length obstruction. Hence

$$
E-\nu\ge2\quad(N=5),\qquad E-\nu\ge3\quad(N=7).
$$

At five, if $E=2$, equality in the determinant bound requires orthogonal rows using every term, with absolute coefficients two and one interchanged. Up to signs and complements their physical terms are $XXY$ and $YYX$. There is no fixed term, cancellation or third component. The argument remains valid after identifying equal lengths whenever actual lengths satisfy the added equations.

Apart from ordinary two-tile bends and T-junctions, let $m$ count interior junctions with only convex angles and $r$ those with a reflex angle. Let $s$ count consecutive pairs of entire walls. Their common corner is split by the opposite-corner lemma. Summing exterior turns gives

$$
4N\ge4+2(n+s+m+r).
$$

An ordinary bend contributes zero. Each extra sector at a corner costs two, and $h-s\le2$. Thus $m+r\le4$ at five and $m+r\le7$ at seven.

Cancel each reflex angle $4-g$ against a convex angle $g$ of the prototype. This is possible by value and multiplicity. Indeed, removing ordinary bends preserves the difference of the two counts, a multiple of $N$ bounded below by $-r$. A deficit could occur only at seven with $r=7,m=0,h=2,s=0,n=5$, with equality in all turn bounds. Then all seven reflex gaps have the same size $g$, no convex $g$ is visible away from ordinary bends, the corners are single, and every straight group and reflex gap has two convex sectors. Give convex $g$ and its reflex complement value two, other convex angles one and their complements three. This dyadic replacement excludes the nonorthogonal case.

For a nonorthogonal prototype let $d$ be the remaining convex count. Away from ordinary bends injectively match each reflex gap to a convex occurrence of equal size. Expand the matched convex angle into the convex angles filling the gap. Sizes strictly decrease, so the process terminates. Roots are the four corners, the $n$ straight groups and the $m$ convex full turns. Leaves are $N$ copies of the uncancelled list, whose sum per copy is $2(d-2)$. Consequently

$$
N(d-2)=2+n+2m,\qquad Nd\ge4+2n+3m,\qquad Nd\le4N+m.
$$

Thus $d=3,4$ at five and $d=3,4,5$ at seven. Leaf replacements extend by summing subtrees and complementing gaps, provided equal original values receive consistent replacements and root sums persist. Values occurring only in ordinary complementary pairs can be assigned zero and four.
