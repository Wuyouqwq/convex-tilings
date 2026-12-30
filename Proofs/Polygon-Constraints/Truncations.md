# Similar pentagons cut from rectangles

[Polygon constraints](README.md) · [Pentagon obstructions](Pentagon-Obstructions.md)

**Abstract.** Cutting off a corner introduces two obtuse endpoints that cannot stop on another tile's edge. We use this fact to force matches, bound the algebraic degree of the cut ratio by $N-5$ for a square with an isosceles cut, and constrain the cut slope when the target aspect ratio is fixed. For two exceptional shapes a quadratic norm gives explicit scale separation.

## 1. The protected endpoints

Use the counterclockwise prototype

$$
(0,0),\ (W,0),\ (W,H-q),\ (W-p,H),\ (0,H)
$$

with $0<p<W$, $0<q<H$. The cut has length $e=\sqrt{p^2+q^2}$. The ordinary sides have lengths $W,H,S_x=W-p,S_y=H-q$. Call the first two long sides and the last two short sides, according to their position. These terms do not compare lengths across the two axes.

In a convex quadrilateral tiled by similar copies, each frame corner measures at least $90^\circ$, hence all four are right angles. Each must be occupied by the right angle between the two long sides. The other right angles would put an obtuse endpoint on the frame. Such an endpoint cannot occur on the frame or inside any other side because the remaining sector would be smaller than a right angle.

The obtuse angles are $90^\circ+\theta$ and $180^\circ-\theta$, where $\tan\theta=q/p$. They meet in pairs with one right angle. Indeed, three obtuse angles cannot fill a turn except for three $120^\circ$ angles. In that exceptional case the equal supply of $150^\circ$ angles already consumes every $120^\circ$ angle in a $150+120+90$ junction. Thus exactly $N$ junctions contain obtuse angles.

Let $B$ denote the number of boundary tiles, $T$ the number of interior through points and $X$ the number of four-right-angle points. Every boundary tile occupies either a single wall interval or two consecutive intervals meeting at one corner. Thus $B$ is also the number of changes away from the four frame corners. Counting right angles gives

$$
3N=N+4+2B+2T+4X,\qquad N=2+B+T+2X.
$$

### The smallest unpaired tile

If two cuts overlap in positive length, both must end together. The two tiles have equal scales. Call such a pair matched. A short side of a matched tile cannot touch a cut in positive length. Its obtuse end already has two obtuse sectors, while an earlier end of the incoming cut is forbidden.

There must be an unmatched tile. To see this, join each matched pair. A half-turn produces the union of $[0,W]\times[0,H]$ with $[S_x,W+S_x]\times[S_y,H+S_y]$. When $p=q$, reflection in the cut can also produce the union with $[S_x,k]\times[S_y,k]$, where $k=W+S_y=S_x+H$. In both cases two axis-aligned rectangles overlap strictly and the second projects beyond the first on two adjacent sides.

Such unions alone cannot tile a rectangle. At its lower left corner the first union has a lower rectangle of height $h$ and an upper rectangle projecting to the right from height $0<\delta<h$. At the end of the bottom interval the next union has a solid lower rectangle of height $h_1\le\delta$ to avoid this projection. It cannot project left from a height below $h_1$, as that would overlap the previous solid rectangle. A projection below the bottom is also impossible. Thus it too projects to the right, so its bottom interval ends strictly before the right wall. The finite row can never end.

Choose an unmatched tile of minimum scale $u$ **among unmatched tiles**. At $e\le\min(S_x,S_y)$ its cut receives only complete ordinary sides, each from a tile of scale at most $u$. Any receiving short side belongs to an unmatched tile, so its scale equals $u$ and it fills the cut alone. Otherwise there is a chain of long sides, all on smaller matched tiles. This dichotomy is the starting point for the following length tests.

| Additional conditions | Consequence of the chain tests |
| --- | --- |
| $p\ne q$, $e\le\min(S_x,S_y)$ | No rectangular tiling |
| $p=q=d$, $m=\min(W,H)$, $M=\max(W,H)$, $\sqrt2d\le m-d$, $2d^2(M-d)<m(m-d)^2$ | No rectangular tiling |
| $p\ne q$, $\mu=\min(S_x,S_y)<e<M_0=\min(W,H,\max(S_x,S_y))$, $e^2<\min(WS_x,HS_y)$ | $T\ge J$ and $N\ge J+8$, where $J=\lceil\log(M_0/e)/\log(e/\mu)\rceil$ |

These statements additionally use the exclusion of a finite run of matched long sides and the endpoint geometry of successive receivers. In the last row a full contact with the shorter side multiplies the scale by $e/\mu$ until the scale factor reaches $M_0/e$. That gives the logarithm and explains the divergence as $e/\mu\to1^+$ with $M_0/\mu$ bounded away from one. The scale sequence alone would only count tiles. To count through points one needs distinct hosts at successive contacts as well as a separate initial point.

## 2. A polynomial for the cut ratio of a square

**Theorem.** Suppose the unit square with a corner removed along two legs of length $0<t<1$ tiles some rectangle in $N$ similar copies. There is a nonzero $D\in\mathbb Z[T]$ with

$$
D(t)=0,\qquad \deg D\le N-5,\qquad \|D\|_1<\frac23\,84^N,
$$

where the norm is the sum of absolute coefficient values.

### Five independent boundary relations

Choose a tiling of this prototype with the fewest pieces $m\le N$ over all rectangular aspect ratios. On any wall, the two corner tiles have inward short sides at their interior endpoints. Each intermediate tile supplies one inward short and one inward long side. Thus short-short contacts outnumber long-long contacts by one on each wall. Choose one short-short match per wall. Their protected ends coincide, forcing equal scales.

If $B=4$, the four equal corner tiles leave a central square rotated by $45^\circ$. Its tiling has fewer pieces. If $B=5$, the three walls without intermediate tiles make all four corner scales equal, leaving the fourth wall too long. Thus $B\ge6$. The four chosen pairs form a forest on the boundary cycle and their scale differences are independent.

Consider the two equalities of opposite wall lengths. If both belonged to the span of the four differences, each would have coefficient sum zero on each forest component. There are at least two components, so some contiguous component contains at most two corner tiles. With no corner, all its terms lie on one wall. With one corner they lie on two adjacent walls. With two corners it spans one complete wall between adjacent corners and misses the opposite wall. Some coefficient sum is nonzero in each case. Hence there is a fifth independent **homogeneous** equation. The first four rows have Euclidean norm $\sqrt2$, the fifth at most $\sqrt m$.

### The contact matrix cannot be generically consistent

Normalize the rectangle to width one and height $h$. All ordinary directions differ from a frame axis by multiples of $45^\circ$, by propagation along the connected positive-contact graph. Express tile $i$ as $z_i+u_iR_iP_T$, where $R_i$ is a signed permutation matrix, possibly multiplied by

$$
\begin{pmatrix}1&-1\\1&1\end{pmatrix},
\qquad R_i^{\mathsf T}R_i=d_i I,\quad d_i\in\{1,2\}.
$$

Use vertex identifications, point-on-line equations and wall incidences from the actual tiling. There are $3m+1$ unknowns including $h$. Only the $m$ scale columns depend on $T$, at most linearly. Include the five homogeneous rows above, which involve boundary scales with $d_i=1$.

Suppose the system were consistent over $\mathbb Q(T)$. Specialize a rational-function solution at a transcendental $\beta\in(0,1)$. Let $F$ be the rational span of the resulting $u_i$. The bottom edge chain gives $1\in F$. For every rational-linear map $f$ on the coordinate span, applying $f$ separately to both coordinates preserves each recorded line direction because its slope is rational or vertical. All internal directed segments therefore cancel in the signed area identity, giving

$$
f(1)f(h)=\sum_i d_i\left(f(u_i)^2-\frac12 f(\beta u_i)^2\right).
$$

A map vanishing on $F$ must annihilate all $\beta u_i$. By separation of linear subspaces, $\beta F\subseteq F$. This puts all powers of $\beta$ in a finite-dimensional rational space containing $1$, a contradiction. No positivity of the specialized scales is required.

### One minor controls both degree and height

If the coefficient matrix has generic rank $r$, its augmentation has rank $r+1$. Extend the five special rows to an augmented row basis and choose $r+1$ columns giving a nonzero minor $D(T)$. At the actual parameter the system is consistent and its coefficient rank cannot increase. Thus $D(t)=0$. Expanding along the five rows consumes five distinct scale columns using constant entries. This leaves degree at most $m-5$. A wall normalization with right side one could use the augmented column and would lose this saving.

Each ordinary contact row uses at most four translation entries of absolute value one and two scale entries with constant and linear parts of absolute value at most two. Indeed the normals are axial or $(1,\pm1)$ and the prototype vertices are $(0,0),(1,0),(1,1-T),(1-T,1),(0,1)$. The wall rows obey the same norm bound $\sqrt{12}$ after choosing either part of each scale column. Expanding multilinearly gives at most $2^m$ constant determinants. Hadamard's inequality gives

$$
\|D\|_1\le 2^m\,4\sqrt m\,12^{(3m-3)/2}
=\frac{\sqrt m}{6\sqrt3}(24\sqrt{12})^m
<\frac23\,84^m,
$$

using $(49/48)^m>m/48$. This proves both bounds on the same polynomial. $\square$

**Consequences.** Interchanging $t$ and $1-t$ as parameter preserves the coefficient estimate. Removing zero constant factors from the two polynomials yields $\min(t,1-t)>3/(2\cdot84^N)$. For fixed $N$ only finitely many integer polynomials and hence finitely many algebraic cut ratios remain. For each one, a finite system of real polynomial conditions on vertices, scales and motions can express coverage and interior disjointness, including through points. Real quantifier elimination therefore decides existence for fixed $N$. This gives no stopping rule for an unbounded search over $N$.

## 3. Recovering an unknown slope

Now normalize $W=1$, $H=r$, $p=t$, $q=\lambda t$ and fix the target aspect ratio $\alpha$. Put $E=\mathbb Q(r,t,\alpha)$.

**Theorem.** If a tiling exists, then

$$
[E(\lambda):E]\le N+\frac{I(I+1)}2+(I+1)T
\le\frac{3N^2-23N+48}{2},\qquad I=N-B.
$$

**Proof.** Root a spanning forest of the positive-contact graph at all boundary tiles. The axes of those tiles agree with the frame. For a formal slope $\Lambda$, crossing a seam adds signed coordinate permutations and at most one factor

$$
\begin{pmatrix}1&-\Lambda\\\Lambda&1\end{pmatrix}
\quad\text{or its transpose}.
$$

Positive normalizing factors are absorbed in the scale. A cut-cut match is a half-turn for unequal angles, with a signed coordinate interchange also possible at slope one. Thus tile $i$ has polynomial orientation matrix $R_i$ with $k_i$ factors, $k_i$ at most its depth, and determinant $\pm(1+\Lambda^2)^{k_i}$.

For each T-junction add a position variable $\tau$ along its host line. Its point is $z_i+u_iR_iv+\tau R_id$, with $d$ axial or $(-1,\Lambda)$. This is linear in the unknowns. Retain all other incidences, including those outside the forest. Translation columns are constant, scale columns have degrees at most $k_i+1$, and position columns have degrees at most $I+1$.

A generic solution over $E(\Lambda)$ could be specialized at $L>2r/t^2$ avoiding its poles. Because the directed boundary subdivision still cancels even when points reverse order, the formal oriented area identity would read

$$
0<\alpha=\left(r-\frac{Lt^2}{2}\right)
\sum_i(1+L^2)^{k_i}u_i^2\le0.
$$

Reflected tiles have their boundary order reversed once, and the sign of each orientation determinant is fixed. Therefore the system is generically inconsistent. A nonzero augmented minor vanishes at $\lambda$ as before. Its degree is bounded by the sum of the column degrees. Removing deepest leaves successively bounds the sum of depths by $I(I+1)/2$. Finally Section 1 gives $T=I-2-2X$ and $I\le N-4$, proving the second inequality. $\square$

In particular algebraic $r,t,\alpha$ force an algebraic slope. The fixed frame ratio belongs in the base field.

## 4. Two exceptional prototypes and the size of the scale gap

The full shape-by-shape scale analysis for similar convex pentagons in a convex quadrilateral gives a positive gap $R\ge1+\varepsilon(P)$ depending on the fixed prototype, with two possible exceptions. Here $R$ denotes the largest scale divided by the smallest. The following direct proof gives bounds that still apply to the two exceptions. It does not assert that they tile.

Both have width one, equal cut legs $q=\sqrt2-1$ and height $h$ either $1/2$ or $2-\sqrt2$. The area $p=h-q^2/2$ is respectively $q$ or $1/2$. Normalize the minimum scale to one. Count the two ordinary long-side types along adjacent walls and put

$$
U_0=a+bh,\quad V_0=c+dh,\quad P_0=U_0V_0.
$$

Both nominal lengths are positive and $b+d>0$ by the corner tile. Actual lengths lie between the nominal lengths and $R$ times them. The area sum gives

$$
Np/R^2\le P_0\le NpR^2,\qquad |P_0-Np|\le Np(R^2-1).
$$

### Height $2-\sqrt2$

Write $P_0=A-B\sqrt2$ with $A,B$ integral and $B=ad+bc+4bd>0$. Its conjugate obeys $0<P_0^*\le(3+2\sqrt2)^2P_0$. The nonzero norm of $P_0-N/2$ lies in $\frac14\mathbb Z$, so

$$
1\le N^2(17+12\sqrt2)R^2(R^2-1).
$$

For $R\le11/10$, the factor $(17+12\sqrt2)R^2(R+1)$ is less than 100. The larger ratios are immediate, giving $R>1+1/(100N^2)$.

### Height $1/2$

Let $w=1$, $h=1/2$, $c_0=h-q$, $d_0=w-q$. Name the central right corner $B$ and the other two $A,C$, so $BA,BC$ have lengths $w,h$ and their adjacent short sides have lengths $c_0,d_0$. When $R<4-2\sqrt2$ the scaled ranges obey

$$
c_0 R<h,\quad hR<d_0,\quad d_0R<w,\quad d_0R<2h.
$$

At a boundary change an $A$ cannot meet a $B$ or $C$ since its inward short side would stop first with an obtuse end. If $C$ meets $B$ with width directed inward, the same problem occurs. With height directed inward the $B$ side ends first, leaving less than $h$ before the protected end on the other side. The missing right angle cannot be $B$ or $C$, whose sides are too long. At $A$ the short side would have to take the residual segment, leaving its width opposite a side of length at most $d_0R<w$, again impossible. Hence only equal labels meet. Counting $A$ and $C$ endpoints yields even counts of each type on each wall, so $P_0$ is an integer.

The norm of $P_0-Nq$ is a nonzero integer and the conjugate factor is at most $N(qR^2+1/q)$. Therefore

$$
1\le N^2(R^2-1)(1+q^2R^2).
$$

For $R\ge4-2\sqrt2>7/6$ this inequality holds directly since $N\ge2$. For $R\le6/5$ one has $(R+1)(1+q^2R^2)<3$. Combining the ranges yields **$R>1+1/(3N^2)$**.

There is also an obstruction for any frame similar to a polygon with rational vertices. Normalize those vertices to rational coordinates. All directions of the placed tiles follow from a rational boundary edge by reflections and multiples of $45^\circ$, with normalization absorbed into scales. The linear contact equations therefore have coefficients in $\mathbb Q(\sqrt2)$ and possess a solution over this field whenever they possess a real solution. Apply conjugation to the signed area identity of that solution. The frame area remains positive. The tile area factor $q$ becomes $-1-\sqrt2$, multiplied by a sum of squares with positive rational direction factors. This is impossible.

## 5. Scale counts and unresolved cases

Two intermediate hypotheses between free lengths and a single congruence class are useful.

* Put $s=\sqrt2$, $k=s-1$, $w=1+s$, and use vertices $(0,0),(w,0),(w,c),(s,1+c),(0,1+c)$. The lowest-endpoint exclusion for parallelograms allows the parameters to vary independently if they all lie in $(0,k)$, or if they all lie in $[k/2,k]$. These are separate tests. A possible example in $(0,k]$ would have to use both $k$ and some value strictly below $k/2$.
* If all pieces are cut rectangles with equal legs of one fixed physical length, their other dimensions may vary. The boundary is still rectangular. Cut edges occur in pairs or in even cycles, giving an even piece count. The reported stronger bound $N\ge16$ uses a finite feasibility analysis of 23, 79 and 161 linear models at counts 10, 12 and 14, respectively. It is a lower bound only.

Distinct linear scales and the ratio $R$ are different invariants. The following case-specific bounds use additional junction and orientation analyses. The two $DBUVE$ tests and the exclusion for $ABCED$ remain subject to checks of those analyses. See the [scope notes](../../Guide/Scope-and-corrections.md) before using them as lower bounds.

* The order $(120,60,60,u,300-u)$ in degrees with $120<u<180$ requires at least four scales. The frame angles are $60,60,120,120$ as a multiset.
* For the order $D,B,U,V,E$ with $D=90^\circ$, $B=180^\circ-\theta$, $E=\theta$ and $U,V$ the two angles $90^\circ+\theta/2,180^\circ-\theta/2$, the four-scale test concerns $0<\theta<90^\circ$ excluding $45^\circ,60^\circ$. The stronger five-scale test additionally assumes $BU=EV$ and $R\le2+\sqrt2$. Both tests require the corresponding seam case analysis.
* In the eighths family labeled in increasing angle order, the two-scale exclusions concern $ABCED$, $ABECD$ and $ABEDC$. They do not cover arbitrary cycles.

Does an isosceles cut with $t=1/2$ from the unit square allow any finite rectangular tiling by similar copies? Do the two exceptional heights admit a scale gap independent of $N$? Neither question is decided by the polynomial or norm bounds.
