# How far must the tiles move to exchange two labels?

[Contents](README.md) · [The tiling graph and labels](Labelled-Motions.md) · [The fixed-square theorem](../../Paper/Odd-Congruent-Tilings/square-space.md)

Divide the unit square into $m\times m$ small squares, where $m\equiv2\pmod4$. Allow the common tile shape to vary continuously while the tiles still cover the square. In the resulting component the distance between **any two unlabelled tilings** is at most $3/m$. Yet if we label the tiles and ask only to exchange two opposite corners, returning all other labels to their original places, the shortest motion has length tending to **five**.

We prove this by giving a finite weighted problem for the exact cost of any permutation at a square grid. A second example, in a fixed rectangle, gives an exact ratio of the two distances at every size in the sequence.

## Length and the starting grid

Fix a rectangular frame with sides $m\rho,n\rho$, where $m,n$ are positive integers and $\rho>0$. Let $S$ be the grid of $m$ columns and $n$ rows of squares of side $\rho$. Number the cells by $(i,j)$ starting at $(0,0)$ in the lower left.

A tiling consists of $N=mn$ congruent compact convex sets of positive area, with disjoint interiors and union the frame. We allow reflections, partial edge contacts and T-junctions. We keep the positions of the tiles in the fixed frame. For unlabelled tilings use the bottleneck Hausdorff distance

$$
\delta(P,Q)=\min_{\phi:P\to Q\ {\rm bijective}}\ \max_{K\in P} d_H(K,\phi(K)),
$$

where $d_H$ denotes Euclidean Hausdorff distance. For a continuous motion $\Gamma$ on $[0,1]$ its length is

$$
\operatorname{Len}(\Gamma)=
\sup_{0=t_0<\cdots<t_k=1}
\sum_{i=1}^k\delta(\Gamma(t_{i-1}),\Gamma(t_i)).
$$

The intrinsic distance $d$ is the infimum of lengths of joining motions. All diameters below are intrinsic and refer to the unlabelled component containing $S$.

Labels follow whole tiles. For $N=1$ all motions are constant. For $N>1$ the least Hausdorff distance between two distinct tiles of a given tiling is positive, say $\eta$. Within $\delta$-distance $\eta/4$ the matching back to this tiling by nearby tiles is unique. In fact between any two tilings in that open ball the resulting matching has cost less than $\eta/2$, whereas any other matching has cost greater than $\eta/2$. Subdivide time into such neighborhoods to continue labels uniquely. This also proves that measuring length with the moving labels gives the same answer, by refining the partitions. For a permutation $\tau$ of the starting cells, write $\ell_S(\tau)$ for the least length of a loop at $S$ sending the label starting at $v$ to $\tau(v)$. Use infinity when it cannot be done.

## The weighted problem

**Theorem 1.** The value $\ell_S(\tau)$ equals the minimum total cost of a sequence of the following two operations whose product is $\tau$. Each operation can choose its own permitted partition of the grid.

**Straight bars at depth $r\ge1$.** Tile the entire grid by bars of $2^r$ consecutive cells in a row or column. Permute the labels within each bar independently. The cost for the whole operation is

$$
2\rho(2^r-2^{-r}).
$$

This operation is available exactly when $2^r$ divides $m$ or $n$. In particular, at depth one, a simultaneous set of swaps of neighbors must extend to a full domino tiling. The cost is $3\rho$.

**Quarter turns.** If $m,n$ are both even, partition the grid into the fixed $2\times2$ blocks with lower left indices $(2i,2j)$. In each block choose independently a cyclic shift by one place clockwise, one place counterclockwise or no shift. The cost for the whole operation is $2\rho$.

The empty sequence costs zero. In the first operation horizontal and vertical bars may occur in the same partition. In the second, even one block may turn while all others keep their labels in place.

To check the divisibility criterion, put $k=2^r$ and give cell $(i,j)$ weight $\exp(2\pi\mathrm i(i+j)/k)$. Each bar sums to zero. The whole grid has weight the product of two geometric sums of lengths $m,n$, so one of the lengths is divisible by $k$. The converse follows by parallel bars.

## Which continuous motions have to be considered?

We use the [description of the moving graph](Labelled-Motions.md#finiteness-and-the-moving-part) and its [incidences](Labelled-Motions.md#counting-cycles). Here the general rectangular frame causes no additional finiteness assumption. Put $L=\operatorname{lcm}(m,n)$ and repeat the entire tiling by translation in $L/m$ columns and $L/n$ rows to make a square of side $L\rho$. A matching can be repeated too, so this embeds any continuous motion in the tiling space of that square. The embedding is injective and its inverse on the image is continuous. For example, near any fixed image tiling the matched tiles stay in their respective copies, since each has a point strictly inside its copy at positive distance from the other copies.

The [square classification](../../Paper/Odd-Congruent-Tilings/square-space.md#two-kinds-of-arcs) and the moving graph theorem now give all the possible motions from the repeated grid. We recall the two types of edges.

In an **ordinary** edge the frame has a fixed tiling by congruent parent rectangles. In local coordinates a parent is $[0,W]\times[0,h]$. A central cut joins

$$
\left(\frac{W(1+z)}2,0\right),\qquad
\left(\frac{W(1-z)}2,h\right),\qquad 0\le z\le1,
$$

or uses the reflected cut. All parents use the same $z$ and each chooses its slope independently. The edge starts at a rectangular bisection and ends at a diagonal bisection. At the latter the two triangular tiles are paired by their hypotenuse, fixing the parent. We may continue along the edge with the other base direction, from this diagonal to the perpendicular rectangular bisection.

In a **four-tile** edge each parent is a square of side $\sigma=2\rho$. With $a_z=\sigma(1+z)/2$, its lower left tile has vertices

$$
(0,0),\qquad(a_z,0),\qquad(\sigma/2,\sigma/2),\qquad(0,\sigma-a_z)
$$

or their reflections in the diagonal $x=y$. The other tiles are its successive quarter turns about the center. The handedness can be chosen separately in every parent. The ends are $S$ and the tiling by triangles from each parent center to its four sides. These edges meet the ordinary graph only at $S$.

In the repeated square all copy boundaries must remain seams. At an interior point of an ordinary edge the internal cut of each parent is sloping, so no horizontal or vertical copy boundary can cross a parent interior. The same holds for the four sloping cuts in an open four-tile edge. Hence the parents used on each such edge restrict to whole parents in the original frame. A four-tile edge requires both $m,n$ even, and its blocks are aligned with the frame. The permitted edges have the same endpoints upon restriction.

More explicitly, in the finite square graph an interior point of an edge coming from a repeated tiling determines its parents, cuts and slope choices. Those data repeat identically in all the copies, so the entire closed edge repeats. The inverse image of the repeated tilings in this graph therefore consists of whole edges and vertices. This proves that there are no extra paths to consider in the original frame. The metric calculations below take place in that frame.

## The actual length of an edge

**Lemma 1.** On one closed edge with fixed choices, let $w=W$ for an ordinary edge and $w=\sigma$ for a four-tile edge. Then

$$
\delta(P_z,P_{z'})=d(P_z,P_{z'})=\frac w2|z-z'|.
$$

Assume $z'\ge z$ and put $\Delta=w(z'-z)/2$. Corresponding vertices move by at most $\Delta$, so using the same convex combinations on the two tiles gives the upper bound, even when some vertices coalesce. To prove the lower bound we must allow an arbitrary rematching.

On an ordinary edge take the parent at the lower left corner of the frame and call its base direction horizontal, interchanging axes if necessary. Write $a_z=W(1+z)/2$. The tile on the left projects horizontally onto $[0,a_z]$. Every target tile with horizontal bases has horizontal projection of length $a_{z'}$, so its right endpoint is at least $a_{z'}$. This already gives a difference of at least $\Delta$.

A target with vertical bases belongs to another parent. The two parent rectangles have disjoint open projections on some axis. On that axis the tile projections also have disjoint interiors. The Hausdorff distance of two such intervals is at least the larger of their lengths. If this is the horizontal axis, the first tile has width $a_z$. If it is vertical, the target has height $a_{z'}$. Both are at least $\Delta$. Orthogonal projection cannot increase Hausdorff distance.

On a four-tile edge both coordinates of the lower left tile are at most $a_z=\sigma(1+z)/2$. Every target has projection length $a_{z'}$ on at least one axis and all coordinates are nonnegative. Once again that tile must move by at least $\Delta$ under every matching.

The direct distance is thus $\Delta$. Monotone travel along the edge has this length by additivity of the parameter differences. Every other motion between these endpoints costs at least their direct distance. $\square$

## An ordinary excursion stays inside a partition into bars

Starting at $S$, pair the squares into dominoes. From this rectangular bisection pass through a diagonal to the perpendicular rectangular bisection of each domino. Call this full passage one step. The new tiles have sides $2\rho$ and $\rho/2$. More generally at depth $j$ the rectangular tiles have sides

$$
a_j=2^j\rho,\qquad b_j=2^{-j}\rho .
$$

A step out from depth $j-1$ uses parents of sides $a_j,b_{j-1}$. By Lemma 1 its two edges have lengths $a_j/2$ and $b_{j-1}/2$. Thus the distance along successive outward steps to depth $r$ is

$$
s_r=\rho\sum_{j=1}^r(2^{j-1}+2^{-j})=\rho(2^r-2^{-r}).
\tag{1}
$$

At a nonsquare rectangular tiling, specifying which dimension to double into a parent fixes the pairing if it exists. Each tile can be joined only to its translate by one such length in either direction along that axis. These candidate pairs form finite straight paths, each with at most one perfect matching, forced from an end. Doubling the shorter dimension takes us back to the preceding parent and doubling the longer gives the sole possible next parent. At a diagonal tiling the same parents are forced by the hypotenuses. Consequently after leaving $S$ by a particular domino tiling, all rectangular stages up to the next return to $S$ lie on one chain. There are choices of diagonals between consecutive stages.

We need a geometric fact about the **actual placements** on this chain. It is insufficient to know only the successive dimensions.

**Lemma 2.** If the chain reaches depth $r$, it has a common tiling by bars of size $2^r\rho\times\rho$. In local coordinates along a bar the rectangular tiling at depth $j$, for $0\le j\le r$, consists of $2^{r-j}$ columns and $2^j$ rows. Every intervening cut stays in a bar.

First consider a nonsquare tiling in the chain with the two full pairings, one doubling each dimension. The ratio of its longer to its shorter side is an even integer. Scale the shorter to one and write $p$ for the longer. All coordinates measured from a frame corner are integers, by following generic horizontal and vertical lines from the frame and adding whole interval lengths.

Let $B$ double the short side. Its parent rectangles have both dimensions even, $p$ and $2$. The same line argument shows that their boundary coordinates are even. Hence on each tile the displacement to its $B$ partner is one unit in the positive short direction if its lower coordinate on that axis is even, and one unit in the negative direction otherwise.

Consider any candidate pair for doubling the long side. Its two members have the same orientation and the same starting coordinate along the short axis. Thus $B$ translates them by the very same vector to another candidate pair. As an involution, $B$ preserves this entire candidate graph. The perfect matching $A$ doubling the long side is unique in that graph. Therefore $BAB^{-1}=A$. Each orbit under the two pairings is a $2\times2$ rectangle of tiles.

Apply this observation at each intermediate rectangular stage $P_j$ of an outward chain $P_0,\ldots,P_r$, with $P_0=S$. Let $M_j$ be the parent tiling for the step from $P_{j-1}$ to $P_j$. At $P_j$ for $1\le j<r$ the two pairings into $M_j$ and $M_{j+1}$ give a common coarsening into rectangles of sides $2a_j,2b_j$. Each such rectangle is bisected in perpendicular ways by $M_j$ and $M_{j+1}$.

The list $M_1,\ldots,M_r$ is thus a chain one step shorter. The argument can be iterated. In detail, for a chain whose initial local sides are $a,b$ with $a/b$ a power of two at least one, the successive sides are $2^j a,2^{-j}b$. Its parent chain starts with $2a,b$, so all the intermediate ratios to which the pairing argument applies are still even integers. Induction on the number of steps, starting with a single parent tiling for one step, gives a common coarsening of size $2^r a\times b$. Restoring the perpendicular bisections gives the stated columns and rows for $a=b=\rho$. The square starting tiles never needed two commuting pairings. $\square$

## Proof of the weighted theorem

Split a loop at its visits to $S$. On an ordinary excursion let $r$ be the deepest rectangular stage reached. A portion that goes towards the next stage and comes back without reaching it cannot change labels there. The diagonal choices give parallel routes between two consecutive rectangular stages, internally disjoint, so any such return retraces the same route up to partial backtracking. In particular if $r=0$ the permutation is trivial.

For $r\ge1$ the loop must make every passage through depth $r$ on the way out and on the way back, at a cost of at least $2s_r$ by Lemma 1. One can take the successive hitting times of the rectangular stages and intervening diagonals in the length partition. By Lemma 2 the resulting permutation preserves every bar of one full partition, even if the excursion revisited some intermediate stages.

Conversely choose any such partition into bars. At depth $j-1$ pair adjacent columns within each bar and bisect the parents in the perpendicular direction, arriving at the grid of depth $j$ in Lemma 2. Every step can pass through either diagonal independently in every parent. For a horizontal parent, one diagonal sends the starting left half to the upper half, and the other sends it to the lower half. This is a freely set two-way switch.

Here is the [switch argument](Labelled-Motions.md#one-outward-and-return-trip-suffices-on-a-prescribed-chain) for completeness. In one bar, pair the input slots by consecutive columns and pair the output slots in the same way. Form a bipartite multigraph with those two sets of pairs as its vertex classes. Each label joins its input pair to its requested output pair. Every vertex has degree two, so the graph is a union of even cycles, including possible double edges. Color the edges of each cycle alternately with two colors. The first outward switches send the two colors into the two rows. The last homeward switches deliver one of each color to the requested outputs. Between those switches the rows remain separate and require two independent permutations of half the size. Indeed each later splitting subdivides each current row internally and each reverse step undoes such a subdivision. Induction, with the single pair as base case, gives the entire permutation. All bars run at the same time. The trip costs exactly $2s_r$.

For a four-tile excursion the two choices of handedness take the lower left square to the triangle based on the bottom side or to the one based on the left side. Quarter-turn symmetry gives the correspondence for the other three squares. On returning, equal choices give the identity, opposite choices give either cyclic shift by one place. These choices are independent in the aligned blocks. Any nontrivial excursion reaches the triangular endpoint and returns, costing at least $2\rho$. A monotone trip each way attains it.

This reasoning also applies to a loop with infinitely many returns. A nontrivial excursion must reach one of finitely many first rectangular or radial triangle endpoints, all at positive direct distance from $S$. Uniform continuity allows only finitely many such excursions in the time interval. The other excursions have no effect. More formally, over the closed set of visit times to $S$ the continued labelling takes values in a finite discrete fiber and is continuous. Across every complementary interval with identical endpoint labellings we can extend that function constantly. Thus the finitely many recorded changes account for the whole permutation.

We have produced a sequence of operations of total cost no greater than the length of any given loop, and realized each sequence by a loop of exactly its cost. There are finitely many grid states and finitely many operations, all of positive cost. A shortest sequence exists whenever the target is reachable, since repeated states can be removed. This proves Theorem 1. $\square$

For instance, on a single row of $m=2^e u$ cells with $u$ odd, the largest bars are the aligned groups of $2^e$ consecutive cells. A permutation must preserve them. For a nonidentity permutation that does, the cost is exactly $2s_r$ for the smallest $r$ whose aligned groups it preserves. All shallower partitions refine those groups.

## How large can the cost be?

Suppose $m,n\ge2$ and $mn$ is even. A single depth-$r$ operation moves any one label by at most $2^r-1$ cell edges and costs at least $2\rho(2^r-1)$. A quarter turn moves a label by at most one edge. Hence

$$
\ell_S(\tau)\ge2\rho\max_v\|v-\tau(v)\|_1.
\tag{2}
$$

There is a matching order of growth even if all we use are **domino rounds**, the depth-one operations of cost $3\rho$. Write $R(\tau)$ for the minimum number of these rounds alone.

**Proposition.** All permutations are reachable and

$$
m+n-2\le\max_\tau R(\tau)\le2(m+n).
$$

When both dimensions are even, the upper bound improves to $m+n+\min(m,n)$. Consequently

$$
2\rho(m+n-2)\le\max_\tau\ell_S(\tau)\le6\rho(m+n).
$$

For the lower bounds take a label between opposite corners. We prove the upper bounds in three steps.

**Routing by rows and columns.** Make a bipartite multigraph with one vertex for each starting row on the left, one for each destination row on the right, and one edge per label. This is $m$-regular. Any set of $s$ left vertices has at least $s$ neighbors by counting its $ms$ incident edges. Hall's matching theorem gives a perfect matching. Removing it and repeating splits the edges into $m$ perfect matchings. Assign each matching a different intermediate column. Permute each starting row to send its labels to those columns. In each column the destination rows are now distinct. Permute each column to send the labels to the correct rows, then each row to put them in the correct columns. The other order, columns followed by rows and columns, works too.

**Sorting one line.** A line of $k$ slots can be sorted by $k$ parallel rounds of adjacent comparisons, alternating the odd and even left endpoints, with positions numbered from one. To verify this, first consider binary inputs. Number the zeros and the ones separately in their initial order. Let $d_j$ be the number of ones originally preceding zero $j$. These counts are nondecreasing. For $1\le i\le d_j$, let $T(j,i)$ be the round in which zero $j$ passes one $i$.

This crossing needs only its existing predecessors $T(j,i+1)$ and $T(j-1,i)$. Indeed every intervening one must pass zero $j$, and every intervening zero must pass one $i$. Like symbols retain their order. Once the predecessors are complete the two symbols are adjacent, with left position $i+j-1$. Either predecessor has the opposite parity of left position, so the next round makes this comparison. With no predecessor, the wait is at most two rounds. Induction gives

$$
T(j,i)\le d_j-i+j+1,
\qquad T(j,1)\le d_j+j\le k
$$

whenever the indicated crossings exist. The last bound uses the original position of zero $j$. This proves the binary case. Replacing general target ranks by zeros and ones at any threshold commutes with comparison and exchange. Any final inversion would survive some threshold, proving the general case.

**Completing every round.** Extra dominoes in a completion make no swaps. When both dimensions are even, the unshifted horizontal comparisons give a full tiling. Shifted comparisons leave two boundary columns, which we pair vertically. Vertical comparisons work by interchanging the axes. The two orders of the three sorting passes therefore cost at most $2m+n$ and $m+2n$ rounds.

Suppose $m$ is even and $n$ odd. Each round of vertical comparisons leaves one row at the top or bottom, which we can pair horizontally. Shifted horizontal comparisons leave two odd columns. First do the required shifted comparisons on the first $n-1$ rows, pairing their boundary cells vertically and the last row horizontally without swaps. Then use shifted pairs on the last two rows, executing swaps only on the last. Pair their boundary cells vertically and the other rows horizontally. Thus a horizontal sorting pass takes at most $2m$ rounds. The column, row, column order takes at most $n+2m+n$. The case of odd $m$ follows by rotation. $\square$

The need for a completion is genuine. On a $4\times4$ board choose the two disjoint edges joining $(1,0)$ to $(2,0)$ and $(0,1)$ to $(0,2)$. They leave the corner $(0,0)$ without a partner.

## A component of diameter three tile widths

For both examples we use the following observation. Suppose the deepest possible bars are dominoes and at least two different domino tilings exist. In this case each ordinary branch from $S$ has one other rectangular endpoint, reached at distance

$$
s_1=3\rho/2.
$$

All diagonal routes of that parent tiling connect these same endpoints. Different domino tilings have distinct other endpoints, since doubling the short side at that endpoint recovers its unique parent pairing. They cannot meet away from $S$, by the chain argument. The possible four-tile edges have length $\rho$ and attach only at $S$. Thus any two points can be joined via $S$ at cost at most $3\rho$. Two different outer rectangular endpoints require a visit to $S$ and give equality. Hence

$$
\operatorname{diam}(\mathcal C_S)=3\rho .
\tag{3}
$$

Here $\mathcal C_S$ denotes the component containing the grid. To see the lower bound on the length of a trip to an ordinary endpoint explicitly, the last diagonal en route is adjacent to that endpoint on an edge of length $\rho/2$ and lies on an edge from $S$ of length $\rho$. A first passage from $S$ has to traverse both lengths.

## Example 1. A single transposition in the unit square

Take $m=n=4q+2$, $\rho=1/m$ and $q\ge0$. Let $\tau$ swap the labels at $(0,0)$ and $(m-1,m-1)$ and fix every other label. Then

$$
\operatorname{diam}(\mathcal C_S)=\frac3m,\qquad
\ell_S(\tau)\in\left\{5-\frac6m,\ 5-\frac5m\right\}.
\tag{4}
$$

Indeed $4$ divides neither dimension, so the horizontal and vertical domino tilings give (3). Both types of operations in Theorem 1 are available, with costs $3\rho$ and $2\rho$.

**Lower bound.** Let $a$ be the number of domino rounds and $b$ the number of quarter-turn rounds. Follow just one corner label. On the fine grid it travels at least $2m-2$ edges. On the coarse grid of aligned $2\times2$ blocks the two corner blocks are $m-2$ edges apart. Only a domino round can change a label's block. Thus

$$
a+b\ge2m-2,\qquad a\ge m-2,
$$

and the cost is at least

$$
\rho(3a+2b)=\rho\bigl(2(a+b)+a\bigr)\ge5-\frac6m.
$$

**Upper bound.** Bring the two labels to opposite corners of the central block, exchange them there, and undo all the transport. At the start of stage $j$, $0\le j<q$, the labels are at

$$
(2j,2j),\qquad(m-1-2j,m-1-2j).
$$

They occupy the lower left and upper right cells of two distinct aligned blocks.

1. Turn each of these blocks twice in the same sense, leaving the other blocks alone. The labels reach $(2j+1,2j+1)$ and $(m-2-2j,m-2-2j)$. The two rounds cost $4\rho$.
2. Use shifted horizontal dominoes, pairing each odd column with the next even column, and pair the two boundary columns vertically. Swap only the two pairs sending the first label right and the second left. This costs $3\rho$.
3. With the analogous shifted vertical tiling send the first label up and the second down, for $3\rho$.

These are the starting positions for the next stage. After $q$ stages the labels occupy $(2q,2q)$ and $(2q+1,2q+1)$. Number the cells of this central block $0,1,2,3$ counterclockwise from its lower left. Use the horizontal domino tiling and swap just the two pairs $(01)(23)$ in this block. Follow by the quarter turn $(0123)$ in this block alone. In this order the product is $(02)$. This costs $5\rho$.

Run the transport rounds in reverse order with inverse operations. This conjugates the central transposition to the desired transposition and restores every other label. The total cost is

$$
(20q+5)\rho=5-\frac5m .
$$

All possible minimum costs are integer multiples of $\rho$ by Theorem 1. This proves (4), and in particular the limit is five while the unlabelled diameter tends to zero.

**The remaining finite question.** For $m=2$ the smaller value would require just two quarter turns and no domino round, which cannot give a single transposition. For $q\ge1$ the bounds above leave one question open. Can one use exactly $m-2$ domino rounds and $m$ quarter-turn rounds? These counts are forced by equality in both displacement bounds. Each corner label would have to move along a shortest fine-grid path at every round, crossing a block boundary on every domino round. For $m=6$ this asks for four domino rounds and six quarter-turn rounds, with the other 34 labels all restored. Following the two distinguished labels alone does not verify that last requirement.

## Example 2. An exact cost in a fixed rectangle

Let $w\ge4$ be even and $h\ge3$ odd, and start with $w$ columns and $h$ rows of side $\rho$. Let $\tau$ exchange opposite corners as before. Using only domino rounds one has exactly

$$
R(\tau)=w+h-2 .
$$

If $4\nmid w$ this gives the shortest motion in the **entire** tiling space,

$$
\ell_S(\tau)=3\rho(w+h-2).
\tag{5}
$$

The lower bound on rounds is the grid distance of one label. Here is a construction attaining it.

First spend $(h-1)/2$ rounds bringing the two labels to the middle row in the two extreme columns. In the leftmost two columns take the vertical pairing of the parity that contains the required edge. One row remains at the top or bottom and can be paired horizontally across the two columns. Do this independently in the rightmost two columns, choosing whichever parity is needed there. The two strips are disjoint. Pair the remaining even number of columns horizontally. Swap only on the two desired edges.

Next move the labels toward one another along the middle row for $w/2-1$ rounds. At horizontal step $j$ starting from zero, the required edges have left indices $j$ and $w-2-j$, of the same parity. For even indices the ordinary horizontal tiling suffices. For odd indices use shifted horizontal pairs in the middle row and the row immediately above it, pair the two exposed end cells of each row vertically with their neighbors in the other row, and pair all other rows horizontally. Again only the desired swaps are made.

The labels are now in the central adjacent cells of the middle row. Exchange them by one round using the same completion rule. Undo all transport in reverse order. As in the square, every other label returns to its starting point. The number of rounds is

$$
2\left(\frac{h-1}{2}+\frac w2-1\right)+1=w+h-2 .
$$

When $4\nmid w$, neither dimension admits bars of length four and the odd row count prevents the four-tile operation. Theorem 1 proves (5). There are at least two domino tilings, since a pair of aligned horizontal dominoes in two adjacent rows may be replaced by two vertical ones. Thus (3) applies.

Finally fix the frame once and for all at $1\times\frac12$. For any odd $m\ge3$ take

$$
w=2m,\qquad h=m,\qquad \rho=\frac1{2m}.
$$

We obtain the exact comparison

$$
\operatorname{diam}(\mathcal C_S)=\frac3{2m},\qquad
\ell_S(\tau)=\frac92-\frac3m,\qquad
\frac{\ell_S(\tau)}{\operatorname{diam}(\mathcal C_S)}=3m-2 .
$$

Thus even in one fixed frame and for a single transposition, no constant times the diameter of the unlabelled component bounds the cost of returning every label to its prescribed place.
