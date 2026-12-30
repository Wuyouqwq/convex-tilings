# The domino lower bound

[Main results](README.md) · [Local patterns](Patterns.md) · [Next · The construction](Domino-Upper.md)

Let $W\ge H\ge1$, with $W,H$ integers and $WH$ even and at least four. The tiles are unit dominoes. We prove that every tiling has at least $cW\log(H+1)$ disjoint pairs with mutually congruent convex unions, where $c>0$ is absolute.

In the proof for [other ratios](Rows.md), the obstruction to a long stretch of a single pattern came from the word on a whole row. For dominoes the useful quantity is its distance from the boundary. At depth $y$ a stretch of one pattern has length at most $8y+7$.

## 1. A bound from one wall

There is an absolute constant $c_0>0$ such that $\nu(T)\ge c_0W$. For $H=1$ we have $\lfloor W/4\rfloor$ disjoint pairs. Suppose $H\ge2$. In eight consecutive unit columns read the complete tiles on the bottom wall from left to right. At most one cell is lost at either end, leaving width at least six. Write $H,V$ for the orientations in this word.

Either $HH$ gives a $4\times1$ rectangle, $VV$ gives a $2\times2$ square, or $VHV$ encloses the two cells above the middle domino. Those two cells are occupied by one horizontal domino or by two vertical dominoes starting together, giving a square in either case. There is no horizontal escape past the two flanking vertical tiles. If the frame height is two the second possibility is simply unavailable. A word avoiding all three configurations is at most $HVH$ in length and width, and this has width only five.

The pairs so obtained are contained in their eight-column strips. Taking disjoint strips and choosing the more frequent union shape gives at least $\frac12\lfloor W/8\rfloor\ge W/32$ pairs for $W\ge8$. If $W<8$ use the entire wall. When the three configurations are absent, an end horizontal tile and a wall give the same enclosed two cells. A word consisting of one vertical tile would require $W=1$, impossible when $W\ge H\ge2$. Thus there is at least one pair. This proves the linear bound, which handles all bounded heights.

## 2. Eight possible patterns

Use lower left cell coordinates. The [pattern lemma](Patterns.md) at $a=2,b=1$ gives exactly these eight tilings of the plane in which no domino has a convex partner. All residues are taken modulo four.

| Pattern | Starts of $H(x,y)$ | Starts of $V(x,y)$ |
|---|---|---|
| $\Sigma_c$ | $x+y\equiv c$ | $x+y\equiv c+2$ |
| $\Delta_d$ | $x-y\equiv d$ | $x-y\equiv d-1$ |

Indeed $(2,2)$ and $(1,-1)$ generate the index-four lattice $x+y\equiv0$. A horizontal reflection takes $\Sigma_c$ to one of the $\Delta_d$, with the shifts of the lower left corners accounting for the difference between the two columns.

We will use the following finite consequence. For a segment on an integer horizontal line, suppose every lattice point of the segment is the center of a square of radius 32 inside the frame, meeting no domino of $U$. Then the vertical dominoes crossing the segment agree with those of a single pattern in the table.

To check the margin 32, repeat the proof of the window lemma. A contact of positive length at the short end of a domino occupies that entire end, by integrality. Thus the stagger test is unnecessary. The local neighbor and slot tests for one propagation step all lie within $4a$ of its starting corner. A seed starts within $2a$ of the center. The required displacements $(ai+bj,ai-bj)$ have maximum norm at most $8a$, and in fact

$$
a|i|+b|j|=\max(|ai+bj|,|ai-bj|).
$$

Consequently every intermediate step, with its tests, is within $(2+8+4)a=28$ of the center. This forces the pattern on the smaller square of radius $4a=8$. As in the window lemma the overlap at consecutive centers determines the same translation and handedness. This argument is local even if the segment is arbitrarily long.

## 3. A potential for the difference of two tilings

Color a unit cell black if its lower left coordinates have even sum, white otherwise. On the graph of adjacent cell centers each domino carries one unit of flow from its black cell to its white cell. Call this flow $q$. Use as reference a parallel tiling along a side of even length, with flow $q_0$. Both flows have divergence $1$ at black centers and $-1$ at white centers. Thus

$$
j=q-q_0
$$

has zero divergence and values in $\{-1,0,1\}$ on any chosen orientation of a center edge. A common domino cancels, since the coloring orients it the same way in both tilings.

Define an integer potential $\psi$ on the *corners* of the unit cells. When taking one unit step along a grid line, increment $\psi$ by the flux of $j$ across the step in the direction of its left normal. A circuit around a cell has increment zero by the divergence condition. Every closed grid walk in the rectangle is a sum of such circuits with signs and multiplicities, so the potential is well defined. No flow crosses the frame. Set the common value on the boundary equal to zero. Each unit step changes $\psi$ by at most one, whence

$$
|\psi(x,y)|\le\min(x,W-x,y,H-y)\le y.
\tag{8}
$$

Take a horizontal segment of integer length $\ell$ at height $y$, with lattice endpoints. Suppose the vertical dominoes crossing it agree with one of the eight patterns. For either row of the table, precisely one step in each complete period of four is crossed by a vertical domino. All its lower cells have the same color, so all crossings contribute with the same sign. The reference flow contributes zero if the reference is horizontal. For a vertical reference the row either has no crossings or has crossings of alternating signs, contributing at most one in absolute value to any interval.

The difference of the two endpoint values in (8) now satisfies

$$
2y\ge|\Delta\psi|\ge\lfloor\ell/4\rfloor-1.
$$

Hence $\ell\le8y+7$. If the reference is horizontal we get $\ell\le8y+3$. Only the list of vertical crossings is needed for this estimate.

## 4. Summing over depths

Take $R=32$ and $Y=\lfloor H/16\rfloor$. For the moment assume $H$ is sufficiently large. For each integer $R\le y\le Y$ consider the $W-2R$ integer positions $R\le x<W-R$. Mark $(x,y)$ if the closed radius-$R$ square about it meets a domino in $U$. Write $E_y$ for the number of marks in the row.

If $\ell$ consecutive positions are unmarked, the segment from first to last has length $\ell-1$ and is governed by one pattern by Section 2. By Section 3 we have $\ell\le8y+8$. At most $E_y+1$ unmarked intervals occur. Therefore

$$
W-2R\le E_y+(E_y+1)(8y+8),\qquad
E_y\ge\frac{W-2R}{8y+9}-1 .
$$

One domino can cause at most $(2R+3)^2$ marks in the whole rectangle, since its dimensions are at most two. Summing gives

$$
(2R+3)^2|U|
\ge\sum_{y=R}^{Y}E_y
\ge\frac W8\log H-O(W).
\tag{9}
$$

For the last estimate, the sum of $(8y+9)^{-1}$ from $R$ to $\lfloor H/16\rfloor$ is $\frac18\log H+O(1)$ by integral comparison. There are at most $H\le W$ subtractions of one and $R$ is constant. Thus the implied constant is absolute.

For all sufficiently large $H$, (9) and $\nu(T)\ge |U|/16$ give the required lower bound. For the remaining bounded range of $H$ reduce the absolute constant and use Section 1. This proves the lower half of Theorem 2.

## 5. Why a single pattern cannot be repaired near the boundary

For an even square of side $L$, take the vector sum of the arrows of $q$. The centers of the black cells and those of the white cells have the same vector sum, since each row and each column has equal numbers of both colors. Thus eastward and westward arrows occur equally often, as do northward and southward arrows. Any two adjacent compass directions together occur on exactly half the dominoes.

One pattern from the table uses only two adjacent compass directions. For example $\Sigma_0$ uses east and north. Therefore no tiling of the square can agree with that pattern on more than half its dominoes. Keeping the pattern everywhere except in a strip of bounded width around the square would preserve all but $O(L)$ dominoes. This is impossible for large $L$. To build a tiling with few partners we will use reflected copies of a pattern on many scales.

[Next · A matching upper bound](Domino-Upper.md)
