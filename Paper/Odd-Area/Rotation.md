# Recovering right angles and comparing areas

[Theorems](README.md) · [Directions and signed area](Directions.md) · [One centrally symmetric filler](One-Filler.md)

We prove Theorem A. Recall that $V$ is the affine space of turn assignments. The formal directions are multiplied by an odd $q\equiv1\pmod4$, and a label is read modulo four. Integer labels correspond to steps in the signed-area calculation. We must distinguish the directions of those steps from the true directions of the sides.

## 1. Which sums of turns are fixed?

Fix $q$ as in the [construction of the labels](Directions.md). Among the solutions $x\in V$ for which every $qx_j$ is dyadic, choose one minimizing the number of consecutive runs of corners on the designated prototile for which

$$
q\sum_{j\text{ in the run}}x_j\quad\text{is an integer}.
$$

We include runs crossing the starting point, going at most once around the tile. There are finitely many runs.

For every run so counted, the **unmultiplied** sum is constant on $V$. Otherwise the homogeneous system has an integer solution $v$ changing that sum, by elimination and clearing denominators. For large $n$ the perturbation $x+2^{-n}v$ loses this run and creates no new one. This contradicts minimality.

## 2. A trip from east to north

Suppose four sides of one designated tile, read counterclockwise, have labels east, north, west, south in that cyclic order. They need not be consecutive. We claim that the four true turns between these sides, including all intermediate corners, are each one right angle.

On a circle of circumference four, travel at unit speed in the positive direction and three times as fast in the negative direction. The least time to cover displacement $t$ is

$$
c(t)=\min\{t,(4-t)/3\}\qquad(0\le t\le4),
$$

extended periodically. Concatenating trips gives subadditivity. Both arcs from zero to one take one unit of time, so every point lies on a shortest route from zero to one. In particular,

$$
0\le c(t)\le1,\qquad c(t)+c(1-t)=1,\qquad c(2)=2/3.
$$

Give corner $j$ the new turn $y_j=c(qx_j)$. We shall prove that $y$ belongs to $V$.

**At a vertex.** With notation as in the vertex equations, the total is at most $b$, which is at most $2b-h$ if $b\ge h$. Since the true interior angles at the $b$ corners are strictly less than two, $h<2b$. The only remaining case is $b=3,h=4$. The three label increments $u,v,w$ then sum to two modulo four. Thus

$$
c(w)\le c(1-u)+c(1-v)=2-c(u)-c(v).
$$

**On a tile.** The chosen sides divide the turn sequence into four runs with total increment one modulo four in each. Their costs are at least one each. On every other designated tile use the corresponding runs. A reflection reverses both the order and the sense of the labels. So the lower bound four holds on every designated tile.

A rectangular filler contributes four. For a rotational filler, let $r$ be its prescribed even order. One rotation step advances the formal turns by $4/r$ since the $r$ runs are identical. If $4\mid r$, split the cycle into quarters. Each has label increment one and costs at least one. If $r=2m$ with $m\ge3$ odd, then $2q/m$ is dyadic, so $m\mid q$. The increment in each rotation step is two modulo four. The total is at least $2m\,c(2)=4m/3\ge4$.

The upper bounds at vertices and the lower bounds on pieces have the same sum. Indeed, the true turns attain both sets of bounds, and each turn is counted once on each side. Thus equality holds everywhere. The new turns also respect every required symmetry and every prescribed right angle. Hence $y\in V$.

Each of the four chosen runs has cost exactly one. Its label increment is an integer, so by §1 its sum of turns is constant on $V$. The true turns therefore sum to one on each run. This proves the claim for **every** such choice of four sides.

## 3. One northbound step

Let $A$ be the true area of a designated tile and $J$ the signed area of its formal walk. We prove $J\le A$, with equality only for a rectangle. Assume $J>0$. Set the horizontal coordinate of a leftmost southbound step $S$ equal to zero. The southbound terms in $J$ are nonpositive, so there is a northbound step $N$ at some $X=d>0$.

On the way from $S$ to $N$ there is an eastbound step, and on the way back there is a westbound step. Any such pair completes the pattern in §2. Fixing the true direction of $S$ therefore fixes all three other true directions. A convex polygon has at most one whole side in a given directed direction. Consequently there is just one northbound side at positive $X$, just one eastbound side on the outward arc and just one westbound side on the return arc. Both horizontal sides have length at least $d$. In particular,

$$
J\le d\,|N|.
$$

Rotate the **actual** tile to make $N$ point up. The other two sides are horizontal supporting segments, each of length at least $d$. Convexity, by interpolation between them, gives a horizontal section of length at least $d$ at every intermediate height. At the heights spanned by $N$, that side supplies the right endpoint. Sweeping $N$ a distance $d$ to the left gives a rectangle contained in the tile. Thus $d\,|N|\le A$, with equality only if the tile is this rectangle.

## 4. The fillers

For a rectangular filler, either all four sides survive or none do. Accordingly $J=A$ or $J=0$.

Let a rotational filler have perimeter $P$ and let the total lengths of its eastbound and northbound steps be $a,b$. Its horizontal span is at most $a$, and $2(a+b)\le P$. Hence

$$
J\le ab\le P^2/16.
$$

Let $\rho$ be the least distance from the rotation center to a supporting side line. The $r$ images of such a line bound a regular circumscribed $r$-gon containing the filler. Cutting a convex polygon by a half-plane cannot increase its perimeter, since a chord replaces a polygonal path. Decomposition into triangles from the center now gives

$$
P\le 2r\rho\tan(\pi/r)\le8\rho,\qquad
A\ge \rho P/2\ge P^2/16.
$$

Here $\tan x$ lies below its chord on $[0,\pi/4]$. Equality requires $r=4$ and no proper cut from the circumscribed square.

Thus $J\le A$ on every piece. The two totals agree, forcing equality on every piece. The pieces are rectangles, and their axes propagate across each positive-length contact. A path from the boundary avoiding the finitely many junctions reaches any given tile, so the axes agree with the frame. This proves Theorem A.

**One further consequence.** A centrally symmetric filler of perimeter $P$ and area $A$ with $16A>P^2$ and a pair of perpendicular sides may also be allowed. In $V$ identify its opposite turns and require the four runs between the perpendicular sides and their opposites to have sum one each. The cost argument preserves those four sums. The strict signed-area comparison precludes even one such filler.
