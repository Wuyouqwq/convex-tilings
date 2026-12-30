# A matching upper bound for dominoes

[Main results](README.md) · [The lower bound](Domino-Lower.md)

Let $W\ge H\ge1$ be integers with $WH$ even and at least four. We construct a tiling in which at most $O(W\log(H+1))$ individual dominoes have any convex partner. The bound on $\nu_*$ follows at once.

The main step will be to retile a region close to a diamond of radius $w$, using whole dominoes of a parallel tiling. Only $O(w)$ cells in such a region can belong to dominoes with partners. We will pack these regions into the frame at different scales, keeping the sum of radii bounded by $8W$ at each scale.

## 1. Reflect a pattern across the sides of a square

Work on the plane of unit cells labelled by their lower left corners. Let $M_0$ pair $(2c,y)$ with $(2c+1,y)$ for every $c,y\in\mathbb Z$. A second tiling will be built from the pattern $\Sigma_0$ in [the preceding chapter](Domino-Lower.md). For a cell $(u,v)$ in $\Sigma_0$, the step $\delta$ to its partner is east, west, north or south according as $u+v$ is $0,1,2$ or $3$ modulo four.

Fix $w=4t$ with $t$ a positive integer. Divide the plane into squares of side $w$. For a cell $(x,y)$ write

$$
x=b_xw+u,\qquad y=b_yw+v,\qquad 0\le u,v<w .
$$

Fold the square back onto the square at the origin by taking $s_x=u$ for $b_x$ even and $s_x=w-1-u$ for $b_x$ odd. Define $s_y$ similarly from $v,b_y$. Read the step $\delta=(\delta_x,\delta_y)$ at $(s_x,s_y)$ in $\Sigma_0$. In the new tiling $M_w$ pair $(x,y)$ with

$$
\big(x+(-1)^{b_x}\delta_x,\ y+(-1)^{b_y}\delta_y\big).
\tag{10}
$$

For a step inside a square, applying the rule again gives the reverse step, as in $\Sigma_0$. For a step across a square boundary, the new cell folds back to the very same $(s_x,s_y)$, while the parity in the coordinate of the step reverses. Again the next step returns. Thus (10) is a perfect matching of the cells. It has period $2w$ in both directions. Within each square the dominoes lying wholly in that square are part of a single reflected or translated copy of $\Sigma_0$.

## 2. The alternating cycles

Superimpose $M_0$ and $M_w$. Contract each horizontal domino of $M_0$ to a vertex $(c,y)$ representing its two cells $(2c,y),(2c+1,y)$. Common dominoes can be set aside. At every other contracted vertex the two cells give two incident edges from $M_w$. A cycle in this graph represents a closed alternating cycle of the two matchings before contraction. On the entire set of cells of such a cycle either matching can be used independently of all other cycles.

We verify that these cycles are finite and locate one that surrounds a large diamond. No $M_0$ domino crosses a reflection line because $w$ is even. In the unreflected square $0\le x,y<w$, the contracted vertices have $0\le c<a=w/2=2t$. The rule before contraction gives the following table, including the edges leaving the square.

| $2c+y\bmod4$ | Neighbors after contraction |
|---:|---|
| 0 | Common domino |
| 1 | Left, up |
| 2 | Up, down |
| 3 | Down, right |

For example in residue 1 the left cell goes left and the right cell goes up. A step up adds one to the residue and a step right adds two. Thus a path entering from the left repeats the steps up, up, right until it exits. A path entering from the bottom starts with up, right and then follows the same repetition. These paths cannot close inside a square.

Here are their endpoints for $0\le j<t$. The counts include the first and last contracted vertices in the square.

| Entry | Exit | Number of vertices |
|---|---|---:|
| Left at $y=1+4j$ | Top at $c=a-1-2j$ | $3(a-1-2j)+1=6(t-j)-2$ |
| Bottom at $c=1+2j$ | Right at $y=w-3-4j$ | $2+3(a-2-2j)=6(t-j)-4$ |

For the first row the path arrives at successive vertices $(i,1+4j+2i)$ of residue 1 until the ordinate is $w-1$. For the second it reaches $(c+1,1)$ after the first two steps if it has not already exited to the right. In the last column it exits at residue 3. Equivalently, from column $1+2j$ to the final column there are $a-2-2j$ right steps inside, with one upward step before the first exit or right step and two more upward steps per additional column. This gives the displayed exit height. The residues on each of the four sides show that all exits and entries have been included.

Across a reflection line an exit connects to its own reflected copy. Four reflected paths of the first family close around the top left corner of the initial square. Four of the second family close around its bottom right corner. In the other squares the same description holds after reflection. In particular every nontrivial component lies in a square of side $2w$ and is a cycle. Per period, counting a cycle by the corner around which it closes, the contracted lengths are

$$
24r-8,\qquad 24r-16,\qquad 1\le r\le t ,
\tag{11}
$$

one cycle of each indicated length. Each of the four squares in a period has $w^2/8$ common dominoes. The lengths in (11) sum to $3w^2/2$ and the common dominoes contribute $w^2/2$, accounting for all $2w^2$ contracted vertices in a period.

### A first construction using only one scale

Already this gives a quick proof that the paired fraction can tend to zero. On an even square of side $L$ use $M_0$ and switch to $M_w$ on every alternating cycle all of whose cells are inside the frame. Each switch uses the same cells before and after. No divisibility of $L$ by $2w$ is required.

Cells at distance at least $2w$ from the boundary agree with $M_w$ since the cycles are contained in squares of side $2w$. Mark a frame strip of width $2w+2$ and every cell whose $x$ or $y$ coordinate modulo $w$ belongs to $\{0,1,w-2,w-1\}$. The frame strip contributes at most $(8w+8)L$ cells and the other marks at most $8L^2/w+8L$. A domino meeting no marked cell, together with any possible partner, would lie in the unchanged part of a single reflection square. There it belongs to a pattern with no partners. Thus

$$
|U|\le 8L^2/w+8wL+16L .
$$

Taking $w=4\lceil\sqrt L/4\rceil$ gives $|U|=O(L^{3/2})$. For the optimal order we need to fill much more of the strip near the frame.

## 3. A region that can be retiled independently

For $s\ge0$ put

$$
D_s(X,Y)=\{(x,y):|x-X|+|y-Y|\le s\},
$$

and take $D_s$ empty if $s<0$. We will find a union $R_w$ of whole standard dominoes such that $M_w$ also restricts to a tiling of it, with

$$
D_{w-5}(w,0)\subseteq R_w\subseteq D_w(w,0).
\tag{12}
$$

Use the second family in Section 2, with bottom entry $c=1$. Its cycle surrounds $(w,0)$ and has $6w-16$ contracted vertices. To see its geometry, locate each vertex $(c,y)$ at the actual center $(2c+1,y+1/2)$ of the standard domino. Draw the edges as straight segments. These are edges of a rectangular grid of horizontal spacing two and vertical spacing one. Distinct edges cannot cross in their interiors.

In the upper left quadrant about $(w,0)$ the path starts at $(3,1/2)$, goes to $(3,3/2)$, and then, if there is a next column, to $(5,3/2),(5,5/2),(5,7/2)$. Continue by one right step and two up steps until the right exit. Each right step reduces the distance $|x-w|+|y|$ by two and each pair of up steps increases it by two. The horizontal connector across the vertical axis has endpoints with $x=w\pm1$ and $y=w-5/2$. The vertical connector across the horizontal axis at the start has $x=3$ and endpoints at heights $\pm1/2$. This description also covers $w=4$, when the first two vertices already reach the right exit.

Together with its three reflections the path is a simple closed curve winding once about $(w,0)$. Indeed each of the four parts stays in its own quadrant between consecutive axis crossings and is monotone in both coordinates there. The whole curve lies in the band

$$
w-\tfrac72\le |x-w|+|y|\le w-\tfrac32 .
$$

Let $R_w$ consist of all standard dominoes whose centers are on this curve or inside it. An edge of the contracted matching cannot cross the curve. At a vertex on the curve both incident edges have already been used by the cycle, so an edge from the interior cannot leave through such a vertex either. The set of centers therefore contains entire components, including any common dominoes. This proves that the folded matching $M_w$ tiles $R_w$ exactly.

A point of a standard domino has distance at most $3/2$ from its center in the norm $|x|+|y|$. Every selected center has distance at most $w-3/2$ from $(w,0)$, proving the outer inclusion in (12). Conversely a point at distance at most $w-5$ belongs to a standard domino whose center has distance at most $w-7/2$, so its center is on or inside the curve. This proves the inner inclusion.

The entire region and its replacement tiling can be translated by any even integer horizontally and any integer vertically while remaining aligned with $M_0$.

## 4. Packing the diamonds

We may assume the horizontal dimension of the frame is even. If only the vertical one is even, first rotate the frame. In either orientation $W,H$ continue to denote the longer and shorter dimensions. Put the origin at a corner. Use coordinates

$$
u=x+y,\qquad v=x-y.
$$

In the $(u,v)$ plane take the nested grids of squares of side $8,16,32,\ldots$, with corners at multiples of the side length. Select all squares contained in the transformed frame whose parent square of twice the side length is not contained in it. The selected squares have pairwise disjoint interiors, since two such grid squares with intersecting interiors are nested.

A selected square of side $2w$ with lower left corner $(2wi,2wj)$ corresponds in the original frame to the diamond $D_w(X,Y)$ where

$$
X=(i+j+1)w,\qquad Y=(i-j)w .
$$

In particular $w$ is a multiple of four, $X-w$ is even and $Y$ is integral. We can translate (12) into each diamond and switch the matching there. The switches have disjoint interiors and each uses entire standard dominoes. Thus they can all be performed at once, leaving the rest of the original frame tiled by $M_0$.

We need two elementary estimates about this packing.

* Every point at distance at least eight from all walls is covered. Any grid square of side eight containing its image moves either original coordinate by at most eight. That square lies in the frame and has a largest ancestor still in the frame, possibly itself. Consequently the uncovered area is at most $16(W+H)\le32W$.
* At a fixed radius $w$, each parent square of side $4w$ has a point outside the frame. Any point of the selected square differs from that point by at most $4w$ in each original coordinate. All selected diamonds of this radius therefore lie in boundary strips of total area at most $8w(W+H)\le16Ww$. Each such diamond has area $2w^2$. The sum of the radii at this scale is at most $8W$.

Since $2w\le H$, the number of available scales is at most

$$
J=\max(0,1+\lfloor\log_2(H/8)\rfloor).
$$

Summing the second estimate over the scales gives $\sum w\le8WJ$, with one summand per chosen diamond.

## 5. Counting dominoes with no possible partner

A pair must remain impossible even after the region has been placed next to other regions. Consider a unit cell center $z$ in a chosen diamond with

$$
|z_x-X|+|z_y-Y|\le w-12,\qquad
|z_x-X|\ge5,\qquad |z_y-Y|\ge5.
\tag{13}
$$

A convex pair is a $1\times4$ rectangle or a $2\times2$ square, up to rotation. Its entire union is within distance four of any of its cell centers in the norm $|x|+|y|$. Thus a pair containing $z$ would be contained in $D_{w-8}(X,Y)$, well inside the replacement region by (12), and would stay strictly in one quadrant relative to the two reflection axes through $(X,Y)$. This quadrant of the diamond lies within a single reflection square. The two dominoes would give a pair in a copy of $\Sigma_0$, a contradiction. This rules out partners across the borders of the replacement regions as well as partners inside them.

A diamond of integer radius $w$ centered at an integer point contains $2w(w+1)$ unit cell centers, by summing the row lengths. Removing the outer twelve layers costs at most $48w$ centers, by subtracting the corresponding count at radius $w-12$ or using the trivial bound when $w<12$. The two strips of width ten about the axes each cost at most $20w$ centers. At least $2w^2-88w$ centers therefore satisfy (13). This lower bound is harmless if negative. The centers counted lie strictly inside distinct diamonds.

The total area of the diamonds is at least $WH-32W$. We have consequently found at least

$$
WH-32W-88\sum w\ \ge\ WH-32W-704WJ
$$

cell centers in dominoes with no possible partner. There are two cell centers per domino, so

$$
|U|\le16W+352WJ,\qquad
\nu(T)\le\nu_*(T)\le8W+176WJ .
$$

This is $O(W\log(H+1))$, also when $H<8$ and the packing is empty. The [lower bound](Domino-Lower.md) completes Theorem 2. Taking squares of increasing even side proves that the exceptional ratio in Theorem 1 cannot be restored.

[Return to the main results](README.md)
