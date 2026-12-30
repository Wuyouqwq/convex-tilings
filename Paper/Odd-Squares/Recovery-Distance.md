# The least number of centers that distinguish two tilings

[Contents](README.md) · [Recovery with an unknown frame](Recovery.md) · [Counting completions](Recovery-Lists.md)

Keep the frame fixed and compare the two sets of tile centers. How close can distinct tilings come? A change of orientation need not change a center. For instance a square turn involving three bars moves only two centers. For wider tiles the closest pair will usually involve a different move, exchanging two layers.

For two tilings of the same size write

$$
d=N-\#\{\text{common centers}\},\qquad
D=N-\#\{\text{identical placed tiles}\}.
$$

Both count losses in **one** picture. We call a center *turned* when the two tiles there have different orientations. Thus $D-d$ is the number of turned centers.

## A fixed rectangle and a fixed tile

We first allow any rectangular frame already known to admit a tiling by the given axis-parallel rectangles. There is no parity condition on the tile count.

**Theorem 1.** If there are two different tilings, the tile sides are commensurable and unequal. Take them to be coprime integers $p<q$ in units of their greatest common measure. Set $L=pq$ and let $\epsilon=1$ if both sides are odd, $\epsilon=0$ otherwise.

There is more than one tiling precisely when the frame is the $L\times L$ square, or when one frame side is $ip+jq$ with $i,j\ge1$ integers and the other is at least $L$. For these frames,

$$
d_{\min}=
\begin{cases}
pq-\epsilon &\text{if }p=1\text{ or the frame is the }L\times L\text{ square},\\
p+q &\text{otherwise}.
\end{cases}
\tag{1}
$$

In the first line every minimizing pair differs just by changing the two pure grids of an $L\times L$ square into each other. In the second line it differs just by exchanging two parallel layers in an $L\times(p+q)$ rectangle, possibly rotated. One layer has height $p$ and contains $p$ horizontal tiles of width $q$, the other has height $q$ and contains $q$ vertical tiles of width $p$. The changed region was allowed to have any number of components or holes.

### Which frames can change?

If the tile sides $u,v$ have irrational ratio, the expressions $W=iu+jv$ and $T=ku+lv$ for width and height read along generic lines are unique. Thus each horizontal line meets $i$ tiles of width $u$ and each vertical line meets $l$ tiles of height $v$. If both orientations occur, all four counts are positive. Computing the area of the width-$u$ tiles in two ways gives

$$
iu(ku+lv)=lv(iu+jv),\qquad iku^2=jlv^2 .
$$

The frame area $Nuv$ would then imply $2ik(u/v)=N-il-jk$, impossible. A single orientation gives only its grid, and the two grids cannot both fit at irrational ratio. Square tiles also give only one grid.

Use integer units $p,q$ henceforth. Following generic lines from the frame shows that all tile vertices have integer coordinates. Each of $p,q$ divides at least one frame dimension. For instance color the four corners of each rectangle alternately $+,-,+,-$ starting with plus at the lower left and reduce both coordinates modulo $p$. The four signed masses of each tile cancel. Their sum is also the frame's four masses by subdivision, so a frame side is divisible by $p$.

If both orientations occur, some generic horizontal or vertical line meets both. Otherwise intersecting the two families of lines would force a single orientation throughout. Say its length is $W=ip+jq$, $i,j\ge1$. If $T<L$ and $p\mid T$, a representation of $T$ cannot use a $q$ step, since it would require at least $p$ such steps. The same argument applies to $q\mid T$. Thus either $T\ge L$ or $T$ is divisible by neither, in which case $L\mid W$ and $T$ itself has a mixed representation. Interchange the axes in the latter case. If the two pure grids fit, both frame sides are multiples of $L$. Any multiple at least $2L$ has a mixed representation. For the $L\times L$ square no line admits one, so precisely the two pure grids occur.

Conversely, with $W=ip+jq$, $T\ge L$, fill a band of height $L$ in columns of widths $p$ and $q$ in any order. We can interchange two consecutive unlike columns. If $L\mid T$ repeat the band. If $p\mid W,q\mid T$ or $q\mid W,p\mid T$, fill the remaining rectangle by the corresponding grid. In the remaining case $L\mid W$ and $T$ has a mixed representation, so interchanging the axes allows repetition of the band. When $p=1$, both dimensions are at least $q$ and at least one is divisible by $q$. Use a pure grid and turn a $q\times q$ square in it.

In an $L\times L$ square the two pure grids share a center only if one coordinate satisfies $(2i+1)p=(2j+1)q$ and similarly for the other. Both products must then equal $pq$ and both dimensions must be odd. The only common center in that case is the middle one. In the layer exchange every center in the two layers changes. Measured from the base, the old center heights are $p/2,p+q/2$ and the new ones $q/2,q+p/2$. The sets are disjoint since $p<q$. These constructions give all required upper bounds.

### Counting changed tiles

Remove all common tiles. The remaining region is the same in both pictures. Call a line generic if it avoids tile vertices. Comparing total length on a horizontal line, the differences in numbers of vertical and horizontal tiles are multiples of $q$ and $p$, respectively. On a vertical line the roles of $p,q$ are reversed. Sum the first comparison over horizontal lines of heights $1/2+jq$ and the second over vertical lines of abscissas $1/2+jp$ in the frame. Each vertical tile is counted once in each sum. Thus the difference of total vertical counts is divisible by $pq$ and so is the difference of horizontal counts.

When the totals differ, $D\ge L$. For $p>1$ this is greater than $p+q$. For $p=1$ equality $D=q$ forces the entire changed region to consist of horizontal bars in one picture and vertical bars in the other. Its area is $q^2$. Every nonempty row and column contains at least $q$ cells, so there are exactly $q$ of each, all intersections filled. Contiguity of the bars gives a single $q\times q$ square.

Now suppose the totals agree and some line sees different orientation counts. Interchange axes and pictures so a horizontal line sees more horizontal tiles in picture $A$ than in picture $B$. The excess is at least $p$, while $B$ has at least $q$ extra vertical tiles on that line. As each orientation has the same total in both pictures, $D\ge p+q$.

For equality with $p>1$, all $p$ horizontal tiles of $A$ and all $q$ vertical tiles of $B$ meet this line, with no other changed tiles on it. Each component of the changed part of the line has length divisible by both $p$ and $q$. It must be a single interval of length $L$. On a vertical line the difference in horizontal tile counts is divisible by $q$, but only $p<q$ horizontal tiles are available. Hence every vertical line has identical counts by orientation in the two pictures. Each column of the interval meets one horizontal and one vertical changed tile in each picture. Outside it there are none.

In each such column the two tiles must be adjacent and exchange vertical order. Separate components would have their lengths prescribed and could not change orientation across the chosen horizontal line. The horizontal projections of the horizontal tiles partition the interval into $p$ equal parts in each picture. The projections of the vertical tiles partition it into $q$ equal parts. The lower boundary of the changed region is the lesser of the two horizontal tile bottom heights in each column, and also the lesser of the two vertical tile bottom heights. Thus it is constant on both partitions. They have no common internal division point, so the boundary is constant throughout. The original line sees a horizontal tile of $A$ everywhere in this interval. Since the top and bottom strips of height $p$ are disjoint, their order is fixed throughout. This is exactly one exchange of layers.

### When every line sees the same counts

We recall the residue conclusion of [the grid matching lemma](Errors.md#how-many-tiles-must-change-in-a-fixed-frame). Among the changed tiles of either picture, the horizontal bottom coordinates or the vertical left coordinates cover every residue modulo $q$. This holds for all coprime $p<q$. Rotate the picture so that the horizontal bottom coordinates have this property in $A$.

Fix a column and color the unit cells by their row index modulo $q$. Each vertical tile contributes one cell of each color. Since the two pictures have the same vertical count in the column, their horizontal tiles cover equally many cells of each color. If $c_s$ is the difference of the numbers of horizontal tiles in this column starting at height $s\bmod q$, then

$$
c_s+c_{s-1}+\cdots+c_{s-p+1}=0.
$$

Subtracting consecutive equations gives $c_s=c_{s-p}$, so coprimality makes all $c_s$ zero. Thus for each bottom residue the horizontal projections have the same coverage counts in every column. The horizontal lines also determine the multiset of actual bottom heights of the horizontal tiles, since the coverage counts of intervals of fixed length recover their starts successively from the leftmost occupied position.

If a bottom residue occurred just once in $A$, the unique tile in $B$ of that residue would have both the same bottom and the same horizontal projection. This would be a common tile. Consequently at least $2q$ horizontal tiles were changed. This already exceeds both $q$ and $p+q$.

We have proved the lower bounds and equality descriptions for $D$. They apply directly to $d$ when there is no turned center. This includes the case of opposite parities, since exchanging the orientation then exchanges which coordinate is an integer and which is a half-integer.

## The cost of a turned center

When $p,q$ are odd and $p=1$, [the extreme-ray argument](Errors.md#centers-that-stay-put-when-their-tiles-turn) shows $d\ge q-1$ with equality only for one square turn. Its proof uses only a common rectangular frame and integer grid coordinates. We prove the following strict form for wider tiles.

**Lemma.** If $1<p<q$ and some common center is turned, then $d>p+q$.

Both sides must be odd. Number unit cells by their centers, taking a leftmost turned center $O$ as $(0,0)$. Suppose its tile is vertical in $A$ and horizontal in $B$. Put

$$
J=\frac{p+q-2}{2},\qquad R=\frac{pq-1}{2}.
$$

Follow row zero from the left wall to the tile at $O$ in each picture. Ignore identical placed tiles. Every remaining tile on the walks has an exclusive center, being strictly left of every turned center. With $i,j$ the counts in $A$ minus those in $B$ for widths $p,q$, we have

$$
ip+jq=(q-p)/2,\qquad 2i+1=tq,\qquad 1-2j=tp
$$

for an odd integer $t$. Thus the two walks count at least $|i|+|j|\ge J$ tiles. Their count has the parity of $J$, by reducing the length equation modulo two. Take the corresponding walks from the other three walls, each time choosing an extreme turned center in that direction. The four collections are disjoint. For example the left collection lies entirely to the left of all turned centers and cannot meet the vertical lines used for the top and bottom walks.

**One more tile per extreme.** If the left collection has exactly $J$ tiles then $t=1$, giving just $(q-1)/2$ vertical tiles in $A$ and $(p-1)/2$ horizontal tiles in $B$. These run consecutively from the tiles at $O$ out to column $-R$. Indeed any changed run to the left of an intervening common tile would have the same length in both pictures, hence length at least $pq$, too much for these counts.

In column $-R$ the outermost of these tiles occupies $q$ cells in $A$ and $p$ in $B$. Choose a cell covered by the former and missed by the latter. The tile covering this cell in $B$ is changed. It cannot be centered at a turned point or belong to another walk, since its column is at distance at least $R>q-1$ from the corresponding centers or vertical walks. It is outside the left collection as well. Thus the left extreme supplies one extra exclusive center.

Do the same for each collection attaining $J$. These extra tiles are distinct. Cells selected for two adjacent extremes differ in **both** coordinates by at least $R-(q-1)>p-1$. For example the left cell is $R$ columns to the left of the leftmost turned center and within $q-1$ rows of its height. The bottom cell is $R$ rows below a lowest turned center and within $q-1$ columns of its abscissa. No tile can cover both. Opposite extremes are still farther apart along one axis. Since a collection exceeding $J$ contains at least $J+2$, we have

$$
2d\ge4(J+1)=2(p+q).
$$

Equality would require four collections of size $J$, one extra tile for each, and no other exclusive centers.

**The last possible pair of dimensions.** Assume equality. In column $-R$ at most five changed tiles can occur in the two pictures together. They are the outer vertical tile of the left collection in $A$, the outer horizontal one in $B$, and the left, top and bottom extra tiles. The other walks and all turned centers are too far away. Since $5<p+q$, the two pictures must have the same counts of each orientation on this line, by the length equation. Any top or bottom extra tile reaching this column must be horizontal, by the horizontal separation $R-(q-1)>p-1$ from its chosen cell. Thus the left extra tile must be vertical in $B$. The total count on the column must be even and at most five. Exactly one of the other two extra tiles reaches the column, as a horizontal tile of $A$.

The column therefore has one tile of each orientation in each picture. The original vertical tile of $A$ and horizontal tile of $B$ both meet row zero. As in the layer argument the two intervals in each picture are adjacent and exchange order. Reflect vertically if necessary so the extra horizontal tile of $A$ comes from the bottom. It contains a cell of this column at distance at most $q$ from row zero, since it abuts the vertical tile meeting that row. It also contains its chosen cell on the bottom extreme row at distance at least $R$ from row zero. Its height is $p$. Thus

$$
R\le q+p-1,\qquad (p-2)(q-2)\le3.
$$

The only possibility is $p=3,q=5$, with equality throughout.

**Four trapped cells.** Now $R=7$. On $x=-7$ the intervals of cell centers, endpoints included, are

| Picture | Vertical tile | Horizontal tile |
| --- | --- | --- |
| $A$ | $[-4,0]$ | $[-7,-5]$ |
| $B$ | $[-7,-3]$ | $[-2,0]$ |

Indeed the bottom extreme row must be $y=-7$, and the extra horizontal tile meets both that row and row $-5$. The other three intervals follow by adjacency and exchange.

On $y=-7$ the same reasoning with the axes exchanged gives eight consecutive changed cells. These include $x=-7$ and the abscissa of the lowest turned center used for the bottom walk, which is at least zero. Thus the interval is $[-7,0]$ and this turned center is also $O$. On that row the horizontal tile of $A$ occupies $[-7,-3]$ and its vertical neighbor occupies $[-2,0]$.

Look at the four cells with $x,y\in\{-4,-3\}$. Their immediate neighbors on the four sides are blocked as follows.

| Side | Tile abutting the four cells |
| --- | --- |
| Left | The vertical tile of $A$ in columns $[-7,-5]$ |
| Right | The vertical tile of $A$ in columns $[-2,0]$ on the bottom walk |
| Below | The extra horizontal tile of $A$ in rows $[-7,-5]$ |
| Above | The horizontal tile of $B$ in rows $[-2,0]$ on the left walk |

No changed tile of $A$ can cover one of the four cells. Its second vertical tile on the left walk occupies columns $[-4,-2]$ and includes row zero. It cannot extend below row $-2$ because of the vertical tile on the right of the four cells. The other left and bottom tiles were just located. The top and right walks and their extra tiles cannot reach the four cells, and all turned centers have both coordinates nonnegative. A common tile, however, cannot pass any of the four listed obstacles, even the one in the other picture. It cannot fit into a $2\times2$ square. This contradiction proves the strict inequality and completes Theorem 1. $\square$

## An odd square with unknown tile shape

Now fix a square in its actual position and an odd number $N>1$ of congruent convex tiles. Include strips for now. Use the parameters $k,p,q$ of [the recovery theorem](Recovery.md#what-the-data-determine), so $N=k^2pq$. Write $N=M^2r$ with $r$ squarefree and let $\ell$ be the smallest prime divisor of $N$.

**Theorem 2.** If every tiling is a grid, the minimum positive center distance is $N-N/\ell$. Equality holds exactly when the column counts are in ratio $\ell$ or $1/\ell$. Otherwise the closest pair uses one and the same tile shape, uniquely determined as follows.

| Condition | Optimal $(k,p,q)$ | $d_{\min}$ |
| --- | --- | --- |
| $r$ prime | $(M,1,r)$ | $r-1$ |
| $r$ composite | $(M,u,v)$ with $uv=r$, $u<v$ as close as possible | $u+v$ |
| $r=1$, $M$ composite | $(M/\ell,1,\ell^2)$ | $\ell^2-1$ |

The minimizing changes are precisely those of Theorem 1. These three rows assume a nongrid tiling exists, equivalently some factorization $N=k^2pq$ with $k\ge3$, $p<q$ coprime by [the grid criterion](Grids.md#turning-one-cell).

**Two grids.** With unit frame side and origin the center, the column positions of an odd grid are all multiples of the spacing strictly between $-1/2$ and $1/2$. For grids with column and row counts $m,n$ and $m',n'$ we obtain

$$
C=\gcd(m,m')\gcd(n,n')=\frac N{uv},
\qquad \frac m{m'}=\frac uv,\quad\gcd(u,v)=1 ,
\tag{2}
$$

where $C=N-d$ counts common centers. Indeed $uv\mid N$ since $mn=m'n'$. Distinct grids give $uv\ge\ell$, attained with $m=1,m'=\ell$.

If strips are excluded and no nongrid exists, this same bound is attained for squarefree $N$ with at least three prime factors by taking $m$ to be a prime other than $\ell$ and $m'=\ell m$. For a product of two distinct primes there are just two nonstrip grids, at distance $N-1$. For a prime square only the square grid remains. A prime has no nonstrip grid.

When a nongrid exists, take $k\ge3$ with $k^2\mid N$, $N/k^2>1$, and use $p=1,q=N/k^2$. A local turn gives distance at most $N/9-1$, much smaller than the distance between distinct grids.

**Different mesh sizes.** Set the frame side equal to $N$, with its center at zero. A tiling with parameter $k$ then has mesh $k$ and sides $kp,kq$. We show that for parameters $k,K$ the intersection satisfies

$$
C\le N\frac{\gcd(k,K)}{\max(k,K)}.
\tag{3}
$$

We first record a uniformity fact. In units of the first mesh, take any $u\mid q$, $v\mid p$. For tiles of width $p$, height $q$, the two center coordinates are jointly uniform modulo $u,v$, respectively. In fact a generic horizontal line meets a multiple of $q$ such tiles, since the remaining widths are $q$ and the whole width is a multiple of $q$. Between successive centers of these tiles the horizontal increment is $p$ modulo $u$. Their abscissas are therefore uniform modulo $u$. All have the same height $q$. Moving the line upwards one unit at a time and subtracting the groups still present from previous levels shows uniformity separately at each center height. The corresponding vertical argument gives uniform ordinates modulo $v$ at every abscissa. In particular all height residues occur equally often. Combining this with the first assertion gives joint uniformity. For the other orientation interchange the moduli.

A common center must have both coordinates in first-mesh units divisible by $z=K/\gcd(k,K)$. As $K^2\mid k^2pq$ we have $z^2\mid pq$. Split $z=uv$ with $u\mid q$, $v\mid p$ by coprimality. The preceding test accepts at most a fraction $1/z$ of either orientation. Exchanging the two pictures proves (3).

Different odd mesh sizes therefore give $C\le N/3$. Equality requires $K=3k$ after renaming the pictures. In that case one of $p,q$ is divisible by three and the other is not. For every tile in the first picture, test its center coordinate **along the tile dimension prime to three**, measured from the frame center in first-mesh units. Exactly one third pass the test of divisibility by three. Equality holds precisely when all passing centers belong to the second picture. For example in a square of side 45 the grids of width and height $(3,15)$ and $(9,5)$ share 15 centers.

**Equal mesh, different shapes.** Use the factorization $ac,bd$ and $ad,bc$ from [the separation lemma](Recovery.md#separating-two-tile-shapes-even-when-the-frame-moves), with $a<b$, $c<d$ pairwise coprime. The lemma gives $N-C>k^2(p+q)/2$ where $p=ac,q=bd$ belong to the thinner tile. If one tiling is mixed then $k\ge3$, and this exceeds the distance obtained within that thinner shape by (1).

There is an exact intersection maximum when at least one picture is a grid. If the first is a grid of width $ac$, height $bd$, the coordinates of common centers must be multiples of $ac,bd$. Among tiles of the second picture of width $ad$, height $bc$ the abscissa must in particular be divisible by $c$ and the ordinate by $d$. Joint uniformity allows a fraction at most $1/(cd)$. The other orientation allows at most $1/(ab)$. The same estimates hold if the second picture is the grid, by interchanging the factors in the test. Thus the best possible value is

$$
C_{\max}=\frac{N}{\min(ab,cd)},
$$

attained by two suitably oriented grids by (2). For two prescribed shapes with **both** pictures required to be mixed, the [row-count bound](Recovery.md#separating-two-tile-shapes-even-when-the-frame-moves) does not in general settle the exact maximum.

**Optimizing one shape.** The comparisons show that a minimizing pair in the nongrid case has the same shape in both pictures. Its parameter $k$ is at least three, since otherwise the two pictures would have to be grids. Thus the frame is larger than the $pq$ square in mesh units. For $p<q$ we minimize $q-1$ when $p=1$, and $p+q$ otherwise.

If $r>1$, moving any square factor from either side to $k^2$ preserves coprimality and decreases the cost strictly, even if the smaller side becomes one. The product of the sides at the optimum is therefore $r$. For composite $r$ any factorization $1<u<v$ gives $u+v<uv-1$, and the closest factors give the least sum. If $r=1$, coprimality makes both dimensions squares. The smallest nonunit option is $\ell^2$ and pairing it with one gives the unique optimal shape. This proves the table. $\square$

For any of these fixed-frame problems the same set-intersection argument as in [the error theorem](Errors.md#minimum-distance-and-reconstruction) gives the sharp condition $e+2t<d_{\min}$ for guaranteed recovery with at most $e$ erasures and $t$ misplacements, assuming distinct observations. When only one tiling is possible it is known without any centers.

## When even the number of tiles changes

The assumption of a known $N$ matters. Suppose $A,B$ are the center sets of two tilings of the same square with odd counts $N_A<N_B$. We give two contrasting facts about almost complete containment.

**Every ratio greater than one of two odd positive integers occurs with $A\subset B$, even with both pictures mixed.** Write the desired ratio as $r/s$, $r>s$ positive odd integers. Put $t=3r$, $q=3s$, $U=\operatorname{lcm}(t,q)$. Divide a square of side $3U$ into nine squares of side $U$. In each use a grid of horizontal $t\times1$ bars for the first picture. For the second, in every column of width $t$ retain the middle width $q$ and use horizontal $q\times1$ bars there. Fill the two strips of width $(t-q)/2$ with vertical $1\times q$ bars. Every original center survives. Turn the contents of the same one of the nine squares in both pictures through a right angle. The two tilings are mixed, with odd counts in ratio $N_B/N_A=t/q$.

**If strips are excluded and at most two points of $A$ are absent from $B$, then $N_B-N_A\ge18$.** Equality is possible only for $(9,27)$. If the first tiling has nonsquare tiles, the bound improves to 30, with equality possible only for $(15,45)$ and $(45,75)$.

To prove this, write $L_i=k_i p_iq_i$ for the side in the mesh units of picture $i$, so $N_i=k_i L_i$. The first picture has four distinct corner tiles, and at least one of their centers is common. With the corresponding frame corner as origin and the side normalized to one, the doubled coordinates of this center are $p_A/L_A,q_A/L_A$ in some order. Both can also be written with denominator $L_B$. Coprimality gives $L_A\mid L_B$, and oddness gives

$$
2L_A\mid N_B-N_A.
\tag{4}
$$

Suppose the first tiles are squares. Choose a common scale making all frame and tile lengths odd integers, for example take the frame side to be $\operatorname{lcm}(L_A,L_B)$. Write $t$ for the first tile side and $p\le q$ for the second dimensions, here possibly with a common factor. The shared corner center gives $q\le t$ by containment of the second tile. At least one full row and one full column of the first grid survive in $B$, since each direction has at least three lines. At their intersection there is a surviving neighbor at distance $t$ along each axis.

Along either joining segment the second tiling gives $2t=ip+jq$ with $i+j$ positive and even by counting two end halves and whole intervening tiles. If $t^2<3pq$, then $t<3p$, so the sum of coefficients is two or four. In the latter case both coefficients cannot be even, as $t$ is odd. The alternatives $(1,3)$ and $(3,1)$ give $t^2\ge3pq$ by the arithmetic-geometric mean inequality. With sum two the two end widths must both be $t$, since neither exceeds it. Applying this on both axes makes the intersection tile a square of side $t$, contradicting different counts. Hence $N_B\ge3N_A$, proving the first bound since $N_A\ge9$.

If the first tiles are nonsquare, then $k_Ap_A\ge3$ and $q_A\ge3$ are odd. Their product $L_A$ is nine or at least fifteen. For $L_A=9$ we have $N_A=27$. The only positive gap below 30 allowed by (4) would give $N_B=45$. Since $9\mid L_B$, we must have $k_B=1$, hence a grid. One of its axis counts is five or one. In that coordinate the only common level with the first mesh of nine subdivisions is the midline, leaving at most nine common centers. This is impossible.

Equality at 30 now requires $L_A=15$, $k_A=1,3$ or $5$. The last choice would give $(75,105)$. As 105 is squarefree the second picture is a grid of coprime counts $m,n$. Its intersection with the mesh of 15 subdivisions has at most $\gcd(m,15)\gcd(n,15)\le15$ centers. This excludes the last possibility.

All three remaining pairs admit full containment. Divide each of nine equal squares into three strips for $(9,27)$. In a square of side 15 split every $5\times3$ tile of a grid into three $5\times1$ bars for $(15,45)$. For $(45,75)$ start with horizontal $5\times1$ bars in that square. In each column of width five use horizontal $3\times1$ bars in the middle three columns and vertical $1\times3$ bars on both sides. $\square$
