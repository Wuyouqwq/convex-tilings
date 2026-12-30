# Reconstructing a square when some centers are missing or misplaced

[Contents](README.md) · [The complete set of centers](Centers.md) · [The distance multiset](Distances.md)

A square is divided into 25 congruent convex tiles and their centers are marked. Erase all the lines and four of the points. Unless the original tiling consisted of parallel strips spanning the square, the 21 surviving points still determine the square in its original position and every tile inside it. With 75 tiles, erasing just two points can make the answer ambiguous.

The difference comes from two ways of losing information. We can slide the entire frame by one column, or turn a smaller square inside it. In the second operation the center of one tile stays put even though the tile turns.

## The sharp threshold

Let $N$ be a known odd composite integer. The tiles are congruent compact convex sets of positive area, with disjoint interiors and union a square. Neither the square nor the tile is given. We exclude tilings by $N$ parallel strips spanning the square. Every candidate reconstruction must satisfy these same conditions. The data are distinct, unlabelled points in the plane. An erasure removes a center and a misplacement replaces a center by an arbitrary point. We allow at most $e$ erasures and at most $t$ misplacements.

For a tiling $P$ write $C(P)$ for its centroid set. For two tilings define

$$
d(P,Q)=N-\lvert C(P)\cap C(Q)\rvert .
$$

This counts the points exclusive to **each** set. We compare points in their given positions, without translating or rotating either picture.

**Theorem.** Let $\ell$ be the smallest prime factor of $N$. The minimum distance between distinct admissible tilings is

$$
D_N=\begin{cases}
\ell-1 & \text{if }N/\ell\text{ is a square},\\
\ell & \text{otherwise}.
\end{cases}
$$

Guaranteed unique reconstruction holds exactly when

$$
e+2t<D_N.
$$

In the first case every pair at minimum distance differs by a quarter turn of a square of $\ell$ parallel bars of aspect ratio $\ell$. In the second case it differs by moving a complete outer row or column to the opposite side. In particular one missing center is always recoverable. Allowing strips would reduce the minimum distance to one, since a row of equally spaced centers can move by one spacing.

By [odd rigidity](../Odd-Congruent-Tilings/odd-rigidity.md), the tiles are rectangles parallel to the frame. Write $S$ for the frame side and $a\le b$ for the tile dimensions. By the [whole-side argument](Grids.md#a-graph-of-whole-sides), both divide $S$. Put

$$
m=S/a,\qquad n=S/b,\qquad
k=\gcd(m,n),\qquad m=kq,\quad n=kp .
$$

Then for some $c>0$,

$$
a=pc,\qquad b=qc,\qquad S=kpqc,\qquad
\gcd(p,q)=1,\qquad N=mn=k^2pq .
\tag{1}
$$

All the integers here are odd. Since $m\ge n>1$, we have $n\ge\ell$. In units of $c$ every tile corner lies on the integer grid based at a frame corner. Indeed, a generic line through the tile parallel to either axis cuts a sequence of intervals of integer lengths starting at the frame. Thus all centers, including the frame center, lie on one translate of this grid.

We only need to compare candidates with $d\le\ell$. For **both** candidates the common point set has lost at most $n$ points, using each candidate's own $n$. This observation lets us recover the two dimensions by elementary counting.

## Enough closest pairs survive

**Lemma 1.** There are at least $n+1$ pairwise disjoint pairs of centers at distance $a$.

A grid gives $n\lfloor m/2\rfloor$ such pairs along the short direction. For the only small exception, a $3\times3$ grid of squares, pair successive cells on a path running back and forth along the three rows to get four pairs.

Suppose both orientations occur. Then $k\ge3$ by [the grid criterion](Grids.md#turning-one-cell), and $q\ge p+2$. Call a tile horizontal if it has width $b$. We construct pairs from the bottom up, using only centers strictly below midheight. We will get at least $(n+1)/2$ pairs. Repeating from the top gives the lemma.

On the bottom wall, pair consecutive vertical tiles in each run, leaving at most one unused in each run. Pass each maximal horizontal run to the following procedure. Suppose we receive a row of $h$ horizontal tiles, side by side on a common base. At either end there is a wall or a vertical tile extending above the row. Thus the tiles resting on the row cover exactly its width. They all start at its top level. A tile crossing an end would meet a wall or the blocking tile.

* Pair neighboring vertical tiles of this new layer within each vertical run.
* At either end, pair the horizontal tiles of the end run with the horizontal tiles immediately below them, starting at the same end. If the whole layer is horizontal, do this just once.
* Pass up only the horizontal runs between two vertical runs.

Every new pair has separation $a$. Runs passed on have unused tiles and disjoint horizontal ranges. Each has the two required obstructions at its ends.

Here is why there is always room to read the next layer. Every width being read is a multiple of $b$, including the initial width $S$. If a layer contains $v$ vertical tiles, $b\mid va$, so $q\mid v$. A layer with any vertical tiles spends at least $qa=pb$ of the width on them. Number the bottom layer zero. Layer $j$ starts at height $ja$. For layer $j\ge1$ to be read, at least $b$ must remain after $j-1$ such losses from width at most $S=kpb$. Thus $j\le k$. All centers used have height at most

$$
ka+b/2\le S/2,\qquad
\frac{2}{q}+\frac{1}{kp}\le1 .
$$

We treat equality below.

For a received row of $h$ tiles let $M$ count all pairs obtained from it and its descendants. We claim $2M\ge h+1$. If the next layer is all horizontal, $M=h$. Otherwise let its $v\ge q$ vertical tiles form $r$ runs. Let $z$ count the horizontal tiles at the two ends and $h_i$ the lengths of the $r-1$ internal horizontal runs. The latter are strictly shorter than $h$. Induction gives

$$
\begin{aligned}
2M&\ge v-r+2z+\sum_i(h_i+1)\\
   &=v-1+2z+\sum_i h_i\ge h+1,
\end{aligned}
$$

since $h=pv/q+z+\sum_i h_i$ and $v(1-p/q)\ge2$. If the bottom layer is horizontal, apply this to $h=n$. Otherwise, for $r$ bottom vertical runs there are at least $r-1$ horizontal runs, **all** passed up. The same estimate with $z=0$ and all these runs in the sum gives at least $(n+1)/2$ pairs.

A center can lie at midheight only if $k=q=3$, $p=1$, and layer three is reached. In units of $c$ the initial width is nine. The bottom must be all horizontal. Layers one and two must each spend just three units on vertical tiles, split on either side of the run passed up. Their vertical runs therefore have sizes one and two in some order. These two layers already give two pairs strictly below midheight, as required. This finishes the proof of Lemma 1.

Two rectangles have disjoint open projections on at least one axis. Their centers are at least $a$ apart, with equality only along a frame axis. Even after deleting $n$ points one of the pairs of Lemma 1 remains. A closest surviving pair reveals $a$ and both axes up to interchange and sign.

## Two diagonal projections

Fix either choice of oriented frame axes, with an arbitrary origin. For each center $(x,y)$ record the two numbers

$$
u=x+y,\qquad v=x-y.
$$

Keep multiplicities in each list. For a fixed frame and tile the two complete lists are independent of the tiling.

To see this, give the lower left and upper right corners of each tile sign $+1$, the other two sign $-1$. The signed sum over all tiles equals the signed sum at the four frame corners. This follows by extending the edges to a rectangular grid and cancelling within the subdivisions. Write $[w]$ for a point mass at $w$. A tile whose lower left corner has coordinate sum $w$ contributes

$$
[w]-[w+a]-[w+b]+[w+a+b]
$$

to the signed list of coordinate sums, in either orientation. Two different multisets of starting values $w$ would differ at a smallest value, where no term from a larger value could help cancel the difference. Thus the list of starting values is fixed. Adding $(a+b)/2$ gives the list for $u$. Reflection gives the other list.

In particular the ordinary grid gives the full $u$ list as

$$
u_{\min}+ia+jb,\qquad 0\le i<kq,\quad 0\le j<kp.
\tag{2}
$$

The corresponding formula holds for $v$ with its own minimum.

**Lemma 2.** Two candidates with $d\le\ell$ have the same axes, tile dimensions and frame side.

Use the common points throughout. Lemma 1 gives the same $a$ and axes. The complete $u$ list has exactly $p$ residue classes modulo $a$, determined by $j\bmod p$. Each contains $k^2q>kp=n$ readings, so none disappears. This determines $p$ and hence $c=a/p$.

Within one such class, write $j=r+tp$ for $0\le t<k$. After an additive shift and division by $a$, the readings form $k$ integer intervals of $kq$ entries each, starting at $0,q,\ldots,(k-1)q$. Their multiplicities are

$$
1,2,\ldots,k-1,k,k-1,\ldots,2,1,
$$

each value in the displayed sequence occupying $q$ consecutive positions. For $k=1$ there is just one block. To lower the maximum multiplicity to $k'<k$, the total number of readings to delete over the $p$ classes is at least

$$
pq(k-k')^2 .
$$

If a second candidate had this smaller $k'$, then $k^2q=(k')^2q'$. Write $k=gu$, $k'=gv$ with $\gcd(u,v)=1$. Thus $v^2\mid q$ and $u-v\ge2$ by oddness. The deletion bound becomes

$$
pq(k-k')^2\ge4p(k')^2>k'p=n'\ge\ell ,
$$

a contradiction. Hence $k$ is the same, and (1) recovers $q,b,S$. For reconstruction one can simply try the finitely many factorizations in (1). $\square$

## Locating the frame

**Lemma 3.** If $d\le\ell$ and the frames differ, then $d=n=\ell$. The tilings differ only by moving one complete row or column to the other side.

Use a common center as origin. The coordinates of the frame center $O$ belong to $c\mathbb Z$. We first determine them modulo $a$. For $p=1$ this is automatic. Suppose $p\ge3$, so $p<q$ and $d\le n<m$.

This time group (2) modulo $b$. There are $q$ groups, given by $i=r\bmod q$, $0\le r<q$. In each group take the $j$th level, meaning the set of readings of multiplicity at least $j$, for $1\le j\le k$. In the complete list this is a progression of step $b$ with endpoints

$$
u_{\min}+ra+(j-1)pb,\qquad
u_{\max}-(q-1-r)a-(j-1)pb.
$$

Indeed the group consists of $k$ progressions of $kp$ entries shifted successively by $pb$. Even the last level has $p$ entries. The $2kq=2m$ endpoints are therefore all distinct, including across levels.

Let $T=u_{\max}-u_{\min}=2S-a-b$, known from Lemma 2. In every surviving nonempty level let its least reading cast a vote after adding $T/2$, and its greatest after subtracting $T/2$. Count votes modulo $a$. All original endpoints vote for $u(O)$ since the two inward offsets are multiples of $a$ and the complete list is symmetric about $u(O)$. A deletion destroys at most one original endpoint vote. Missing levels abstain. At least $2m-d>m$ correct votes remain out of at most $2m$ votes. The same calculation recovers $v(O)\bmod a$. In units of $c$, division by two modulo the odd integer $p$ recovers both coordinates of $O\bmod a$.

The mean of all $N$ centers is $O$ by equal areas. Each coordinate of the mean of the common centers differs from the corresponding coordinate of $O$ by at most

$$
\frac{d(S-a)}{2(N-d)}\le\frac a2 .
$$

Equality requires $d=n$, since $Na=nS$. Thus if the two frame centers differ, some coordinate differs by exactly $a$ and $d=n=\ell$.

Say the second frame is shifted to the right by $a$. The sum of the horizontal coordinates of its exclusive centers exceeds the first sum by $Na=nS$. Each of the $n$ differences, under any pairing, is at most $S$. All must equal $S$. With the first left wall at $x=0$, the exclusive centers are therefore at $x=a/2$ and $x=S+a/2$, respectively. They belong to tiles of width $a$ filling whole columns of height $nb=S$. A simultaneous vertical shift is impossible, since then every exclusive center of a column would have the same height. What remains has the same region, dimensions and centers in the two pictures. [Recovering the leftmost tile successively](Centers.md#drawing-one-tile-at-a-time) gives identical tilings there. $\square$

## How many tiles must change in a fixed frame?

The remaining problem is subtle because two tiles may have the same center and different orientations. First we count tiles that change, even if their centers stay put.

**Lemma 4.** Suppose two different tilings of the same rectangle use axial $p\times q$ tiles, with coprime integers $1\le p<q$. On deleting all tiles common in both position and orientation, at least $q$ tiles remain in each picture.

Use integer coordinates from the lower left corner of the frame. Call the remaining tiles changed. We first prove a fact about bars of size $1\times q$. Index unit cells by their lower left corners. In either tiling, at least one of the following sets contains all residues modulo $q$.

* The row indices of changed horizontal bars.
* The column indices of changed vertical bars.

Suppose the first picture misses a row residue $s$ and a column residue $r$, respectively. Every cell of residue $(r,s)$ belongs to an unchanged bar. There must be a cell whose bar direction changes. Otherwise each maximal run of cells of one direction, read along that direction, has a unique subdivision into bars. Write $(u,v)$ for the residue of a cell changing direction. Then $u\ne r$ and $v\ne s$. Indeed, for $u=r$ the vertical bar covering this cell in one picture would meet a cell of residue $(r,s)$, forcing that bar to be common. The horizontal argument excludes $v=s$.

Extend the two tilings to the plane by translating the first tiling to every other copy of the rectangular frame. They differ only inside the original frame. Mark the following four residue classes of cells, using their centers as marks.

| Residue | Position in the square grid of mesh $q$ with vertices of residue $(u,v)$ |
| --- | --- |
| $(u,v)$ | A vertex |
| $(r,v)$ | One point inside each horizontal edge |
| $(u,s)$ | One point inside each vertical edge |
| $(r,s)$ | One point inside each face |

A bar meeting any mark contains exactly two marks. It pairs a vertex or a face with an incident edge. Thus each picture gives a perfect matching of all vertices and faces to all edges. The face matches agree because their bars are unchanged. The vertex at the chosen cell changes its match.

The difference of the two matchings is finite and consists of alternating cycles. Since the faces have fixed matches, one such cycle is a simple grid polygon through vertices and edges. In the first matching every edge on the polygon is paired with a vertex on the polygon. Write $F,V,E$ for the numbers of faces inside, vertices strictly inside and edges off the boundary on the inside, respectively. Euler's formula for the disk gives

$$
E=F+V-1 .
$$

But each of those $F+V$ faces and vertices must be paired to a different one of the $E$ edges. This contradiction proves the assertion about bars.

We reduce general $p$ to this case. Suppose the bottom coordinates of the changed horizontal tiles of the first picture miss a residue $s\bmod q$, and the left coordinates of its changed vertical tiles miss $r\bmod q$. We will rearrange the coordinates without losing the tiling identities.

On the horizontal axis write each integer uniquely as

$$
z=r+ip+jq,\qquad 1\le i\le q,\quad j\in\mathbb Z,
\qquad f_r(z)=i+jq .
$$

This is a bijection permuting the residue classes modulo $q$. A positive step $q$ remains $q$. A positive step $p$ becomes one except at a starting coordinate congruent to $r$, where it becomes $1+q(p-1)$. Use $f_s$ on the vertical axis.

Apply these two maps to all rectangle corners. Each tile remains a rectangle of positive dimensions. The image frame does too, because its sides are sums of positive steps along tiled walls. Although the maps need not be monotone on the whole axis, the signed corner identity used for (2) holds in the plane and survives any such coordinate permutations. Summing the signed masses southwest of an interior point of each unit cell gives its coverage multiplicity. Thus both new pictures tile the image frame exactly.

Common tiles still coincide, and distinct rectangles remain distinct. Every changed tile in the first picture now has area $q$. In the second each has area at least $q$. Both the number of changed tiles and their total area agree, so every changed tile in the second picture is a bar too. Subdivide the common rectangles identically into bars along their preserved dimension $q$. The changed bars of the first picture still miss one residue in each of the two tests, contradicting the bar assertion. Some set of starting coordinates must therefore contain all $q$ residues, proving Lemma 4. $\square$

## Centers that stay put when their tiles turn

Use units of $c$ again. Keep the frame and tile dimensions fixed. A square tile admits only the grid. For $p<q$, call a common center *turned* if the directions of its two tiles differ. If there is no turned center, every changed tile has an exclusive center, so Lemma 4 gives $d\ge q$.

**Lemma 5.** If there is a turned center, then $d\ge p+q-2$. When $p=1$ and $d=q-1$, the two pictures differ just by turning a $q\times q$ square of parallel bars.

Choose a leftmost turned center $O$ and make it the origin. Since $p,q$ are odd, all unit cell centers have integer coordinates in this system. Call the tilings $P,Q$, choosing $P$ to have a vertical tile at $O$. Follow the line $y=0$ from the left wall up to the left edge of the tile at $O$ in each picture. Discard common tiles. Every tile still counted has its center strictly to the left of $O$, so that center is exclusive. A common tile met on one walk is also met on the other, since it cannot overlap either tile at $O$.

Let $i,j$ be the counts in $P$ minus the counts in $Q$ for widths $p,q$ respectively. The difference between the two distances walked is $(q-p)/2$. Hence

$$
ip+jq=(q-p)/2,\qquad
2i+1=tq,\qquad 1-2j=tp
$$

for an odd integer $t$. Together the walks count at least

$$
|i|+|j|\ge J,\qquad J=(p+q-2)/2
$$

exclusive centers. Repeat from the right, top and bottom, selecting an extreme turned center for each walk. These four counts are disjoint. For example every tile counted from the left lies strictly to the left of all turned centers, so it cannot meet the vertical line through any one of them. Thus $2d\ge4J$.

Suppose now $p=1$ and $d=q-1$. Each pair of walks counts exactly $J=(q-1)/2$ tiles, and the four counts exhaust all exclusive centers. On the left, equality in the integer estimate requires $t=1$. The whole count consists of $J$ vertical bars of $P$. They cover the unit cells of row zero from $x=-J$ through $-1$, since the horizontal bar of $Q$ at $O$ rules out common bars there.

Consider the vertical bar of $P$ in column $-J$ just counted. Its cell in row zero belongs to the bar at $O$ in $Q$. Its other $q-1$ cells must all be covered in $Q$ by bars with exclusive centers. Indeed they cannot be covered by a common bar. A vertical bar there would have center to the left of $O$. A horizontal bar reaching this column from a turned center would have center $(0,y)$ with $0<|y|\le q-1$, making two vertical bars of $P$ overlap in column zero.

The count from the right cannot reach column $-J$. Thus the top and bottom counts, together just $q-1$ bars, have to cover those $q-1$ cells. Any vertical bar in one of those counts would be in a column through a turned center and could not reach column $-J$. All $q-1$ bars must therefore be horizontal bars of $Q$, one through each cell. Let $y_{\min},y_{\max}$ be the extreme heights of the turned centers. As on the left, the top and bottom walks each force a consecutive run of $J$ bars. Their outermost rows are $y_{\min}-J$ and $y_{\max}+J$. Both meet the same vertical bar, so the row difference is at most $q-1=2J$. Thus $y_{\max}=y_{\min}$. Interchanging the axes and renaming the two pictures if necessary gives the same conclusion for the columns. Only $O$ is turned.

There are now exactly $q$ changed bars in each picture. In $P$ they are vertical, one in each column from $-J$ to $J$. In $Q$ they are horizontal, one in each row from $-J$ to $J$. The common changed region is contained in the intersection of those columns and rows and has area $q^2$. It fills that square. $\square$

## Minimum distance and reconstruction

Take two different admissible tilings with $d\le\ell$. By Lemmas 1–3 either they differ by moving a whole column or row at cost $\ell$, or they have the same frame and tile dimensions.

In the latter case $p<q$. If $p>1$ then $p\mid N$ gives $p\ge\ell$, and both $q$ and $p+q-2$ exceed $\ell$. This contradicts Lemmas 4 and 5. Thus $p=1$. Now $q$ is a divisor of $N$ greater than one and $q-1\le d\le\ell$. Oddness forces $q=\ell$. In particular $N/\ell=k^2$, and the only way to attain $d=\ell-1$ is the square turn in Lemma 5.

Both obstructions really occur.

* Use a grid with $m=N/\ell$ columns and $n=\ell$ rows. Translate the leftmost column just beyond the right wall, leaving the other columns fixed. This changes the frame and costs $\ell$ centers.
* If $N/\ell=k^2$, then $k\ge3$. Divide the square into $k^2$ square cells, each filled by $\ell$ parallel bars. Turn the contents of one cell by a quarter turn. The old and new centers within it have just the middle point in common, giving distance $\ell-1$.

This proves the minimum and the equality statements. For $N=25,45,75$ the distances are respectively $5,3,2$.

Finally, any two candidates giving the same observation have at least $N-e-2t$ centers in common. Indeed if the observed size is $N-h$, at most $t$ of those $N-h$ points are foreign to each candidate and $h\le e$. Thus $e+2t<D_N$ suffices. For sharpness take a minimizing pair. Keep its common points and erase $\min(e,D_N)$ exclusive points from each picture. Put $r=\max(0,D_N-e)$. If $e+2t\ge D_N$, then $r\le2t$. Choose a common observation by adding $\lfloor r/2\rfloor$ points exclusive to one picture and $\lceil r/2\rceil$ exclusive to the other. The erasures can avoid the selected points of each picture. Each picture needs at most $t$ misplacements of the remaining exclusive points to give exactly that observation. $\square$

**A finite reconstruction procedure.** In the unique range, temporarily set aside each possible subset of at most $t$ suspect observations. In at least one trial the remaining points are all genuine, with at most $e+2t$ genuine centers absent. Find a closest pair and try the finitely many choices in (1). Use the two level votes and the mean to recover the frame. Subtract the observed diagonal readings from each of the two complete lists, rejecting negative multiplicities. Pair the two remaining multisets in every possible way and invert $u=x+y,v=x-y$. For each completion apply [the leftmost-center test](Centers.md#drawing-one-tile-at-a-time), checking containment, disjoint interiors and coverage. Finally compare the proposed full set with the original observation to enforce the error budgets. Every genuine solution occurs in this finite list and the theorem makes it unique.

For one erasure the two missing diagonal readings are singletons, so there is no pairing choice. At the other extreme, the loss of an entire column can change the position of the frame without changing a single surviving tile.
