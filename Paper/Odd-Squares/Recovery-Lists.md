# Counting the completions of a damaged center set

[Contents](README.md) · [Recovering the dimensions](Recovery.md) · [Minimum distances](Recovery-Distance.md) · [Exact checks](../../Code/Square-Tilings/recovery.py)

How many different originals can give exactly the same surviving points? We count pictures in their given positions, without factoring out symmetries. Our main results for odd square tilings by congruent convex tiles, excluding strips, are the following.

* With the square and the odd number of tiles known, the largest possible list sizes over all counts and observations are
  $1,1,2,3,5,8,13$ for zero through six erasures. One 75-tile picture realizes all seven maxima.
* With only the odd count given, two erasures allow at most two pictures and three allow at most three. A single supplementary symbol with three possible values corrects three erasures. At 27 tiles the unknown-frame maxima through five erasures are $1,1,2,3,5,8$. The last assertion uses a finite enumeration.
* For every $e$ there is an example, even with unknown frame, with exactly $F_{e+1}$ pictures after $e$ erasures. We use $F_1=F_2=1$.

All pictures have disjoint tile interiors and allow reflections and partial contacts. By [odd rigidity](../Odd-Congruent-Tilings/odd-rigidity.md) the tiles are rectangles parallel to the square. We begin with a bound valid more generally.

## One diagonal layer at a time

Fix a rectangle and the dimensions of its axis-parallel tiles. Let $d_0$ be the least positive center distance between tilings, where distance counts the centers of one picture absent in the other. If there is just one tiling there is nothing to bound. Otherwise use the coprime integer dimensions $p<q$ of [the fixed-frame theorem](Recovery-Distance.md#a-fixed-rectangle-and-a-fixed-tile).

**Branching lemma.** After $e$ erasures the number of completions is at most

$$
2^{\max(0,e-d_0+1)} .
\tag{1}
$$

In particular it is at most $2^{e-1}$ for $e\ge1$, since $d_0\ge2$. The number of tiles can be even.

Tile the unit lattice cells successively in order of increasing $u=x+y$ at the lower left corner. In the remaining region all cells in the lowest such layer must be lower left cells of tiles. Both possible orientations at each start have the same center value of $u$, increased by $(p+q)/2$, and their values of $v=x-y$ differ by $q-p$. Join these two possible centers by an edge, even if some placements will later be ruled out. These edges lie on a line and have the same length in $v$, with distinct starting positions. They therefore form disjoint paths, using only their endpoints for incidence.

Each edge must select one endpoint. Selected endpoints are distinct and include every observed center at this level. A path with $j$ edges has $j+1$ vertices, so it omits exactly one. Specifying that omitted vertex determines all the edge choices, working in both directions away from it. No later layer can contribute another center at the same $u$.

If there are two different completions, take their first ambiguous layer after the forced placements, and a path there whose omitted vertex can vary. Two possible omissions $P,Q$ are both unobserved. Divide the candidates according as $P$ is present or absent. In the first branch one may add $P$ to the data. In the second one may add $Q$, since at most one vertex is omitted on the path. Thus each branch is bounded by the maximum for $e-1$ erasures. If $e<d_0$ there is at most one completion by definition. Induction proves (1). $\square$

We also use the [two invariant diagonal multisets](Recovery.md#what-the-data-determine). In a fixed frame with fixed dimensions, the lists of missing $u$ and $v$ readings are known separately. In the last layer with missing centers their common $u$ and all remaining $v$ readings recover the centers without a choice. More generally, if the first layer with a loss lacks just one center, that center has at most two possible positions. All earlier layers are forced and the one affected path has exactly two unobserved vertices, of which just one is selected.

## A strip three cells high

A $1\times3$ bar covering a center in the middle row of a three-row band can be vertical, occupying the full height. Between vertical bars the remaining columns are tiled horizontally, with three successive columns making a square of three horizontal bars. Every band tiling is a sequence of these two kinds of blocks.

Start with an all-vertical band and erase the centers in columns

$$
0,2,4,\ldots,2e-2
$$

of its middle row, leaving all other centers. Replacing three vertical bars by three horizontal ones preserves the central center and removes just the two outside centers of this group. Consequently a group can be turned precisely when its two outside positions are consecutive members of the erased list. Disjoint turns are matchings of a path on $e$ vertices. Either its first vertex is unused or paired with its successor, so the answer counts satisfy

$$
L_0=L_1=1,\qquad L_e=L_{e-1}+L_{e-2}=F_{e+1}.
$$

For a fixed $15\times15$ square use 75 vertical bars and erase the indicated centers on the middle row of centers. The other four rows of centers are complete. Each forces every bar there to be vertical, since a horizontal bar would cover a neighboring observed center. This isolates exactly the band above. The construction gives all the stated lower bounds for $0\le e\le6$. The [dimension theorem](Recovery.md#what-the-data-determine) ensures the same tile is forced even if only the count and the square are specified.

**An unknown square, any number of erasures.** Take a prime $s\ge5$ with $3s\ge2e-1$. Use $3s^2$ vertical bars in a square of side $3s$, erasing the indicated centers on a row other than the first and last. The only nonstrip factorizations $N=mn$, $m\ge n\ge3$, are $(3s,s)$ and $(s^2,3)$. The latter gives only a pure grid by coprimality. Its points lie on three parallel lines. The surviving points include at least four complete rows of $3s$ points each, which cannot lie on three parallel lines.

For the remaining factorization the dimensions and position follow from equality in a simple estimate. Let $D$ be the greatest surviving pair distance and $\delta$ the least. Every center relative to the frame center has its two absolute coordinates at most $(S-a)/2,(S-b)/2$ in some order, where $a=S/m$, $b=S/n$. Also $\delta\ge a$. Thus

$$
\frac D\delta\le\sqrt{(m-1)^2+(m-m/n)^2}.
\tag{2}
$$

Two surviving opposite corner centers of the original grid and one neighboring pair give equality. Every candidate must have $\delta=a$, so a nearest pair gives the axes. Its selected farthest pair must be antipodal at the maximum radius, giving the frame center by their midpoint. The complete rows again leave exactly the three-row band, as claimed.

## Two or three missing centers with no frame given

Here $e\le3\le\sqrt N$ since nonstrip odd tilings have $N\ge9$. By [the two recovery theorems](Recovery.md#what-the-data-determine) the axes and dimensions are fixed. The frame is fixed as well except possibly for $e=n=3$, when a whole row or column can move. Any two possible frame centers then differ by exactly one short tile width along one axis, so there are at most two positions. For two different positions all three erasures are accounted for by the moved column or row. The remaining region and its centers force its tiling, and the moved band is prescribed. Thus each position has only one answer in this case.

With one fixed position, the [minimum-distance classification](Recovery-Distance.md#a-fixed-rectangle-and-a-fixed-tile) restricts any ambiguity at distance at most three to $1\times3$ bars in mesh units. Distance two is just a turn of three parallel bars in one $3\times3$ square. It changes the number of vertical bars by three. Three different integers cannot be pairwise at distance three, so with two erasures at most two pictures occur. The turn is possible first at $N=27$.

### Classifying distance three

Suppose two pictures $A,B$ have center distance three in a common frame. Remove every tile common in position and orientation. Their common remaining region has a smallest bounding rectangle. On its left edge some vertical bar must occur. Otherwise both tilings would fill each interval on that edge by identical horizontal bars of unit height. The center of any such leftmost vertical bar is exclusive, since a horizontal bar at that center in the other picture would cross the bounding edge. Similarly the right edge supplies a vertical bar and the top and bottom edges supply horizontal bars with exclusive centers. These four sets are disjoint, since both orientations must occur among the changed tiles and the bounding rectangle has both dimensions at least three.

There are six exclusive centers altogether, so some edge supplies just one such bar. Take it to be the left edge and put the center of its vertical bar in $A$ at $(0,0)$. Use unit cell centers as integer coordinates. The other picture has three horizontal bars there, with centers $(1,-1),(1,0),(1,1)$. At most one of these centers can be common, since vertical bars in $A$ at any two of them would overlap.

After cancellation of common centers, the triples of exclusive centers have identical $u$ multisets and identical $v$ multisets. If a value of $u$ occurred twice, its two accompanying $v$ entries in each picture would have to overlap among just three entries, giving a common center. Thus each list has three distinct values. The two pairings of $u$ with $v$ differ by a fixed-point-free permutation, a three-cycle. Since $u,v$ have the same parity at each center, all six readings have the same parity. It is even by the origin. Therefore $(1,0)$ is common and $(1,\pm1)$ are exclusive to $B$.

Write the remaining exclusive center of $B$ in diagonal coordinates as $(2+2r,2+2s)$. Neither $r$ nor $s$ can be $-1$ or zero, since the first two centers already use the readings zero and two. In $A$ the two zero readings pair at the origin. The new readings cannot pair with each other, so the two other exclusive centers of $A$ in Cartesian coordinates must be

$$
(2+r,r),\qquad(2+s,-s).
$$

Both abscissas are positive since there is only one boundary vertical bar at the left. Thus $r,s\ge1$. The third exclusive center of $B$ is $(2+r+s,r-s)$, strictly farther right than any other exclusive center. It must be the sole right-edge vertical center by the same boundary argument. Applying the left-edge analysis at the right puts both remaining exclusive centers of $A$ one column to its left. Hence $r=s=1$.

The top and bottom edges must contain horizontal bars with exclusive centers, and the four such centers just located have heights $\pm1$. Thus the bounding rectangle has five columns and three rows. The three horizontal bars on the left in $B$ and the three on the right in $A$ together cover this box, so the changed region is the full box. Each picture has two vertical bars in its remaining columns.

### The third picture and a check symbol

Write $V$ for a vertical column and $H$ for a three-column square of horizontal bars. The two pictures just found are $HVV$ and $VVH$. Their entire common set survives when three centers are erased. In the box only $(1,0)$ and $(3,0)$ remain. The all-vertical picture $VVVVV$ supplies a third answer, with erased centers $(0,0),(2,0),(4,0)$. A fourth answer cannot differ from this one at distance three, since the three exclusive centers in a distance-three pair are noncollinear. A distance-two turn needs two of the erased positions at separation two. Both choices are already used. If all pair distances were two, we already saw that at most two pictures could occur. Hence the sharp maximum is three.

One symbol taking three values distinguishes all answers at distance at most three, including different frame positions. Fix a reference origin and a consistent rule for choosing oriented axes from the two wall directions. For tiles other than three-cell bars, record the parity of the floor of the coordinate sum of the lower left frame corner in short-side units. The only possible ambiguity is a unit shift of the frame, which changes this parity.

For three-cell bars measure all coordinates in short-side units and round each unit cell center coordinate down to an integer. Let $(i,j)$ be the lower left cell index, $u=i+j$ and $s(t)=(-1)^{\lfloor t/2\rfloor}$. Record

$$
K=\sum_{\text{vertical bar centers }(x,y)} s(x+y)
+\lceil u/2\rceil+j\pmod3.
$$

Here $s(t-1)+s(t)+s(t+1)=s(t)$ and $s(t+2)=-s(t)$. Thus a turn from three vertical bars to three horizontal ones changes the sum by one in absolute value. In the five-column strip the two possible turn centers differ by two in their coordinate sums, giving opposite changes. The three pictures have distinct symbols.

A frame shift with these bars requires $n=3$, hence a square of side nine. Moving the bottom row to the top moves only horizontal bars, so the sum stays put and the last two terms increase by one or two. For a rightward shift the three vertical bars in the old column contribute

$$
s(u+1)+s(u+4)+s(u+7)=s(u),
$$

and their new contribution is $s(u+9)=s(u+1)$. If $u$ is even the sum stays fixed and the ceiling term increases by one. If $u$ is odd the sum changes by two in absolute value and the ceiling term stays fixed. These changes are all nonzero modulo three. Reverse shifts give the inverse comparisons.

The same symbol corrects one erasure and one misplaced point, since any two explanations then share at least $N-3$ centers. The three pictures in the strip prove that three values are needed when a nonstrip three-cell bar tiling exists, that is, $N=3k^2$ with odd $k\ge3$. At other odd composite counts divisible by three, two values are necessary and sufficient by the grid with three rows and a moving column. If $3\nmid N$ no supplementary symbol is necessary.

## A fixed square through six erasures

We now prove the maxima $1,1,2,3,5,8,13$ with the frame fixed and the odd count known. For $N\ge36$, [the dimension theorem](Recovery.md#what-the-data-determine) fixes the tile for up to six erasures. The smaller possible counts $9,15,21,25,27,33,35$ each have just one unordered factorization into two factors at least three. The square tile is unique. By [the minimum-distance theorem](Recovery-Distance.md#a-fixed-rectangle-and-a-fixed-tile), every nonsquare tile except the three-cell bar has $d_0\ge4$ when different pictures exist. Formula (1) gives at most $2,4,8$ answers for four through six erasures in these cases. The only remaining problem is to bound lists of three-cell bar tilings.

### A system of diagonal lines

Color unit cell centers black and white according to the parity of $x+y$ in integer cell coordinates. Assume first that all black centers are given and only white centers have been lost. Call an observed black center variable if its bar can have either orientation among the completions.

Two black centers at diagonally adjacent cells must have the same orientation. Otherwise their bars meet in a cell. If one is variable, so is the other. Each component of variable black centers joined by such adjacencies is therefore a straight diagonal chain, possibly a single point. Indeed a bend would put the two neighbors of the bend two steps apart horizontally or vertically. In one of the two orientations of the whole chain their bars would overlap.

For each adjacent pair of chain centers the two common white neighbors are covered in either orientation. Four further white cells remain as possible endpoints, two at each end of the chain. In coordinates $u=x+y$, $v=x-y$ they are the four corners of a rectangle. To see this, the centers have one diagonal coordinate constant and the other running in steps of two. Extend their ranges by one at both ends in each coordinate. The four corners so obtained correspond to the four possible outer endpoints. Horizontal bars cover the lower left and upper right corners in these coordinates, and vertical bars the other two. Here we draw $v$ horizontally and $u$ vertically.

None of these corners is covered by a fixed black bar, since its own chain can cover it. If two chains can cover the same corner, their two contributing centers are on opposite sides of that cell along a single axis in the original grid. Otherwise the centers would be diagonal neighbors and would already be in the same chain. Thus a corner belongs to at most two rectangles. At a shared corner, one rectangle has its upper $u$ level and the other its lower level there. Likewise one has its larger $v$ value and the other its smaller.

For each rectangle draw the two segments at constant $v$ joining its lower and upper corners. Continue a segment through a shared corner into the next rectangle. This gives **lines** running in order of strictly increasing $u$. We count disjoint lines separately even if they have the same $v$. Each rectangle represents a meeting of two lines. Read the meetings by increasing lower $u$, breaking ties arbitrarily. Meetings on a common line are strictly ordered.

At entry a line carries a mark if its lower corner is already covered by the preceding rectangle. Each rectangle covers one of its two diagonals, so exactly one upper corner gets a mark as we leave. The rule is

| Incoming marks | Outgoing marks |
| --- | --- |
| Neither | Choose either line to receive a mark |
| Exactly one | Keep that mark in place |
| Both | Impossible because a lower corner would be covered twice |

Marks persist. Each line leaves exactly one of its corners uncovered by all black bars. If a mark is first acquired at a meeting, this is the lower corner on that line at that meeting. If no mark is acquired, it is the final upper corner. An uncovered white cell must itself be a white center because the end cells of a bar have color opposite to its center. Moreover this center is missing from the data, since the chain could cover it in another completion. Different lines give distinct missing centers. Thus the number $l$ of lines is at most $e$.

Each possible history of the marks determines all the variable black bar orientations. The white cells left uncovered are exactly the white centers. The full center set determines a tiling uniquely by [successive reconstruction](Centers.md#drawing-one-tile-at-a-time). Counting histories is therefore an upper bound, even though some histories may fail to give a tiling.

There is one extra constraint. Along a line the successive partners lie alternately to its left and right in $v$ order, since a common corner is the greater $v$ endpoint for one rectangle and the lesser for the other. Lines tied in $v$ may be ordered arbitrarily, as meeting partners always have distinct $v$. The two extreme lines thus each have at most one meeting.

### Removing a leaf

Consider any chronological list of meetings starting with all lines unmarked. For upper bounds one may delete repetitions of the same pair after their first meeting. At least one line of the pair is then already marked, so the repeated meeting can only retain a state or rule it out. For arguments using left-right alternation keep the original list until alternation has been used.

An isolated line may be deleted. If line $i$ occurs just once, with partner $j$, split the histories at this meeting.

* If the state of $j$ does not change there, delete $i$ and this meeting. The state of $i$ on departure was forced by that of $j$.
* Otherwise $j$ receives its first mark there. Delete both $i$ and $j$. At earlier meetings of $j$ its partner had to leave marked. At later meetings its partner had to stay unmarked. Omitting all those forced operations can only increase the number of possible histories on the remaining lines.

For the latter assertion, reproduce the recorded choices of marked outgoing line at every retained meeting and skip the forced operations. The reduced marked set remains contained in the original one. Hence the same output choice is always legal. Two distinct histories could first differ only at a retained meeting, so this is an injection.

The number of histories is therefore at most the sum of the numbers for the two shorter lists. On a forest of distinct meeting pairs this gives $F_{l+1}$ by induction, starting with one history on zero or one line. For arbitrary lists on $0,1,2,3$ lines the bounds are $1,1,2,3$. The only extra graph is a triangle, whose three meetings $ab,ac,bc$ give three histories. Four lines with a leaf give at most $3+2=5$. Five lines with left-right alternation give at most $5+3=8$ by deleting one extreme, since the opposite extreme still has degree at most one when only the first is deleted. Isolated extremes can simply be dropped. We cannot repeat the argument indiscriminately, since deleting meetings can destroy alternation on intermediate lines.

### The critical four-line order

For an arbitrary list on four lines there are at most **six** histories. If six occur, the list after suppressing repeats and renaming has to be

$$
ab,\ ac,\ [ad],\ bd,\ cd,
\tag{3}
$$

where the bracketed meeting is optional.

A leaf gives at most five. Suppose the first two meetings are disjoint. They give four two-mark states forming two complementary pairs. For each complementary pair, a future meeting either leaves both unchanged or kills one and splits the other into two three-mark states. Three marks admit no further branching. Thus the total is at most four.

Otherwise the first meetings are $ab,ac$. Denote a state by its marked letters. We have $a,ab,bc$. From $a$ there are at most three continuations, by dropping the already marked line and its restrictions. From $ab$ the only possible branching is at $cd$, and from $bc$ it is at $ad$. If both meetings occur, the later kills one of the earlier branches. These two initial states together therefore give at most three more.

Equality forbids $bc$ later, since it would eliminate every continuation of $bc$. To obtain three continuations from $a$ both $bd$ and $cd$ must occur. If $ad$ occurs it must precede them, since otherwise a branch marking $d$ at the first of them dies at $ad$. Finally if $cd$ precedes $bd$, the branch $abd$ obtained from $ab$ dies at $bd$. From $bc$, the possible branch $bcd$ also dies at $bd$. Their combined contribution would be at most two. This proves (3).

### Six lines give at most thirteen histories

Order the lines $1,\ldots,6$ by $v$. We may assume every line has a meeting, dropping any isolated one before applying the smaller bounds. Remove line 6. The term deleting both 6 and its partner has at most five histories. Indeed line 1 still has at most one meeting, unless it was the deleted partner. In that case line 2 could never meet 1 between two rightward meetings, so it too has at most one.

In the term deleting only 6, remove line 1 next. This bounds that term by the contribution of the middle four lines plus at most three. If the middle four give at most five, we have $5+5+3=13$. If line 1 has become isolated, there is just the middle-four term and the bound is smaller still.

Suppose the middle four give six. Each of them has at least two distinct partners among the middle four by (3). In particular line 2 must have two rightward meetings there. In the original list it must meet 1 between these, and can have no other meeting since 1 occurs only once. In the term where removing 1 changes the state of 2, line 2 must acquire its mark precisely between its two middle meetings.

This condition cuts the apparent bound of three down to two. Call the middle lines $a,b,c,d$ as in (3). In the following table “choose” specifies the marked outgoing line.

| Name of line 2 | Restrictions in the term where 1 marks 2 |
| --- | --- |
| $a$ | At $ab$ choose $b$, at $ac$ choose $a$, at $bd$ choose $b$. Only $cd$ can branch. |
| $b$ | At $ab,ac$ choose $a$, at $bd$ choose $b$. Only $cd$ can branch. |
| $c$ | At $ac$ choose $a$. At $bd$ choose $b$ to leave $d$ free for $cd$. Only $ab$ can branch. |
| $d$ | After $ab,ac$ the line $c$ must be free for $cd$. Only states $a,ab$ remain, and later choices are forced. |

A repeated middle meeting cannot involve line 2 because its two rightward meetings already have distinct partners. Repetitions on other lines give no new choices. The optional $ad$ cannot involve line 2 when present. In the two remaining rows, $b$ and $c$, the line $a$ is marked by the time of $ad$, so this meeting gives no new branch either. We obtain $5+6+2=13$. This proves the bound for losses of just one color.

### When both colors are missing

The two diagonal coordinates $u,v$ have the same parity at any center. Thus the lost readings in each list split by color without knowing the pairings. If the less frequent color loses one center, recover it directly. If it loses two centers, try the at most two pairings and then apply the one-color bound. These cases give at most $4,6,10$ completions for four, five and six losses, respectively.

Only a split of three and three remains. If one color has a repeated reading in either list, that color has at most three pairings. Otherwise the smallest missing $u$ occurs once, since the two colors have opposite parity. By the first-ambiguous-layer argument after (1), that center has at most two possible positions. The other two of its color have at most two pairings. In either case that entire color can be fixed in at most four ways. The remaining three losses of the other color have at most three completions. Thus this case gives at most twelve. This completes the proof through six erasures. $\square$

**What remains at seven.** The construction gives 21. If there are more, the tile must be a three-cell bar. Indeed the dimension theorem applies for $N\ge49$. Below 49 only $N=45$ has more than one nonstrip factorization, and its two meshes differ, allowing at most 15 common centers by [the mesh bound](Recovery-Distance.md#an-odd-square-with-unknown-tile-shape). Every other nonsquare shape has $d_0\ge4$, so (1) gives at most 16.

For three-cell bars with all seven losses of one color, exceeding 21 would require seven lines with a cycle in the meeting graph. The splits $1+6$ and $2+5$ give at most 13 and 16. For a split $3+4$, any repeated missing reading of the three-point color gives at most $3\cdot5=15$. If that color supplies the least missing $u$ and its readings are distinct, the first ambiguous layer gives at most $2\cdot2\cdot5=20$. Rotating the frame applies the same argument at all four extremes. Thus in any remaining two-color example the three readings of the smaller color must lie strictly between the extremes of the other color in **both** projections. These restrictions leave the general seven-loss maximum open.

## At 27 tiles the square can be unknown

The maxima for zero through five erasures at $N=27$ are still

$$
1,\ 1,\ 2,\ 3,\ 5,\ 8 .
$$

Here we give the reduction to two frame positions and the finite computation. In a $9\times9$ square of vertical three-cell bars, erase consecutive even-indexed centers on the middle row of centers, starting with column zero. The other two complete rows of centers force their tiles. The corner pair and a nearest pair still give equality in (2). Hence the band construction supplies the lower bounds with the square unknown.

For the upper bounds the [lattice recovery theorem](Recovery.md#the-lattice-survives) applies since $5<\sqrt{27}$. Thus all candidates use the same unit mesh, directions and tile, and frame centers differ by integer vectors. In a complete diagonal list, the sets of values with multiplicity at least one, two and three are intervals of respectively 15, 9 and 3 consecutive integers. Translating the list by $s$ integer steps costs

$$
\min(|s|,15)+\min(|s|,9)+\min(|s|,3)
$$

readings, since the multiset intersection can be computed level by level. A displacement $(h,k)$ of the frame translates the two lists by $h+k$ and $h-k$. With at most five losses both translations have absolute value at most one. Hence two distinct positions differ by one axial step and there cannot be a third. Rotating the whole arrangement if needed, use a base square and a second one shifted one step to the right.

**Finite test.** The recursion in [the projection chapter](Recovery-Projections.md#finding-the-required-lines) lists 37,160 center sets in the base square. Keep all of them in a fixed order followed by the translated list, restricting the latter sets to the original square. In any possible list of answers choose its earliest member $A$ in the base square. When only one position occurs take that position as the base. For each later member $B$ put $D_B=A\setminus B$. If the erased subset of $A$ is $U$, then $B$ qualifies exactly when $D_B\subseteq U$.

To retain just the $B$ with $|D_B|\le5$, form for each cell $t$ the set $Z_t$ of indices whose center set contains that cell. Start $E_0,\ldots,E_5$ all equal to the indices after $A$. For each $t\in A$ update simultaneously by

$$
E'_0=E_0\cap Z_t,\qquad
E'_j=(E_j\cap Z_t)\cup E_{j-1}\qquad(1\le j\le5).
$$

The set $E_j$ allows at most $j$ missing points among the centers processed. At the end group the indices of $E_5$ by their exact difference $D_B$, with frequency $f(D_B)$. Generate all unions of these differences of size at most five, including the empty union. For each union $U$ the number of compatible answers from this part of the ordered list is

$$
1+\sum_{D\subseteq U} f(D).
$$

It suffices to use these unions. For any set of compatible answers the union of their differences from $A$ is contained in the original erased subset. Restoring the other points loses none of those answers. Conversely further erasures cannot decrease a list size, so the maximum over unions of size at most $e$ is also the maximum for exactly $e$ losses. Distinct full translated tilings must still count separately even if restriction to the base square gives identical sets. This is why the test keeps frequencies.

The [enumeration](../../Code/Square-Tilings/recovery.py) uses integer bit sets for the simultaneous updates and returns the six maxima above. This computation concerns the unknown-frame bound at 27 tiles. The bounds for arbitrary fixed squares through six losses were proved without enumeration.

## Running the exact checks

In [the square code directory](../../Code/Square-Tilings/) run the following with Python 3.10 or later and assertions enabled.

```sh
python -B recovery.py --lists
```

Omitting `--lists` skips the last search. The default checks reconstruct damaged pictures in rational coordinates and perform the lifted-point tests for nine and 27 tiles. The code writes no files and uses only the standard library.

The function `recover(N, points)` implements the [mesh and diagonal reconstruction](Recovery.md#locating-the-frame-and-listing-all-completions) for integer or rational points with at most $\lfloor\sqrt N\rfloor$ erasures. For example, in the same directory the following lists the three possible five-column pictures embedded in the nine-unit square.

```python
from recovery import recover

points = [(x, y) for x in range(9) for y in (1, 4, 7)
          if y != 4 or x not in (0, 2, 4)]
answers = list(recover(27, points))
assert len(answers) == 3
for origin, step, side, p, q, tiles in answers:
    print(origin, step, side, p, q)
    print([tile for tile in tiles if tile[1] in (3, 4, 5)])
```

The origin returned is the center of the lower left unit cell. The step is the physical vector of a single mesh interval to the right. Its counterclockwise quarter turn gives the upward step. All other sizes are in mesh units, and a tile is recorded by the column and row of its lower left cell followed by width and height. The implementation tries possible pairings of the missing diagonal readings, then checks actual coverage. It is intended for exact small examples. The branching lemma bounds the number of valid answers, while unsuccessful trials may be much more numerous.

## One point in the wrong place

Suppose exactly one center of a nonstrip odd square tiling has been moved, giving $N$ distinct observations. Assume at least one explanation exists. The [recovery theorem](Recovery.md#locating-the-frame-and-listing-all-completions) determines the frame and tile, since two explanations share at least $N-2$ points. We can say exactly when a second explanation occurs.

Any two distinct originals must differ by a turn of three parallel bars. Their $N-2$ common points must all be in the observations, together with one of the two exclusive points from each original. There are at most two originals, since every pair would have vertical bar counts differing by three. The parity of the vertical count therefore suffices as a check bit. The turn shows that one bit can be necessary. If the misplaced point coincides with a genuine point, discard the duplicate and use single-erasure reconstruction instead.

Take the frame center as origin. For either $\lambda=x+y$ or $\lambda=x-y$ compute

$$
A=\sum_{\mathrm{observed}}\lambda,\qquad
B=\sum_{\mathrm{observed}}\lambda^2-\frac{N(2S^2-a^2-b^2)}{12}.
$$

The subtracted term is the complete sum of squares. For a uniform point of the frame the variance of $\lambda$ is $2S^2/12$, and within each tile its variance about the corresponding center value is $(a^2+b^2)/12$ in either orientation. If the false and erased readings are $F,E$, then $A=F-E$, $B=F^2-E^2$. For $A=0$ the list is unchanged. Otherwise

$$
F=\frac{B/A+A}{2},\qquad E=\frac{B/A-A}{2}.
$$

If both lists change, intersect the two false lines to find the false point and the two erased lines to find its true location. Otherwise just one list changes. Denote the extra line by $L_+$ and the deficient one by $L_-$.

**Two answers occur precisely under the following conditions.** We have $b=3a$, and the data contain three points $C,C+f,C+g$ where $f,g$ are perpendicular axial vectors of length $a$. Both $C+f,C+g$ lie on $L_+$ and both $C-f,C-g$ lie on $L_-$. Necessity follows by looking at the two exclusive pairs of a turned square.

For sufficiency a true tiling cannot contain this short right angle. A horizontal pair at distance $a$ would force the middle tile to be vertical, and the vertical pair would force it to be horizontal. The false point must therefore be one of the two ends on $L_+$. If it is $C+f$, keeping the other diagonal reading fixes its original position at $C-g$. The three centers $C-g,C,C+g$ force parallel bars filling one square. Turn it to obtain the second answer, which instead moves $C+g$ back to $C-f$. Both forward displacements are $f+g$. Even knowing the error vector does not resolve the ambiguity.

When there is no such second answer one can test each observed point on $L_+$ by moving it to $L_-$ while retaining its other diagonal reading. There are at most $k+1$ trials by [the multiplicity bound](Recovery.md#reading-the-size-of-the-square). Verify each completed set by the leftmost-center rule. A short right angle by itself is insufficient. In the vertical grid $\{0,\ldots,8\}\times\{1,4,7\}$, moving $(8,7)$ to $(0,2)$ produces one at $(0,1)$ but changes both diagonal lists.

**Counting misleading moves.** In a three-cell bar tiling of a $3k\times3k$ square, count maximal runs of bars aligned side by side along the short direction, with lengths $t$ in bars. Each group of three consecutive bars in one run permits four misleading displacements. Move either outer center to either of the two new outer centers of the turned square. No displacement is counted twice. In the resulting ambiguous data any short right angle must contain both possible false points, which are its hypotenuse endpoints. The other possible right-angle vertex $C+f+g$ is a noncenter cell of the turned square. Hence the right angle and the square are unique. The number of ordered misleading moves is

$$
4\sum_{\mathrm{runs}}\max(0,t-2)\le4(N-2k).
$$

Indeed $\sum t=N=3k^2$, $t\le3k$ and $\min(t,2)\ge2t/(3k)$. Equality requires every run to cross the whole square. Perpendicular full runs would intersect, so just the two pure grids attain equality. Each individual center has at most four misleading destinations, its four diagonal neighbors.

## If strips are also admitted

After one erasure the survivors of a nonstrip tiling cannot be collinear. Its four distinct corner centers are exposed by the four diagonal extrema and at least three remain. A strip picture is an arithmetic progression of $N$ points with spacing the strip width, and the square side is $N$ times this spacing. For odd $N\ge5$ a single double gap determines the missing midpoint. Uniform remaining gaps give exactly two extensions. At $N=3$ two survivors allow both extensions and insertion of a midpoint with a different scale.

For one misplaced point with $N$ distinct observations, strip and nonstrip originals cannot coexist. A line contains at most $1+\sqrt2(m-1)<N-2$ centers of a nonstrip picture, by the minimum separation $a$, the coordinate spans at most $S-a$ and $n\ge3$. Two originals would have to share at least $N-2$. Among strip originals the sharp worst-case list sizes are

| Odd count | Maximum after one misplacement |
| --- | ---: |
| $3$ | $9$ |
| $5$ | $4$ |
| $N\ge7$ | $3$ |

At three points, choose either pair to be genuine and insert its midpoint or extend at either end. Noncollinear observations give all nine answers. For $N\ge5$ noncollinear observations allow at most one line containing $N-1$ of them and at most two completions on that line. Thus consider collinear observations.

For $N\ge7$ any two candidate progressions have more than $(N+1)/2$ points in common. If their spacings differed, successive common points in the finer progression would be at least two steps apart, impossible. With equal spacings the starting positions differ by at most two steps. The observations $\{0,2,3,\ldots,N\}$ allow starts $0,1,2$.

At five points, different spacings require the three common points to be every other point of the finer progression. The spacing ratio is two and there cannot be a third spacing. Normalize the finer progression to $0,1,2,3,4$. The observations include $0,2,4$, one of $1,3$ and another even integer. A spacing-two candidate must contain all four even observations, allowing at most two starts. A spacing-one candidate must include three successive even integers from these four, again giving at most two starts. The observations $\{0,2,3,4,6\}$ attain four, with starts $0,2$ at spacing one and $-2,0$ at spacing two.
