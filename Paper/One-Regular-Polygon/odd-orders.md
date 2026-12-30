# One regular polygon of odd order at least five

**You Wu**

[One regular polygon](README.md) · [Signed lengths and quadrilaterals](odd-lengths.md) · [Verification guide](../../Code/Regular-Polygon/README.md)

A rectangle is partitioned into one regular $n$-gon and finitely many other pieces, called tiles. Here $n\ge5$ is odd. All pieces are compact and convex, with nonempty and mutually disjoint interiors. The regular polygon is sometimes called the hole, but it counts as a piece of the tiling. It may touch the frame. Reflections, partial side contacts and T-junctions are allowed. There are no additional fillers.

**Theorem 1.** If the tiles are similar with pairwise commensurable linear scales, choose a common unit so that their scales $\lambda_j$ are positive integers with greatest common divisor one. Then

$$
 \sum_j \lambda_j\equiv0\pmod 2.
$$

In particular an odd number of congruent tiles is impossible.

**Theorem 2.** If $n\ge11$, no number of congruent tiles is possible. For similar tiles of pairwise commensurable scales the same exclusion holds regardless of parity except possibly for quadrilaterals at $n=13$. By Theorem 1 the remaining case requires at least two distinct scales and an even sum in the primitive integral normalization.

**Angular restriction.** Suppose only that the tiles have a common cyclic list of interior angles up to reversal. Their side lengths may vary independently. The regular polygon then has at most 35 sides. Quadrilateral tiles require $n\in\{5,7,9,13\}$, and pentagonal tiles require $n\in\{5,7,9\}$.

No bound on $n$, the number of tiles, the angles' denominators or the side lengths is imposed in the enumeration. The restriction on $n$ comes out of a simultaneous search over angles and $1/n$. The resulting angle lists are necessary conditions. The proof does not establish existence for the smaller orders at even scale sum.

## Structure of the proof

| Section | Role |
|---|---|
| [1. All odd orders at once](#1-all-odd-orders-at-once) | Reduce to 37 triangular, 31 quadrilateral and 18 pentagonal orders |
| [2–3. Signed lengths and four area products](odd-lengths.md) | Prove Theorem 1 for triangles and quadrilaterals |
| [4. Two inward arms of a pentagon](odd-pentagon-tiles.md) | Finish Theorem 1 |
| [5. Large orders without a parity hypothesis](odd-large.md) | Prove Theorem 2 directly from §1 |
| [Appendix A. Two right angles](odd-right-angles.md) | Two hand arguments avoiding the enumeration, including different large polygon orders |
| [Appendix B. Several regular pentagons](odd-several.md) | Allow arbitrary pentagon sizes with a single commensurable triangle type |

The [verification package](../../Code/Regular-Polygon/README.md) regenerates the entire [table of 86 orders](../../Code/Regular-Polygon/orders.tsv) and checks the cyclotomic calculations with integer and rational arithmetic. The table is a comparison target and an optional input for checking just the later steps. The enumeration does not use it. Appendix B has its own independent enumeration.

## 1. All odd orders at once

### 1.1. The corner budget

Two distinct pieces have intersection contained in a line, since otherwise they share a triangle of positive area. Every interior boundary point of a piece lies on another piece by finiteness and closedness. Together with the frame sides these intersection lines cover its boundary. Thus every piece is a polygon. Merge consecutive collinear sides.

Count only vertices bearing genuine angles, and remove any straight sector. The remaining sums are a quarter turn, a half turn or a full turn. Quarter turns occur at the four frame corners, where the regular polygon cannot contribute since its angles are obtuse. Suppose there are $N$ tiles with $k$ corners each and $J,I$ vertices of the last two types. Let $U$ be the total excess of the genuine angle counts over $1,2,3$ respectively. Counting angles and summing their measures in units of $\pi$ gives

$$
 kN+n=4+2J+3I+U,\qquad
 (k-2)N+n-2=2+J+2I.
$$

Consequently $J+2U=(6-k)N+4-n$. Since $n\ge5$, only $k=3,4,5$ are possible.

**On every frame side some whole tile edge has two nonobtuse ends.** Indeed, the side is a union of whole edges. Among $b$ such edges only the $b-1$ intermediate points can take an obtuse end, at most one each. An edge with neither end obtuse cannot belong to the regular polygon.

### 1.2. Finite branching with the order unknown

Use a full turn as the unit. Sort the tile angles as

$$
 0<v_1\le\cdots\le v_k<1/2,\qquad v_2\le1/4,\qquad
 \sum v_i=(k-2)/2 .
$$

Keep equal positions separately labeled. Introduce the additional variable $t=1/n$. A vertex row has the form

$$
 p\cdot v-ht=b,\qquad p\in\mathbb Z_{\ge0}^k, \tag{1}
$$

where $h$ indicates the presence of a corner of the regular polygon. Its angle is $1/2-t$.

| Row number | Vertex after removal of straight sectors | $h$ | $b$ | Minimum $\sum p_i$ |
|---|---|---:|---:|---:|
| 0 | Full turn without a polygon corner | 0 | 1 | 3 |
| 1 | Half turn without a polygon corner | 0 | $1/2$ | 2 |
| 2 | Frame corner | 0 | $1/4$ | 1 |
| 3 | Full turn with a polygon corner | 1 | $1/2$ | 2 |
| 4 | Half turn with a polygon corner | 1 | 0 | 1 |

Start from the tile angle sum. At any stage intersect the current affine equations with the closed angle domain and $0\le t\le1/5$. This is a bounded rational polytope. A vertex can be found by adjoining a full independent set of active walls, also when the polytope has smaller dimension than the affine space. Reject empty intersections, those with $t$ or $v_1$ identically zero, and those with $v_k$ identically $1/2$.

We need a rational trial point $(z,s)$ in this polytope with $z_1>0$ and $s$ at least every still possible actual reciprocal order. Take the vertex $x$ maximizing $v_1$, breaking ties by largest $t$, and the vertex $y$ maximizing $t$, breaking ties by largest $v_1$. Write $T=t(y)$ and let $m$ be the smallest odd integer at least $1/T$. If $1/m=T$ and $v_1(y)=0$, no point on the maximizing face has positive first angle, so increase $m$ by two. Thus $1/m$ bounds all still possible actual values from above. Reject the space if $\min t>1/m$. Otherwise take $x$ when $t(x)\ge1/m$, or interpolate from $x$ toward $y$ until $s=1/m$. The correction when $T=1/m$ ensures $z_1>0$ even if the interpolation ends at $y$.

Sum the residuals of the **actual** vertex rows at this trial point, with their actual multiplicities. Every position occurs $N$ times, and $n$ rows contain the polygon corner. Evaluating the same sum at the actual solution gives zero, so the trial sum is

$$
 N\sum(z_i-v_i)-n(s-1/n)=1-ns\le0.
$$

All rows already implied by the current space have zero residual. If an independent actual row remains, at least one such row must have $p\cdot z\le b+hs$. Each coefficient is therefore bounded by $(1+s)/z_1$ at this node. Enumerate all the nonnegative integer vectors satisfying this inequality and the count minimum. Retain a row if its equation meets the polytope. Given its nonpositive trial residual this just tests for a nonnegative residual at some vertex. Recurse on each independent retained row. The rank increases at each step, and primitive reduced row form identifies repeated spaces. This proves finiteness and provides a branch reaching the actual row space of every tiling.

Every visited space is also considered as a possible final space. The complete actual rows fix $t$, since their sum minus $N$ times the initial angle equation gives $-nt=-1$. When $t$ is fixed it must equal $1/n$ for some odd integer $n\ge5$. Collect every vertex row implied by the space, all of which occur among the bounded candidates above, and require both a frame-corner row and a row with $h=1$. This includes spaces of positive dimension in the angles. No assumption of rational angles has been made.

### 1.3. Balance and the eight edges from the frame corners

For a fixed $n$ associate to each possible row the column

$$
 B=(p_1-p_k,\ldots,p_{k-1}-p_k,\ 4h-nc),
$$

where $c$ is one for a frame corner and zero otherwise. The actual multiplicities give a nonnegative zero sum with a strictly positive coefficient at every row used. Delete any row which cannot participate with positive weight in such a sum.

Now try each cyclic order of the $k$ labeled positions, up to reversal. For each nonempty proper subset $A$ of positions, count the far endpoints in $A$ when traveling one whole edge from each of the four frame corners along both incident frame sides.

* At a corner occupied by a single position $i$ the two departures reach its two cyclic neighbors. Count how many of those belong to $A$. At a split corner let $e$ be the number of angle occurrences having a neighbor outside $A$. The two departures use distinct occurrences, so at least $\max(0,2-e)$ of their destinations lie in $A$.
* A full turn receives no arrival. A single-position frame corner receives at most $2\mathbf1_{i\in A}$. A split corner or half turn receives at most $\min(2,\sum_{i\in A}p_i)$. Two different edges coming along the same straight frame side have different terminal occurrences. Giving an interior half turn the same allowance only weakens the test.

Append the upper bound for arrivals minus the lower bound for departures as a new coordinate of $B$. Add a negative unit column in that last coordinate to absorb any slack. The actual rows still participate in a nonnegative zero sum. Apply the support deletion for each subset separately and repeat until no rows are lost. Require an adjacent nonobtuse pair as in §1.1.

**Exact support deletion.** Eliminate one coordinate at a time. Pass the columns with zero there unchanged, dropping that coordinate. Combine each positive entry $a$ with each negative entry $-b$ by taking $b$ times the first column plus $a$ times the second. Carry along the union of their source sets. In any zero sum, the positive and negative contributions to that coordinate have equal total and can be matched in portions, which gives the same sum of reduced columns. Conversely every reduced column expands with positive weights on its sources. Positive multiples may be identified, keeping all sources since a positive contribution can be split among them. The sources left after eliminating all coordinates are precisely those usable in a nonnegative zero sum. The test permits real multiplicities and so is necessary for integral ones.

### 1.4. Recomputed table

[orders.cpp](../../Code/Regular-Polygon/orders.cpp) traverses the row spaces. [angles.py](../../Code/Regular-Polygon/angles.py) tests balance, cyclic orders and endpoints. The first numerical column counts distinct reduced spaces before feasibility pruning. Candidates are spaces with fixed admissible $t$ and both required kinds of rows. The final column counts angle lists up to cyclic shift and reversal, including identifications when angle values coincide.

| $k$ | Spaces | Candidates | After balance | Cyclic orders |
|---:|---:|---:|---:|---:|
| 3 | 10,434 | 87 | 37 | 37 |
| 4 | 39,296 | 432 | 93 | 31 |
| 5 | 398,283 | 1,549 | 72 | 18 |

| $k$ | $n=5$ | 7 | 9 | 11 | 13 | 15 | 21 | 25 | 35 |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | 12 | 8 | 6 | 2 | 2 | 4 | 1 | 1 | 1 |
| 4 | 15 | 9 | 6 | 0 | 1 | 0 | 0 | 0 | 0 |
| 5 | 8 | 6 | 4 | 0 | 0 | 0 | 0 | 0 | 0 |

No space with a free angle survives. The [full angle list](../../Code/Regular-Polygon/orders.tsv) records $k,n,d$ and the cyclic angle numerators, where $d$ is their least common denominator in turns. These figures prove the angular restriction. They use only the common cyclic angle order. The length hypotheses enter next.

**Result entries.** [T250161](../../Results/Topics/G0095.md#t250161) for the odd orders at least five, [T250162–T250163](../../Results/Topics/G0095.md#t250162), [D250081–D250082](../../Results/Topics/G0095.md#d250081).
