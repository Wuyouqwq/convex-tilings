# When do the sloping sides pair?

Consider a square of side $S$ tiled by $N$ congruent nonrectangular right trapezoids. Reflections, arbitrary orientations, partial side contacts and T-junctions are allowed. Let $a<b$ be the bases, $h$ the perpendicular leg, and $\alpha$ the acute angle. Write

$$
W=a+b,\qquad d=b-a,\qquad L=\sqrt{h^2+d^2},\qquad 2S^2=NWh.
$$

Call the side of length $L$ joining the two nonright angles the **sloping side**. Direct it from the obtuse to the acute vertex. In the resulting multigraph, merge coincident endpoints but never split an edge at an interior contact.

The pairing question in [Rao, Ren and Wang, *Dissecting a square into congruent polygons*, §7, Problem 3](https://doi.org/10.23638/DMTCS-22-1-21) has three distinct readings.

1. Every connected component, ignoring orientation for connectivity, is a directed two-cycle.
2. The directed edges partition into two-cycles that may share vertices.
3. Each sloping side coincides as an entire unoriented segment with another.

An entire mate is unique since the two interiors must lie on opposite sides. Opposite arrows give a half-turn pair forming a $W\times h$ rectangle. Equal arrows give a mirror pair. Write $B$ for the number of sloping sides without an entire mate.

**Theorem.** The three conditions first fail at $4,6,12$ tiles respectively. At $N=12$ and $B>0$ there is just one tile up to similarity. In units with $h=2$,

$$
S=6,\qquad W=L=3,\qquad
a=\frac{3-\sqrt5}{2},\qquad b=\frac{3+\sqrt5}{2}.
$$

There are $304$ unlabelled tilings with $B>0$ in a fixed square and $42$ up to square symmetry. Exactly one symmetry class has $B=12$.

## 1. Three constructions

**Four tiles.** Divide $[0,16]^2$ at $y=8$. Cut the lower strip from $(5,0)$ to $(11,8)$ and the upper from $(11,8)$ to $(5,16)$. The two directed two-cycles share a vertex.

**Six tiles.** For the configuration of Rao, Ren and Wang, Fig. 11(a), use the following two polygons and their half-turns about $(3/2,1)$.

$$
\begin{aligned}
&(0,0),(1,0),(1,1),(0,2),\\
&(0,2),(1,1),(2,1),(2,2).
\end{aligned}
$$

They fill $[0,3]\times[0,2]$. Cut the remaining strip of $[0,3]^2$ from $(1,3)$ to $(2,2)$. Every tile has $a=h=1,\ b=2$. The arrows from $(1,1)$ to $(0,2)$ and from $(2,1)$ to $(3,0)$ each occur twice in the same direction.

**Twelve tiles and an infinite family.** Suppose $L=W$, equivalently $h^2=4ab$. In $[0,2W]\times[0,h]$ take

$$
\begin{aligned}
A&=(a,0),& U&=(W+a,0),& E&=(W,0),\\
D&=(b,h),& C&=(W+b,h),& F&=(W,h).
\end{aligned}
$$

Cut along $AD,EF,UC$. This gives two half-turn pairs. The middle two tiles fill the rhombus $AUCD$. Reflect **only those two tiles** in its diagonal $AC$. The new inner cut has endpoints

$$
E'=A+\frac bW(d,h),\qquad F'=U+\frac aW(d,h).
$$

The inner tiles are $AE'F'U$ and $E'DCF'$. The old sloping cuts $AD,UC$ now face pairs of bases. The new horizontal sloping sides are $AU,DC$.

Stack three such strips with the parameters of the theorem. At each join the sloping intervals are $[b,W+b]$ and $[a,W+a]$, overlapping in length $W-d$ strictly between zero and $L$. All twelve sides lack entire mates. Reflecting the middle strip alone instead gives four unmatched sides, all internal and none sharing a positive interval with any other sloping side.

More generally, if $2W/h=M/K$ in lowest terms, put $K$ strips across and $M$ up, all reflected the same way. The dimensions agree and all $4MK$ sloping sides are unmatched. For $a=1,\ b=h=4$ this gives forty tiles with rational coordinates. The same boxes also allow the original paired strips.

## 2. Mirror pairs and a boundary count

Suppose $B=0$ and a mirror pair occurs. At its common obtuse endpoint the two obtuse angles leave a sector of angle $2\alpha<180^\circ$ bounded by ordinary sides. Any nonright angle here must bring its mate into the sector, since the other side of either bounding ray is already occupied by an ordinary edge. An obtuse angle and any nonright mate would take at least a half-turn. Hence two acute angles fill the sector, or it is filled entirely by right angles. In the former case the new shared sloping side bisects the sector and continues straight ahead by $L$ to another double obtuse endpoint. The square is bounded, so this must stop. Then $2\alpha=90^\circ$.

A mirror pair now forms a $b\times b$ square with an $a\times a$ corner removed. All merged pieces are orthogonal and share the square axes by propagation across positive-length contacts. One such L-shaped piece cannot fill the square. If there were only two pieces and $S=b$, the missing $a$-square would be too small for the second piece. If $S>b$, the L-shaped piece reaches at most one box corner. A second L-shaped piece does no better and a proper rectangle reaches at most two. Thus $N\ge6$.

For any wall let $n_b,n_a,j,k$ count long bases, short bases, perpendicular legs and sloping sides. Score each endpoint of a wall edge by $+1,0,-1$ for acute, right, obtuse. The two scores at an interior division sum to at least zero, since an obtuse angle requires an acute angle alongside it. The box corners have nonnegative scores. The sloping sides cancel their own scores, giving

$$
n_b-n_a\ge0.
$$

Only the two angles along the wall are scored at a division, even if more tiles meet it.

## 3. The angle of 45 degrees

We prove $B=0$ for $\alpha=45^\circ$ and $N\le12$. Normalize $h=d=1$, so $L=\sqrt2$. Every side is axial or diagonal by propagation of directions. Let $u,v$ count tiles with axial and diagonal bases. If $v=0$, all diagonal seams consist exclusively of sloping sides. Along a maximal straight seam both lists start together and have constant length $L$, so they match. Assume $v>0$.

### Separating the areas

Put $\mathcal E=\operatorname{span}_{\mathbb Q}\{1,W\}$. If $\mathcal E\cap\sqrt2\mathcal E=\{0\}$, choose a rational-linear map $f$ fixing $\mathcal E$ and killing $\sqrt2\mathcal E$, extend it to all vertex coordinates, and put $g=\mathrm{id}-f$. Use one box corner as origin. Acting on both coordinates, $f$ translates every axial tile and collapses every diagonal tile. The roles reverse for $g$.

Subdivide sides at all contacts before summing signed areas. Slopes $0,\infty,\pm1$ are preserved whenever an edge survives. Collinear subdivisions telescope even if point order changes, and the internal boundary contributions cancel. Thus

$$
f(S)^2=uW/2,\qquad g(S)^2=vW/2.
$$

A wall made of $k$ sloping sides alone would need $k$ different interior divisions for their obtuse ends, but has only $k-1$. Each wall therefore contains an ordinary edge of an axial tile, giving $f(S)>0$. Comparing the sum of the two area identities with $S^2=(f(S)+g(S))^2$ gives $f(S)g(S)=0$, impossible.

A nonzero relation $p+qW=\sqrt2(p'+q'W)$ over the rationals now gives $W\in\mathbb Q(\sqrt2)\setminus\mathbb Q$. The wall sum and area identity put $S$ in the same set.

### A short arithmetic reduction

On a wall set $m=n_b+n_a,\ \lambda=n_b-n_a+2j$. If $m=0$, all scores vanish locally. Starting with a right angle at a corner forces perpendicular legs all along that wall, contradicting irrational $S$. Choose a wall with a perpendicular leg if possible. Otherwise every corner consists of two acute angles and each wall has two positive endpoint scores. Hence $m\ge1,\ \lambda\ge2$ with the same parity, and

$$
\begin{aligned}
2S&=mW+\lambda+2k\sqrt2,\\
N&\ge 2m(\lambda+2k\sqrt2),\\
(2mS-N)^2&=N(N-2m\lambda-4mk\sqrt2).
\end{aligned}
$$

The inequality uses the arithmetic-geometric mean and $2S^2=NW$. If $k>0$, the bounds force $m=k=1,\lambda=3,N=12$. The final right side is $24(\sqrt2-1)^2$, impossible since $\sqrt{24}\notin\mathbb Q(\sqrt2)$.

If $k=0$, the square of an irrational element of this field that is an integer is twice an integer square. Indeed the rational part of the element must vanish, and the squared denominator of its remaining coefficient must divide two. Thus $N$ is even. Put $N=2r$ and apply the same observation to $(mS-r)^2$ to get

$$
3\le m\lambda<r\le6,\qquad r(r-m\lambda)=2t^2,\qquad 1\le t\le3.
$$

For $r=4$ the left side is four. For $r=5$ we would need $5\mid t$. Thus $r=6$, $t=3$, $m\lambda=3$. We get $m=1,\lambda=3$, a long base and a perpendicular leg. Solving gives $S=6+3\sqrt2$, since the other sign makes $a=S-2$ negative. Now $W=2S-3>S$, so no wall can contain two bases by the score inequality. Each has exactly one, and the wall sum forces $\lambda=3,k=0$ on every wall.

### A line near the center

Let $u_x,u_y$ count tiles with horizontal and vertical bases. Both are at least two by the perpendicular legs on opposite walls. Each base of a vertical or diagonal tile has vertical projection of length at least $a/\sqrt2>S/2$. A generic horizontal line at height in $(S-a/\sqrt2,a/\sqrt2)$ therefore crosses both bases of every such tile, in lengths $1$ or $\sqrt2$ between them. If it met a horizontal-base tile as well, the length would be at least $2+\sqrt2+a>S$. The same reasoning on the other axis yields

$$
S=u_y+v\sqrt2=u_x+v\sqrt2=6+3\sqrt2.
$$

This requires fifteen tiles, a contradiction.

## 4. Other angles and the first exposed sloping side

Keep $N\le12$. If $\alpha\ne45^\circ,60^\circ$, the acute and obtuse counts agree at every vertex. Otherwise some vertex has an excess $t>0$ of obtuse angles, by equality of the global counts. The angle sum including straight angles forces $t\alpha$ to be a multiple of $90^\circ$ and $t\le3$. The only remaining candidate is $t=3,\alpha=30^\circ$, but three $150^\circ$ angles exceed a full turn.

Each corner is therefore one right angle and each wall division consists of two right angles or an acute and an obtuse angle. At $60^\circ$ the only extra wall possibility is three acute angles, two along the wall. If $r$ counts these divisions, then $n_b-n_a=2r$. Put $m=(n_b+n_a)/2$. Whenever $m=0$ a wall consists entirely of perpendicular legs, by propagation from the corner. In general

$$
S=mW+jh+kL+rd,\qquad
N\ge8m\left(j+\frac{kL+rd}{h}\right).
\tag{1}
$$

**The exceptional wall divisions at $60^\circ$.** Set $d=1,h=\sqrt3,L=2$. Pick a wall containing a perpendicular leg, which exists at a corner. If that wall has only such legs, $S/h$ is integral and the area gives $W/h$ rational. Then $(2k+r)/\sqrt3$ is rational on every wall, so $k=r=0$. Otherwise (1) and $8(1+1/\sqrt3)>12$ force $m=j=1,k=r=0$, so $S=W+\sqrt3$. Any other wall with $2k+r>0$ has $m\ge1$. For $m\ge2$ its length is at least $2W+1>W+\sqrt3$, since $W>1$. For $m=1$ it would give $j\sqrt3+2k+r=\sqrt3$, impossible.

Hence $r=0$ throughout. On any wall without a sloping side, each base meets the opposite kind of base at its nonright end. The two sloping sides leave the join on the same ray with opposite arrows. Each such **base pair** thus supplies a half-turn rectangle of width $W$ and depth $h$.

### A forced seam

Consider a rectangle with only perpendicular legs on its right wall and bottom word $a,L,b$, with $\alpha\ne45^\circ,60^\circ$. We claim

$$
L=pW+zh,\qquad p\ge1,\quad z\ge0,\quad p,z\in\mathbb Z.
\tag{2}
$$

Write $X=W+L$ for the width. The bottom right tile has sloping side from $U=(X-b,0)$ to $C=(X-a,h)$. Its opposite side across this seam starts at $U$ with a short base, because the acute corner there meets the obtuse end of the exposed sloping side.

At $C$ the corner tile contributes an obtuse angle. If $C$ lies on the top wall, only an acute angle remains. Otherwise the next right-wall tile contributes another obtuse angle if its lower base is short, or a straight angle if long. Local balance leaves respectively two acute angles or one. No opposite edge can run beyond $C$, and the last endpoint is acute. The opposite chain thus consists of full edges. After its initial short base there is no room for a sloping side. The intermediate scores are zero, and the initial obtuse and final acute scores cancel. Equal numbers of short and long bases prove (2).

If $L=W$, then $p=1,z=0$. The two corner tiles and the tile on the exposed side are forced. The remaining long base along $UC$ starts at a right angle where the short base ends, fixing the fourth tile. The reflected strip in Section 1 realizes exactly those positions.

### An exposed wall

Normalize $h=1$. A wall with $k>0$ has $m\ge1$, and (1) forces $m=k=1,j=0$ since $L>1$. No sloping side reaches a corner, so the wall reads $a,L,b$ up to reversal. Both neighboring walls start with perpendicular legs. If either also had bases, (1) would give $S=W+1$ instead of $S=W+L$. Hence both consist entirely of perpendicular legs and $S=q$ is an integer greater than one. By (2),

$$
q=(p+1)W+z,\qquad N=\frac{2(p+1)q^2}{q-z}.
$$

For $z\ge1$, the inequality $q^2\ge4z(q-z)$ gives $N\ge16$. Thus $z=0$, $N=2(p+1)q$. If $p=1$ then $q=2L>2$. If $p\ge2$ then $q\ge2$. Either way $N\ge12$, with equality only for $(p,q)=(1,3)$ or $(2,2)$. The latter implies $d=\sqrt7/3>W=2/3$. The former gives $W=L=3/2$.

## 5. No sloping side on the square boundary

Assume $B>0$. Every wall consists of base pairs of length $W$ and perpendicular legs of length $h$. Adjacent segments at a box corner have opposite types.

**A wall with both types.** Equation (1) gives $m=j=1$ and $S=W+h$. If $W=h$, the four corner base pairs fill the four quadrants. If $W\ne h$, each corner needs a longer segment, and no wall can contain two. Every wall therefore contains one longer segment at a corner and one shorter segment. Their order is cyclically consistent. The four half-turn rectangles wind around a central square of side $|W-h|$.

At most four tiles remain. Applying (1) and the $60^\circ$ argument to this small square excludes mixed walls and exposed sloping sides. Its walls alternate between pure types, so $t=W/h$ is rational. The larger square's area gives

$$
2t^2-(N-4)t+2=0.
$$

The reduced numerator and denominator divide two. Since $t\ne1$, we get $t=2$ or $1/2$, both giving $N=9$. One nonrectangular tile cannot fill the central square.

**Pure walls.** Put the perpendicular legs on the left and right. Then $S=mW=jh$ and $N=2mj$. For $j=1,2$ the boundary rectangles already fill the square. If $m=1$, the $j$ tiles on each side exhaust the count. The two tiles at each matching height lie in a strip of height $h$ and have combined area $Wh=Sh$, so they fill it and must pair.

The remaining case has $m\ge2,j\ge3$, forcing $m=2,j=3,N=12$. Remove the top and bottom rows of half-turn rectangles. The central strip has width $2W=3h$, height $h$, and a perpendicular leg at either end. Its lower wall begins and ends with bases. At $60^\circ$ the irrational term $(2k+r)/\sqrt3$ in its normalized length must vanish. In every case the wall equation becomes

$$
3=\tfrac32m'+j'+k'L/h,\qquad m'\ge1,\qquad L/h>1.
$$

If $k'=0$ the only solution is $m'=2,j'=0$ and the strip pairs. Otherwise $m'=k'=1,j'=0$, giving $L=W$.

This proves $N=12$ and $S=2W=2L=3h$ whenever $N\le12$ and $B>0$. The tile is now determined by $d=\sqrt{L^2-h^2}$. Below twelve, complete pairing forces an even count. The mirror-pair bound from Section 2 gives the other two minima.

## 6. Counting the equality case

Set $h=2,S=6$. Place the two walls made entirely of perpendicular legs on the left and right. Repeatedly read the bottom wall of the remaining rectangle. The preceding wall equation and forced seam allow exactly six rows of height two.

- Four ordinary rows $O_{++},O_{+-},O_{-+},O_{--}$ consist of two $3\times2$ rectangles whose cuts have the indicated slope signs, left to right.
- Two reflected rows $R_+,R_-$ are the rhombus construction and its left-right reflection.

Any three rows stack, with no alignment required. There is an unmatched side precisely when a reflected row occurs. Hence there are $6^3-4^3=152$ words. The pair of pure walls is unique, giving $304$ fixed-square tilings after allowing both axes.

Among the four symmetries preserving the chosen wall pair, left-right reflection switches the sign of every reflected row. Top-bottom reflection reverses row order and negates the signs, so the middle row cannot be fixed. A half-turn reverses row order, swaps the two signs of each ordinary row and preserves each reflected row type. It fixes $6\cdot4-4\cdot2=16$ admissible words. The orbit count is $(152+16)/4=42$.

With $r$ reflected rows and $s$ interfaces of opposite-sign reflected rows, $B=4r-2s$. Only at those interfaces do the horizontal sloping intervals coincide. Sorting the three-letter words gives

| Unmatched sides | 4 | 6 | 8 | 10 | 12 |
|---|---:|---:|---:|---:|---:|
| Words | 96 | 16 | 34 | 4 | 2 |
| Fixed by a half-turn | 8 | 0 | 6 | 0 | 2 |
| Symmetry classes | 26 | 4 | 10 | 1 | 1 |

All twelve fail to pair exactly when all three rows are reflected with the same sign.

**T-junctions.** Count distinct positions where a true vertex lies inside another tile edge. Each reflected row contributes two internal positions. An interface contributes the size of the symmetric difference of its two breakpoint sets. For $R_+$ the bottom and top sets are $\{a,a+3\}$ and $\{b,b+3\}$, reversed for $R_-$. An ordinary row adds the midpoint $3$ and one independent cut in each half. A mixed interface therefore costs at least one junction, attainable by aligning both cuts. The minimum is three with the reflected row outermost. If no sloping side may lie on the box boundary the middle row alone must be reflected, and the minimum is four. In either case the required alignment forces both ordinary rows up to symmetry.

## 7. A rectangular box that defeats the paired rectangles

A separate question asks whether **some** tiling by half-turn pairs always exists whenever the trapezoid tiles a rectangle. For the tile with vertices

$$
(0,0),(2,0),(1,\sqrt3),(0,\sqrt3)
$$

the answer is negative. Put $h=\sqrt3$. Up to swapping axes, its exact rectangular spectrum is

$$
A\times mh,\qquad A,m\in\mathbb Z_{>0},\qquad
3\mid A\quad\text{or}\quad(3\mid m\ \text{and}\ A\ge5).
$$

The tile count is $2Am/3$. The smallest box for this tile that defeats the paired rectangles is $5\times3h$, using ten tiles.

### Necessity

Write the dimensions as $x+yh$ and $z+th$ by summing whole edges, with all coefficients nonnegative integers. The area $3Nh/2$ has rational part zero, giving $xz+3yt=0$. This forces the stated form and $3\mid Am$. Only perpendicular legs can appear on the vertical walls. Each wall uses $m$ tiles and the two sets are disjoint, so area gives $A\ge3$.

Suppose $A=4$. Then $3\mid m$ and $m\ge3$. If one bottom corner tile has its short base below, its obtuse endpoint requires an acute angle. Both incident edges at an acute angle have length two. The remaining bottom interval must therefore have length at least two, forcing both corner tiles to have their short bases below. The middle edge of length two would need acute angles at both ends, impossible.

Both long bases are consequently below and meet at $(2,0)$. The third acute angle there belongs to a tile whose incident edges end at $(1,h)$ and $(3,h)$. The open segment joining these points is a diagonal inside that tile. Neither second-layer wall tile can extend along it, so both have short bases below. Removing the four wall tiles from the first two layers leaves the rhombus with vertices $(2,0),(3,h),(2,2h),(1,h)$. It touches the region above at a single point. No tile interior can pass through that point, so the rhombus must consist of whole tiles. Its area divided by the tile area is $2h/(3h/2)=4/3$, a contradiction.

### Coordinates for widths five and seven

In the following tables $(x,t)$ denotes the physical point $(x,ht)$. An entry $[a,b]\to[c,d]$ means the horizontal interval changes linearly from the lower to the upper edge of the layer. An unmarked entry is one tile. Entries bearing the same $J$ label in different layers belong to one isosceles trapezoid of base lengths four and two, legs two and height $h$. Bisect each such trapezoid on its symmetry axis to get two tiles.

**Width five.** Use the following layers.

| Layer | Intervals from left to right |
|---|---|
| $0$ to $1$ | $[0,2]\to[0,1]$, $J_1:[2,4]\to[1,3]$, $[4,5]\to[3,5]$ |
| $1$ to $2$ | $[0,1]\to[0,2]$, $J_1:[1,3]\to[2,2]$, $J_2:[3,3]\to[2,4]$, $[3,5]\to[4,5]$ |
| $2$ to $3$ | Half-turn of the first layer about the box center, exchanging $J_1,J_2$ |

Here $J_1$ has vertices $(2,0),(4,0),(2,2),(1,1)$. Its parallel bases run from $(4,0)$ to $(2,2)$ and from $(1,1)$ to $(2,0)$. Thus six single tiles and two bisected trapezoids give ten tiles.

**Width seven.** The analogous layers are

| Layer | Intervals from left to right |
|---|---|
| $0$ to $1$ | $[0,2]\to[0,1]$, $[2,3]\to[1,3]$, $[3,5]\to[3,4]$, $J_1:[5,5]\to[4,6]$, $[5,7]\to[6,7]$ |
| $1$ to $2$ | $[0,2]\to[0,1]$, $J_2:[2,4]\to[1,3]$, $J_1:[4,6]\to[3,5]$, $[6,7]\to[5,7]$ |
| $2$ to $3$ | Half-turn of the first layer about the box center, exchanging $J_1,J_2$ |

Now $J_1$ has vertices $(5,0),(6,1),(5,2),(3,2)$. Ten single tiles and the two bisected trapezoids give fourteen tiles. In both tables the intervals partition the lower and upper edges of every layer. Linear interpolation preserves the partition at every intermediate height.

For $3\mid A$ use ordinary $3\times h$ half-turn rectangles. Otherwise an admissible width is $5+3k$ or $7+3k$ with $k\ge0$. Append width-three strips to the appropriate table and stack $m/3$ copies. Conversely a tiling by the paired rectangles alone requires a box dimension divisible by three, by the [whole-side path argument](Rectangles.md). Since $mh$ is irrational this means $3\mid A$. The first exception is therefore $A=5,m=3$. This minimum concerns this particular tile, which itself admits no square at all.

## 8. An open question for squares

**Must $W/h$ be rational whenever a right trapezoid tiles a square?** Rationality suffices for existence. If $W/h=p/q$ in lowest terms, the squares of side $kph=kqW$ admit grids of half-turn pairs, giving $2pqk^2$ tiles. Conversely these are the only sizes and counts obtainable using only half-turn pairs, since both $W$ and $h$ must divide the side by the whole-side path argument.

The twelve-tile example shows why the converse for arbitrary tilings requires a separate proof. Its sloping sides can all lack mates while $W/h$ remains rational. The rectangular example in Section 7 does not decide this square question either.
