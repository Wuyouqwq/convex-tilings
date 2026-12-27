# Rectangular L-trominoes in a square

For $a,b>0$ write

$$
T(a,b)=([0,2a]\times[0,b])\cup([0,a]\times[b,2b]).
$$

A tiling uses finitely many congruent copies with disjoint interiors. Rotations, reflections, arbitrary translations and partial edge contacts are allowed.

## Exact side lengths

**Theorem.** A square of side $S$ admits a tiling by $T(a,b)$ if and only if $U=S/a$ and $V=S/b$ are integers satisfying

1. $U,V\ge 2$,
2. $3\mid UV$,
3. if one equals $3$, the other is even.

The tile count is $UV/3$. Every admissible side length has a realization using only translations and coordinate sign changes. Individual tilings may use both assignments of the tile axes.

### Two periods

Tiles sharing a positive-length edge segment have the same unordered pair of axes. This adjacency graph is connected, as witnessed by paths between interior points crossing edges transversely and missing the finitely many vertices. A wall fixes the common axes.

Each tile splits into three $a\times b$ rectangles. For $c=a$ and for $c=b$, the integral of $\sin(2\pi x/c)\sin(2\pi y/c)$ vanishes on each rectangle in either orientation. Its integral on $[0,S]^2$ is

$$
\left[\frac{c}{2\pi}(1-\cos(2\pi S/c))\right]^2.
$$

Thus $U,V$ are integers. The two bounding spans and the area give conditions 1 and 2. Write $a=m\lambda$, $b=n\lambda$ with $m\le n$ coprime integers, interchanging axes if needed. Then

$$
S=mn\lambda k,\qquad (U,V)=(nk,mk),\qquad N=mnk^2/3
$$

for a positive integer $k$. Scale $\lambda$ to one. A horizontal line avoiding vertices cuts intervals of lengths $m,2m,n,2n$. Summing from the wall puts every vertical edge on an integer coordinate. Vertical lines do the same for horizontal edges.

### The grid construction

The unit-grid L-tromino criterion is classical. See [Ash and Golomb, *Tiling rectangles and deficient rectangles with trominoes*, Theorem 1](https://condor.depaul.edu/mash/tilerec2a.pdf). Here is a direct argument.

In a $3\times q$ grid weight the three rows $1,-1,1$. Each L has weight $\pm1$, while both the board weight and the tile count are $q$. Thus every L has its double row on an outside row. Each outside row must have even length.

For sufficiency, if an even side faces a dimension divisible by three, use $2\times3$ blocks, each filled by two Ls. If the even side itself is divisible by three, it is divisible by six. Decompose the other side into twos and possibly one three and use the same blocks in either orientation. For two odd dimensions the width divisible by three is at least nine and the height is at least five. Start with the following $9\times5$ grid, one tile per letter.

```text
C C F H H K K O O
B C F F H J K N O
B B D G G J J N N
A D D E G I L M M
A A E E I I L L M
```

Increase the height in steps of two and the width in steps of six. Each added strip admits the same block construction. Stretch the resulting $U\times V$ grid by $(x,y)\mapsto(ax,by)$. All four corners that can be omitted in a $2\times2$ block are related by coordinate reflections, which commute with the stretch. This proves sufficiency with Euclidean congruence.

### Why exchanging axes cannot evade the three-row obstruction

Suppose $mk=3$ and $nk$ is odd. If $m=3,k=1$, every generic horizontal slice gives $mu+nv=mn$ with $u,v$ nonnegative integers. Coprimality leaves only $(n,0)$ and $(0,m)$. Each slice meets tiles of a single axis assignment. Vertical slices have the same property and crossing the two families forces a single assignment throughout. Summing from the walls now gives the corresponding rectangular grid. The three-row argument rules it out.

The remaining case is $m=1,k=3$, so we must exclude $T(1,r)$ in a square of side $3r$ for odd $r$. For $r=1$ the grid proof suffices. Take $r\ge3$. Integer coordinates have already been proved.

Call a tile vertical if it has a column of height $2r$ and a neighboring arm of height $r$. The horizontal type is its transpose. Let $v,h$ be their counts, so $v+h=3r$. For each column residue $i$ modulo $r$ let $F_i=R_i+L_i$ count full vertical columns, split according to whether their arm points right or left. A horizontal tile contributes three cells to each residue. Counting all $9r$ cells of residue $i$ gives

$$
2F_i+R_{i-1}+L_{i+1}=9-3h/r=3v/r=:A.
$$

The integer $A$ becomes $9-A$ upon interchanging axes. Take $0\le A\le4$. In **each individual row** the number of vertically covered cells in columns $i,i+r,i+2r$ is independent of $i$, because a horizontal tile contributes an interval of length $r$ or $2r$ when present. Denote this number by $c(j)$ for row $j$.

- **$A=0$ or $1$.** Zero gives the single-assignment grid obstruction. One gives $F_i=0$ for all $i$ despite $v>0$.
- **$A=2$.** Each occupied residue has one full column and no incoming arm. Its row indicator is therefore exactly $c(j)$. All vertical tiles have the same vertical span $[t,t+2r]$, including their arms. Below and above this strip the heights are $t$ and $r-t$. Both must be even. Indeed, a wall of width $3r$ meeting only horizontal tiles forces two complete rows of horizontal tiles. In units of $r$ the wall pattern $1+1+1$ makes the first two full bars overlap in the next row. In pattern $2+1$ the right tile fills $[r,3r]$ in the next row, forcing the left arm to fill $[0,r]$. Reflection covers $1+2$. Remove these two whole tiles and repeat. A last single row would force one further all-horizontal row where vertical columns already occur. Applying this at both walls contradicts odd $r$.
- **$A=3$.** Each $F_i\le1$, and a missing column could receive at most two arms. Thus every residue has one column and receives one arm. The induced permutation of the odd cycle uses neighboring steps. Its cycles are adjacent pairs or a full circuit, so all arms point the same way, say right. Let $f_j$ count full vertical columns in actual column $j$, with $f_{-1}=0$. Each $f_j$ is zero or one since two spans of length $2r$ would overlap, and $f_{3r-1}=0$. The vertical coverage of column $j$ is $d_j=r(2f_j+f_{j-1})$. It is nonincreasing in the first $r$ columns and nondecreasing in the last $r$ columns. Indeed a horizontal tile beginning at $s\in[0,r]$ changes coverage only at $s,s+r,s+2r$, so in the interiors of those two ranges its coverage can only start or only end, respectively. If $f_0=0$ the first range is empty of vertical tiles. If $f_0=1$, monotonicity forces $f_1=0$, then $f_2=0$, then all subsequent entries in that range vanish. Thus $f_{r-1}=0$. At the far end $d_{3r-1}/r=f_{3r-2}$ cannot equal one since the preceding value would be at least two. Hence the last range has zero coverage, including $f_{2r-1}=0$ by the formula for $d_{2r}$. Residue $r-1$ has no column, a contradiction.
- **$A=4$.** Here $F_i\le2$ and the mean is $4/3$. Some residue has two columns and no incoming arm. Every full column spans the central rows $r,\ldots,2r-1$. Consequently $c(j)=2$ there, leaving horizontal coverage of exactly $r$ in each such row. The horizontal arm in row $r+1$ must have a full bar of length $2r$ in a neighboring central row, which is impossible.

This completes the necessity proof.

## Consequences for odd counts

Allowing $a,b$ to vary, the odd counts are **exactly the odd composite integers greater than nine**. Indeed the grid dimensions must both be odd, one at least nine and divisible by three, the other at least five. Thus $UV/3$ factors into two integers at least three and five. Conversely factor any such count as $xy$ with $x\ge3,y\ge5$, choose grid dimensions $3x,y$, and stretch to a square.

For $T(5,9)$ the full count set is $\{15k^2:k\ge1\}$. The displayed grid with cells of width five and height nine is the smallest example, of side $45$. More generally, for any integer $\kappa=3^u c\ge1$ with $3\nmid c$, take $a=5c^2$ and $b=9\cdot3^{2u}$. These are coprime and at least five. The smallest common side $ab$ works, so the minimum count is exactly $15\kappa^2$.

These count statements concern the specified family of Ls. The next argument allows unequal arm fractions.

## Rectangular aspect ratios for general Ls

**Theorem.** Fix an odd $N>1$. The aspect ratios $\rho\ge1$ of rectangles tiled by $N$ congruent copies of some

$$
L=([0,W]\times[0,Y])\cup([0,X]\times[Y,H]),
\qquad 0<X<W,\quad 0<Y<H
$$

form a finite union of intervals and isolated points. Every finite endpoint and isolated point is rational with reduced numerator and denominator at most $8(N+2)N^3$.

**Proof.** Normalize the rectangle to $[0,\rho]\times[0,1]$. As before the axes propagate. Each generic horizontal or vertical slice counts lengths from $\ell=(W,X,H,Y)$ with a nonnegative integer row of sum at most $N$. If lengths coincide, label them by their original role on the tile. We first prove that the rows span dimension four.

Let $z$ annihilate all rows. Integrating the zero sums over each family of slices gives

$$
N_0 A+N_1 B=N_1 A+N_0 B=0,
\quad A=Yz_W+(H-Y)z_X,\quad B=Xz_H+(W-X)z_Y,
$$

where $N_0,N_1$ count the two axis assignments. They differ since $N$ is odd, so $A=B=0$. Integrate again, multiplying each slice by its transverse coordinate. The translation terms vanish by $A=B=0$. For the original L the moments simplify to

$$
U=\tfrac12 H(H-Y)z_X,\qquad V=\tfrac12 W(W-X)z_Y.
$$

Reflections change the corresponding sign and exchanging axes exchanges the moments. The two equations in $U,V$ thus have an integer coefficient matrix congruent modulo two to the matrix with diagonal $N_0$ and off-diagonal $N_1$. Its determinant is odd. Hence $U=V=0$, then $z_X=z_Y=0$ and finally $z_W=z_H=0$.

Choose four independent rows, forming $M$. The right-hand sides are $1$ or $\rho$. With $D=|\det M|\le N^4$, Cramer's rule gives $\ell_i=(A_i+B_i\rho)/D$ with $|A_i|,|B_i|\le4N^3$ by expansion along the replaced column and the row norm bound. Only finitely many such systems occur.

A slice through a full arm locates the left or bottom of each bounding box by summing at most $N$ lengths from a wall. Vertex offsets require at most two further signed lengths. Thus all coordinates, including the frame, have the form $(a+b\rho)/D$ with integer coefficients of magnitude at most $K=4(N+2)N^3$. There are finitely many choices of these translation formulas and tile orientations.

For each choice cut $[1,\infty)$ at one and at every root of a nonidentically zero difference of two like coordinates. All cuts have reduced numerator and denominator at most $2K$. On an intervening open interval the weak order of every coordinate list is fixed. Increasing piecewise linear maps of the two axes send the coordinates of a tiling at one parameter to those at any other parameter in that interval. Their product sends each constituent rectangle to the prescribed one, preserving strict arm inequalities, coverage and interior disjointness. The prescribed common lengths still give congruent Ls. Each interval therefore works in full or is empty, while the cut points can be considered separately. Taking the finite union proves the claim.
