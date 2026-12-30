# Small dissections and area rigidity

[Polygon constraints](README.md) · [Pentagon obstructions](Pentagon-Obstructions.md)

**Abstract.** A count in the contact graph gives a universal eight-piece lower bound for dissections of convex quadrilaterals into convex pentagons. At nine pieces only two graphs survive. We give exact eight- and nine-piece constructions, distinguish similarity from congruence in a two-parameter example, and prove uniqueness from prescribed directions and individual areas.

## 1. The contact graph

Join tiles across positive-length contacts. This gives a connected simple plane graph. Convexity prevents two different contacts between the same pair and prevents one neighbor from occupying two noncollinear sides. Write $e$ for the edge count, $\ell$ for the outer facial walk length with repetitions, $B$ for the number of distinct vertices of that walk and $I=N-B$. Let $M$ count whole tile sides on the frame. Put

$$
\alpha=\ell-M+4,\qquad D=2e-5N+M,\qquad
F=\sum_{f\ {\rm bounded}}(\deg f-3).
$$

Each is nonnegative. At a boundary point with $b$ sectors the outer walk takes $b-1$ steps. Thus $\alpha$ counts extra sectors beyond two at ordinary points and beyond one at corners. Each additional neighbor along a tile side creates an interior through point, counted once by $D$. Finally $F$ counts excess face degrees. Euler's formula gives

$$
e=3N-3-\ell-F,\qquad N=\ell+2+\alpha+D+2F.
$$

A tree would have $\ell=2N-2$, impossible. Hence the outer boundary contains a cycle, $B\le\ell$ and $I\ge2$. Let $e_I,e_B$ count edges internal to the respective vertex sets, and set $\lambda=\ell-B$, $\beta=e_B-B$, $U=\sum_{\text{interior }i}(d_i-5)$. The interior degree sum is $5I+U=e+e_I-e_B$, so

$$
N=3I+3-e_I+\lambda+F+\beta+U.
$$

For $I=2$ one has $e_I\le1$. For $I\ge3$ planarity gives $e_I\le3I-6$. Thus **at least eight tiles are required**, and at least nine if there are three or more interior tiles.

### The two graphs for nine pieces

If $I\ge3$, equality forces all four error terms to vanish and the interior graph to be maximal planar. Its outer triangle would enclose $J=I-3\le3$ vertices of degree five. Counting edges off this triangle gives $5J=3J+e_J$, impossible for $1\le J\le3$. Hence $I=3$. The interior triangle meets the outer six-cycle in three consecutive paths $(0,1,2),(2,3,4),(4,5,0)$, one per vertex. Since $\alpha+D=1$, there is either one split corner or one T-junction. In the latter case the host can have degree four with the junction on its middle or side face, or degree three. This gives four seam patterns.

For $I=2$ the first identity gives $\ell=7$, $\alpha=D=F=0$. The second gives $\beta=e_I\le1$. If the two interior vertices were nonadjacent, every bounded triangle would consume an edge of the outer seven-cycle, while nine triangles are needed. Thus there is one chord cutting off a triangular ear. Removing the ear leaves a six-cycle with the two interior vertices each adjacent to four successive boundary vertices and to each other. The ear can only be restored between two degree-three vertices since degree five would leave no frame side. This is the fifth pattern. All bounded faces in both graphs are triangles.

The further angle assignment test for a **common cyclic order** leaves a rectangle, $(144,72,72,72)$ or $(150,90,60,60)$ in degrees. It also gives a lower bound of three similarity classes. In the last family a three-class realization has multiplicities $3,5,1$ and each class consists of congruent pieces. For each fixed frame in the $72^\circ$ family, five similarity classes suffice and at least three are necessary. The proposed minimum of five uses a further test of 15,540 partitions into four groups. The individual exclusions still need verification. See the [scope of the nine-piece argument](../../Guide/Scope-and-corrections.md).

## 2. Eight pieces in every rectangle

Choose the order $(90,90,90,90+\theta,180-\theta)$ in degrees with $0<\theta<90$. Reversal interchanges $\theta$ and $90-\theta$, so put $t=\tan(\min(\theta,90-\theta))$ with the argument in degrees. Set $a=t/(1+t^2)$ and $b=1/(1+t^2)$. Use the following points in $[0,5+2t]\times[0,4+t+2a]$.

| Point | $x$ | $y$ |
| --- | --- | --- |
| $P_{0}$ | $0$ | $0$ |
| $P_{1}$ | $0$ | $3+a$ |
| $P_{2}$ | $0$ | $4+t+2a$ |
| $P_{3}$ | $1$ | $3+a$ |
| $P_{4}$ | $1+t$ | $0$ |
| $P_{5}$ | $1+t$ | $2+a$ |
| $P_{6}$ | $2+b$ | $3+t+2a$ |
| $P_{7}$ | $2+b$ | $4+t+2a$ |
| $P_{8}$ | $2+t$ | $2+a$ |
| $P_{9}$ | $3+t$ | $2+t+a$ |
| $P_{10}$ | $3+2t-b$ | $0$ |
| $P_{11}$ | $3+2t-b$ | $1$ |
| $P_{12}$ | $4+t$ | $2+t+a$ |
| $P_{13}$ | $4+t$ | $4+t+2a$ |
| $P_{14}$ | $4+2t$ | $1+t+a$ |
| $P_{15}$ | $5+2t$ | $0$ |
| $P_{16}$ | $5+2t$ | $1+t+a$ |
| $P_{17}$ | $5+2t$ | $4+t+2a$ |

The counterclockwise face cycles, using subscripts only, are

$$
\begin{array}{lllll}
5&3&1&0&4\\
3&6&7&2&1\\
5&8&9&6&3\\
11&8&5&4&10\\
12&9&8&11&14\\
14&11&10&15&16\\
12&14&16&17&13\\
6&9&12&13&7
\end{array}
$$

To check the angles, subtract successive coordinates, using $a=tb$ and $1-b=ta$. The directions are the two axes and the orthogonal pair $(1,t),(-t,1)$. Each cycle turns through three right angles and two positive complementary angles, with all lengths positive since $0<t\le1$. Every interior edge occurs twice in opposite directions. The remaining edges trace the rectangle once. Adding winding numbers off the edge set proves coverage with disjoint interiors, and closedness gives coverage on edges as well.

**Changing the frame.** A tile side on the rectangle has two right endpoints, since no obtuse angle can be completed to a straight angle here. Move one wall outward and extend the two perpendicular neighbors of each incident side. The added strips have disjoint interiors and fill the new band. Their union with each old tile is convex because the perpendicular neighbors are supporting lines. Scale the example down to fit a given rectangle, then extend the right and top walls. This preserves all angles and the number of sides. Together with Section 1 this proves the sharp minimum for every such angle and frame.

### A related self-dissection obstruction

For a rectangle with one corner cut off, each of its two obtuse corners must be single in a dissection by pentagons of the same order. The cut edge at an outer obtuse corner cannot run along an ordinary frame side, since its far obtuse endpoint cannot end at a straight point or a right corner. It must coincide with the whole outer cut. If the pieces are all similar to the original pentagon, the tile occupying this cut has scale one, leaving no area for another piece.

If only the angles are prescribed, the same tile leaves an L or a rectangle. The L-shaped construction and its lower bound give the counts $N\ge7$ for a nondegenerate orthogonal L and $\{1\}\cup\{N\ge8\}$ for one cut pentagon. In the rectangle the full spectrum is $N\ge8$. The general constructions can attain two tiles whose ordinary sides are inclined to the axes, four undirected edge directions and minimum edge length at least $\min(W,H)/(240\sqrt N)$ together. A different construction gives at most one interior T-junction for every such $N$. Among $8\le N\le19$ the T-free counts are $8,12,16,18$. All multiples of four from eight and all even counts from 48 are T-free. The complete T-free spectrum is open.

## 3. Two nonrectangular nine-piece constructions

### A frame with angles $90,150,60,60$

In this table interpret $(X,Y)$ as the Euclidean point $(X/\sqrt3,Y)$. Take frame vertices $(25,17),(13,13),(0,0),(42,0)$.

| Tile | Cyclic vertices |
| --- | --- |
| 1 | (22,3), (33,3), (33,5), (30,6), (25,6) |
| 2 | (30,6), (25,11), (22,10), (22,9), (25,6) |
| 3 | (22,9), (16,3), (19,2), (22,3), (25,6) |
| 4 | (36,0), (33,3), (22,3), (19,2), (19,0) |
| 5 | (28,14), (25,11), (30,6), (33,5), (36,6) |
| 6 | (3,3), (16,3), (22,9), (22,10), (13,13) |
| 7 | (36,6), (33,5), (33,3), (36,0), (42,0) |
| 8 | (13,13), (22,10), (25,11), (28,14), (25,17) |
| 9 | (19,0), (19,2), (16,3), (3,3), (0,0) |

All cycles have angle order $(60,90,120,150,120)$ up to reversal and cyclic shift. In the displayed coordinates their doubled signed areas are $54,43,60,90,84,217,60,108,102$, totaling $818$. The 18 interior edges cancel in pairs, and the nine remaining edges trace the frame. This supplies a full-edge example with Euclidean area $409/\sqrt3$.

### Every frame with angles $144,72,72,72$

Write $\phi=(1+\sqrt5)/2$, $s=\sin36^\circ$. Interpret $(X,Y)$ as $(X,sY)$ throughout this construction. Let $A,D>0$ be the lengths adjacent to the obtuse corner. The frame vertices are

$$
(0,0),\quad(A,0),\quad
\left(\frac{\phi A-(\phi-1)D}{2}, A+\phi D\right),\quad
(-\phi D/2,D).
$$

The two intermediate lengths are $(\phi-1)A+D$ and $A+(\phi-1)D$ by closure. Thus every frame of this angle type is covered. Start with the following points $U_i$.

| $i$ | $16X_i$ | $16Y_i$ |
| --- | --- | --- |
| 1 | $0$ | $0$ |
| 2 | $15$ | $2+2\phi$ |
| 3 | $15-\phi$ | $4+6\phi$ |
| 4 | $10-5\phi$ | $2+20\phi$ |
| 5 | $10-8\phi$ | $-4+20\phi$ |
| 6 | $-3-3\phi$ | $6\phi$ |
| 7 | $-1+\phi$ | $2\phi$ |
| 8 | $-1+2\phi$ | $2+2\phi$ |
| 9 | $-1+5\phi$ | $4+6\phi$ |
| 10 | $-1+4\phi$ | $6+6\phi$ |
| 11 | $-5+2\phi$ | $6+10\phi$ |
| 12 | $-3$ | $6+6\phi$ |
| 13 | $-2+3\phi$ | $2+4\phi$ |
| 14 | $-3+4\phi$ | $6+6\phi$ |
| 15 | $-3+\phi$ | $4+6\phi$ |
| 16 | $-3+3\phi$ | $4+6\phi$ |
| 17 | $16$ | $0$ |
| 18 | $8$ | $16+16\phi$ |
| 19 | $-8\phi$ | $16$ |

Use displacement lists $R_A,R_D$, zero except as follows.

| List | Indices | Displacement |
| --- | --- | --- |
| $R_A$ | $2,3,17$ | $(1,0)$ |
| $R_A$ | $18$ | $(\phi/2,1)$ |
| $R_D$ | $4,5,18$ | $(-(\phi-1)/2,\phi)$ |
| $R_D$ | $19$ | $(-\phi/2,1)$ |

Set $\delta=\min(A,D)$ and $V_i=\delta U_i+(A-\delta)(R_A)_i+(D-\delta)(R_D)_i$. Take the nine cycles

$$
\begin{array}{lllll}
1&7&15&12&6\\
2&8&7&1&17\\
3&9&13&8&2\\
4&10&9&3&18\\
5&11&14&10&4\\
6&12&11&5&19\\
7&8&13&16&15\\
9&10&14&16&13\\
15&16&14&11&12
\end{array}
$$

Subtracting each adjacent pair and using $\phi^2=\phi+1$ gives nonnegative parallel increments for both displacement lists. The seed contributes strictly positive lengths in the required directions, so the cycles keep their order $(72,72,108,144,144)$ at every parameter. Their interior directed edges cancel, leaving $1,17,2,3,18,4,5,19,6$ on the frame. The winding-number argument again gives a tiling.

## 4. Nine squares with an isosceles corner removed

There is a two-parameter family even after normalizing the outer square. Set $a,t>0$, $0<r<2t$, $L=-a-2t-r$, $R=2a+t+r$. Work in $[L,R]^2$. A prime exchanges the coordinates.

$$
\begin{aligned}
P&=(0,0),& Q&=(a,a),& U&=(-2t,0),& V&=U',\\
X&=(-2t-a,a),&Y&=(-t,2a+t),&T&=(-2t,-r),\\
H&=(L,a),&J&=(-t,R),&O&=(L,-r).
\end{aligned}
$$

| Tile | Counterclockwise cycle | Completed side $s$ | Cut leg $d$ |
| --- | --- | --- | --- |
| $A$ | $P,Q,Y,X,U$ | $\sqrt2(a+t)$ | $\sqrt2\,t$ |
| $B$ | $O,T,U,X,H$ | $a+r$ | $a$ |
| $C$ | $H,X,Y,J,(L,R)$ | $a+t+r$ | $a+t$ |
| $D$ | $J,Y,Y',J',(R,R)$ | $2a+2t+r$ | $2a+2t$ |
| $E$ | $(L,L),O',T',T,O$ | $a+2t$ | $2t-r$ |
| $F$ | $U,T,T',V,P$ | $2t$ | $2t-r$ |

Include the reflections of $A,B,C$. All rows satisfy $0<d<s$. The only T-junction is $Q=(Y+Y')/2$ on the cut of $D$. Splitting there cancels all internal edges. The nine areas $s^2-d^2/2$ sum to $(R-L)^2$.

Conversely, all nine such cut squares force this pattern. Single frame corners force a rectangle. A tile cannot occupy adjacent corners, as the resulting boundary arc would require four distinct right angles. In the graph classification this rules out the ear and the degree-three host, and no frame corner can split. A T-point must have two right angles opposite the host. This rules out the side-face location because a corner tile has spent its three right angles on the frame. In the remaining pattern the ordinary sides of $F$ are axial. Place its completed square at $[-2t,0]^2$. Its cut determines $r$. The two central cuts $UP,PV$ force the common side $PQ$ to be diagonal. Equality of the two remaining short sides in each completed square gives $X,X'$, then perpendicularity gives $Y,Y'$. The completed sides of $B,B'$ force the lower and left walls to coordinate $L$, and $C,C'$ force both upper coordinates to $R$.

Put $x=a/t$ and $z=r/t$. The similarity invariant is $\rho=d/s$. The table gives $\rho_B<\rho_C<\rho_D$ and $\rho_E<\rho_F<\rho_D$. Exactly three classes require $\rho_E=\rho_B$ and $\rho_F=\rho_C$, hence $z=1-x$ and $x^2+x=1$. At $x=(\sqrt5-1)/2$ the three class sizes are $5,3,1$. There are five congruence classes at this point. Equating both $s$ and $d$ in the table instead gives a minimum of four congruence classes, attained only at

$$
(x,z)=(\sqrt2-1,2-\sqrt2),\qquad (\sqrt2,2-\sqrt2).
$$

The multiplicities are $5,2,1,1$ and $3,3,2,1$, respectively.

## 5. Prescribed areas determine the realization

**Theorem.** Suppose two convex polygonal partitions of the same fixed region have identical labeled vertex, edge and face incidences, the same fixed frame corners and sides, and corresponding directed sides parallel with the same orientation. If corresponding tiles have equal positive areas, the two partitions coincide. T-junctions, a nonconvex frame and holes are allowed.

**Proof.** Insert all subdivision vertices, then average corresponding vertices. For each tile this gives exactly the Minkowski average of its two realizations because the ordered outward normals agree. The Brunn–Minkowski inequality gives area at least the common tile area. The signed area sums of the averaged boundaries telescope to the fixed frame area, since internal segments occur in opposite directions. Even at a through point the averaged points stay ordered on the supporting line. Hence equality holds tile by tile. The equality case for positive-area convex bodies gives homothety, and equal area leaves only translation. Write $K_i$ and $K_i+v_i$ for the two copies.

Set $J(K)=\int_K\|x\|^2\,dx$. By the divergence theorem it is the boundary integral of $\|x\|^2x/4$ against the outer normal. Hence the sum of $J$ over the tiles is the same in the original, translated and averaged configurations. Yet

$$
\frac{J(K_i)+J(K_i+v_i)}2-J(K_i+v_i/2)
=\frac{\operatorname{area}(K_i)}4\|v_i\|^2.
$$

Summing makes the left side zero. Every $v_i$ vanishes. $\square$

## 6. Classification tables and their range

The tables below record the further case analyses. The nine-piece graph argument and the coordinate examples above are independent of the larger enumerations. In particular the ten-piece lower exclusions use 242 topological models, followed by angle assignments and positive-length tests.

### Minimum over common cyclic orders for each fixed quadrilateral

Here is the reported list through ten pieces. Its exhaustiveness depends on the 242-model exclusion. See the [status of the individual classifications](../../Guide/Scope-and-corrections.md). Frame angles are cyclic and in degrees.

| Minimum | Frame | Additional restrictions |
| ---: | --- | --- |
| 8 | Rectangle | None |
| 9 | $(72,72,72,144)$ | None |
| 9 | $(60,150,90,60)$ | None |
| 10 | $(90,60,150,60)$ | None |
| 10 | $(90,120,90,60)$ | None |
| 10 | $(90,90,120,60)$ | Long to short base ratio $>5/4$ |
| 10 | $(120,60,120,60)$ | Parallelogram other than a rhombus |

If equal areas are required, the global minimum over nonrectangular quadrilaterals is ten. The further classification, subject to its finite checks, would force the angle order at ten to be $(60,90,120,150,120)$ and the frame a right trapezoid with base ratio greater than $5/4$. The restriction on the ratio is part of that classification. The minimum over nonrectangular rhombi is bounded by 13 and 14 from the small-map tests and construction alone. The reported exclusion of 13 depends on a supplementary-pair classification that still requires verification.

### Fixed orders

The next four items summarize the classification calculations. In particular the exclusions for a single tile at the obtuse corner and the initial counts for the triangle use additional finite analyses. The [status table](../../Guide/Scope-and-corrections.md) separates the constructions from the lower bounds.

Let $P=(60,90,120,150,120)$, $P'=(60,90,150,120,120)$ and $B(u)=(120,60,60,u,300-u)$, $120<u<180$.

* Every fixed $(60,90,120,90)$ frame admits $P$ exactly for $N\ge10$. At ten let $h=BC/(\sqrt3 AB)$ with corners named in that cyclic order. The minimum number of congruence classes is five for $5/21<h<4/9$, $h\ne1/3$, six elsewhere in $1/9<h<2/3$, and eight in the rest of $0<h<1$.
* In the $(60,60,90,150)$ and $(60,90,60,150)$ frames, splitting the $150^\circ$ corner gives minima nine and ten for $P$. A single tile there raises the minima to fourteen and fifteen. For $P'$ with that corner single, the first minimum is thirteen and the second frame is impossible.
* In an equilateral triangle the spectra are $N\ge9$ for $P$, $N\ge15$ for $P'$ and $\{9\}\cup\{N\ge11\}$ for every $B(u)$. These count results use finite initial constructions and insertion of smaller triangular modules.
* In a $60^\circ$ parallelogram write $R\ge1$ for the side ratio. For $B(150)$, thirteen pieces are possible exactly when $1<R<5/2$ and fourteen are impossible. Fifteen work for $1\le R<5/2$ and are minimal for the rhombus. For $120<u<180$ with $u\ne150$, define $0<\rho<1$ by $\cos u=-(1+\rho)/(2\sqrt{1-\rho+\rho^2})$ in degrees. The minimum is sixteen for $1<R<\rho+1/\rho$ and eighteen otherwise. The exclusion of seventeen uses triangulated disks.

### Direction-sensitive lower bounds

For clarity, the following bounds use fixed orders and additional endpoint-weight or orientation enumerations. A lower bound in this table does not imply a realization at equality. In each row label the given tile angles $a,b,c,d,e$ in increasing order.

| Angles in degrees | Frame angles in degrees | Cycle | Lower bound on $N$ |
| --- | --- | --- | ---: |
| $40,80,120,140,160$ | $80,80,80,120$ | $abdce$ | 26 |
| $40,80,120,140,160$ | $80,80,80,120$ | $abdec$ | 18 |
| $72,90,108,126,144$ | $72,72,72,144$ | $abdec$ | 24 |
| $72,90,108,126,144$ | $72,72,72,144$ | $abedc$ | 18 |
| $45,90,112.5,135,157.5$ | $45^\circ$ parallelogram | $abecd$ | 26 (reported) |

In the last row the pentagons may have different shapes. The certificate for the count 26 is still needed. For similar copies of one shape the [geometric argument](../../Paper/Dyadic-Areas/Hand/02.md) rules out every count.

In the last row at least four interior T-junctions are required. Measure directed edges in steps of $\pi/8$ with frame directions $0,2,8,10$. If $O$ counts tiles with odd direction index on $ab$ and $H$ counts full $aee$ junctions where the $a$ comes from such a tile, the directional weight bound is $O\ge H\ge4$. This parity refers to direction and is independent of reflection.

For the same five angle values in order $abedc$, record the four corner words separated by slashes. The respective bounds for $a/a/c/ac$, $a/c/a/ac$, $a/aa/c/c$, $a/c/aa/c$ are $18,18,19,20$. The two angles in a word such as $ac$ belong to separate tiles. Forgetting the order of frame corners loses the distinction between the last two bounds.

### A sharp equal-area threshold in a triangle

Nine equal-area pentagons of common cyclic order force an equilateral triangle in the nine-piece angle classification. The cycle $(90,60,120,150,120)$ has a unique realization up to similarities and reflection. For $B(180-\varepsilon)$ the permitted interval is $\varepsilon_*<\varepsilon<60^\circ$, where $\varepsilon_*\approx31.9087285922^\circ$. More precisely let $z_*$ be the unique root in $(1/4,1/2)$ of

$$
\begin{aligned}
Q(z)={}&5z^{12}-42z^{11}+163z^{10}-376z^9+581z^8-662z^7\\
&+579z^6-402z^5+229z^4-104z^3+39z^2-10z+1.
\end{aligned}
$$

Then $\varepsilon_*=\arctan(\sqrt3(1-z_*)/(1+z_*))$. The threshold calculation first uses the labeled directions of the nine-piece graph to compare with its rotation by one third of a turn. Section 5 forces symmetry. This leaves three area orbits. Equating those areas and imposing positive lengths gives the stated root test. At the lower endpoint six cells lose a side. Thus the interval is open even though the limiting areas stay positive.
