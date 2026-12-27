# Two square-tiling criteria for right trapezoids

For a proper right trapezoid let $W$ denote the base sum, $d$ their positive difference, $h$ the perpendicular leg and $L=\sqrt{h^2+d^2}$ the sloping leg. We prove two results used in [Prime dimensions](Prime-Dimensions.md). In each of the following cases the criterion for a square of side $S$ to admit the tile is

$$
S/h,\quad S/W\ \in\mathbb Z_{>0}.
$$

1. The acute angle is $60^\circ$. In this case every sloping leg has a half-turn partner.
2. Both $W/h,L/h$ are rational and $d/h$ is irrational. In this case a failure of half-turn pairing requires $L/W$ integral.

The reverse implication in both cases follows from a $W\times h$ grid cut into half-turn pairs. When $W/h=p/q$ in lowest terms the counts are exactly $2pqk^2$, $k\ge1$.

## Sixty degrees

Normalize $d=1$, so $h=\sqrt3,\ L=2$ and the bases are $a=(W-1)/2,b=(W+1)/2$. Call the bases and perpendicular leg ordinary.

**No pure contrast.** If a nonempty ordinary string equalled a nonempty string of slopes, then $ia+jb+k\sqrt3=2l$ for nonnegative integers with $l>0$ and $i+j>0$. This gives $W=s+t\sqrt3$ with rational $s,t$ and $t=-2k/(i+j)\le0$. The wall sum puts $S=x+y\sqrt3$ in the same field. The rational part of $S^2=N\sqrt3 W/2$ gives $0<x^2+3y^2=3Nt/2\le0$, impossible.

**Seam equality.** Color slopes black and ordinary edges white. Write $A,B,R$ for acute, obtuse and right angles. Only $A,B$ change color between their two arms. Follow straight seams until both strings of whole edges end together, or until a wall. At a vertex $P$ let $E_P$ count incident ends with unlike colors, and let $C_P$ be one for a T-junction where the changing side changes color, zero otherwise. Along a segment the match status flips exactly at color changes. Thus changes are at least mismatched ends, the only exception being the excluded pure contrast.

Let $n_P$ count true angles and $r_P$ their sum in right-angle units. Then $\sum(E_P-C_P+n_P-r_P)\le0$ since $\sum(n_P-r_P)=0$. Every summand is nonnegative. A full vertex with just three angles is $BBB$ and must mismatch by parity. Four or more true angles suffice directly. A T-junction with two angles is $RR$ or $AB$ and a change forces a mismatch on the inward ray. A three-angle T-junction is $AAA$ and has $n_P-r_P=1$. On the wall $C_P=0$ and $n_P\ge r_P$. Thus every vertex and every segment gives equality.

Hence the walls have only ordinary edges, starting from the right frame corners with no change at a wall joint. Full vertices have either $BBB$ with one mismatch or four angles with none. An $AAA$ T-junction has one change and no mismatch.

**Unpaired slopes.** Direct each slope from $B$ to $A$. A whole coincidence gives a half-turn pair for opposite arrows and a mirror pair for coincident arrows. Call the remaining slopes single. A segment containing one single slope must have ordinary edges on each side. If one side were purely slopes, canceling equal numbers of slopes would give a pure contrast or exact pairing.

On each side the maximal runs of slopes must touch a segment endpoint. Indeed a run at an endpoint goes from a mismatch to a color change, since equal slopes starting together would already end together. An internal run would contribute two more changes, contradicting segment equality. Traverse each run from its mismatch to its change. Internal joins are $AB$, with the same arrow direction and the same unit direction along the base toward the perpendicular leg.

Suppose a run travels from $A$ to $B$. Write its travel and base directions as $x,y$, so $x\cdot y=1/2$. At the last $B$ the change must be an $AB$ junction. The base ray $y$ meets the next acute angle's slope, whose base points along $x$. This starts another $A$-to-$B$ run with $(x,y)$ exchanged. Continuing keeps $x+y$ fixed and increases $(x+y)\cdot P$ by three per slope, impossible in a bounded square. Therefore all runs travel from $B$ to $A$.

**A vector balance.** Ignore half-turn pairs. Give each single arrow with unit direction $u$ and base direction $v$ the vector $m=-u-v$. This is a unit vector since the angle between $u,v$ is $120^\circ$. Give each mirror pair one arrow with vector its actual unit direction $w$. At every vertex the sum of incoming vectors minus outgoing vectors is the same for both kinds of arrows.

* On the frame an $AB$ joint gives a half-turn pair. An $RR$ joint has no slopes.
* At an $AB$ T-junction the common ray either has paired slopes, has two bases with the single arrows continuing unchanged, or interchanges $u,v$ as a single arrow arrives and another leaves. The last case uses the run direction just proved. All three give zero net vector.
* With four true angles there are no mismatches. If mirrors occur, the angles are $AABB$. The shared slopes bisect the two sectors of $120^\circ$ and $240^\circ$, so one mirror arrow continues the other.
* At $BBB$ the unique mismatch leaves one departing single arrow and one departing mirror arrow. The latter bisects the other two obtuse angles and points along $-u-v$.
* At an $AAA$ T-junction the outer arms change color while both internal rays match. There is one arriving single and one arriving mirror arrow. The outward bisector of the other two acute angles is $u+v$, so the arriving mirror also has vector $-u-v$.

Take the scalar product of the local identity with the vertex position and sum. Each single contributes $(-u-v)\cdot2u=-1$ on the first side and each mirror pair contributes $w\cdot2w=2$ on the second. Both counts vanish. The resulting half-turn rectangles give both divisibilities by the [rectangle test](Continuous-Sections.md).

## Rational base sum and slope length, irrational base difference

Normalize $h=1$. Now $W,L$ are rational and $d$ irrational. Every vertex has equal numbers of acute and obtuse angles. The only possible unbalanced cases are $45^\circ$ and $60^\circ$, excluded by $d=1$ and $L=2/\sqrt3$ respectively. The angle reduction follows by taking a point with excess obtuse angles, as in [Prime dimensions](Prime-Dimensions.md).

### Separation of the two kinds of corners

On one side of any seam segment the length is $(mW+ed)/2+j+kL$, where $m$ counts bases and $e$ is the excess of long over short bases. The irrational coefficient forces the same $e$ on both sides. Give $A,B,R$ scores $1,-1,0$. Internal joins on each string cancel, so the sum of its two end scores equals $e$. Reading the equality modulo two implies that one endpoint has exactly one right angle along its two rays facing each other across the seam if and only if the other endpoint does.

Such a mixed end can occur only at a full $RRAB$ vertex. Maximize a generic linear function among all these vertices. If $A,B$ are adjacent the mixed rays are opposite, separated by two right angles. Otherwise all four rays are mixed with gaps less than $\pi$. In either case some mixed ray increases the function and leads to another such vertex, impossible. Hence the true angles at a vertex are all right or all nonright.

### Separating curves along both legs

Use the ordinary integer direction indices of [the balanced side argument](Prime-Dimensions.md). They are obtained by adding one across $A$, subtracting one across $B$ and adding zero across other sectors. Edge endpoint indices are synchronized by the zero sum around each face. Turning a direction of index $k$ through $-k\alpha$ for acute angle $\alpha$ leaves one of the two unoriented frame axes. Record the pair $(k,s)$ of index and resulting axis. If the bases have data $(k,s)$, the perpendicular leg has $(k,s^\perp)$ and the slope $(k\pm1,s)$.

Thicken the planar subdivision into small disjoint vertex disks, narrow edge strips between disks and a central disk inside every tile. Use partial disks on the boundary. Across each central disk draw two disjoint arcs following the two legs, joining the short boundary intervals of their corresponding true corners. This leaves one central piece touching both bases and two pieces adjacent to the legs. Give these three pieces the corresponding edge data. Even a leg with several T-junctions uses one arc.

At a nonright vertex disk only the index changes. Join an adjacent increase and decrease by an arc cutting off a sector, and repeat on the remaining disk. This matches endpoints between the same pair of indices without crossings. At a right vertex disk only the axis changes. Join adjacent switches in pairs in the same fashion. Straight passages give no endpoints. At a wall keep the exterior boundary data fixed. At each frame corner the single remaining arc goes to that corner.

The result consists of disjoint simple closed curves, each using only one kind of leg, and two perpendicular-leg arcs joining frame corners. Complementary regions have constant data. Assign a tile to the region containing its central piece, so its bases are parallel to those of every other tile assigned there. Cut first along the two arcs. In each part order the closed curves by nesting. Each region has an outer boundary and the directly enclosed curves as inner boundaries.

Collapse the disks and strips back to the subdivision. The resulting walks may repeat or retrace edges. For an outer boundary or any closed curve oriented with its inside on the left, the restored chain is the sum of the positively oriented tile boundaries whose central pieces it encloses. Indeed add the boundaries of all small pieces inside. Shared parts cancel, vertex arcs collapse to points, and pieces alongside legs go out and back along one leg. Only central pieces restore complete tile boundaries. Thus the winding number off these walks is zero or one, and signed area is the actual enclosed tile area.

### Row widths

In a given region take its base direction as horizontal. On a perpendicular-leg boundary the steps are horizontal or vertical unit steps, apart from horizontal portions of the frame. On a slope curve they are horizontal steps of length $L$ or steps parallel to $(\epsilon d,1)$ with $\epsilon=\pm1$ fixed on that curve. Indeed the adjacent region data differ by one index with the same corrected axis. A slope of a tile assigned here is oblique, while a slope belonging to the other side is parallel to this region's bases. Similarly a perpendicular boundary has vertical steps from this region and horizontal ones from its neighbor. Each nonhorizontal step comes from exactly one leg of a tile assigned here, and each such tile contributes its two legs.

For a single boundary group the nonhorizontal steps by the height $y$ of their lower endpoint. In each row the upward and downward counts agree. The signed sum of their midpoint abscissas, upward positive, is the winding-number integral on the line of height $y+1/2$ when the inside is on the left. This defines a nonnegative row width. An inner boundary has the opposite sign in the boundary of its parent region. Perpendicular-leg curves have integer widths. A slope curve lies on the lattice

$$
(x_0+iL+\epsilon jd,\ y_0+j),\qquad i,j\in\mathbb Z .
$$

Thus a row has width $L$ times the number of lattice cells of winding number one.

Choose a rational-linear functional $\lambda$ on the necessary finite-dimensional coordinate span with $\lambda(1)=0,\lambda(d)=1$. Group each step also by $c=\lambda(X)$ for midpoint abscissa $X$. All steps of one row of a boundary share $c$. On a perpendicular-leg curve it is constant across rows. This holds also on outer boundaries involving the frame, since $S$ is rational by the balanced wall sum. On row $j$ of a slope curve it is $\lambda(x_0)+\epsilon(j+1/2)$, distinct for different rows.

A tile's two leg midpoints differ horizontally by $W/2$, so they belong to one group $(y,c)$ and contribute $W/2$ together. There are evenly many such tiles in that group, since each contributes exactly one nonhorizontal slope and every slope curve has equal numbers up and down in a group. Writing the count as $2t$ gives the identity

$$
\text{outer row width}=tW+\sum_{\text{directly enclosed curves}}\text{row width}.
$$

Every term on the right is nonnegative and absent rows count as zero.

### The first positive slope curve

If a slope curve of positive area exists, choose one with no positive slope ancestor. Its parent region has an outer boundary with a single value of $c$, since a zero-area curve cannot enclose positive area. The row identity therefore forces the chosen slope curve to have only one positive-width row in the parent coordinates. In the child coordinates the same lattice has its two axes exchanged, up to reversal. Each positive-width row now has just one occupied cell and width $L$.

In any such child row the outer curve supplies at least one upward and one downward slope of tiles assigned to the child region. The identity reads

$$
L=tW+m+jL,\qquad t\ge1,\qquad m,j\in\mathbb Z_{\ge0}.
$$

Hence $j=0$, and $L=\sqrt{1+d^2}<1+d<1+W$ forces $m=0$. Thus $L/W$ is integral.

If all slope curves have zero area, none encloses a central piece. Their steps come only from the exterior side, hence are collinear and of equal length. Such a closed walk uses each step interval equally often each way. The paired endpoints at the vertex disks always join an acute to an obtuse angle, so the same traversal convention applies to all arrows of the curve. Opposite traversals therefore give half-turn partners.

### Returning to the frame

Use the right corners of tiles of ordinary index zero. They align with the frame. Give northeast and southwest quadrants sign $+1$ and the others sign $-1$. At each right vertex the ordinary indices agree by separation of angle types. Except at the four frame corners the signs cancel. Reducing both coordinates modulo one cancels each tile's two right corners along its unit leg. Unless $S$ is integral the four frame corners would remain in distinct classes, impossible.

Reduce instead modulo $W$. If half-turn pairing is complete, each resulting $W\times1$ rectangle cancels its four signs. Otherwise $W\mid L$ by the positive-curve argument. For each slope curve adjacent to an index-zero region use the axes of that region and orient it with the region to the left. In a row the oblique step midpoint abscissas $X$ differ by multiples of $L$. The corresponding perpendicular legs have abscissas $X-W/2$ for upward steps and $X+W/2$ for downward ones. These coincide modulo $W$. The equal numbers of upward and downward steps give opposite corner signs at both levels. Thus every row cancels. Again the four frame corner classes force $S/W$ integral. This proves both criteria.
