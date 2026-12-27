# Which shapes can be approximated at the same tile counts?

Let $P_N(\rho)$ be the set of shapes of convex tiles which tile a rectangle of width-to-height ratio $\rho$ in $N$ congruent copies. Divide each tile by its own diameter and quotient by all Euclidean isometries. Use Hausdorff distance after optimal alignment. Put $P_N=P_N(1)$ and $X=\overline{\bigcup_N P_N}$. The segment $\sigma$ of length one is allowed in the closure.

For $K\subset X$, common approximation means that a **single** sequence $N_i\to\infty$ gives $\operatorname{dist}(x,P_{N_i})\to0$ for every $x\in K$. Each target has its own tiling. The constructions below give uniform convergence on $K$.

## Coordinates and geometric inputs

Normalize each of the following convex hulls after taking it. For $r>0$ and $0\le z\le1$, put

$$
T(r,z)=\operatorname{conv}\{(0,0),(r(1+z)/2,0),(r(1-z)/2,1),(0,1)\},
$$

$$
J(z)=\operatorname{conv}\{(0,0),((1+z)/2,0),(1/2,1/2),(0,(1-z)/2)\}.
$$

Write $\mathcal S$ for the family $T$ together with $\sigma$, $J$ for the second arc and $J^\circ$ for its open part. Let $H$ be the Reid quadrilateral with vertices $(0,0),(3,0),(3,1),(2,2)$ before normalization.

We use these inputs from the [rectangle classification](../../Paper/Odd-Congruent-Tilings/).

* Every tile belongs to one of the three families above. In the first family the endpoints in $z$ are rectangles and right triangles.
* In the displayed scale of $J$, every rectangle tiled by a member of $J^\circ$ has integer sides $m,n$ and count $4mn$. Four quarter-turn copies tile the unit square.
* In the displayed scale of $H$, a tiled rectangle has integer sides $U,V\ge3$, area $7N/2$, and neither side can be four. In particular $7\mid UV$.

For later use the six-tile construction in $[0,3]\times[0,7]$ is explicit. Take the following cyclic vertex lists and their half-turns about the frame center.

| Tile | First | Second | Third | Fourth |
|---|---|---|---|---|
| 1 | $(3,0)$ | $(0,0)$ | $(0,1)$ | $(1,2)$ |
| 2 | $(3,0)$ | $(3,3)$ | $(2,3)$ | $(1,2)$ |
| 3 | $(0,1)$ | $(0,4)$ | $(1,4)$ | $(2,3)$ |

The first three fill the region below the half-turn invariant broken line $(0,4),(1,4),(2,3),(3,3)$. Seven columns and three rows give a square of side $21$ with $126$ tiles.

## A sphere, an arc and an isolated point

**Theorem.** $X=(\mathcal S\cup J)\sqcup\{H\}$. The space $\mathcal S$ is a two-sphere. The arc $J$ attaches to it at the square and the isosceles right triangle. Common approximation fails exactly when

$$
H\in K\quad\text{and}\quad K\cap J^\circ\ne\varnothing.
$$

The inclusion-maximal Hausdorff limits of whole square layers are exactly

$$
P_{4\cdot15^{2n}}\longrightarrow\mathcal S\cup J,\qquad
P_{126\cdot15^{2n}}\longrightarrow\mathcal S\cup\{H\}.
$$

**Topology.** For a true trapezoid the height and bases recover $(r,z)$. The only other identifications are $r\sim4/r$ at $z=0$ and $r\sim1/r$ at $z=1$. The normalized area is

$$
\frac{r}{2+2(r(1+z)/2)^2}.
$$

This tends uniformly to zero as $r\to0$ or $r\to\infty$. The perpendicular distance to a diameter is bounded by twice the area by inscribing a triangle, and orthogonal projection stays on the diameter. Both ends therefore converge to $\sigma$. Set $x=\log_2 r-1+z$. Each horizontal boundary now identifies $x$ with $-x$. The map

$$
(x,z)\longmapsto\cosh(\pi(x+iz))
$$

takes the common point at infinity to infinity on the Riemann sphere. Indeed $w=\exp(\pi(x+iz))$ runs over the nonzero closed upper half-plane, and the two preimages for $(w+w^{-1})/2$ are reciprocal. Nonreal preimages lie on opposite sides of the real axis and real ones are identified on the boundary. This is a continuous bijection of the compact quotient onto the sphere. The shape map is also a continuous bijection of that quotient onto $\mathcal S$, hence a homeomorphism. The open $J$ arc has opposite right angles and acute angle strictly above $45^\circ$, while $H$ has opposite right angles and acute angle $45^\circ$. Compactness separates $H$ from both families.

**The obstruction.** In a square the $J^\circ$ count is $4m^2$. If $H$ tiles a square of side $s$, then $2s^2=7N$ with integer $s$, hence $N=14k^2$. These classes are disjoint. Approximating $H$ forces its eventual presence, after which the layers stay in the closed set $\mathcal S\cup\{H\}$.

**Density.** For $2B=4$ or $126$ choose $|h|,|k|\le n$ and put

$$
i=B\,3^{n+h}5^{n+k},\qquad j=3^{n-h}5^{n-k}.
$$

In an $i$-row, $j$-column grid use central cuts in every cell to realize $T(i/j,z)$ for all $z$ at count $2ij=2B\cdot15^{2n}$. The logarithms of the ratios are $\log B+2h\log3+2k\log5$. Their union is dense since $\log3/\log5$ is irrational. Indeed the pigeonhole principle gives arbitrarily small nonzero integer combinations, whose multiples approximate any given real number. Replication in a $15\times15$ grid makes each sequence increasing. The first sequence always contains $J$, the second always contains $H$. A finite net of either compact target is approximated at one common index by taking the largest index required for its net points. This proves both limits and the asserted closure. Each allowable $K$ lies in one of these limits. Conversely any whole-layer limit is commonly approximable, proving maximality. $\square$

## Two fixed frames

Fix $J_*\in J^\circ$ and let $V_N=P_N(\rho_1)\cup P_N(\rho_2)$. The following conditions are equivalent.

1. $V_{N_i}\to X$ for some $N_i\to\infty$.
2. $J_*,H\in V_B$ for one positive integer $B$.
3. Both frame ratios are rational and $\rho_2/\rho_1=14q^2$ for a positive rational $q$.

Write $[x]$ for the class of a positive rational modulo rational squares. For $\rho=u/v$ in lowest terms the two necessary count classes and one sufficient starting count in each class are

| Target | Necessary class | Starting count |
|---|---|---|
| Any point of $J^\circ$ | $[N]=[\rho]$ | $4uv$ |
| $H$ | $[N]=[14\rho]$ | $126uv$ |

Indeed $N=4mn$ with $m/n=\rho$ in the first row, and $N=2UV/7$ with $U/V=\rho$ in the second. Replicate the respective square constructions in $u$ columns and $v$ rows. Neither row is possible at an irrational frame. Since $H$ is isolated and $J_*$ has positive distance from $\mathcal S\cup\{H\}$, convergence forces both rows to occur eventually. One interior $J$ shape implies the entire arc by changing every square-cell pattern. The rows require different frames, proving necessity. Under condition 3 take the two starting counts as $d m_1^2,d m_2^2$ with common squarefree $d$. Replicate to $B=d\,\operatorname{lcm}(m_1,m_2)^2$.

From **any** such $B$, let $b$ be even with an odd prime factor $p$. At count $Bb^{2n}$ in either frame the integer grid choices

$$
i=B b^n q,\qquad j=b^n/(2q),\qquad q=2^h p^k,\quad h,k\in\mathbb Z
$$

are valid for each fixed $q$ once $n$ is large. They give all $T(2B\rho q^2,z)$. These ratios are dense, and replication makes the layers nested. Hence $V_{Bb^{2n}}\to X$.

At count twelve the two possible pairs up to rotation are a $1\times3$ frame together with either $14\times3$ or $7\times6$. Indeed $mn=3$ and $UV=42$ with both Reid sides at least three. Double the six-tile rectangle along either coordinate. For either pair,

$$
V_{12^{2n+1}}\longrightarrow X,\qquad
V_{12^{2n}}\longrightarrow\mathcal S .
$$

The even powers are squares, whereas the two rows across these frames require class $[3]$ or $[42]$.

**Prescribed targets in several frames.** For a square class $D$ let $F_D(\rho)$ consist of $\mathcal S$ plus the row of the table, if any, whose required class is $D$. For squarefree $d$ representing $D$,

$$
\overline{\bigcup_{[N]=D}P_N(\rho)}=F_D(\rho)
=\lim_{n\to\infty}P_{4d(n!)^2}(\rho).
$$

Every starting count $dm^2$ replicates into these counts eventually. For the sphere use $i=2d\,n!\,q,\ j=n!/q$ with arbitrary fixed positive rational $q$. Thus finitely many specified target sets $K_i$ in specified frames $\rho_i$ are commonly approximable exactly when one class $D$ satisfies $K_i\subset F_D(\rho_i)$ for all $i$. Each target outside the sphere forces its class eventually.

## Twelve is the least universal count when frames may vary

Every nondegenerate shape in $X$ tiles some rectangle with exactly twelve copies. Its least rectangle count is one for rectangles, two for right triangles and true right trapezoids by half-turn pairing, four for $J^\circ$, and six for $H$. For the last lower bound use $7\mid UV$ and $\min(U,V)\ge3$. Each count divides twelve. Conversely a universal count must be divisible by four because of $J^\circ$. Four copies of $H$ are impossible, and eight would require $UV=28$, hence the excluded width four. Each target here may choose its own frame.

There is an exact reduction for universal counts beyond multiples of twelve. The following assertions stand or fall together.

* Some universal count is not divisible by twelve.
* The tile $H$ tiles an integer rectangle $U\times V$ with $3\nmid UV$.
* All sufficiently large integer rectangles in both dimensions with area divisible by seven admit $H$.
* Some power of two is universal.

Indeed universality requires exactly divisibility by four and an $H$ rectangle at that count. The first assertion implies the second by area. From a counterexample to three-divisibility replicate to a square of side $s=UV$, with $7\mid s$ and $3\nmid s$. For $X_0,Y_0\ge3s$ with $7\mid X_0$ choose $i,j\in\{1,2,3\}$ so that $is,js$ match the two target sides modulo three. Fill $is\times js$ with the squares, then fill $(X_0-is)\times js$ and $X_0\times(Y_0-js)$ with $3\times7$ rectangles in the appropriate directions. Taking $X_0=7\cdot2^k,Y_0=2^k$ gives $2^{2k+1}$ copies for large $k$. A power of two immediately gives the first assertion.

This reduction leaves the general three-divisibility question open. The [boundary-word argument](Reid-Components.md) proves a restricted obstruction.
