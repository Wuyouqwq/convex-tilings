# A square with no through seam and no four-way junction

[Contents](README.md) · [Grids](Grids.md) · [Turning smaller squares](Turns.md)

A **through seam** is a straight segment joining opposite walls, lying in the tile boundaries and otherwise inside the frame. A **four-way junction** is a point belonging to four tiles. We count unlabelled tilings in fixed coordinates and indicate separately when we identify drawings under the eight symmetries of the square.

**Theorem.** Among tilings of a square by an odd number $N>1$ of congruent convex pieces, the least $N$ for which both through seams and four-way junctions can be avoided is **75**. Among nongrid tilings, avoiding either feature on its own first becomes possible at **27**.

The pieces are compact with nonempty, pairwise disjoint interiors. Reflections and partial edge contacts are allowed. By [odd rigidity](../Odd-Congruent-Tilings/odd-rigidity.md), all pieces are rectangles parallel to the frame. Thus through seams are horizontal or vertical, and a four-way junction consists of four right angles at an interior point. A grid with more than one tile always has a through seam.

We will classify the through-seam-free tilings of a $3q$ square by $1\times q$ bars for every integer $q\ge3$, even or odd. There are exactly

$$
4(j-1)(q-1)^2
\tag{1}
$$

drawings with $j$ four-way junctions for $2\le j\le q-1$, and none with any other number. This proves the lower bound of 75 without enumerating large tilings. A separate [finite count](../../Code/Square-Tilings/seams.py) gives 32 drawings at 75, in five symmetry classes.

## 1. Which shapes can occur below 75?

By the [grid criterion](Grids.md) we may scale a nonsquare tile to coprime integer sides $p<q$. The square then has side $kpq$ and

$$
N=k^2pq.
$$

All tile vertices have integer coordinates, as we see by following ordinary horizontal and vertical lines from the walls and adding the tile widths and heights. If $k=1$ every tiling is a grid. For odd $N$ in a nongrid tiling, $k\ge3$ and $p,q$ are odd. If $k\ge5$, already $N\ge25\cdot3=75$. For $k=3$ and $N<75$ we must have

$$
p=1,\qquad q\in\{3,5,7\}.
$$

At $N=75$ the only nongrid possibility is $k=5,p=1,q=3$. Thus we must understand a small family of bar tilings and then construct a tiling of a $15\times15$ square.

## 2. Four batches of vertical bars

Let the square have side $3q$, with $1\times q$ bars and no through seam. Number rows and columns from zero. A bar of height $q$ is vertical. Exchange the axes if necessary so that there are no more vertical than horizontal bars.

In any unit row the number of vertical bars is divisible by $q$ since all the remaining cells are covered by horizontal bars of width $q$. Let $s_i$ be the number of vertical bars starting at height $i$, extended by zero outside the range $0\le i\le2q$. The number in row $i$ is $s_i+\cdots+s_{i-q+1}$. Subtracting successive equations and using induction gives $q\mid s_i$ for every $i$.

To cross the horizontal lines at heights $1$ and $3q-1$, we need starts at $0$ and $2q$. Two consecutive start heights can differ by at most $q-1$, or the line where the earlier bars end would be a through seam. Consequently there are at least four start heights. Since the minority orientation accounts for at most $9q/2$ bars, there are exactly four heights and each batch contains exactly $q$ bars. In particular the minority is strict.

Write the heights as $0,u,v,2q$, with spacings

$$
d_1=u,\qquad d_2=v-u,\qquad d_3=2q-v,\qquad
1\le d_i<q,\quad d_1+d_2+d_3=2q .
\tag{2}
$$

The sum of any two spacings exceeds $q$. Thus only consecutive batches overlap in height. Each batch has a row to itself, and consecutive batches share at least one row.

### Reading the columns of one batch

In a row occupied by just one batch, exactly two horizontal bars remain. Each horizontal bar occupies one column of every residue modulo $q$. Thus in each residue $r=0,\ldots,q-1$ exactly one column is occupied by the vertical batch, say

$$
r+qf(r),\qquad f(r)\in\{0,1,2\}.
$$

If the two horizontal bars start at $\alpha$ and $q+\beta$, then $0\le\alpha\le\beta\le q$. The first covers columns in the first or second band of width $q$, the second in the second or third band. Reading by residues gives

$$
f(r)=
\begin{cases}
0,&r<\alpha,\\
1,&\alpha\le r<\beta,\\
2,&\beta\le r.
\end{cases}
$$

In particular $f$ is nondecreasing.

In a row shared by two consecutive batches with functions $f,g$, only one horizontal bar remains. Its column of residue $r$ has band index $3-f(r)-g(r)$, since the indices $0,1,2$ sum to three. For any single horizontal bar the band index is nonincreasing in $r$ and drops by at most one overall. Therefore

$$
(f(q-1)-f(0))+(g(q-1)-g(0))\le1.
$$

Each function is constant or makes a single jump from 0 to 1 (type A) or from 1 to 2 (type B). A neighbor of A must be constant and must avoid both values of A at the corresponding residues, hence it is identically 2. Similarly every neighbor of B is identically 0.

If A is absent, every batch either fills the leftmost band $[0,q)$ or misses it entirely. In the latter case, unless another batch fills that band, the horizontal bar beginning at the left wall fills it exactly. This gives a through seam at $x=q$. Absence of B similarly gives one at $x=2q$. Both A and B must therefore occur. They cannot be adjacent or share a neighbor. In a sequence of length four they must occupy the two ends. The whole sequence is

$$
\mathrm A,\ 2,\ 0,\ \mathrm B
$$

or its reversal.

### Normal form and converse

Choose the order displayed above, reflecting vertically if necessary to reverse the order of the rows. Let $a,b$ be the two jump positions, $1\le a,b<q$. In the tables, $[s,t)$ means the integer indices $s,s+1,\ldots,t-1$.

| Height of vertical starts | Columns of these starts |
|---:|---|
| $0$ | $[0,a)\cup[q+a,2q)$ |
| $u$ | $[2q,3q)$ |
| $v$ | $[0,q)$ |
| $2q$ | $[q,q+b)\cup[2q+b,3q)$ |

Conversely choose any spacings in (2) and either jump position independently. These four batches are disjoint. Each remaining interval in a row is tiled uniquely by horizontal bars. For verification the whole list of horizontal starts is as follows.

| Left endpoint | Rows |
|---:|---|
| $0$ | $[q,v)\cup[v+q,3q)$ |
| $a$ | $[0,q)$ |
| $q$ | $[q,2q)$ |
| $q+b$ | $[2q,3q)$ |
| $2q$ | $[0,u)\cup[u+q,2q)$ |

The spacings ensure that all internal horizontal lines at integer heights are crossed. Horizontal bars starting at $0,q,2q$ cross all internal vertical lines except those at $q,2q$. The bars at $a,q+b$ cross these two. Lines at noninteger positions cannot follow tile boundaries. Thus every setting gives a tiling with no through seam.

## 3. Exactly how many four-way junctions?

At an interior lattice point $(x,i)$ a four-way junction is impossible if a horizontal bar in row $i-1$ or $i$ crosses the line at $x$ there, or if a vertical bar in column $x-1$ or $x$ crosses the line at $i$ there. These four tests are sufficient as well. If all fail, the four cells at the point belong to four different bars.

In the bottom $q$ rows the first batch runs all the way through the band. It separates the horizontal bar starting at $a$ from the last block of width $q$, which has a horizontal bar or is occupied by the second vertical batch. At a height strictly between 0 and $q$, every internal point is therefore blocked by a continuing vertical bar or crossed by a horizontal one. The top $q$ rows give the reflected argument. At height $q$, the row just above has horizontal bars starting at $0,q$, and the second batch continues in the last block. The possible junction at $x=q$ is blocked by the bar starting at $a$ in the row below. Similarly there are none at $2q$.

In the middle band the central block $[q,2q)$ is horizontal throughout. The left block changes from horizontal to vertical at $v$, and the right block changes from vertical to horizontal at $u+q$. Inside each block there can be no four-way junction, even at a change, since a horizontal row spans the entire block or a vertical bar continues across the line. Only the edges of the central block remain. The four-way junctions are precisely

$$
\begin{aligned}
&(q,i)   &&\text{for }q<i\le v,\\
&(2q,i)  &&\text{for }u+q\le i<2q .
\end{aligned}
$$

The total is

$$
j=(v-q)+(q-u)=v-u=d_2 .
$$

Both summands are positive and $d_2<q$. For each $2\le j\le q-1$ the $j-1$ decompositions into these two positive parts determine $u,v$ and satisfy (2). There are $(q-1)^2$ choices of $a,b$, two readings of the batch sequence and two minority directions. The data can be recovered from the tiles, so the count is exactly (1). Summing gives

$$
4\binom{q-1}{2}(q-1)^2 .
$$

For the count modulo symmetry, first impose vertical minority and the chosen order of the four batches. The only remaining symmetries are the identity and the half-turn. The half-turn exchanges $d_1,d_3$ and sends $(a,b)$ to $(q-b,q-a)$. It has fixed points precisely for even $j$, in which case $d_1=d_3=q-j/2$ and $a+b=q$ give $q-1$ settings. Thus the number of symmetry classes at $j$ is

$$
\frac{(j-1)(q-1)^2+\mathbf1_{2\mid j}(q-1)}2 .
$$

## 4. The sixteen drawings at 27 and the legal turns

For $q=3$ all three spacings are two. Every drawing has twelve minority bars, fifteen majority bars and two four-way junctions. The four normalized settings have jump pairs $(1,1),(1,2),(2,1),(2,2)$. A half-turn exchanges the first and the last and fixes the other two. The sixteen drawings therefore form orbits of sizes $8,4,4$.

Here are the three representatives, with the bottom wall at the bottom. Each has two four-way junctions on opposite sides of the central square. The third drawing is the only representative in which turning that square still leaves no through seam.

~~~text
         (1, 1)                          (1, 2)                         (2, 1)
┌────────┬──┬────────┬──┬──┐   ┌────────┬──┬──┬────────┬──┐   ┌────────┬──┬────────┬──┬──┐
│        │  │        │  │  │   │        │  │  │        │  │   │        │  │        │  │  │
├────────┤  ├────────┤  │  │   ├────────┤  │  ├────────┤  │   ├────────┤  ├────────┤  │  │
│        │  │        │  │  │   │        │  │  │        │  │   │        │  │        │  │  │
├──┬──┬──┤  ├────────┤  │  │   ├──┬──┬──┤  │  ├────────┤  │   ├──┬──┬──┤  ├────────┤  │  │
│  │  │  │  │        │  │  │   │  │  │  │  │  │        │  │   │  │  │  │  │        │  │  │
│  │  │  ├──┴─────┬──┴──┴──┤   │  │  │  ├──┴──┴──┬─────┴──┤   │  │  │  ├──┴─────┬──┴──┴──┤
│  │  │  │        │        │   │  │  │  │        │        │   │  │  │  │        │        │
│  │  │  ├────────┼──┬──┬──┤   │  │  │  ├────────┼──┬──┬──┤   │  │  │  ├────────┼──┬──┬──┤
│  │  │  │        │  │  │  │   │  │  │  │        │  │  │  │   │  │  │  │        │  │  │  │
├──┴──┴──┼────────┤  │  │  │   ├──┴──┴──┼────────┤  │  │  │   ├──┴──┴──┼────────┤  │  │  │
│        │        │  │  │  │   │        │        │  │  │  │   │        │        │  │  │  │
├──┬─────┴──┬──┬──┤  │  │  │   ├──┬─────┴──┬──┬──┤  │  │  │   ├──┬──┬──┴─────┬──┤  │  │  │
│  │        │  │  │  │  │  │   │  │        │  │  │  │  │  │   │  │  │        │  │  │  │  │
│  ├────────┤  │  ├──┴──┴──┤   │  ├────────┤  │  ├──┴──┴──┤   │  │  ├────────┤  ├──┴──┴──┤
│  │        │  │  │        │   │  │        │  │  │        │   │  │  │        │  │        │
│  ├────────┤  │  ├────────┤   │  ├────────┤  │  ├────────┤   │  │  ├────────┤  ├────────┤
│  │        │  │  │        │   │  │        │  │  │        │   │  │  │        │  │        │
└──┴────────┴──┴──┴────────┘   └──┴────────┴──┴──┴────────┘   └──┴──┴────────┴──┴────────┘
~~~

A [square turn](Turns.md) rotates any proper subsquare made up of whole tiles by $90^\circ$. We now require that the result still have no through seam at every step. This changes the move graph even for the sixteen drawings above.

For general $q$ the side length of such a subsquare is a multiple of $q$, by the [whole-side argument](Grids.md). Its boundary follows the frame axes. A subsquare of side $q$ must be a grid of bars spanning it, because a horizontal and a vertical spanning bar would overlap. The tables in Section 2 give exactly five such subsquares. The two vertical ones are the two constant batches. The three horizontal ones have left edges at $a,q,q+b$ and bottom heights $0,q,2q$ respectively. The other horizontal starts at $0$ and $2q$ occur only in shorter runs of rows. These five squares have disjoint interiors.

There is no subsquare of side $2q$ made up of whole tiles. If its bottom height is strictly between 0 and $q$, that bottom side covers the interval $[q,2q]$ and cuts through the vertical bars of the first batch in $[q+a,2q)$. If the bottom is on the frame, its top at $2q$ must avoid the vertical batch in $[0,q)$ starting at $v$. Its left edge must therefore be at $x=q$, where it cuts the horizontal bars starting at $a$. The top-wall case follows by a half-turn.

Turning a vertical square leaves just $3q$ vertical bars, too few by Section 2. Turning the bottom or top horizontal square exposes the line $x=q$ or $x=2q$. Only the central square can work. After turning it no previously crossed horizontal line has lost a vertical bar. The remaining horizontal starts are $0,a,q+b,2q$. All interior vertical lines are crossed exactly when consecutive starts differ by less than $q$, which reduces to $b<a$.

Hence every drawing has at most one neighbor under the restricted rule. The number with a neighbor is

$$
4\binom{q-1}{2}^2,
$$

since the spacings give $\binom{q-1}{2}$ choices by writing $q-d_i$ as three positive parts of $q$, and there are $\binom{q-1}{2}$ ordered jump pairs with $b<a$. At $q=3$ this leaves just four drawings of degree one. The graph consists of **two edges and twelve isolated vertices**. If through seams are allowed at intermediate stages, the [bar-straightening proof](Turns.md) connects every one of the drawings to a grid.

## 5. How expensive is the cheapest straight cut?

We can quantify the absence of a through seam. For a tiling $T$ let $c(T)$ be the minimum number of tiles whose **interiors** are cut by a straight segment joining opposite walls. We allow diagonal cuts and cuts that run along tile edges or through vertices.

For odd $N>1$ write $\pi$ for its least prime divisor. Then

$$
c(T)=0\qquad\text{or}\qquad c(T)\ge\pi .
$$

To see this, suppose first that there is no through seam. Use $p,q,k$ as in Section 1. In each unit column let $h_i,v_i$ count horizontal and vertical tiles met in their interiors. We have

$$
ph_i+qv_i=kpq,
$$

so $q\mid h_i$ and $p\mid v_i$. If $a_i$ counts horizontal tiles starting at $x=i$, then $h_i=a_i+\cdots+a_{i-q+1}$ with zeros outside the board. Successive differences again give $q\mid a_i$. Exactly $h_i-a_i$ horizontal tiles cross the integer line $x=i$ in their interiors. This number is divisible by $q$. The number of vertical tiles crossing it is divisible by $p$, and when $p=1$ no vertical tile can cross an integer vertical line. The same argument with the axes exchanged applies to horizontal lines. Any positive contribution is therefore at least $\pi$.

An oblique cut or an axial cut at noninteger position meets the tile boundaries in only finitely many points. Project the segments inside tiles onto the normal to the two walls joined. Their projections have to account for the side length $kpq$ and each tile contributes at most $q$. Hence the cut costs at least $kp\ge\pi$, since $k>1$ divides $N$. A through seam itself gives cost zero. The dichotomy concerns the **minimum** cost in a drawing.

At 27 the twelve minority vertical bars in a through-seam-free drawing each cross two interior horizontal lines. Their 24 incidences on eight lines give a cut of cost at most three. Thus every such drawing has $c(T)=3$.

## 6. Avoiding both features for the first time

By Section 1 all candidates below 75 are grids or bars in the $3q$ square. A grid has a through seam. By Section 3 a bar tiling at this size with no through seam has at least two four-way junctions. This proves the required lower bound.

For the upper bound take $1\times3$ bars in a $15\times15$ square. In the bottom eight rows the horizontal starts, using zero-based columns, are

$$
(1,6,10),\quad(1,6,10),\quad(6,10),\quad(4,8,12),\quad
(12),\quad(1),\quad(0),\quad(4,8).
$$

Complete by a half-turn about the center and fill the remaining runs vertically. The cell record below prints the **bottom row first**. Read H horizontally and V vertically. Split every maximal run in its indicated direction into consecutive triples from one end. This determines each bar even in runs of six or more like letters.

~~~text
VHHHVVHHHVHHHVV
VHHHVVHHHVHHHVV
VVVVVVHHHVHHHVV
VVVVHHHVHHHVHHH
VVVVVVVVVVVVHHH
VHHHVVVVVVVVVVV
HHHVVVVVVVVVVVV
VVVVHHHVHHHVVVV
VVVVVVVVVVVVHHH
VVVVVVVVVVVHHHV
HHHVVVVVVVVVVVV
HHHVHHHVHHHVVVV
VVHHHVHHHVVVVVV
VVHHHVHHHVVHHHV
VVHHHVHHHVVHHHV
~~~

Every horizontal H run and every vertical V run has length divisible by three. There are 30 horizontal and 45 vertical bars. The following check of seams and four-way junctions uses only the displayed rows.

For the check number rows and columns **from one**. The internal vertical lines are numbered $j=1,\ldots,14$, with line $j$ just after column $j$. For $j=1,\ldots,7$ a horizontal bar crosses that line in row $7,1,1,13,4,4,1$ respectively. A half-turn covers the other seven lines.

At the horizontal line between rows $i$ and $i+1$ list the columns $C_i$ where a vertical bar continues across the line. Also list the positions $J_i$ where neither of the two rows has a horizontal bar crossing the vertical line $j$. Inclusive ranges abbreviate consecutive integers.

| $i$ | $C_i$ | $J_i$ |
|---:|---|---|
| 1, 2 | $1,5,6,10,14,15$ | $1,4,5,6,9,10,13,14$ |
| 3 | $2,3,4$ | $1,2,3,4$ |
| 4 | $1,2,3,4,8,12$ | $1,2,3,4,7,8,11,12$ |
| 5 | $1,5$–$12$ | $1,4$–$12$ |
| 6 | $5,6,7,9,10,11,13,14,15$ | $4$–$14$ |
| 7 | $4,8,12,13,14,15$ | $3,4,7,8,11,12,13,14$ |

Every $C_i$ is nonempty. For each $j\in J_i$, either $j$ or $j+1$ belongs to $C_i$. The same holds for the upper half by symmetry. Thus every internal horizontal line is crossed and every possible four-way junction is blocked. This proves existence at 75 by hand.

**If only one feature is forbidden.** A nongrid tiling first occurs at 27 by [the grid criterion](Grids.md). Section 4 supplies examples without through seams. To avoid four-way junctions instead, divide the $9\times9$ square into three vertical strips of width three. In each outer strip stack, from bottom to top, a row of three vertical bars, one horizontal bar, a row of three vertical bars and two horizontal bars. Reverse the order in the middle strip. The vertical rows inside any strip are separated by horizontal bars. The internal horizontal joins on the two sides of a strip boundary occur at heights $\{3,4,7,8\}$ and $\{1,2,5,6\}$, disjoint sets. There is no four-way junction. The qualification “nongrid” matters here, since parallel strips alone have no four-way junctions.

## 7. Counting the drawings at 75

The [row enumeration](../../Code/Square-Tilings/seams.py) gives exactly **32** drawings without either feature, in symmetry classes of sizes $4,4,8,8,8$. Unlike the first occurrence at 75, this count uses a finite computation. Here is the full recurrence.

A row word records a choice of disjoint horizontal triples in that row. Every remaining column is vertical. The number of words in width $n$ satisfies $f(n)=f(n-1)+f(n-3)$ with $f(0)=f(1)=f(2)=1$, according as the first cell is vertical or begins a horizontal triple. There are 189 words in width 15. For each word store the horizontal cells and the internal vertical lines crossed by a triple.

On arrival at a row, keep four sets.

1. Columns where an old vertical bar needs exactly one more cell, in this row.
2. Columns where an old vertical bar needs exactly two more cells, starting in this row.
3. Vertical lines crossed by horizontal bars in the preceding row.
4. Vertical lines not yet crossed anywhere.

Initially the first three sets are empty and the fourth contains every internal vertical line. The union of the first two sets is the set of busy columns. Except in the bottom row this set must be nonempty to avoid a horizontal through seam. Try every row word avoiding horizontal cells in busy columns. Except in the bottom row, for every line $j$ require at least one of the following.

* A horizontal triple crosses $j$ in the previous or the present row.
* The column immediately left or right of $j$ is busy.

This is exactly the four-cell test of Section 3. Every vertical cell that is not busy must start a new three-cell bar. Reject such a start with fewer than three rows left including the present one. For the next row the old second set becomes the first, the new starts become the second, the present crossings become the third and those crossings are removed from the fourth. At the end there must be no unfinished bars and no remaining uncrossed line.

Every drawing selects a unique sequence of row words. Conversely each accepted sequence supplies all bars, with both prohibitions checked at the only stage at which a junction or a horizontal seam is completed. The program reconstructs the actual sets of triples, checks every internal line and every interior lattice point directly from the cell owners, and forms the orbits under all eight square symmetries.

For comparison, at 27 the program also runs the unrestricted recurrence and checks the number of drawings at each horizontal count. The table for the other five counts is obtained by exchanging the axes.

| Horizontal bars | All drawings | Without a through seam |
|---:|---:|---:|
| 0 | 1 | 0 |
| 3 | 70 | 0 |
| 6 | 1,203 | 0 |
| 9 | 5,703 | 0 |
| 12 | 11,603 | 8 |

The total unrestricted count is 37,160. For the sixteen drawings without a through seam, the program tries both quarter turns of every proper subsquare of whole bars and checks the graph in Section 4.

Run the following from the repository root with Python 3.10 or later. No external packages are needed.

~~~sh
python -B Code/Square-Tilings/seams.py
python -B Code/Square-Tilings/seams.py --show
~~~

The second form also prints the three representatives at 27, the hand construction at 75 and a representative of each of the five orbits at 75. All printed rows start at the bottom.

[Contents](README.md) · [Turning smaller squares](Turns.md)
