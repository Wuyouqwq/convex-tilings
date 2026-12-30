# Twenty turns apart

[Odd squares](README.md) · [Straightening bars](Turns.md) · [Seams](Seams.md) · [Enumeration and distance calculations](../../Code/Square-Tilings/turn_graph.py)

Consider the tilings of a fixed $9\times9$ square by twenty-seven $1\times3$ rectangles. Select any proper square made up of whole bars and turn its contents through a right angle in either direction. The frame stays fixed. Two tilings are adjacent if one turn changes one into the other. We count a path by its sequence of tilings, so two turns with the same effect give the same step.

**Theorem 1.** There are $37\,160$ tilings. The turn graph has diameter **twenty**, attained by a unique unordered pair. The two tilings in that pair are quarter turns of one another. Exactly $4\,263\,837\,488$ shortest paths connect them, each using seventeen turns of a $3\times3$ square and three turns of a $6\times6$ square.

![Tilings P and R(P) at distance twenty, with a common midpoint Z. Horizontal bars are teal and vertical bars are ochre.](turn-diameter.svg)

*The labels below each tiling give its distances to the horizontal and vertical grids. The middle drawing lies on $17\,280\cdot5\,450=94\,176\,000$ shortest paths between the two ends.*

Call the grids $H$ and $V$, and put $g(X)=\min\{d(X,H),d(X,V)\}$. The largest value of $g$ is ten. A path from one end of the diameter to the other via either grid would cost twenty-three turns. Even a path of length twenty-one or twenty-two could not pass through a grid.

**Theorem 2.** If only $3\times3$ turns are allowed, the diameter is **thirty-five**, with $256$ unordered pairs at that distance. The largest distance to the nearer grid is thirteen. Every tiling attaining thirteen has just one legal small square. Once large turns are allowed, all thirty-two such tilings are just five steps from a grid.

These are finite enumeration theorems. Sections 1–6 give the enumeration, checks on its completeness and two ways to compute each diameter. Sections 7 and 8 give bounds by hand for bars of any length, including the exact elementary bound of thirteen. Section 9 keeps the drawings and changes the move to an exchange of adjacent layers.

## 1. The vertices and the edges

All lengths in this example are in units of the short side of a bar. The [orientation and divisibility argument](Turns.md) puts the vertices on the integer lattice. It applies also to each square made up of whole bars. The sides of such a square follow tile edges, and its area is a multiple of three. Thus its side is divisible by three. The proper choices are exactly three and six.

This fixes the tile shape throughout. At order twenty-seven a different bar, $1\times27$, tiles a $27\times27$ square in strips. No such tiling enters the count here.

Take the lowest row with a vacant cell and the leftmost vacancy in that row. Its bar must start there and extend right or up. Try each choice that stays on the board and avoids the bars already placed. The bar through the chosen cell forces the next choice in any given completed tiling. Induction proves that every tiling occurs exactly once.

For each completed tiling record three sets of cells.

* $B$ consists of the cells occupied by vertical bars.
* $X$ consists of the cells joined to the cell on their right within a bar.
* $Y$ consists of those joined to the cell above within a bar.

The set $B$ alone determines the tiling. Each vertical run in a column is partitioned into triples starting at its lower end. The horizontal runs of the complement are partitioned starting at their left ends. The other sets let us reject squares whose boundary cuts a bar. Merely seeing nine cells of the same orientation would not suffice.

There are $7^2$ positions to test for the small square and $4^2$ for the large one. For every position we also count whole bars inside it. An $s\times s$ square passes the boundary test precisely when it contains $s^2/3$ whole bars. The two tests are implemented separately. If a square passes, rotate its portion of $B$ about its center and complement the rotated set inside the square, since a quarter turn interchanges the directions. Look up the new mask in the list of tilings.

| Square side | Legal occurrences over all drawings | Both senses give the same result | Both senses fix the drawing | Distinct undirected edges |
|---:|---:|---:|---:|---:|
| 3 | 322,040 | 322,040 | 0 | 161,020 |
| 6 | 50,176 | 6,272 | 1,568 | 45,936 |

The third column includes the fourth. For example, among the large squares there are $2\cdot50\,176-6\,272-1\,568=91\,872$ directed nontrivial outcomes. Deduplicating the neighbors and checking the reverse edges gives $45\,936$ edges. Small and large turns give disjoint edge sets. Indeed, a small turn changes the number of vertical bars by three in absolute value. In a legal large square with $v$ vertical bars, the change is $12-2v$, an even number.

**A counting detail.** The simple graph has $161\,020+45\,936=206\,956$ edges. There are $1\,406$ drawings admitting a large turn that fixes the drawing. Keeping the drawing itself once in each such neighbor set and then halving the sum of the set sizes gives $207\,659$. This counts a loop with weight one half. Dropping loops before halving resolves the discrepancy, with no effect on any distance.

## 2. Distances to the two grids

Run breadth-first search from each grid. To verify the minima, run a third search starting at both simultaneously. The two columns below each sum to $37\,160$.

| Distance to the nearer grid | Both sizes | Small squares only |
|---:|---:|---:|
| 0 | 2 | 2 |
| 1 | 58 | 42 |
| 2 | 658 | 354 |
| 3 | 3,500 | 1,588 |
| 4 | 8,996 | 4,336 |
| 5 | 11,780 | 7,748 |
| 6 | 7,614 | 9,238 |
| 7 | 3,106 | 7,402 |
| 8 | 1,068 | 4,228 |
| 9 | 336 | 1,664 |
| 10 | 42 | 398 |
| 11 | 0 | 80 |
| 12 | 0 | 48 |
| 13 | 0 | 32 |

### The first two layers by hand

The grids have distance four when both sizes are allowed. Each corner must be touched and no proper square touches two corners. In the following array one character denotes a standard $3\times3$ square, with $0$ horizontal and $1$ vertical. Turn the small lower left square, then the large lower right, upper right and upper left squares. Turn the upper right square clockwise.

~~~text
000     000     000     001     111
000  →  000  →  011  →  001  →  111
000     100     111     111     111
~~~

In $H$ the left edge of the first square must lie at a multiple of three. Its bottom edge may be at any integer height where it fits. This gives $3\cdot7=21$ small and $2\cdot4=8$ large choices. The first layers of the two grids are disjoint, giving $58$.

Measure vertical area in units of nine cells. The following table counts drawings at distance exactly two from $H$.

| Two squares | Vertical area | Drawings |
|---|---:|---:|
| Disjoint interiors, both small | 2 | 177 |
| Disjoint interiors, one of each size | 5 | 64 |
| One contained in the other | 3 | 64 |
| Two large squares displaced along one axis | 4 | 24 |
| Two large squares at opposite corners | 6 | 8 |

For two small squares there are $21^2$ ordered choices in the original grid. Intersecting interiors require the same column of width three and a difference of at most two in bottom height. Subtract $3(7+2\cdot6+2\cdot5)$, then divide by two. For one square of each size, horizontal separation gives $2\cdot4\cdot7=56$ choices and vertical separation gives $2\cdot2\cdot3=12$. Four have been counted twice. In either disjoint case the squares can be recovered from their union. Equal squares can be read from the lowest, leftmost cell in succession. For unequal squares the small one cannot extend an entire side of the large one.

In the containment case the result is a large vertical square with a small horizontal square removed. Either order gives this form. The enclosing square is legal in the original grid even when turned second, since the first move was wholly inside it. All results arise by turning the large one first, with eight choices, then choosing one of $4\cdot2$ small positions in its vertical grid. The bounding box and the missing square recover the choices.

For partial overlap, the second square has a vertical edge meeting original horizontal bars over a positive length. Its horizontal position is therefore a multiple of three. Whenever a horizontal boundary of the second square cuts into the first, its height relative to the first must be divisible by three, because the first now contains vertical bars. If no such boundary cuts in, the whole height of the first lies in the second. Thus both overlap lengths are multiples of three. Two small squares cannot overlap partially with this property, nor can one small and one large. The two large squares must have absolute displacement $(3,0)$, $(0,3)$ or $(3,3)$.

In the first case the bounding box is $9\times6$, at one of four heights. A $6\times3$ rectangle is missing from one of four corners, determined by which square was second and its sense of rotation. In the second case the box is $6\times9$, at one of two horizontal positions, with four similar choices. The total is $4(4+2)=24$. In the diagonal case the two omitted opposite corners of the standard array specify the diagonal. The middle cell on one of the four sides is also missing. This gives eight.

To be two steps from both grids, the two changed areas have to add to nine. Areas three and six cannot work together since the complement of the diagonal shape contains two opposite corners, too far apart to fit in a single large square. For four and five, the missing rectangle of the area-four shape must abut the empty strip along the frame, so that together they accommodate a large square. The strip must be three units wide. There are four choices of frame side and two positions along it, giving eight with vertical area four and eight with vertical area five. Thus the second layer has

$$
2(177+64+64+24+8)-16=658
$$

drawings. Each of the sixteen common midpoints is reached in one way from the grid giving the area-four shape and two ways from the other grid, where the two disjoint turns commute. This gives thirty-two shortest grid-to-grid paths.

With only small turns, the grid distance is nine by area. Equality requires nine disjoint squares, hence the standard partition. The squares can be turned in any of $9!$ orders.

## 3. All forty-two drawings at distance ten

Number columns and rows from zero at the lower left. In a horizontal band of height three put vertical bars in columns $0,i,8$ for $i\in\{1,4,7\}$. Fill each gap horizontally. Make two such bands with bottom heights chosen from the table, leaving all other rows horizontal. In a band touching the top or bottom edge require $i=4$.

| Bottom heights | Choices of the two middle columns |
|---|---:|
| $(0,4)$ | 3 |
| $(0,5)$ | 3 |
| $(1,5)$ | 9 |
| $(1,6)$ | 3 |
| $(2,6)$ | 3 |

The twenty-one drawings and their quarter turns give the whole last layer. The program compares sets of masks, so the assertion includes both necessity and sufficiency. They form eight orbits under the frame symmetries, one of size two, four of size four and three of size eight. Exactly twenty-four drawings have grid distances $(10,10)$, nine have $(10,13)$ and nine have $(13,10)$. All forty-two have degree four, with no large move changing the drawing initially.

Take heights $1,5$ and both middle columns equal to four. This is $P$ in the figure. The two gaps in each band are small horizontal squares. Turn both to vertical, then turn three small squares across the band to horizontal. The two bands cost five steps each. The searches give $d(P,H)=10$ and $d(P,V)=13$. For its quarter turn $R(P)$ the distances are reversed.


## 4. Proving the two diameters

Write $S(X)=d(X,H)+d(X,V)$ in whichever graph is being considered. Going via the two grids gives

$$
2d(X,Y)\le S(X)+S(Y).
$$

For the full graph, a pair at distance at least twenty must have an endpoint with $S\ge20$. Exactly $146$ vertices qualify, with counts $80,48,18$ at $20,21,23$ respectively. They fall into twenty-two orbits under the eight symmetries of the square. Each symmetry preserves adjacency, for it moves the selected square with the tiling and can at most interchange the senses of a turn.

The eccentricity of a vertex is the greatest distance from it to any vertex. A single-source search in the **full** graph from one representative of each of these orbits gives the following counts.

| Eccentricity | 14 | 16 | 17 | 18 | 19 | 20 |
|---|---:|---:|---:|---:|---:|---:|
| Representatives | 2 | 4 | 5 | 6 | 4 | 1 |

The last orbit is $\{P,R(P)\}$. The representative has only one vertex at distance twenty, the other member of its orbit. This proves uniqueness in the fixed frame.

### How the shortest paths are counted

Let $Q=R(P)$. Keep the vertices $X$ for which $d(P,X)+d(X,Q)=20$, and put each in layer $d(P,X)$. Orient every edge between consecutive layers forward. A directed path from the first to the last layer is precisely a shortest path. The layer sizes from the first to the middle are

$$
1,\ 4,\ 10,\ 26,\ 51,\ 88,\ 140,\ 180,\ 198,\ 180,\ 160.
$$

The remaining ten sizes occur in reverse order by the quarter turn. The $1\,916$ vertices in these layers all have grid distance at least two. The two endpoints are each fixed by both midline reflections, but **none of the 160 midpoints** is fixed by any nonidentity symmetry of the square.

Give $P$ the polynomial $1$. At every other vertex add the polynomials of its predecessors, multiplying each contribution by $t$ when the incoming edge uses a large square. Induction on the layer shows that the coefficient of $t^j$ counts shortest prefixes using $j$ large turns. At $Q$ the result is

$$
4\,263\,837\,488\,t^3.
$$

A separate check counts shortest paths from each end. At every intermediate layer, the sum over its vertices of the products of the two counts equals $4\,263\,837\,488$. The figure shows a midpoint maximizing that product.

### The elementary graph

With only side-three turns the maximum of $S$ is thirty-five, attained precisely on the thirty-two vertices of degree one. Sixteen have grid distances $(13,22)$ and sixteen have $(22,13)$. This also describes the entire last layer for the nearer grid. In the graph with both sizes, each of these leaves has grid distance five.

The inequality for $S$ bounds every elementary distance by thirty-five, with equality possible only at a pair of leaves. Two leaves of the same type are at distance at most twenty-six through their nearer grid. Searching from each of the sixteen leaves of the first type gives distance thirty-five to every leaf of the other type. Hence the extremal pairs are exactly the $16\cdot16=256$ cross pairs.

## 5. Frame symmetries, radii and a second computation

Let $R$ be a counterclockwise quarter turn of the frame and $M$ reflection in the vertical midline. The fixed-point counts in the order $1,R,R^2,R^3,M,RM,R^2M,R^3M$ are

$$
37\,160,\quad 0,\quad 212,\quad 0,\quad 546,\quad 0,\quad 546,\quad 0.
$$

Their average is $4\,808$, the number of orbits. Directly grouping the drawings gives $18$ orbits of size two, $299$ of size four and $4\,491$ of size eight.

Identifying drawings under all frame symmetries changes the metric. In the quotient, adjacent orbits contain adjacent representatives. A path in the quotient lifts step by step starting at **any** representative of its first orbit, by applying the necessary symmetry to the next edge. Thus the quotient distance is the minimum over choices of relative frame orientation. In particular $P$ and $R(P)$ are the same vertex there.

The radius is the minimum eccentricity. A center is a vertex of that eccentricity. The last column counts unordered pairs at maximum distance, with the stated convention on the frame.

| Turns | Frame | Vertices | Edges | Radius | Centers | Diameter | Pairs |
|---|---|---:|---:|---:|---:|---:|---:|
| Both sizes | Fixed | 37,160 | 206,956 | 11 | 564 | 20 | 1 |
| Small only | Fixed | 37,160 | 161,020 | 18 | 252 | 35 | 256 |
| Both sizes | Up to symmetry | 4,808 | 26,021 | 8 | 41 | 14 | 24 |
| Small only | Up to symmetry | 4,808 | 20,311 | 10 | 2 | 20 | 12 |

### Counting all pairs with sets of sources

For a second calculation, give each orbit a single distinguished representative $r_i$ and one bit $i$. At vertex $x$ initialize $A_0(x)$ to the set of indices with $r_i=x$. Update all vertices simultaneously by

$$
A_{j+1}(x)=A_j(x)\cup\bigcup_{y\sim x} A_j(y).
$$

Induction gives $i\in A_j(x)$ exactly when $d(r_i,x)\le j$. Crucially, each source bit starts at just **one** vertex. Starting it at every member of its orbit would compute distances to the orbit.

For each destination $x$, a newly arrived bit $i$ contributes the size of the source orbit to the tally for this distance. This weighting is justified **after summing over destinations**. Every member of an orbit has the same distance histogram, even though distances from two such members to the same individual vertex may differ. Halving the resulting ordered tally at each positive distance counts unordered pairs. The last layer in which bit $i$ arrives anywhere gives the eccentricity of the whole orbit. In a quotient graph the same procedure uses one bit per vertex with weight one.

The calculation accounts for all $\binom{37\,160}{2}=690\,414\,220$ unordered pairs in each fixed-frame graph. The number at distance one agrees with the edge count. For both sizes, the tail of the distribution is particularly short.

| Distance | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---:|---:|---:|---:|---:|---:|
| Unordered pairs | 60,168 | 13,726 | 2,932 | 540 | 88 | 1 |

The program prints the complete distance and eccentricity histograms for all four graphs.

## 6. The exact cost of replacing a large turn

For each possible lower left corner $(x,y)$, let $E_{x,y}$ denote the indicator of the nine cells of the small square there. These indicators are linearly independent. In any nonzero relation, take the lowest row of starting positions with a nonzero coefficient, and in that row the leftmost such position. The lower left cell of its square sees only that coefficient.

Write the indicator of the vertical cells of a tiling $T$ as

$$
\mathbf 1_{B(T)}=\sum_{x,y} c_T(x,y)E_{x,y}.
$$

This representation exists because small turns connect every drawing to $H$, and each changes the indicator by one signed square. It is unique by independence. One can compute the coefficients without any path by scanning cells from bottom to top and left to right, subtracting at each starting position the multiple of its square needed to clear that cell.

Every elementary path from $T$ to $U$ has at least $\lVert c_T-c_U\rVert_1$ steps. For all $37\,160$ drawings the calculation gives equality to **each grid**. Equality fails for some other pairs. Among the $256$ pairs at elementary distance thirty-five, the lower bound takes the following values.

| Bound | 27 | 29 | 31 | 33 | 35 |
|---|---:|---:|---:|---:|---:|
| Pairs | 8 | 32 | 36 | 40 | 140 |

For a single large turn the bound is always exact. Enumerate the $64$ tilings of the $6\times6$ square in isolation, using the same first vacant cell rule. For each tiling and each sense of a quarter turn, run a search with small squares only. In each of the $128$ tests the internal distance equals the coefficient bound. Extending those coefficients by zero outside the large square gives the unique coefficient difference on the full board. Therefore borrowing bars outside cannot save even one step.

| Elementary cost | 0 | 2 | 4 | 6 | 8 | 10 |
|---|---:|---:|---:|---:|---:|---:|
| Local drawings with a chosen sense | 4 | 24 | 52 | 16 | 16 | 16 |
| Distinct large edges on the full board | 0 | 9,088 | 19,600 | 6,272 | 4,704 | 6,272 |

Here is an example requiring ten, with both bounds visible by hand. In $H$ turn the small squares starting at $(0,1)$ and $(3,1)$ to vertical, then the one at $(1,1)$ to horizontal. The vertical indicator in the lower left large square is

$$
E_{0,1}+E_{3,1}-E_{1,1}.
$$

Turn that large square counterclockwise. The new vertical indicator is the sum of the four standard corner squares minus the rotated expression. Its three rotated positions are $(2,0),(2,3),(2,1)$. The four corner positions, the three original positions and the three rotated positions are all distinct. Thus the difference has ten unit coefficients in absolute value. To achieve ten, reverse the three preparatory moves, change the four standard small squares to vertical, then perform the rotated three moves.

This ten-step replacement concerns **one prescribed move**. The other ten-step maximum in Section 2 concerns reaching **either grid** with both sizes allowed.


## 7. Why elementary distances grow cubically

Return to $1\times q$ bars in a $kq\times kq$ square, where $k,q\ge2$ are integers. The elementary move turns a square of side $q$. Let $D_q(k)$ be the maximum, over all tilings, of the elementary distance to the nearer grid.

**Theorem 3.** Uniformly in $q$,

$$
\frac{k(k-1)(4k+1)}6
\ \le\ D_q(k)\ \le\
(2k-1)\left\lfloor\frac{k^2}{2}\right\rfloor .
$$

In particular $D_q(k)=\Theta(k^3)$ with absolute constants.

### The exact cost of clearing one stack

The [minimum-span argument](Turns.md) finds a stack of width $q$ and height $rq$ whose first and last layers are horizontal bars. It contains $q$ horizontal bars in all, and the gaps between them consist of $r-1$ square arrays of vertical bars. Here $1\le r\le k$.

Turn the $r-1$ arrays horizontal. Then turn the $r$ consecutive standard squares of the stack vertical. This costs $2r-1$ elementary turns, which is best possible if the work has to stay inside the stack.

Indeed, measuring heights from the base of the stack, each old vertical array starts at a height whose residue modulo $q$ is the number of horizontal bars below it, between one and $q-1$. All final vertical bars start at multiples of $q$. Every old vertical bar must therefore disappear, and every final one must be created. The two operations use opposite senses of change of orientation, each affecting just $q$ bars. This gives at least $r-1$ steps in one direction and $r$ in the other.

If there are $h$ horizontal and $v$ vertical bars in the whole tiling, first interchange axes if necessary to make $h\le v$. Each clearing removes exactly $q$ horizontal bars and introduces none outside its stack. Thus $h/q$ is an integer and at most $\lfloor k^2/2\rfloor$. The cost is bounded by $(2k-1)\min(h,v)/q$, proving the upper bound. If disjoint interiors may be turned simultaneously, clearing a stack takes at most two rounds.

### Nested squares with no cancellation

Use the signed square coefficients of Section 6 with side $q$ in place of three. The same lower left cell argument proves independence. Start with $V$. In round $j=0,\ldots,k-1$, work in the square of side $rq$ with lower left corner $(j,j)$, where $r=k-j$. At the start of the round the square is vertical.

First turn all its $r^2$ standard squares horizontal. In each of the $r$ strips of width $q$, start one unit above the bottom and turn $r-1$ consecutive squares back to vertical. This leaves one horizontal row below and $q-1$ horizontal rows above. The middle is vertical with its bars starting at height $j+1$ modulo $q$, so the next square is legal.

Every change from vertical to horizontal has starting coordinates $x\equiv y\pmod q$. Every reverse change has $y\equiv x+1\pmod q$. No square contributes with opposite signs. The norm bound therefore proves that the distance of the final tiling to $V$ is exactly

$$
D=\sum_{r=1}^k r(2r-1)=\frac{k(k+1)(4k-1)}6.
$$

The first $k^2$ moves already reached $H$. The remaining path also has no cancellation, so the distance to $H$ is exactly $D-k^2$. This proves the lower bound. For $k=3$ the two distances are twenty-two and thirteen.

## 8. A hand bound for three times the bar length

**Theorem 4.** For $q\ge3$ the worst elementary distance to the nearer grid in the $3q\times3q$ square is exactly thirteen. If all proper square turns are allowed, ten suffice. The bound ten is sharp as a uniform bound over $q$, by the computation at $q=3$.

To see that the only other size is $2q$, consider any square of whole bars. Along a generic horizontal line its side is an integer. Color the cells by $x+y\bmod q$. Each bar contains every color once. For a primitive $q$th root $\zeta$, summing $\zeta^{x+y}$ over a square of side $s$ gives, up to a nonzero factor, $(1+\zeta+\cdots+\zeta^{s-1})^2$. The sum must vanish, so $q$ divides $s$.

### Reading the clearing procedure backwards

Assume horizontal bars are in the minority. Reverse the clearings of Section 7, starting at $V$. An insertion takes a vertical rectangle of width $q$ and height $rq$ and installs $q$ horizontal bars, interspersed with $r-1$ vertical arrays of side $q$. The first and last layers are horizontal. The cost is $2r-1$.

No later insertion touches the interior of an installed horizontal bar. If the interiors of two insertion rectangles overlap, the later one must fit strictly between the first and last layers of the earlier one in height. Thus the later rectangle has smaller $r$. Disjoint operations commute, so we can order the insertions by decreasing height. Write $a,b,c$ for the numbers with $r=3,2,1$, respectively. We have

$$
a+b+c\le4,\qquad \text{initial cost}=5a+3b+c .
$$

We will use three savings.

1. **Alignment.** Two insertions of height $3q$ are disjoint in width, and so are two of height $2q$. Indeed, in either case the heights force an overlap in vertical projection. A height-$2q$ insertion meeting a full-height strip starts at a height strictly between $0$ and $q$. It cannot extend into untouched columns, whose vertical bars still begin at multiples of $q$. Its width must lie entirely in the union of the full-height strips. If $b=0$, the same conclusion holds for height-$q$ insertions meeting a full-height strip. The vertical arrays inside a strip have nonzero bottom residue modulo $q$.
2. **Three strips.** If three width-disjoint insertions can be made first and include all full-height strips, they fill the width. Start at $H$ instead. Each strip after its insertion has just $2q$ vertical bars in two square arrays, counting also any untouched portions above and below the insertion. Restore these two arrays in each strip, costing six steps. At most one insertion remains, of cost at most three.
3. **Two aligned operations.** A full-height strip and an insertion immediately inside it of exactly the same width and position leave just one vertical array. Starting at $V$, turn the three standard squares horizontal and restore this one array. Four turns suffice, saving four if the second height is $2q$ and two if it is $q$.

If $a=0$, at most three height-$2q$ insertions fit, so the cost is at most ten. If $a=3$, use the three-strip saving. If $a=1$, a cost above ten requires $b\ge2$. A height-$2q$ insertion meeting the full strip must align with it and saves four, enough even when $b=3$. If none meets it, take the full strip and two of the disjoint height-$2q$ insertions first.

### Two full-height strips

Suppose $a=2$. Without further operations the cost is ten. If the next insertion can be placed outside both strips, the three-strip saving applies. If $b=2$ and neither height-$2q$ insertion lies outside, their widths partition the two strips and hence align with them. If $b=1$ and this insertion aligns, the four-step saving suffices even with one last height-$q$ insertion. If $b=0$, a single aligned insertion saves two, also enough.

It remains to handle an insertion straddling both strips. The strips must be adjacent, since no untouched column can occur between them in the insertion. When $b=0$ the original elementary cost is at most twelve. With large squares allowed, make the two strips horizontal by one $2q$ turn and two $q$ turns. Restore their four vertical arrays, for a total of seven. The remaining one or two small turns give a cost of at most nine.

In the other straddling case $b=1$. Across the straddling rectangle the two strips must have vertical arrays of height $2q$ starting at the same height $t$, with $0<t<q$. Each strip has only two such elementary arrays available, so together all four form one $2q$ square. With large turns, three steps make the two strips horizontal and one restores that square. The two remaining insertions cost at most three and one.

For elementary turns alone the two strips and the straddling insertion have cost thirteen so far. Only a last height-$q$ insertion could exceed the bound. After the straddling insertion, the old $2q$ square has two outer vertical strips of widths strictly less than $q$, with bottom residue $t$. Its middle strip of width $q$ contains just one vertical array, with a different bottom residue because there is at least one horizontal layer above and below it. Untouched columns outside the two full strips have residue zero. Thus a last vertical square of side $q$ must either lie outside both full strips or be exactly the middle array. In the first case move it to the beginning and use the three-strip saving. In the second, the last two insertions simply make the middle $q\times2q$ rectangle entirely horizontal. Do this directly in two turns instead of four.

This proves both upper bounds. The nested construction gives the elementary lower bound without any enumeration.


## 9. Changing the move to an exchange of layers

Keep all $37\,160$ drawings. In a $3\times4$ window formed by one horizontal bar and a layer of three vertical bars, interchange the two layers. Allow the transposed operation as well. These are half turns of the indicated rectangles. Permit through seams at every step.

Every move preserves the number $h$ of horizontal bars. The stack argument gives $3\mid h$, and any multiple of three from zero to twenty-seven can be realized by choosing the orientations of the nine standard squares. There are exactly ten connected components, one for each possible $h$.

For the last assertion enumerate the $3\times4$ and $4\times3$ windows. Reject every boundary cutting a bar. In a $3\times4$ window the vertical cells must fill either the bottom or top three rows, leaving one horizontal row. In the transposed window the vertical cells must fill just the first or last column. Switching between these masks gives all exchanges. Starting from a single drawing of each type reaches every drawing with that same $h$. A quarter turn gives an isomorphism between the classes $h$ and $27-h$, so five searches suffice.

The following numbers are **per component**. The radius and diameter use exchanges as steps. For the all-pairs calculation within a class we use just the four frame symmetries preserving the directions of the bars.

| $h$ | Drawings | Edges | Radius | Centers | Diameter | Pairs at diameter |
|---|---:|---:|---:|---:|---:|---:|
| 0 or 27 | 1 | 0 | 0 | 1 | 0 | 0 |
| 3 or 24 | 70 | 102 | 6 | 1 | 12 | 4 |
| 6 or 21 | 1,203 | 3,234 | 11 | 2 | 18 | 8 |
| 9 or 18 | 5,703 | 18,908 | 12 | 4 | 24 | 2 |
| 12 or 15 | 11,603 | 42,032 | 12 | 1 | 24 | 20 |

Pairs here have distinct endpoints. The total number of exchange edges is $128\,552$.

## Reproducing the calculations

Run [turn_graph.py](../../Code/Square-Tilings/turn_graph.py) from the repository root with Python 3.10 or later. It uses only the standard library.

~~~sh
python Code/Square-Tilings/turn_graph.py
~~~

The full run constructs both turn graphs and the exchange graph, checks the boundary tests and symmetries, recomputes the shortest-path polynomial, and prints all the distance histograms. The last line reports whether the requested checks passed.

~~~sh
python Code/Square-Tilings/turn_graph.py --quick
python Code/Square-Tilings/turn_graph.py --quick --svg example.svg
~~~

The first command skips the all-pairs calculations. It retains the twenty-two-source diameter test for the full graph, the leaf searches for the elementary graph and the component checks for exchanges. The second also creates the opening figure in a new file. No stored list of drawings or distances is needed. For an independent enumeration by rows, see [the seam calculation](Seams.md) and [its program](../../Code/Square-Tilings/seams.py).
