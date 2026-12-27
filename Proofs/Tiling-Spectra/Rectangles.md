# Orientation counts for congruent rectangles

There are two counting problems. How many tiles **can** stand vertically in a given box? How many **tilings** have that count? We solve the first for every rectangle. For the second we obtain a binomial formula at prime area ratio and the leading term of an eventual polynomial for a fixed vertical count.

A tiling is finite, with disjoint interiors. The box has fixed coordinates, tiles are unlabelled, and reflections of a diagram are counted separately when they change the diagram. Partial side contacts are allowed. All tiles share the box axes. Indeed, two rectangles sharing an interval have the same axes, and a generic polygonal path between interiors avoids all vertices and propagates this relation from the boundary.

## 1. The two orientations

Write the tile sides as $a>b>0$. A horizontal tile has width $a$. Let $P,Q$ count horizontal and vertical tiles in a box of width $W$ and height $H$.

**Irrational ratio.** If $a/b$ is irrational, every tiling is a single regular grid. A generic horizontal line gives $W=ia+jb$. The pair of nonnegative integers $(i,j)$ is unique, so it is constant across all generic lines. In a mixed tiling $i,j>0$. Integrating the horizontal count gives $iH=bP$. A vertical line through a vertical tile gives $H=ka+\ell b$ with $k>0$. Together they imply $ik a/b=P-i\ell$, a contradiction. With a single orientation the bottom row is forced, and successive rows are forced in turn.

**Rational ratio.** Rescale uniformly to relatively prime integers $m>n\ge1$. Write the horizontal tile as $m\times n$, the vertical tile as $n\times m$. All vertices now have integer coordinates. For example, to obtain the abscissa of a vertical side, cut horizontally through an interior point of that side while avoiding vertices and add full widths from the left wall.

For each $\ell\in\{m,n\}$, at least one box dimension is divisible by $\ell$. To see this, take the two sides of length $\ell$ from each tile as edges of a multigraph. Keep coincident copies, and do not split an edge at a vertex lying in its interior. The degree counts genuine tile corners. Only the four box corners have odd degree, so a path joins two distinct box corners. Both coordinate differences along the path lie in $\ell\mathbb Z$. This is the planar divisibility property of de Bruijn's [*Filling boxes with bricks*](https://pure.tue.nl/ws/portalfiles/portal/1833298/597543.pdf).

Up to exchanging axes and swapping $P,Q$, the only possibilities are therefore

- $W=Am,\ H=Bn$, or
- $W=kmn$, with $H$ an arbitrary positive integer.

All box parameters below are positive integers. The formulas agree where the cases overlap.

## 2. The complete set of counts

**Residue lemma.** Compare two tilings of the same finite region of unit cells, even one with holes. If the vertical count changes by $\Delta Q$, the number of horizontal lower-left corners in **each** class $(x\bmod n,y\bmod m)$ changes by $-\Delta Q/(mn)$.

Indeed, a vertical tile covers one cell of each class. On horizontal corner counts the map to covered-cell counts sums $m$ consecutive entries cyclically in the first coordinate and $n$ in the second. Each operation is invertible over the rationals. A cyclic sum of length $L$ on $d$ positions with $\gcd(L,d)=1$ has zero kernel, since consecutive differences of the vanishing sums give $z_r=z_{r-L}$, and a constant in the kernel must vanish. The unique preimage of the constant change $-\Delta Q$ is thus the stated constant table. In particular $mn\mid\Delta Q$.

### Divisibility on different axes

For $Am\times Bn$ the exact answer is

$$
Q=mnq,\qquad P=AB-mnq,\qquad
0\le q\le \left\lfloor A/n\right\rfloor\left\lfloor B/m\right\rfloor,
\quad q\in\mathbb Z.
$$

In the all-horizontal grid, class $(r,s)$ contains $U_rV_s$ corners, where $U_r$ counts $0\le i<A$ with $im\equiv r\pmod n$ and $V_s$ counts $0\le j<B$ with $jn\equiv s\pmod m$. Their separate minima are $\lfloor A/n\rfloor$ and $\lfloor B/m\rfloor$. The residue lemma subtracts $q$ everywhere, giving the bound. Conversely, group $n$ columns and $m$ rows at a time into disjoint squares of side $mn$. Retile any $q$ of these squares vertically.

For a unit square, the path argument before scaling shows that the tile sides must be $1/r,1/s$ with integers $r<s$. Put $d=\gcd(r,s)$. The normalized sides are $s/d,r/d$ and the square has side $rs/d$. Thus the number of horizontal tiles runs through

$$
\frac{rs}{d^2}j,\qquad j=0,1,\ldots,d^2.
$$

Mixed orientations occur exactly when $d>1$.

### Divisibility on the same axis

For $kmn\times H$ let $0\le u_0<m$ solve $nu_0\equiv H\pmod m$ and put $v_0=(H-nu_0)/m$. If $v_0<0$ there is no tiling. Otherwise put $t_0=\lfloor v_0/n\rfloor$. The complete answer is

$$
P=knu_0+mnT,\qquad Q=kmv_0-mnT,\qquad
T=0,1,\ldots,kt_0.
$$

A vertical line meets $u$ horizontal and $v$ vertical tiles with $nu+mv=H$. All solutions are $u=u_0+mt,\ v=v_0-nt$ for $0\le t\le t_0$. Integrating $u$ across the width bounds $mP$ between $Wu_0$ and $W(u_0+mt_0)$. A reference tiling consists of $k$ columns of width $mn$, each with $u_0$ horizontal rows and $v_0$ vertical rows. The residue lemma supplies the step $mn$ relative to this reference. To realize $T$, distribute it as $\sum_{i=1}^k t_i$ with $0\le t_i\le t_0$ and use the solution for $t_i$ in column $i$.

For example, $3\times2$ tiles in a $12\times11$ box allow exactly $4,10,16$ horizontal tiles. Both constructions above admit successive straight cuts through the entire current subrectangle. The count alone therefore never forces a tiling that resists such a decomposition.

## 3. A prime number of tiles

**Theorem.** A mixed tiling by a prime number $p$ of tiles exists exactly when the normalized box, up to exchanging axes, is $mn\times p$ and $p=nu+mv$ for positive integers $u,v$. For each such solution there are precisely $\binom{u+v}{u}$ tilings.

**Proof.** Both dimensions are at least $m$. Take $m\mid W$. If also $n\mid W$, then $W=kmn$ and $kH=p$, forcing $k=1$. Otherwise $W=Am,\ H=Bn$ and $AB=p$. The inequality $H\ge m$ leaves $A=1$. A horizontal line meeting a vertical tile cannot meet a horizontal tile, which would occupy all of width $m$. Thus $n\mid m$, forcing $n=1$ and again $W=mn$.

On width $mn$ every horizontal line gives $mi+nj=mn$, hence $(i,j)=(n,0)$ or $(0,m)$. The bottom tiles have equal height and fill a complete row. Remove it and repeat. The resulting word of $u$ horizontal rows and $v$ vertical rows determines the tiling uniquely, and any such word works. For example, on $6\times5$ with $3\times2$ tiles there are precisely two mixed tilings, obtained by interchanging the rows of heights $2$ and $3$. $\square$

## 4. A fixed number of vertical tiles

Set $s=mn$ and fix $q\ge1$. Write $T_q(A,B)$ for the number of tilings of $Am\times Bn$ with exactly $qs$ vertical tiles. We allow through cuts throughout.

**Theorem.** For $A,B>q(m+n)-1$, this count is a polynomial in $A,B$ of total degree $q(m+1)$. Its entire highest-degree part is

$$
\frac{A^{qm}B^q}{q!(m!)^q}.
$$

### A finite generating function

Once the vertical tiles are placed, any horizontal completion is unique. Cover the lowest remaining cell, taking the leftmost in case of ties. It must be the lower-left cell of its horizontal tile. Repeat.

Let $X,Y$ be the unions of the closed projections of the vertical tiles onto the respective axes. Let $c_X,c_Y$ count their components, merging intervals that touch. On a generic vertical line the vertical tile count is a multiple of $n$, by reduction of the height equation modulo $n$. On a horizontal line it is a multiple of $m$. Each active line therefore meets vertical tiles over length at least $s$. Their total area $qs^2$ gives

$$
|X|,|Y|\le qs,\qquad c_X\le qm,\quad c_Y\le qn.
$$

Strip away the exterior of the bounding rectangle of all vertical tiles. Its left and right edges have abscissas in $m\mathbb Z$, by counting horizontal tiles before the first or after the last vertical tile on suitable lines. Its upper and lower edges similarly lie on the $n$ grid. No horizontal tile can straddle these cuts, since the outer portion on each generic line is a regular chain starting at the box boundary. The discarded margins are uniquely tiled.

Compress every positive gap of $X$ to the unique length in $\{1,\ldots,m\}$ congruent to its length modulo $m$. For $Y$ use $\{1,\ldots,n\}$. To justify the operation, a positive gap $(a,a+d)$ of $X$ meets only horizontal tiles. Every vertical line there sees rows of height $n$ from the bottom. In each row the chain covering the gap can lose $k$ tiles whenever $d-km>0$. Keep its left endpoint fixed and translate its right endpoint and everything beyond the chain by $-km$. Each shortened chain still spans the new gap. The operation is reversible and the same argument works vertically. The vertical tile coordinates determine the completion, so the order of operations is immaterial.

The remaining tiling $C$ has dimensions $a_Cm\times b_Cn$ with

$$
a_C,b_C\le D=q(m+n)-1,
$$

since the width is at most $qs+m(qm-1)$ and the height at most $qs+n(qn-1)$. There are finitely many such tilings. Let $\mathcal C$ contain exactly those with the prescribed count, vertical tiles touching all four walls, and every positive gap already compressed. Each gap and each outer margin can be expanded independently in whole periods. Thus

$$
\sum_{A,B\ge1}T_q(A,B)z^Aw^B
=\sum_{C\in\mathcal C}
\frac{z^{a_C}w^{b_C}}{(1-z)^{c_X(C)+1}(1-w)^{c_Y(C)+1}}.
$$

The two margins and $c_X-1$ gaps account for the first exponent. For $A,B>D$ each summand contributes

$$
\binom{A-a_C+c_X}{c_X}\binom{B-b_C+c_Y}{c_Y}.
$$

It remains to maximize $c_X+c_Y$ and count the maximizers.

### The projection graph

Join an $X$ component to a $Y$ component if their product contains vertical tiles. Weight this edge by their number. Each $X$ vertex has total incident weight divisible by $n$, since the count of vertical tiles with left edge exactly at $x$ is divisible by $n$. Indeed, if that count is $v_x$ and $P_x$ is the count crossing unit column $x$, then $v_x-v_{x-n}=P_x-P_{x-1}$, and one starts with zeros outside the box. Likewise every $Y$ vertex has incident weight divisible by $m$. A connected component consequently has weight divisible by $s$. There are at most $q$ components.

**Local bound.** Each edge has weight at least $n$. Consider a product $X_i\times Y_j$ of weight $0<p<m$. Any horizontal tile crossing a side of $X_i$ meets a positive gap and hence starts and ends at heights divisible by $n$. At an event height $t\in Y_j$ outside $n\mathbb Z$, such crossing tiles are unchanged. Compare occupied widths just below and above $t$ inside $X_i$. If $e,f$ vertical tiles end and begin there, all belong to this same product, since $Y$ components have positive separation. The other changes have widths divisible by $m$, so $m\mid n(f-e)$. As $e,f\le p<m$, we get $e=f$.

Pair the ending and starting tiles arbitrarily at each such height. This partitions the vertical tiles in the product into chains increasing by $m$ in height, starting and ending on the $n$ grid. Each chain length is a multiple of $n$, so $n\mid p$. Weights at least $m$ already satisfy the bound.

The graph has at most $qs/n=qm$ edges. The vertex count of each connected component is at most its edge count plus one. Therefore $c_X+c_Y\le q(m+1)$.

### The equality diagrams

Equality requires $q$ trees of weight $s$, each edge of weight $n$. Within one tree each active row meets at least $s$ cells of its vertical tiles, because all vertical tiles in that row belong to the same tree. The same holds for columns. Their total area is $s^2$, so there are exactly $s$ active rows and $s$ active columns, and every intersection is covered. The graph of this tree is complete bipartite. A complete bipartite tree with $m$ edges is a star. It has at most $n$ vertices on the $Y$ side, since each such interval has height at least $m$. Thus it has one $Y$ interval of height $s$ and $m$ separated $X$ intervals each of width $n$.

Number the $q$ resulting horizontal bands from bottom to top. The bottom of each band is on the $n$ grid by looking below any of its vertical columns. In a compressed diagram consecutive bands have gap $n$. Reading the $qm$ columns from left to right gives a word with each band number occurring $m$ times. Conversely, take any such word. Start the first column at zero. If the next letter has already occurred $r$ times, choose the least abscissa strictly beyond the preceding column's right edge satisfying

$$
x\equiv nr\pmod m.
$$

This leaves a gap in $\{1,\ldots,m\}$. In each band the intervening horizontal spaces have widths divisible by $m$. The final column ends at a multiple of $m$ because it is its letter's $m$th occurrence. Fill each column with $n$ vertical tiles and all remaining spaces horizontally. This constructs the unique compressed diagram for the word.

There are $(qm)!/(m!)^q$ words. Each gives $c_X=qm,\ c_Y=q$ and contributes the leading monomial $A^{qm}B^q/((qm)!q!)$. Their sum proves the theorem. $\square$

The threshold applies with both variables large and $q$ fixed. The argument does not give the leading term after imposing a ban on through cuts or after identifying symmetries.
