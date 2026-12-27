# 6. Six orders on sixteen directed edge directions

[Contents](README.md) · [Previous — Eight directions](04-eight-directions.md) · [Next — Pentagons](06-pentagons.md)

All angles in this part are in units of $\theta=\pi/8$. Write $p=\cos\theta$, $q=\sin\theta$, $s_j=\sin(j\theta)$, and $R_N=1+4/(N-1)^2$. Unless stated otherwise suppose $N$ odd, $1\le s_i^{\rm tile}\le t=\sqrt R\le\sqrt{R_N}$. By [Part 8](07-equality.md) three tiles without parallel sides are impossible. We use the independent rows and product bound of [Part 2](01-boundary.md) throughout.

## 6.1. The orders 1456 and 1465

Label the successive positions $A,B,C,D$ with $A=1,B=4$. Write $w,m,s,\ell$ for $AB,BC,CD,DA$. With $AB$ horizontal and $AD$ at angle $\theta$, closure gives

| Order | $w$ | $m$ |
|---|---|---|
| 1456 | $p(\ell+s)$ | $q(\ell-s)$ |
| 1465 | $p\ell+s/\sqrt2$ | $q\ell-s/\sqrt2$ |

**At least seven tiles.** A straight group other than $BB$ uses at least two $A$. A rectangular corner uses four $A$ or a $B$ whose wall $BC$ reaches an ordinary $C$ requiring at least two $A$. The latter points are distinct since two $C$ cannot fit a straight angle. Thus eight $A$ are needed. Oblique acute angles of size three need six $A$. For acute angle two, four $A$ are spent. Each $AB$ leaving these corners on a wall must end in $BB$, since the obtuse frame corner would need two more $A$. At most two such joints are possible in five tiles. Hence at least two $AD$ on walls reach distinct obtuse corners. A $D$ of size five needs another $A$ at each, and one of size six occupies the corner alone, sending $DC$ down a wall to a $C$ requiring three $A$.

For acute angle one the two acute and two obtuse corners together require at least four $A$. Every straight joint is then $BB$. The two $AD$ from the acute corners reach distinct obtuse corners, forcing $D=6$ with corner groups $D+A$. The two $AB$ meet $BB$ and their continuations go directly to those terminal $A$. Four tiles have now used their $B$, leaving none for an internal T-junction. The fifth tile has all vertices interior, but only $5\cdot16-16-2\cdot8=48$ angle units remain, three full turns for four distinct vertices. This excludes five.

**A local restriction.** We show, for either kind of frame,

$$
t<\sec\theta\quad\Longrightarrow\quad
\text{the order is }1456,\qquad ts\ge\ell>s. \tag{1}
$$

Put $d=\min(w,\ell)$. The table gives $2tm<2\tan\theta\,\ell<p\ell\le d$. For 1465 also $ts<\sqrt2\tan\theta\,\ell<d$. For 1456 we have $ts<w$. Assume $ts<d$. Any complete comparison with one short edge ($BC$ or $CD$), or two consecutive $BC$, has only short edges opposite, since the length is below $d$. Such a chain is a single short edge or $CB,BC$, as only two right ends can join.

Take successive tiles meeting with $A$ at one point, and call $AB,AD$ their radial edges. Mark one of their far endpoints as follows. A through edge at an endpoint means one on the same line passing through it.

1. Mark $D$ if $CD$ has a through edge at $D$ or is off the walls and has no through edge at either end. In the latter case a facing short edge supplies at least four units at $D$.
2. Otherwise $CD$ is on a wall or has a through edge at $C$. That straight sector at $C$ precludes a through edge along $BC$ or a complete comparison of $BC$, since $C$ plus any short-edge end exceeds eight. Thus $BC$ has a through edge at $B$. Mark $B$. If $BC$ itself lies on a wall then $CD$ points inward at $C$ and cannot be passed through there, so the first rule applies.

A marked endpoint cannot be on a wall or inside another radial edge. When two radial edges point the same way and overlap on opposite sides, two marks force equal endpoints. Two marked $B$ would have collinear $BC$ edges on a through segment. At both far $C$ ends another straight sector is already present, so the joined pair faces a complete short chain with no room for its end angles. A marked $B,D$ leaves no room for the through sector at $B$. For $D,D$ neither $CD$ can be passed through there. Two distinct opposite tiles would use at least $5+5+4+4>16$ units. One common tile $Q$ must supply its $C$ between the two rays, requiring $2D+C=16$. This leaves only 1465.

In this last configuration call $M$ the tile whose $DC$ faces $Q.CD$ and $P$ the other, facing $Q.CB$. No short chain continues at $Q.D$, so $M.C=Q.D$ and these two tiles have equal scales. The second side must accommodate $Q.CB$, giving $m\le ts$. With coincident radial origins the two $AD$ also agree, giving $m\le s$ and

$$
w/\ell\ge p+q/(1+\sqrt2)=\sec\theta>t. \tag{2}
$$

The point $M.B$ cannot lie on a wall or inside another radial edge. Indeed $M.C=Q.D$ already has eleven units. In either proposed situation the complete comparison of $M.BC$ would have to start with $B$ opposite and match a single $BC$, giving $6+5+6>16$ at $M.C$.

Two consequences will be used. First, under (2), the next tile $T$ sharing the ray of $M.AB$ from the same origin cannot mark that ray. Its $AD$ would be too short, and if it uses $AB$ neither $B$ can be passed through radially. Equal lengths would put the joined $BC$ pair against a short chain with no room at $T.C$. Second, two adjacent tiles cannot both serve as $M$ in two meetings on their other rays. Their common-ray $AB$ lengths would agree, with both outer $C$ ends already carrying eleven units. If a through edge joins the two $BC$, the opposite short chain has at least one $C$ end, impossible. Otherwise each separate comparison must put $C$ at the common $B$ end, costing $4+4+6+6>16$. Here the tiles facing $BC$ and $CD$ of the same tile must be distinct since convex tiles cannot share two noncollinear segments.

At an acute frame corner there are $k\le3$ successive $A$ tiles with $k$ marks on $k-1$ internal rays, forcing a double mark. The tile $M$ cannot be an end tile since its $AB$ would follow a wall. A middle $M$ has an end neighbor forced to mark toward it, contradicting the first consequence. At a rectangular corner of four $A$, a meeting between tiles two and three has the same contradiction. A meeting on an end pair forces tile two to be $M$ after reflection, then tiles three and four to meet, with tile three also $M$, contrary to the second consequence.

At a rectangular corner occupied by $B_0$, place $B_0A_0$ on the positive horizontal axis and $B_0C_0$ on the positive vertical. At $C_0$ the gap between $C_0D_0$ and the upward wall contains $8-C$ consecutive $A$. Their radial edge on $C_0D_0$ extends beyond $D_0$ since $ts<d$. At the resulting T-junction $D_0$ there are $8-D$ further $A$ between $D_0A_0$ and the forward continuation of $C_0D_0$. The five tiles have only four possible marked rays. Neither the wall nor the ray along $D_0A_0$ can carry a mark, since the latter ends on a wall or is passed through. The preceding double-mark analysis covers the shared ray even with different origins. Hence we have 1465 and $m\le ts$. This implies $s/\ell\ge q/(t+1/\sqrt2)$ and $w/\ell\ge p+q/(1+\sqrt2 t)>1$. But $tw-s=tp\ell+(t/\sqrt2-1)s<\ell$. The radial edge from $C_0$ on the shared ray therefore ends inside the one from $D_0$. The two tiles at $C_0$ must both mark their internal ray. The one at the wall cannot be $M$, so the other is $M$ with its $B$ passed through, impossible. This proves (1).

**Two integer coordinates.** In fact $R-1>4/(5N)$. Otherwise $t<\sec\theta$ and $\eta=(t-1)/(t+1)\le1/(5N)\le1/35$. Normalize $(\ell+s)/2=1$. With $e=(\ell-s)/(\ell+s)\le\eta$, $\beta=2p$, $\gamma=2q$, the length column and area are

$$
a=(\beta,\gamma e,1-e,1+e)^{\mathsf T},\qquad S=pq(1+2e-e^2).
$$

For a comparison row $v$ keep $(x,y)=(v_{AB},v_{CD}+v_{AD})$. By binary rank and multilinearity select independent pairs from two different axes, with lengths $X_i$. Then $|x_i|\le X_i/\beta$ and

$$
|x_1x_2|\le X_1X_2/\beta^2\le Nt^2(1+2\eta)/(4p)<N/3 .
$$

Recenter scales by multiplying by $2/(1+t)$. Each differs from one by at most $\eta$. Replacing the nominal lengths by $(\beta,0,1,1)$ costs at most $e$ per edge except $AB$. Each axis has exactly $N$ tile edges, so $\Delta_i=\beta x_i+y_i$ satisfies $|\Delta_i|\le(2+\eta)\eta N<1/2$. Neither $x_i$ can vanish, and if both have modulus at most two then $|2x_i+y_i|<1/2+2/5<1$ forces dependence. Hence $N\ge11$.

On one side let $n_w,n_m,n_s,n_\ell$ count types. Every internal $C,D$ end needs an $A$ neighbor, so $n_m+2n_s\le n_w+2$. Its unscaled sum is $U+e(n_\ell+\gamma n_m-n_s)$ where $U=\beta n_w+n_s+n_\ell$. Since $\beta n_w+n_\ell\le X$, we have $n_s\le X/(2\beta)+1$ and $n_\ell+\gamma n_m\le X+2\gamma$. Consequently

$$
X/t-\eta(X+2\gamma)\le U\le X+\eta(X/(2\beta)+1),\qquad
|\Delta|\le\eta(10X/3+13/5).
$$

Now $|x_1|+|x_2|\le1+|x_1x_2|<13N/30$ and $t^2(1+2\eta)<9/8$. Using $X_1X_2q\le Nt^2 S$ gives

$$
1\le|x_1\Delta_2-x_2\Delta_1|
<\eta N\left(\frac{10}3\frac98+\frac{13}5\frac{13}{30}\right)
<5\eta N\le1 .
$$

Since $(N-1)^2>5N$ for $N\ge7$, both orders are settled.

## 6.2. Common counts for the other four orders

Normalize the successive lengths $(u,v,x,y)$ by $u+v=1$. Here are their directed exponents in the same order, read modulo 16. A shift of the starting edge changes none of the calculations.

| Cycle | $d=(d_1,d_2,d_3,d_4)$ |
|---|---|
| 1546 | $(3,7,9,0)$ |
| 2347 | $(9,10,0,5)$ |
| 2374 | $(5,6,10,0)$ |
| 2437 | $(9,10,0,4)$ |

Closure gives

$$
\binom{x}{y}=\frac1{s_{d_4-d_3}}
\begin{pmatrix}s_{d_1-d_4}&s_{d_2-d_4}\\s_{d_3-d_1}&s_{d_3-d_2}\end{pmatrix}
\binom{u}{v}.
$$

A side of a comparison has at most two edges of types $u,v$ together. In orders with a seven that angle can only occur at an end of the chain, since no straight group contains it. In 1546 an internal five or six end must be met by a one. The end count of fives and sixes minus ones equals the number of $u,v$.

Let $f,g$ count straight and full groups, including one pairing of frame corners. Then $f+2g=2N$. A seven occurs at most twice per full group, so $2g\ge N+1$ in those orders. For 1546 a straight group takes at least two positions from one and four, with equality only for $44,116$. Thus $f\le N$, and equality would consume odd inventories in pairs. In every case $f\le N-1$. For a comparison of $K$ full edges on both sides together, $K-2$ counts exactly its intervening T-junctions or wall joints. They are disjoint because we split at common breaks. Thus

$$
\sum_{\rm comparisons}(K-2)=f-2\le N-3.
$$

In particular four independent rows have total size at most $N+5$.

At five, at least two independent rows have $K=2$. Each compares unlike lengths within a factor $1.119$. Solving these pairs of linear inequalities using the displayed closure gives the following simultaneous possibilities, rounded outward.

| Order | Pairs | Range of $u$ |
|---|---|---|
| 1546 | $uv,xy$ | $[.471,.529]$ |
| 2347 | $uv,uy$ | $[.520,.529]$ |
| 2374 | none | |
| 2437 | two among $uv,uy,vy$ | $[.471,.529]$ |

In each case these rows span at most two dimensions, so the sizes are $2,2,3,3$. For 1546, $1.666<x<1.749$ and $y=2p$. A pair of shorts is too small and a pair containing a long too large for a single opposite edge. For 2437 two edges have sum at least $.942$ while every length is below $.823$. For 2347 only $x$ against two from $u,v,y$ is possible. Modulo the two size-two rows these three coordinate vectors agree, so both size-three rows have the same binary image. This excludes five.

## 6.3. The order 1546 for seven through twenty-three

Call the positions $A,B,C,D$ in this order, so $u=BC$, $v=CD$, $x=DA=1+\sqrt2 u$, $y=AB=2p$. With $b=1/\sqrt2$ we have $S=b/2+u-u^2/2$ for the tile area. In local tile coordinates $C=(0,0),B=(u,0),D=(0,v),A=(u+b,1+b)$.

There is a frame corner consisting only of $A$. In the oblique case take an acute corner. If all four rectangular corners were single $C$, each would supply a wall $B$ and a wall $D$ at eight distinct ordinary joints. They need $4(3+2)=20$ copies of $A$. A corner tile cannot itself have $A$ at a frame corner, by the ratio

$$
(u+b)(1+b)/S\le2+\sqrt2<N/t^2
$$

using the chord lower bound for the concave $S$. Nor can its $A$ be one of the twenty. From the lower left tile both rays from $A$ lead into the southwest quadrant. If $A$ is on the top wall, a coincident $B$ or $D$ from the upper left corner would cover that quadrant and overlap. On the right wall the lower right corner is likewise excluded. Thus the other tile comes from the opposite corner, bounding the frame sides by $t(1+b),t(2+b)$. This contradicts $F\ge20S\ge10b>t^2(1+b)(2+b)$. Hence four such corners need at least 24 tiles.

At a corner made of $k$ copies of $A$ we claim that some nonzero comparison has just $u$ or just $v$ on one side. Otherwise mark each incident tile at $B$ if $BC$ is passed through at $B$ or matches a single edge of its own type internally. In all other cases $BC$ lies on a wall or is passed through at $C$. Then $CD$ cannot be passed through at $C$ or be on a wall, since both on walls would put $A$ and $C$ at frame corners. Thus $CD$ is passed through at $D$ or matches its own type. Mark $D$. Each mark already has a transverse straight sector or an opposite angle at least four. It cannot be at a wall or on the interior of a longer radial edge. Two marks on a common radial ray would therefore coincide. Two separate opposite tiles use at least $5+5+4+4>16$ units. A common tile must receive $B,D$ with its $C$, but $5+6+4=15$ leaves one unit. Thus $k$ marks require more than the $k-1$ available rays, proving the claim.

Write $z\sim z'$ if their ratio is in $[1/t,t]$. Since $x>2.4u$ and $y=2p$, a single $u$ can face $v,2v$ or $u+v$. A single $v$ facing $v$ plus another edge or facing $x$ requires $v\ge1/t$. Otherwise it faces $u,2u$. These give the five intervals below.

For an interval take lower and upper bounds $L_j,H_j$ on the four lengths by substituting its endpoints. Let $S_+$ bound $S$ above, obtained by replacing every length by its upper bound in $2S=qxy+uv$. For a nonnegative integer weight $P$ define

$$
A_P=\max(P_3/L_3,P_4/L_4),\quad B_P=\min(P_3/H_3,P_4/H_4),
$$

$$
e_P=\max(0,P_1-A_PL_1,P_2-A_PL_2)
+\max(0,B_PH_1-P_1,B_PH_2-P_2).
$$

Each side uses at most two $u,v$ edges. Bounding the weighted sum of the other edges by length gives, for an odd $P$ discrepancy on a comparison of length $X$,

$$
1\le(A_P-B_P/\sqrt{R_N})X+2e_P.
$$

The table specifies two discrepancies separated by at least $r$ axes. For equal weights their two odd entries have separations $6,3,1$ respectively on the equal-weight rows, so Part 4's residue-pair argument applies. For different weights write $\mathcal P=\sum P_j Z^{d_j}$ and likewise $\mathcal Q$ in $\mathbb F_2[Z]/((1+Z)^8)$. With $*$ inverting $Z$, their cross sum $\mathcal P\mathcal Q^*+\mathcal Q\mathcal P^*$ equals $Z(1+Z)^6$ and $Z^2(1+Z)^4$ respectively. The tile operator of Part 2 has form $T(P)=AP+BP^*$, $A(1)+B(1)=1$. Its cross sum is the old one times the unit $AA^*+BB^*$. If every pair in the two supports were closer than $r$, after a shift this would be a nonzero polynomial of degree at most $2r-2$, contradicting its order at one.

The product bound now requires

$$
1\le C(N)=\frac{NR_N S_+}{s_r}
\frac{(A_P-B_P/\sqrt{R_N})(A_Q-B_Q/\sqrt{R_N})}
{(1-2e_P)(1-2e_Q)}.
$$

All denominators are positive. Convexity in $N$ is exactly as in Part 4. The endpoint upper bounds below follow using the same eight-place outward bounds on sines and downward rounding of $1/\sqrt{R_N}$.

| Condition | $N$ | $10^5u$ interval | $P$ | $Q$ | $r$ | Endpoint bounds |
|---|---|---|---|---|---:|---|
| $u\le1-1/t$ | 7–23 | $[0,5132]$ | 0112 | 0112 | 2 | .214, .385 |
| $v\sim2u$ | 9–23 | $[32663,34011]$ | 1245 | 1245 | 1 | .574, .223 |
| $u\sim v$ | 7–23 | $[48683,51317]$ | 0011 | 1133 | 3 | .359, .489 |
| $u\sim2v$ | 7–23 | $[65485,67828]$ | 0011 | 0011 | 1 | .565, .561 |
| $u\ge1/t$ | 7–23 | $[94868,100000]$ | 2054 | 1032 | 2 | .748, .911 |

For seven and $v\sim2u$, $.321<u<.346$ and $1.453<x<1.490$. No distinct single edges match. By Section 6.2 all four independent rows have size three. With $t<1.055$ only $v$ against $2u$ or $y$ against $x+u$ survives, of rank at most two.

## 6.4. The order 1546 from twenty-five onward

Write the binary total rows $W_i=(a_i,b_i,c_i,d_i')$ in length order $(u,v,x,y)$, with axes modulo eight. The indices $(3,7,1,0)$ give termwise under translations and reflections

$$
b_i=a_{i+4},\quad c_i+c_{i+4}=a_{i+2}+a_{i+6},\quad
d'_{i-1}+d'_{i+1}=c_i+b_i. \tag{3}
$$

We may select a basis of four rows whose axis set up to shift and reversal is outside $0123,0124,0125$, or a basis $0124$ where the first two entries of $W_0,W_4$ are $10,01$ in some order and those of $W_1,W_2$ are zero.

Indeed assume no basis of the first kind. Since $\sum a_i=1$ in the binary field we can find the indicated perpendicular pair at $0,4$. Extend it to a basis, necessarily $0124$ or $0147$ up to swapping the perpendicular axes and reversal. Whenever replacing one basis axis by another gives a forbidden set, the replacing row has zero coefficient at that basis row. For $0147$ this yields $W_2\in\langle W_4,W_7\rangle$, $W_6\in\langle W_1,W_4\rangle$. A nonzero $W_7$ or $W_1$ coefficient respectively gives a basis of type $0124$ retaining the pair. Otherwise both are multiples of $W_4$, hence zero by the swapped first entries, contradicting $c_2+c_6=1$.

For $0124$, the same replacement rule gives

$$
W_5=eW_4,\quad W_6=fW_4,\quad W_7=gW_2+hW_4,\quad
W_3\in\langle W_0,W_1,W_4\rangle.
$$

If $e=f=0$ we are done. Otherwise $0235,0236$ are forbidden bases, forcing $W_3\in\langle W_0,W_4\rangle$. Swapping the first entries gives $W_3=hW_0+gfW_4$, and summing $a_i$ gives $h+gf=e+f$. Since $c_0+c_4=f$, $c_2+fc_4=1$, we get $e=c_3+c_7=(e+f)f+g(1+f)$. Thus $f=0$, $e=g=h=1$. Now $W_3=W_0$, $W_5=W_4$, $W_6=0$, $W_7=W_2+W_4$. Applying (3) at $i=6,3,5$ gives $d'_2=0$ and $c_3+b_3=d'_4=c_5+b_5$, impossible since $c_3=c_5$ but $b_3\ne b_5$.

Expand the chosen total rows into actual comparisons with odd determinant. For the second basis choose the rows at $0,4$ first to keep their first two columns independent. Since the other two totals have zero first pair and independent last pair, expansion then preserves an odd determinant.

Let $z_i$ be the integer pairs in the $u,v$ columns of these comparisons, $X_i$ their lengths, $F$ the frame area, and $\eta=(t-1)/(t+1)$. They lie in twice the hexagon with vertices $\pm(1,0),\pm(0,1),\pm(1,-1)$ by the two-edge bound. Define

$$
L_{ij}=X_iX_j/F,\qquad h_{ij}=\tfrac14|\det(z_k,z_l)|\le1
$$

using the complementary rows $k,l$. Replace the $x$ column by the signed nominal length difference and multiply the $y$ column by $y$. The determinant has modulus at least $xy$. Entries of the two columns have moduli at most $2\eta X_i,X_i$ by recentering the scales. Their extremal determinant occurs at endpoints by multilinearity. Make the first column positive by row signs and separate the second by sign. Only cross pairs contribute, giving

$$
xy\le16\eta F\max_I\sum_{i\in I,j\notin I}h_{ij}L_{ij}. \tag{4}
$$

Put $U=1/s_1,V=1/s_2,W=1/s_3$. For a one-against-three split the three $h_{ij}$ sum to at most $5/2$. Among the three $z$ on the larger side, at least one $(a,b)$ is odd modulo two. Move the other two to hexagon vertices by convexity. Parallel vertices give total absolute minors at most eight. Otherwise their minor is four and the others are two of $2|a|,2|b|,2|a+b|$, at most one equal to four. The total is at most ten. At most two $L_{ij}$ exceed $V$ and all are at most $U$, giving $2U+V/2<6$.

For a split $ab$ against $cd$ put $P_{ij}=1/|s_{i-j}|$ and $D=\min(P_{ab}P_{cd},P_{ac}P_{bd},P_{ad}P_{bc})$. The three products of complementary $L$ are equal, at most $D$. Convexity therefore gives

$$
L_{ac}+L_{bd}\le\max(P_{ac}+D/P_{ac},P_{bd}+D/P_{bd}).
$$

Apply it also to the other pair. Substituting all three partitions gives the following upper bounds with $h_{ij}\le1$. The first five types exhaust the first basis by listing four positive cyclic gaps of sum eight.

| Axes | 0134 | 0135 | 0136 | 0145 | 0246 | 0124, except 02 against 41 |
|---|---:|---:|---:|---:|---:|---:|
| Bound | 5.31 | 5.21 | 5.31 | 5.01 | 4.25 | 5.70 |

For the remaining split $D=VW$ and the odd minor at $0,4$ gives $h_{12}\le3/4$. The sum is at most $\max(1+3D/4,3U/4+D/U)+U+D/U<5.75$. Thus the maximum in (4) is below six. From $x=1+\sqrt2u,y=2p$ we get $xy\ge12uv$ (or minimize $xy/(uv)$ by differentiation), hence $S/(xy)=(q+uv/(xy))/2<.234$. Now $F\le NR_NS$, $\eta<1/(N-1)^2$ yield

$$
1<96(.234)\frac{NR_N}{(N-1)^2},
$$

already false at 25 and decreasing thereafter.

## 6.5. The order 2347

Let $A,B,C,D$ denote the four positions. Thus $u=CD,v=DA,x=AB,y=BC$ and

$$
x=v+u/s_3,\qquad y=(s_1u+s_2v)/s_3 .
$$

The angle $D=7$ cannot occur on a wall or inside a through edge, since a straight group would need one more unit. An edge ending there cannot be shorter than a facing edge starting at the same point. Two such edges must end together. No edge running to a wall can face an edge ending at $D$ from the same start.

In fact suppose only $t\le a=s_3/s_2=\sqrt{1+1/\sqrt2}$, without parity. Then $x>1>ty$ and $1+1/a>a$. A wall at $A,C$ must use $x,y$ respectively, so neither can occupy a corner alone. Rectangular corners are $AA$. In an oblique frame the acute corner is $B$ and the obtuse one $AB$.

At an oblique obtuse corner the inward $v$ faces $x$ or $y$, so $tv\ge y$. Hence $u/v\le(as_3-s_2)/s_1=a$, and $x>u+v\ge(1+1/a)u>tu$. Follow the $y$ of an acute corner tile to $C$. It needs $AA$ or $C$. In the former case the middle $A$ cannot use $x$ against the inward $u$, so its $v$ meets $u$ at $D$, giving $tu\ge v$. Its $x$ faces the other $v$, requiring $tv\ge x>u+v\ge(1+1/a)v$, impossible. Thus two $C$ meet. Their $u$ edges coincide and the tiles have the same scale $\lambda$. At the common $DD$ a single $A$ of scale $\mu$ faces two $\lambda v$ edges. One reaches the wall, so must face $\mu x\le\lambda v$. Then $\mu<\lambda$, and $\mu v$ ends at $D$ inside the other edge, impossible.

In a rectangle the two $v$ from a corner coincide with scale $\lambda$. At $DD$ the additional $A$ has scale $\mu$ with $\mu v\ge\lambda u$. Thus $\mu x$ passes through the other tile's $C$ at $Q$. That tile's $y$ runs to the wall. Its partner at $Q$ can neither end at $D$ nor be $x>ty$, leaving another $C$ with $y$. Both reach the wall together since the leftover length would be below $y$ and its filling edge cannot have a $D$ end. The second $u$ continues along the through $x$ and cannot stop in its interior, so $2tu\ge x$. At the wall $BB$ needs an $A$ whose inward $v$ faces the second $B$'s $x$, giving $tv\ge x$. Now $3x\le2t(u+v)=2t<3$, impossible.

## 6.6. The order 2437

Use $A=2,B=3,C=4,D=7$ in cyclic order $A,C,B,D$. Then $u=BD,v=DA,x=AC,y=CB$,

$$
x=s_3u+s_2v,\qquad y=s_1u+s_2v .
$$

As above $D$ is protected. We now have $N\ge7$, $t<1.055$. Some comparison with a single $u$ on one side has nonzero row. Otherwise all singly comparable $u$ pair with the same type. A remaining $u$ must be passed through at $B$ in a straight $ABB$. If just one $u$ there is passed through, the other would have to match another transverse $u$ in the group, impossible since $A$ has none. Thus the remaining $u$ also occur in pairs, contradicting oddness.

If $tu<v$, then $x>y>tu$ since $s_1+s_2t>t$. The single $u$ could face only another $u$. Hence $tu\ge v$ and $y/v\ge s_1/t+s_2>t$. An acute frame corner would be a single $A$ or $B$, putting $D$ on the boundary. The frame is rectangular, corners $C$ or $AA$. At a wall joint containing $B$ the group is $ABB$. The two outer tiles have inward edges ending at $D$. If the middle is $A$, its $v,x$ face $u,u$. This gives $tv\ge u$ and $u<.514$, contradicting $tu\ge x>s_2$. If the middle is $B$, its $y$ cannot face $v$. Thus $u$ faces $v$ and $y$ faces the other $u$, giving $tv\ge u$, $tu\ge y$. Without wall $B$, every corner is $AA$. The inward $v$ coincide at $DD$ and the required $A$ there sends its $v$ along a corner tile's $u$, again giving $tv\ge u$. Thus $1/t\le u/v\le t$.

At seven $u,v\in[.486,.514]$, $x\in[.812,.819]$, $y\in[.540,.550]$. Size-two nonzero rows compare only $u,v,y$, of rank at most two. Size three is impossible since $2(.486)>1.055(.819)$. By the count in Section 6.2 the four sizes must be $2,2,4,4$. All have even row sum, contradicting binary rank.

From nine on, $t<1.031$ and $y/u\ge s_1+s_2/t>t$, excluding both wall patterns with $B$. At a corner $AA$ the $v$ edges meet at $DD$, with the additional $A$ sending $x>tu$ through a corner tile's $B$ at $Q$. The straight group at $Q$ needs another $B$ and an $A$. The corner tile's $y$ runs from $Q$ perpendicular to the wall to its $C$. The edge facing it cannot end at $D$ or be $x>ty$, so it is the new $B$'s $y$. Both reach the wall together since $(t-1)y$ is below the shortest edge. The new tile's $x$ therefore lies on the wall with its $A$ there. From $Q$ its $u$ faces the added $A$'s $v$, since $x>tu$. Both end at another $DD$. The required $A$ there faces the new tile's $v$ reaching the wall. Neither a protected end nor $x>tv$ fits. This excludes the order.

## 6.7. The order 2374

For this last proof rename the positions in order $A,B,E,D=(2,4,7,3)$, and normalize $BE=1$. Call $ED,BE$ the edges $U,V$ and call $AB,AD$ low. Write $m=ED$, $g=p+q$. Projection gives

$$
w=AB=1+gm,\qquad \ell=AD=\sqrt2+gm.
$$

We prove that scales in $[1,T]$ for $T=1.1$ force an even count, valid for either frame. This suffices for $N\ge7$. The endpoint $E$ is protected and every low is longer than every $U$ since $g>T$. A $U$ starting at $D$ cannot face a low starting there, as it would end inside it.

**Chain restrictions.** A side containing $U$ is either $U$ or $UU$. Indeed $E$ is a group end. At an internal $D$ the straight sector needs $A,D$. The order $D,D,A$ would put the middle $D$'s $U$ against a low. Hence it is $D,A,D$, with the last edge also $U$ for the same reason. Any side containing only $U,V$ has at most two edges by protection, and cannot mix types because $D+B=7$ leaves one unit. The possibilities are $U,UU,V,VV$.

If one side contains $U$ and the other a low, the former must be $UU$, the latter one low plus $n$ copies of $V$. Two lows cannot fit. Here $2mT\ge w$ implies $m\ge1/(2T-g)>T$ and $w>T$. A $V$ cannot meet the low at $D$ since $B+D=7$. At $B$ two right angles would put $AB$ against the shorter $BE$ ending protected. Thus $V$ can join only at $A$, so $n=0,1$ and

$$
m\ge(1+n)/(2T-g)>(1+n)T. \tag{5}
$$

**A low forces a single $U$ against $VV$.** At the non-$A$ end of this low there is an $E_i$ opposite and no room for another $E$. The nine remaining units contain an odd number of $D$, the only odd angle now available. Their $U$ cannot meet a low, and $U_i$ already faces the low. Thus some $U$ from $D$ faces a $V$. The point has $E_i$ so no through edge. This $U$ can be compared singly and is shorter than all lows. Its opposite chain must be $VV$ since $m>T$. Its outer $V$ is necessarily $V_i$ with tip $E_i$. In particular $m\le2T$, excluding $n=1$ everywhere by (5). All mixed $U,V$ contacts now compare a single $U$ with $VV$.

Conversely whenever $V_j$ is in such a comparison its $U_j$ belongs to $UU$ against one low. At $E_j$, if two $E$ meet, the remaining $A$ gives the low facing $U_j$. If there is just one $E_j$, one of the odd number of $D$ already sends $U$ against $V_j$. The remaining even number of such $U$, together with $U_j$, cannot all pair. No other $V$ can receive them since it would start at $B$, and the $B$ joint in $VV$ is inside a through edge. Only $U_j$ can meet a low.

Now choose a single $U$ against $VV$ and look at its $E$ end, with two $E$ and one $A$. The $V$ tile's $U$ faces one of this $A$'s lows. This selects $UU$ against a low where the tile at the $A$ end has its $V$ in a single-$U$ against $VV$ comparison. The same holds at the other end by the preceding argument.

**Two through axes cannot coincide at a point.** In the situation selected, all actual edges have length at least one. For two edges from one point on the same ray with positive length difference below one, both far ends are passed through along the line. Indeed the continuation at the shorter end has length at least one and must pass the longer end. At most one axis can pass through an interior point because the two open half-disks would overlap.

By $m\le2.2$ we have $w<4,\ell<4.3$, so $\ell-Tw>0$ and $T\ell-w<1$. Every actual $AB$ is shorter than every $AD$, and differences among any two lows are below one. At the internal $D,A,D$ of the selected $UU$, the middle $AB$ runs along an outer tile $i$'s $D_iA_i$. Thus $A_i$ is passed through on $AD$. At the $B_i$ of its $VV$ comparison the neighboring $V_j$ gives two right corners and $B_iA_i,B_jA_j$ on the same ray. Unequal lengths would pass through $A_i$ on another axis. Thus $A_i=A_j$.

By the converse above, $U_j$ also belongs to $UU$ facing a low. At its $D,A,D$ the central low running along $D_jA_j$ must be equal to it. Otherwise $A_j$ would be passed through along $A_jD_j$, perpendicular to $A_iD_i$ since the tiles are on opposite sides of the common $AB$. The equal low must be $AD$. At $A_i=A_j$ there are now a through sector, two $A$ and a $D$, totaling $8+2+2+3=15$, leaving one unit. This contradiction excludes all $U$ groups with lows.

**No mixed cycle.** In a mixed comparison the $U$ and $V$ sides cannot both have $E$ at the same end, since the remaining $A$ would put a low against the $V$ tile's $U$. A two-edge chain has both tips $E$, so only a single $U_i$ matching a single $V_j$ with opposite protected ends remains. Direct an arrow $i\to j$. Then $E_i=B_j,D_i=E_j$. At $E_i=B_j$ the remaining five units are $A+D$. The $D$'s $U$ cannot face a low and must face $V_i$, giving a predecessor arrow. Finiteness gives a directed cycle if any arrow exists.

Along the cycle the step $E_i\to E_j$ is simultaneously $E_iD_i$ and $B_jE_j$. The labeled cyclic readings of adjacent tiles therefore have opposite orientations since the interiors are on opposite sides. The turns at successive $E$ alternate $+\theta,-\theta$. There are just two step directions, each with positive projection on their bisector. The cycle cannot close. Thus every $U$ meets only its own type. With $T<2$ a comparison must have the same number of $U$ on each side. Counting them gives even $N$, the final contradiction.
