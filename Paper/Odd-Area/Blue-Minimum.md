[Contents](README.md) · [Blue triangles of prescribed shape](Blue-Triangles.md) · [Code and data](../../Code/Blue-Triangles/README.md)

# Five blue pieces or eight pieces in all?

**You Wu**

Tile a square by $B$ mutually congruent blue compact convex sets and $H$ yellow equilateral triangles. Both colors occur. All pieces have interior, their interiors are pairwise disjoint, and their union is the square. The yellow triangles may have different sizes. We allow reflections, T-junctions, partial edge contacts and all contacts with the boundary.

**Theorem 1.** If $H=3$, then $B\ge5$, with no parity assumption.

**Theorem 2.** If $B$ is odd, then $B+H\ge8$, with no prescribed number of yellow triangles.

**Equality in either theorem** forces the same tiling. There are five blue isosceles triangles with apex angle $150^\circ$ and three yellow triangles. On a fixed square there are four unlabeled layouts, all equivalent by rotation.

The blue prototype is unrestricted, even in its number of sides. The proof is computer-assisted. The smaller search for Theorem 1 has 20 branches, contained in the 50 branches for the combined proof. We give the coverage argument, the exact tests and a way to read the equality picture directly from the remaining records. The [angle argument](Blue-Angles.md) provides a separate approach under extra hypotheses. The last section here gives a hand classification when the parity condition is dropped and we minimize the total count.

## 1. The equality construction

![The left square is the eight-piece tiling. The other examples use the same blue shape.](../../Figures/blue-triangles.svg)

Let $A,B$ be the lower corners of the unit square and $C,D$ the upper corners, left to right. In geometric labels $B$ denotes the lower right corner. Erect $ABE$ inward and equilateral. On $CE,DE$ erect equilateral triangles $CEF,DEG$ toward $A,B$ respectively. Join $AF,BG$.

The triangles $ACE,BDE$ are isosceles with vertex angles $30^\circ$ at $A,B$ and base angles $75^\circ$. Thus the two small equilateral triangles fit inside them. In $ACE$ the line $AF$ bisects the vertex angle by symmetry, and the remaining angle at $C$ in $ACF$ is $15^\circ$. This gives two blue triangles with unit bases and angles $15^\circ,15^\circ,150^\circ$. The same holds on the right. The fifth blue triangle is $CDE$, with angles $15^\circ$ at $C,D$.

For later use put $t=\sqrt{2-\sqrt3}=2\sin15^\circ$. The yellow side lengths are $1,t,t$. The seven vertices are the four corners and

$$
E=(1/2,\sqrt3/2),\qquad F=(1-\sqrt3/2,1/2),\qquad G=(\sqrt3/2,1/2).
$$

The [coordinate check](../../Code/Blue-Triangles/check.py) doubles these coordinates. In $\mathbb Z[\sqrt3]$ it verifies the squared lengths, a separating line for each of the 28 pairs, containment and the area sum. The proof below starts over with arbitrary blue pieces.

## 2. Bounding the number of sides

A square corner cannot be filled by angles of $60^\circ$ alone. If $B=1$ the single blue piece contains all four corners, leaving no room for yellow. To prove both theorems, including equality, it suffices to consider

$$
B\ge2,\qquad H\ge1,\qquad B+H\le8,\qquad H=3\ \text{or}\ B\ \text{odd}. \tag{1}
$$

Two distinct pieces meet in a point, a segment or the empty set, since three noncollinear common points would give interior overlap. The boundary of each piece is covered by these finitely many contacts and the four walls, so each piece is a polygon. Merge consecutive collinear sides. Let $k$ be the number of true sides of a blue piece.

A *junction* is a point at which some piece has a true corner. At a noncorner junction on the boundary the true angles sum to $\pi$. At an interior junction there is at most one straight angle. If present, the remaining angles sum to $\pi$ and we call it a T-junction, even when several corners meet the passing side. Otherwise the true angles sum to $2\pi$.

Let $J,I$ count the junctions with true-angle sum $\pi,2\pi$ respectively, with $T$ of the $J$ in the interior. The minimum numbers of true corners at the square corners, half-turn junctions and full-turn junctions are $1,2,3$. Let $E$ be the total excess over these minima. Summing angles in units of $\pi$ and counting true corners gives

$$
2+J+2I=B(k-2)+H,\qquad
4+2J+3I+E=Bk+3H.
$$

Elimination yields the useful budget

$$
J+2E=B(6-k)+3H-2. \tag{2}
$$

Join two pieces when they share positive length. This is a simple plane graph. In each piece join a fixed interior point to the midpoints of its contacts. The spokes cannot cross except at their common endpoint. Splitting passing sides at T-junctions gives $Bk+3H+T$ edge occurrences, of which $4+J-T$ are on the boundary. Each positive contact between pieces is counted twice. Thus

$$
\frac{Bk+3H-4-J+2T}{2}=Bk-3B-1+E+T\le3(B+H)-6 .
$$

Also, every true side of a blue piece needs at least one neighbor, possibly a wall. Distinct sides require distinct neighbors by convexity. Therefore

$$
3\le k\le\min\left\{B+H+3,\ 6+\left\lfloor\frac{3H-5}{B}\right\rfloor\right\}. \tag{3}
$$

## 3. A plane graph that includes the walls

Add a vertex for each wall, joining it to pieces having positive contact with that wall. Connect consecutive walls in an outer four-cycle. The bounded faces of this graph correspond to the junctions. One way to see the correspondence is to subdivide every piece at the contact endpoints. The spokes from its interior point to the midpoints of consecutive segments leave a region at each intervening junction. At a passing side there are two such segments and one region for the straight angle. Glue these regions across the half-segments incident with each junction, using a fan outside each wall and the outer cycle at the four corners. This gives one bounded face per junction.

Each face is a simple cycle. A convex piece occupies only one sector at a point, and the same holds for a wall. Moreover **nonconsecutive vertices of the face cannot meet again**. Such pieces meet at the junction alone. Another common point would put the entire segment from the junction in their intersection, making them consecutive. The same reasoning applies to a piece and a wall.

Use units of $30^\circ$. For a bounded face of length $m$ the possibilities are as follows. A straight angle in the table refers to a piece. Two walls must be consecutive and joined by an outer edge.

| Walls | Straight angles | True corners | True-angle sum | Cost in (2) |
| ---: | ---: | ---: | ---: | ---: |
| 2 | 0 | $m-2$ | 3 | $2(m-3)$ |
| 1 | 0 | $m-1$ | 6 | $2(m-3)+1$ |
| 0 | 1 | $m-1$ | 6 | $2(m-3)+1$ |
| 0 | 0 | $m$ | 12 | $2(m-3)$ |

## 4. Why the search covers every tiling

Here we describe the recursion of [frames.cpp](../../Code/Blue-Triangles/frames.cpp). A disk is an unfilled region with a simple boundary cycle, an assigned number of unseen vertices of each color, and a count of true corners remaining at each boundary occurrence. One piece may occur on the boundaries of several disks, with separate counts in its different sectors. Initially there is just the outer four-cycle with all pieces unseen.

### Exposing a face

Choose a directed boundary edge of the disk and expose its incident face inside the disk. The routine `run` favors walls and vertices with no remaining turns, solely to select this edge. Starting with its two endpoints, `extend` tries any subsequent boundary vertices in their cyclic order, with arbitrary skips and arbitrary insertions of unseen vertices of either color. It tries closing the face at every length at least three. Vertices of each color receive consecutive numbers at first appearance. This loses no labeling needed for a tiling.

The cyclic order of the old vertices is necessary. Two disjoint subarcs of a simple face cannot join alternating points of the disk boundary. An edge shared with the disk boundary is used as such. Every other edge must be new, by simplicity. A pair already marked as meeting only at a point cannot meet on a new face. Nonconsecutive pairs of the new face must still be unused and are now marked. The routine `eval` tests each possible location of a straight angle, including the alternative with none.

### Corners and side labels

Number the blue prototype sides cyclically from $0$ to $k-1$. At a true corner of a particular copy, passing from the preceding to the following neighbor in a face changes its side label by $+1$ or $-1$ modulo $k$, according to the reading fixed for this copy. The label is unchanged at a straight angle. A yellow triangle needs just one reading and one initial label. A wall has one label and consumes no true corners.

For a new blue piece `orient` tries all initial side labels and both readings, except on the first blue piece, whose initial label and reading define the prototype. The unused corners of any new piece belong to its single remaining sector. At an old vertex subtract the corner used now, if any. Try all ways to allocate the remaining corners to the sectors on the two sides of this face. An absent sector receives zero. This split also fixes the label at which to start the current face, by advancing from the side facing the previous boundary neighbor through the assigned number of turns. Thus a single choice carries both the angle position and the side length label.

### Subdisks and capacity tests

Between successive old vertices of the face, its chain and the corresponding old boundary arc enclose a child disk, unless they are the very same edge. The old arc runs forward and the new chain backward on the child boundary. The children have disjoint interiors and include every unfilled face. The routine `allocate` distributes all remaining unseen vertices of both colors among the children in every possible way. If there are no children there can be no unused vertices.

For a child with $d$ boundary vertices and $b,h$ unseen vertices the routine `fits` uses three necessary conditions.

1. An unseen piece has at most $d+b+h-1$ neighbors. A yellow triangle can meet at most one wall in positive length, since no two of its sides are parallel or perpendicular. If there are $w$ boundary walls, subtract $\max(0,w-1)$ from that bound for a yellow piece.
2. A boundary occurrence still requiring $g$ true corners needs at least $g-1$ additional neighbors between its two boundary neighbors. Only unseen vertices and old vertices with no previous contact or point meeting are available.
3. Triangulating the disk gives $2(b+h)+d-2$ triangles. Before triangulation, each old vertex occurs at least once and at least $g$ times on the faces inside. Each new one needs at least its number of true sides. Hence

$$
kb+3h+\sum_{\text{old vertices}}\max(1,g)\le6(b+h)+3d-6 . \tag{4}
$$

### Early rejections and coverage

Face costs are nonnegative and their total is fixed by (2). An unfinished face requiring at least $m$ entries already needs at least $2(m-3)$ units, with one more if it must have exactly one wall. No completed face may exceed the remaining budget. The search also rejects impossible readings of the angle-sum table, for example a passing piece facing just two yellow corners. The only symmetry restriction on the first face is in the branch $(B,H,k)=(7,1,4)$. Among the four square corners, maximize first the indicator that yellow occurs, then the number of true corners. A rotation puts such a corner first. Ties remain in the search.

Take an actual tiling and its graph, making this rotation if needed. At the chosen edge there is an actual incident face. Its cyclic list, straight angle if any, readings, residual corner counts and numbers of unseen vertices in each child all occur among the choices above. The capacity and budget tests hold for this choice. The next section proves that the equation tests hold as well. Induction on the number of faces still to fill proves coverage. The search is finite because each step consumes a bounded face in a simple plane graph on at most twelve vertices.

## 5. The equations at a search node

### True angles

Let $x_i$ be the angle between blue sides $i$ and $i+1$, and write $s_i$ for the length of side $i$. We have

$$
0<x_i<6,\qquad \sum_i x_i=6(k-2).
$$

In a face, arrival on side $p$ followed by a true corner contributes $x_p$ for a positive reading and $x_{p-1}$ for a negative one. Subtract two per true yellow corner from the right side of the angle-sum equation. A necessary condition on every nonzero reduced row $\sum c_ix_i=u$ is

$$
6\sum_{c_i<0}c_i<u<6\sum_{c_i>0}c_i . \tag{5}
$$

Indeed these are the extrema on the closed box, neither attained inside for a nonconstant functional. A row with all coefficients zero and a nonzero right side fails as well. This leaves real free angles available throughout the search.

### Lengths along a seam

Use one positive variable per prototype side, one per yellow triangle and one for the square side $W$. A positive contact gives a segment between two junctions. To obtain a length equation start at a segment end where both sides stop. Follow the segment. If one piece continues straight at the other end, follow that same side across the junction into the next contact. Count the continued side only once. Stop when both sides change. A wall acts as one whole side, so its segment continues at every intermediate junction.

The two lists of whole sides have equal total length. In the search an unknown continuation postpones the equation. Once both stops are known the entire chain is fixed. The array `flat` records which bank continues and which contact comes next. A final pass starts again from every stop. An equality with all nonzero coefficients of one sign is impossible for positive lengths, including any equality of this kind obtained by elimination.

Both systems are reduced by integer cross multiplication and cancellation of common factors. The program checks the bounds on the factors before multiplying. Each product has magnitude below $10^{18}$ and a difference of two such products fits in a signed 64-bit integer. Assertions stay enabled.

### Independent reconstruction and closure

The [record checker](../../Code/Blue-Triangles/check.py) verifies the cycles around the pieces and walls, the two ends of every contact, incidences of isolated pairs, all true corner labels, (2) and Euler's formula. It uses a different calculation for lengths. Make each whole side a vertex and join two such vertices whenever the sides share positive length. Each connected component is one of the chains just described. Indeed a whole side connects the contacts across every junction at which it passes straight, and no connection crosses a point where both sides stop. Two-coloring each component recovers its two banks. The checker reconstructs both rational row spaces with arbitrary-precision integers and compares the primitive pivot rows with the recorded ones.

If the angles are uniquely determined and all are integral in our units, set $d_0=0$, $d_{i+1}=d_i+6-x_i$. The prototype must close, so add

$$
\sum_i 2s_i\cos(\pi d_i/6)=0,\qquad
\sum_i 2s_i\sin(\pi d_i/6)=0 . \tag{6}
$$

The coefficients lie in $\mathbb Z[\sqrt3]$. To eliminate a pivot, multiply its row by the conjugate of the pivot and then clear its column. A sign test for $a+b\sqrt3$ with opposite signs on the two terms compares $a^2$ and $3b^2$. For free angles or angles off this grid we use the original equations alone. Every rejection is necessary for a tiling, with no converse assumed.

## 6. Results of the finite search

Each row runs over all $k$ from 3 through its indicated maximum. A state is a call to the recursive solver, including its initial call. A record is a completed list of faces with readings and row spaces. These counts include multiple encodings of one layout.

| $B$ | $H$ | Maximum $k$ | States | Records |
| ---: | ---: | ---: | ---: | ---: |
| 2 | 3 | 8 | 5,314 | 40 |
| 3 | 1 | 5 | 13,847 | 0 |
| 3 | 2 | 6 | 42,964 | 0 |
| 3 | 3 | 7 | 115,755 | 80 |
| 3 | 4 | 8 | 304,701 | 40 |
| 3 | 5 | 9 | 843,096 | 112 |
| 4 | 3 | 7 | 2,088,676 | 120 |
| 5 | 1 | 5 | 4,234,736 | 328 |
| 5 | 2 | 6 | 12,737,134 | 336 |
| 5 | 3 | 6 | 38,569,465 | 480 |
| 7 | 1 | 5 | 3,565,330,389 | 2,992 |
| **All** | | **50 branches** | **3,624,286,077** | **4,528** |

For $H=3$ alone the totals are 40,779,210 states and 720 records. The [branch table](../../Code/Blue-Triangles/counts.tsv) gives separate figures for each $k$.

After (6) where applicable, 4,048 records have full column rank in the length variables, forcing every length to be zero. Another 316 have a nonzero row of one sign. For $H=3$ these two counts are 592 and 60. The following table accounts for every remaining record in the full search. Each claimed linear identity is checked by adjoining it and verifying that the rank does not change.

| $(B,H,k)$ | Records | Consequence |
| --- | ---: | --- |
| $(2,3,5)$ | 4 | A side joins two right angles. Its two neighboring sides have lengths $u,v$ with $6(u+v)=(6-4\sqrt3)W<0$. |
| $(5,2,4)$ | 8 | Two consecutive sides of length $W$ meet at $30^\circ$. By convexity each blue piece contains a triangle of area $W^2/4$. Five exceed the square. |
| $(7,1,3)$ | 88 | The angles are $15^\circ,45^\circ,120^\circ$, but all three sides must equal $W$. |
| $(5,3,3)$ | 60 | The angles are $15^\circ,15^\circ,150^\circ$. |
| $(5,3,3)$ | 4 | Two equal sides enclose a $150^\circ$ angle. The same shape follows. |

Thus every tiling in (1) has five blue and three yellow pieces and the blue prototype of §1. This proves the lower bounds. The [reproduction guide](../../Code/Blue-Triangles/README.md) separates a check of the retained records from a regeneration of the entire tree. The former alone cannot check coverage of the rejected prefixes.

## 7. Reading the equality picture

The last 64 records permit a shorter uniqueness check than solving for all the lengths. We spell out the test performed by `layout` on [the face lists](../../Code/Blue-Triangles/faces.txt).

* In every record there are seven junctions. None has a straight angle. Every wall occurs at exactly two junctions, the two ends of that wall. Every tile occurs at three, its vertices.
* Exactly one wall has both its endpoints in the same yellow triangle. Call it $AB$, and call the opposite wall $CD$ as in §1. The three yellow triangles have a unique common junction $E$. Name the remaining vertices of the yellow triangles at $C,D$ respectively $F,G$.
* These give seven distinct labels. Reading off the unordered triples of junctions incident with each piece gives exactly

$$
\begin{array}{c|l}
\text{Blue} & ACF,\ AEF,\ BDG,\ BEG,\ CDE\\
\text{Yellow} & ABE,\ CEF,\ DEG .
\end{array} \tag{7}
$$

In fact each of the four choices of yellow wall occurs once with each of the $2^4$ choices of reading signs on blue pieces after the first. The different readings of the isosceles triangles create no new geometry.

For a given wall $AB$, the yellow triangle on it fixes $E$ uniquely inside the square. The equilateral triangles on $CE,DE$ must be on the sides away from the interior of $CDE$. Thus they fix $F,G$. Now (7) determines every triangle as a convex hull. This is precisely the construction in §1. The unique yellow wall distinguishes the four rotations. Reflection in its perpendicular bisector preserves the picture. This proves both equality assertions.

**Consequences.** In an equality tiling the yellow triangles meet pairwise at just one common point. One has a whole wall and each of the other two touches the boundary only at a corner. If the yellow triangles must all be congruent, must be pairwise disjoint as closed sets, or must lie strictly inside the square, equality in either theorem is impossible. In each of these variants three yellow triangles require at least six blue pieces, and an odd number of blue pieces requires at least nine pieces in all. These are lower bounds.

If all pieces carry distinct labels within their colors and yellow sizes are free, the fixed square has $4\cdot5!\cdot3!$ labeled equality tilings. No nonidentity square symmetry fixes every labeled piece, giving 360 classes under all eight symmetries.

## 8. All minima without the parity condition

Without the oddness assumption the total minimum is three. The equality pictures form a one-parameter family up to square symmetry. On a centered segment of length $0<d\le1$ of the bottom wall of the unit square, erect an equilateral triangle inward. Join its apex to the midpoint of the top wall. The two remaining pieces are congruent convex pentagons for $d<1$ and congruent convex quadrilaterals for $d=1$.

**Proof.** At least two blue pieces are needed by §2. The stated construction works for every $d$, by reflection about the vertical axis. For example, on the left the boundary from the bottom wall to the vertical dividing segment follows a side of the yellow triangle at $60^\circ$, so the successive turns are positive. The bottom segment of this pentagon disappears at $d=1$.

Conversely a three-piece tiling has two blue pieces and one yellow. Each blue piece has area less than half the square, so it contains at most two square corners. Together they cover the four corners, hence take two apiece. They cannot take the two diagonals. Indeed a line separating their interiors would have to contain the center, then both diagonals since their relative interiors meet there. Thus the blue pieces take adjacent pairs and contain, say, the left and right walls respectively.

The yellow triangle needs three distinct neighbors, counting walls. It has to use a wall, and can use only one. Neither vertical wall is available, so after reflection take the bottom wall. Its yellow contact is an entire side of the triangle. Write the ends as $P=(x-d/2,0)$ and $Q=(x+d/2,0)$, the apex as $E=(x,y)$ with $y=\sqrt3d/2$. The apex lies in the interior. Each sloping side must be shared in full with a different blue piece. The left piece takes $PE$, since the lower left corner lies strictly on the triangle's side of the line through $QE$.

The two blue pieces divide the top wall at some $M=(m,1)$ with $0<m<1$. A piece containing the whole wall would contain three corners. Both pieces contain $E,M$ and hence the segment $EM$. Their common boundary cannot extend beyond $E$, where the yellow angle intervenes. On the bottom wall the intervals to the left and right of $PQ$ belong to the corresponding blue pieces by convexity. These contacts specify all sides of both pieces.

After canceling the vertical sides, the common segment and the two equal sloping sides, equality of perimeters gives

$$
m+x=1.
$$

The doubled area of the left piece, computed around $(0,0),P,E,M,(0,1)$, is $m+x+y(x-d/2-m)$. It equals the area $1-dy/2$ remaining after the yellow triangle is removed. Therefore

$$
m+x+y(x-m)=1 .
$$

Since $y>0$, we get $x=m=1/2$. This proves the classification. Distinct parameters have different yellow side lengths, so they remain distinct under square symmetries.

The converse argument used only equal area and equal perimeter of the two convex blue pieces. In a three-piece tiling with one equilateral triangle those two numerical conditions already force congruence.
