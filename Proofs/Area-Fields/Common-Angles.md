# A length test for convex tiles with a common angle sequence

Suppose a rectangle is tiled by $N$ convex polygons with the same cyclic sequence of interior angles, allowing reversal. Merge consecutive collinear sides first. Fix a correspondence of the $n$ genuine sides consistent with the angle sequence. The lengths $\ell_{ij}$ of side $j$ of tile $i$ may vary independently. There are no fillers. T-junctions are allowed.

Choose a finitely generated additive subgroup $\Lambda\subset\mathbb R$ containing the lengths, for instance their integer span. Put

$$
\nu(x)=\max\{k\ge0:x\in 2^k\Lambda\},\qquad \nu(0)=\infty .
$$

This is a divisibility order in the chosen group. A nonzero element has finite order in this sense, since $\Lambda$ is a free abelian group of finite rank.

## Theorem. A finite sufficient condition

For each $c\in\{-1,0,1\}^n$, write $x_i=\sum_j c_j\ell_{ij}$. Suppose

$$
\nu\left(\sum_{i=1}^N x_i\right)=\min_i\nu(x_i). \tag{1}
$$

Then every tile is a rectangle parallel to the frame. At most 121 tests are needed, after identifying $c$ and $-c$ and omitting the zero vector.

For integer lengths with $\Lambda=\mathbb Z$, a nonzero column of signed sums passes precisely when an odd number of tiles attain its minimum order. For an odd number of congruent tiles, with the sides matched by congruence, (1) holds automatically. The theorem does not require odd $N$ in general.

### 1. Formal angles and directed edge labels

Measure angles in right angles. Subdivide the tiling at every vertex. At a vertex let $b$ count genuine tile angles and let $m$ be their sum, omitting straight angles introduced by subdivision. At a corner of the frame $m=1$. Elsewhere $m=2$ or $4$, according as a half-turn or a full turn remains. In these three cases $b\ge1,2,3$, respectively, by strict convexity at genuine corners. Thus $3m\le4b$, strictly at the frame corners. Summing gives

$$
3N(2n-4)<4Nn,\qquad n\le5 .
$$

The count is also a special case of the classical restrictions on equal-sided-count convex dissections, going back to [Mahlo, Part II, §8](https://archive.org/download/topologischeunte00mahl/topologischeunte00mahl.pdf#page=53).

Give the corresponding angles common variables $\theta_1,\ldots,\theta_n$. Impose the sum $2n-4$ on a tile and the sum $m$ of genuine angles at each vertex. This rational linear system has a real solution, hence a rational solution. Use **any** rational solution, with no sign restrictions. Choose an odd positive integer $q\equiv1\pmod4$ clearing the odd parts of its denominators. For a sufficiently large $s$, direction labels lie in the cyclic group

$$
G=(2^{-s}\mathbb Z)/(4\mathbb Z).
$$

Label an eastward bottom edge by $0$. Reversing a directed segment adds $2$. Passing counterclockwise across a sector at a vertex adds the angle of the sector multiplied by $q$, using $2$ for an introduced straight angle. Around each interior vertex this adds $4q=0$ in $G$. At the boundary the prescribed angles together with the exterior sector give the same consistency. On walking counterclockwise around a tile the exterior turns add $4q=0$, since each turn is $2-q\theta_j$ modulo four.

For clarity, first assign the outgoing rays at each vertex relative labels using the sector rule, leaving one additive constant per vertex. The reversal rule fixes differences of these constants along edges. Their sum around each bounded face is zero by the turn calculation. Those face boundaries generate all cycles of the subdivided disk, so the constants exist globally. The frame directions in order are $0,1,2,3$, because $q\equiv1\pmod4$.

Let $\tau_j$ be the labels on one formal prototype traversed counterclockwise. When all tiles are traversed counterclockwise, the labels of corresponding sides on tile $i$ have the form

$$
g_i(\tau_j),\qquad g_i(t)=a_i\pm t .
$$

The minus sign accounts for reversed cyclic order, with reversal of traversal absorbed in the constant.

### 2. Opposite lengths balance separately on each tile

Write $L_j=(\ell_{1j},\ldots,\ell_{Nj})$ and define a vector function

$$
F(t)=\sum_{\tau_j=t}L_j-\sum_{\tau_j=t+2}L_j.
$$

Let $F_i$ denote coordinate $i$. Summing directed lengths and subtracting the opposite direction cancels both sides of every interior segment and also opposite frame sides. Thus

$$
\sum_i F_i(g_i^{-1}(t))=0\qquad(t\in G). \tag{2}
$$

Assume some coordinate is nonzero. Take the least order $k$ of any nonzero coordinate of any $F(t)$ and reduce (2) in the vector space $V=2^k\Lambda/2^{k+1}\Lambda$ over $\mathbb F_2$. At least one entry remains nonzero. For any subset $S\subseteq G$, the vector $\sum_{t\in S}F(t)$ is a column of signed sums as in (1), since each side index occurs once with each sign before restriction. Consequently, in $V$ we have

$$
\sum_i\sum_{t\in S}F_i(t)=0
\quad\Longrightarrow\quad \sum_{t\in S}F(t)=0 . \tag{3}
$$

Indeed, the left side means that the lifted total lies in $2^{k+1}\Lambda$, so (1) puts every coordinate there.

We show by induction on the order of a cyclic group of order a power of two that (2) and (3) force all entries to vanish. The trivial group follows from (3). In a larger group let $h$ be the unique element of order two. Add the equations indexed by $t,t+h$. Each $g_i$ preserves these pairs and induces an affine permutation on the quotient. The new values $F(t)+F(t+h)$ inherit (3) by taking unions of pairs. Induction gives $F(t)=F(t+h)$ in characteristic two. Now descend again, taking the common value of each pair. Equation (2) descends directly and (3) follows by choosing one representative per pair. A second application of induction gives zero everywhere.

This contradicts the choice of $k$. Thus the original $F$ is zero, giving exact length balance between opposite labels **on each individual tile**.

### 3. Recovering the genuine angles

A formal axis consists of a pair of opposite labels. Each axis used by a tile needs at least two sides, by positivity and balance. There are at most two axes since $n\le5$. A single axis would propagate across every positive-length contact, contradicting the two frame axes. Hence each tile has two.

On a directed segment use the increment equal to its length for label $0$, minus its length for label $2$, and zero otherwise. The increments sum to zero around each tile by Step 2, so they integrate to a vertex function $X$ on the disk. Normalize it to zero on the left frame side. Its value on the right side is the frame width.

Count the length of label $1$ minus that of label $3$ only on segments at $X=0$. Interior contributions cancel. The frame contributes the nonzero signed length of its left side. Some tile therefore has an imbalance there. Overall balance forces that tile to have another vertical-label side at $X\ne0$. Each of the two boundary arcs between these sides must change $X$, hence must use the horizontal axis. This tile uses exactly the two frame axes, with at least four switches between them. The number of switches is even and at most five, so it is four.

Thus all its labels are integers modulo four. This gives $q\theta_j\in\mathbb Z$ for every $j$. The rational solution was arbitrary, so **every rational solution has only odd denominators**. The linear system has a unique real solution. Otherwise a rational kernel vector with some nonzero coordinate would allow that coordinate of a rational solution to be set to $1/2$.

For the chosen labeling replace each angle by $1$ at an axis switch and $2$ elsewhere. This depends only on the prototype position. Each tile still has angle sum $2n-4$ because it has four switches. At a vertex the new sum is congruent to $m$ modulo two, since a switch occurs precisely when $q\theta_j$ is odd. It is at least $b$, hence at least $m$ by the three cases of Step 1 and parity. The total sum did not change, so every vertex equation holds. Uniqueness makes these the genuine angles. A genuine convex corner cannot have angle $2$, so all angles are right angles. The rectangles share the frame axes by propagation along contacts. $\square$

## Example with three different shapes

Take consecutive unit directions

$$
(1,0),\quad(0,1),\quad(-3,-4)/5,\quad(4,-3)/5
$$

and side lengths $(3p-4,4p+3,5p,5)$, once each for $p=16,48,80$. The weighted vectors close, and the four turns lie strictly between zero and a straight angle and sum to one turn. These are convex quadrilaterals without parallel sides.

For a coefficient vector $(a,b,c,d)$ the signed sum is $Ap+B$ with

$$
A=3a+4b+5c,\qquad B=-4a+3b+5d.
$$

If $B\ne0$ then $|B|\le12$ and all three orders equal $\nu(B)$. If $B=0$ and $A\ne0$, all equal $\nu(A)+4$. The zero column is automatic. Condition (1) excludes any rectangular tiling by these three shapes. Their length vectors have rank two, so a single common scale vector would miss this example.

The common angle sequence alone is insufficient. Bisect a rectangle by a diagonal and split one of the two right triangles by its altitude to the hypotenuse. All three triangles are similar.

[Index](README.md)
