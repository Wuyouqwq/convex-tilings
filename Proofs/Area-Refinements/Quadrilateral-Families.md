# Area bounds for right trapezoids

## 1. Three bounds for odd tilings

Let a nonrectangular right trapezoid have bases of lengths $a>b>0$, perpendicular leg of length $h$, and acute angle $\alpha$. Write $A,B,Q$ for its acute, obtuse, and right angles, respectively. Suppose $N\ge3$ is odd and $N$ similar copies tile a nondegenerate parallelogram. Reflections, partial edge contacts, interior T-junctions, and multiple tiles meeting at a point are allowed. Let $R$ be the ratio of the largest tile area to the smallest and put $\delta=\sqrt R-1$.

An **alternating vertex** is an interior full vertex with cyclic order $Q,A,Q,B$, up to reversal and cyclic permutation. A tiling is **balanced** if the numbers of $A$ and $B$ angles agree at every junction other than a corner of the parallelogram, after removing any straight angle of a through edge, and also agree in each pair of adjacent corners taken together.

**Theorem.** The following bounds are independent of the aspect ratio of the parallelogram.

1. In a balanced tiling without alternating vertices, the linear scales split into two classes of equal sum. Hence

$$
 R\ge\left(\frac{N+1}{N-1}\right)^2. \tag{1}
$$

2. Every such tiling, with or without balance or alternating vertices, satisfies

$$
 N\left(\delta+\frac{(a-b)^2}{h^2}\right)\ge\frac1{2048}. \tag{2}
$$

In particular,

$$
 \frac{a-b}{h}\le\frac1{64\sqrt N}
 \quad\Longrightarrow\quad R-1\ge\frac1{2048N}. \tag{3}
$$

3. If the perpendicular leg, the difference of the bases, and the oblique leg are proportional to positive integers $H_*,D_*,C_*$, respectively, then

$$
 R-1\ge\frac1{32 C_*N}. \tag{4}
$$

Here $H_*^2+D_*^2=C_*^2$. The sum of the bases relative to the height remains unrestricted apart from positivity of the shorter base.

Use $h$ as the unit of length, retaining $a,b$ for the normalized bases. Write

$$
 W=a+b,\qquad d=a-b,\qquad L=\sqrt{1+d^2},\qquad
 \rho=e^{i\alpha}=(d+i)/L .
$$

The legs have lengths $1,L$. Scale the tiling so that the linear scales satisfy $1\le s_t\le1+\delta$.

## 2. Balance and direction labels

Balance is automatic except possibly at $\alpha=45^\circ,60^\circ$. Indeed, group the angles at each noncorner junction and pair the four corners into two disjoint adjacent pairs. Each group sums to $j\pi$ with $j=1$ or $2$. Since the total numbers of $A$ and $B$ agree, any imbalance gives a group with $v$ obtuse angles, $u<v$ acute angles and $r$ right angles. Then $1\le v\le3$ and

$$
 0<(v-u)\alpha/\pi=v+r/2-j<(v-u)/2 .
$$

The middle quantity is a positive multiple of $1/2$. A difference of one is impossible, two gives only $45^\circ$, and for three we have $v=3$ and the middle quantity is at least one, giving only $60^\circ$. Repeat with the other pairing of corners.

Under balance a straight angle decomposes only as $QQ$ or $AB$. Each corner belongs to just one tile. The parallelogram is a rectangle or has successive angles $A,B,A,B$. Full vertices consist of four right angles, two right angles and one each of $A,B$, or two each of $A,B$.

After a common rotation, assign each directed edge a label $(k,j)\in\mathbb Z\times\mathbb Z/4$ representing direction $\rho^k i^j$. Reversal adds two to $j$. In passing counterclockwise from one outgoing ray to the next, add the increment for the intervening sector,

$$
 \begin{array}{c|rrrr}
 \text{sector}&A&B&Q&\text{straight}\\ \hline
 (\Delta k,\Delta j)&(1,0)&(-1,2)&(0,1)&(0,2).
 \end{array}
$$

For an exterior sector take the negative of the total interior increment. Balance makes the increments around a vertex sum to zero. They are also consistent around a tile, since its four angle increments sum to $(0,4)$ and each straight subdivision cancels the reversal of a subedge. After cutting out small disks around the vertices, their boundary circles and the tile boundaries generate the cycles of the plane graph. Thus one initial label determines consistent labels everywhere.

Subdivisions leave the label of an entire edge unchanged. Opposite sides read around the parallelogram differ by $(0,2)$, since consecutive corner increments sum to $(0,2)$. Call $k$ the level and $(k,j\bmod2)$ the unoriented axis label. Distinct labels may represent the same geometric direction when $\alpha/\pi$ is rational. We keep them separate.

## 3. Splitting the scales in the absence of alternating vertices

Direct every oblique leg from $A$ to $B$, keeping it whole at intervening T-junctions. At noncorner junctions pair adjacent acute and obtuse angles, skipping any straight sector. Without alternating vertices this is always possible. With two angles of each kind, pair adjacent unlike angles first and then the remaining two. Make the connections without crossings in small vertex disks, separating coincident arrows slightly toward the interiors of their respective tiles so each is used once.

Each nonright sector has axes $(k,s),(k+1,s)$ for some $s\in\{0,1\}$. Paired angles have the same pair of axes, since one raises the level and the other lowers it without changing $s$. Both ends of an oblique leg also have the same pair because the bases have the same axis label. Thus each resulting circuit or open path uses only two nonparallel axes. Restoring the original arrows, zero displacement on a circuit forces the signed lengths on each axis to sum to zero separately.

For a rectangle this accounts for every arrow. For a nonrectangular parallelogram there are also two paths from acute to obtuse corners, both using the two boundary axes. They connect two pairs of adjacent corners and have opposite displacements, so together they again give zero signed length on each axis. Each tile contributes $Ls_t$ exactly once. Dividing by $L$ gives a signed zero sum of the scales. The smaller class has at most $(N-1)/2$ members and the larger at least $(N+1)/2$, proving (1).

## 4. A transverse comparison group

For (2) suppose to the contrary that

$$
 \tau=\delta+d^2,\qquad N\tau<1/2048 .
$$

Then $\alpha>60^\circ$, so balance holds and (1) forces an alternating vertex. Let $U$ be the longest side of the parallelogram and $H$ the corresponding altitude. We have

$$
 H\le U,\qquad UH=\tfrac12 W\sum_t s_t^2\le NW .
$$

Call an axis longitudinal if its unoriented angle with the longest side is less than $\pi/12$, and transverse otherwise.

On each interior supporting line take connected segments of tile edges and cut wherever edges on both sides end simultaneously, stopping at the boundary. Each resulting segment forms a **comparison group**. Each pair of opposite boundary sides gives one further group. Both sides of a group are chains of entire edges. At each interior change of edge the other side has a through edge, so the group has one axis label. Choose a positive direction for each label and sign the edges according to the counterclockwise tile boundaries. Let $X$ be the actual length on either side. Write the signed counts of long bases, short bases, perpendicular legs, and oblique legs as

$$
 r=(p,q,j,l),\qquad m=p+q,\qquad e=p-q .
$$

Always $X\le2U$, and on transverse axes $X\le H/\sin(\pi/12)<4H$. Each chain at unit scale has length in $[X/(1+\delta),X]$, whence

$$
 |ap+bq+j+Ll|\le\delta X,\qquad |j|+|l|\le2X . \tag{5}
$$

Score $A,B,Q$ by $1,-1,0$. The endpoint scores of a long base sum to one, those of a short base to minus one, and those of either leg to zero. Interior joints of a chain are $QQ$ or $AB$, so the excess of long over short bases on each side equals its two endpoint scores combined. Hence $|e|\le4$.

**Transverse odd segment.** For any prescribed direction $P$, some interior group makes an angle with $P$ whose sine is at least $\sin(\alpha/2)$ and has $m,e$ odd with $|e|\le3$.

Call an endpoint mixed if exactly one of its two incident tile angles across the segment is right. This can occur only at a vertex of cyclic type $QQAB$ or at an alternating vertex. The former has two opposite mixed rays and the latter four. Maximize a linear functional with unit gradient perpendicular to $P$ over all alternating vertices. At a maximum the largest gap between rays is $\pi-\alpha$, so some ray has projection at least $\sin(\alpha/2)$ on the gradient. Follow its segment. If the far endpoint is mixed it can only be of type $QQAB$, and we continue straight along the opposite ray. Finiteness gives a final segment with just one mixed endpoint. Boundary junctions have $QQ$ or $AB$, and corners contain only one angle. Thus the four endpoint angles of the final segment include one or three nonright angles. The score formula gives odd $e$ with $|e|\le3$, and $m$ has the same parity.

Take $P$ along the longest side. Since $\alpha>60^\circ$, this gives a transverse group $r_0$ with length $X_0$.

## 5. Rank and elimination on transverse axes

Orient the prototile with successive counterclockwise edge vectors $-b,-L\rho,a,i$. Up to translation a direct copy is given by $z\mapsto s_t i^j\rho^k z$ and a reflected copy by $z\mapsto s_t i^j\rho^k\bar z$, using the propagated labels. Reflection reverses the boundary traversal, so the reflected long base has directed label $(k,j+2)$. Both bases have axis label $(k,j\bmod2)$. The perpendicular leg changes the axis index, and the oblique leg keeps that index and moves up one level for direct copies or down one for reflected copies.

Sum the group rows for each axis label. Modulo two, encode labels by $T^kZ^j$ in $\mathbb F_2[T^{\pm1},Z]/(Z^2-1)$. Let $D,E$ sum the placement monomials of direct and reflected tiles, respectively, and put $P=D+E$. The four columns of axis totals are

$$
 P,\qquad P,\qquad ZP,\qquad TD+T^{-1}E .
$$

At $T=1$, $P,ZP$ are independent since $P(1,1)=1$. If the last column were in their span, evaluation at $(1,1)$ would make the coefficients sum to one. Setting $Z=1$ then gives $(T+1)D(T,1)=(T^{-1}+1)E(T,1)$, hence $TD(T,1)=E(T,1)$, impossible at $T=1$. Thus the axis totals have rank three modulo two and span the hyperplane $p=q$. Adding $r_0$ gives rank four for the actual group rows.

For each row form

$$
 e_0r-er_0=(x,x,u,v),\qquad y=u+v .
$$

Modulo two this operation fixes the hyperplane $p=q$, since $e_0$ is odd. Hence the pairs $(x,y)$ have rank two modulo two. From (5) and $L-1\le d^2/2$,

$$
 |xW+y|\le4\tau(X+X_0),\qquad |y|\le8(X+X_0).
$$

For a transverse first row and any second row,

$$
 W|x_1y_2-x_2y_1|
 \le64\tau(X_1+X_0)(X_2+X_0)
 \le2048\tau HU<W .
$$

The integer determinant vanishes. Since the pairs span a real plane, every transverse group has $x=y=0$. Sum over each transverse label. The two bases of every tile have opposite directions, so the total has $m=0$. From $2x=e_0m-em_0$ and odd $m_0$ we obtain $e=0$, and then $y=0$ gives

$$
 p=q=0,\qquad j+l=0 . \tag{6}
$$

## 6. Rotation across consecutive levels

Let $A_k,B_k$ be the Gaussian integer sums of $i^j$ for direct and reflected placements at level $k$. A tilde weights each summand by its tile scale. Cancellation along the two axes at level $k$, read as real and imaginary components, gives

$$
 (d+i)\widetilde A_k-(d-i)\widetilde B_k
 -L\widetilde A_{k-1}+L\widetilde B_{k+1}=0 . \tag{7}
$$

Indeed the reflected bases contribute $-d$, the perpendicular leg $i$, and the oblique leg $L\rho^{-1}$ before multiplication by the placement phase. Opposite boundary labels cancel. For $T_k=\rho\widetilde A_k+\widetilde B_{k+1}$, (7) says $T_k=\rho^{-1}T_{k-1}$, so finite support gives $T_k=0$. Put

$$
 \varepsilon=\pi/2-\alpha=\arctan d,\qquad
 a_k=i^k A_k,\quad b_k=i^k B_k,\quad z_k=a_k-b_{k+1}.
$$

Then

$$
 \widetilde b_{k+1}=e^{-i\varepsilon}\widetilde a_k . \tag{8}
$$

Reindex the axes by $e^{-ik\varepsilon}i^s$, $s=0,1$, writing $(w)_0,(w)_1$ for real and imaginary parts. The long-base and combined leg totals are

$$
 p=(a_k-b_k)_s,\qquad j+l=\big(i(z_k-z_{k-1})\big)_s . \tag{9}
$$

The latter comes from $i^k[i(A_k+B_k)-A_{k-1}+B_{k+1}]$. Reorienting the axes preserves (6).

Call the boundary between levels $k,k+1$ active if $(a_k,b_{k+1})\ne(0,0)$. Let $n_k$ count direct tiles at $k$ and reflected tiles at $k+1$, so $\sum n_k=N$. By (8),

$$
 |b_{k+1}-e^{-i\varepsilon}a_k|\le\delta n_k .
$$

Every active boundary satisfies $\varepsilon\le2\tau n_k$. Indeed, if $z_k\ne0$, multiply $1\le|z_k|\le(\delta+\varepsilon)n_k$ by $\varepsilon$. Otherwise $|a_k|\ge1$ and $\varepsilon/2\le|1-e^{-i\varepsilon}|\le\delta n_k$.

On any maximal consecutive active interval $u,\ldots,v$, the total rotation across levels $u,\ldots,v+1$ is at most $2\tau N<1/1024$. Choose an axis index $s$ making an angle at least $\pi/4$ with the longest side at the first level. It stays transverse throughout. By (6) and (9),

$$
 (a_k-b_k)_s=0,\qquad (z_k-z_{k-1})_{1-s}=0 .
$$

Since $z_{u-1}=0$, we have $(z_k)_{1-s}=0$ throughout. Also $b_u=b_{v+2}=0$, so

$$
 \sum_{k=u}^{v+1}(a_k-b_k)_{1-s}
 =\sum_{k=u}^{v+1}(b_{k+1}-b_k)_{1-s}=0 .
$$

These level intervals are disjoint and all other levels have $a_k=b_k=0$. Hence $\sum_k(a_k-b_k)=0$. Every tile contributes one of $\pm1,\pm i$, so reduction modulo $1+i$ makes $N$ even, a contradiction. This proves (2), and (3) follows from $R-1\ge2\delta$.

## 7. Fixed Pythagorean ratios

Now $d=D_*/H_*$ and $L=C_*/H_*$. At the two exceptional angles either $L$ or $d$ is irrational, so balance holds. By (1) it suffices to consider an alternating vertex and $\delta<1/4$, giving $UH\le NW$. The transverse odd segment argument supplies a group $r_0$ with odd $m_0$ relative to the longest side. The rank-four argument used only balance, odd $N$, and this group. Write

$$
 B_r=ed+2j+2lL,\qquad |mW+B_r|\le2\delta X .
$$

Some row has $m_0B_r-mB_{r_0}\ne0$, since otherwise all rows would satisfy one nontrivial real linear equation. As $B_r\in H_*^{-1}\mathbb Z$,

$$
 1/H_*\le2\delta\big(|m_0|X+|m|X_0\big).
$$

Each chain has total unit-scale base length at most $X$, so $|ap+bq|\le X$ and $|m|W\le2X+4d$. Moreover,

$$
 X_0\le H/\sin(\alpha/2)\le2LH,\qquad
 XX_0\le4LNW,\qquad X+X_0\le4U .
$$

Every tile contains a scaled right triangle with legs $a,1$, of minimum width at least $a/\sqrt{1+a^2}\ge d/L$. Hence $H\ge d/L$ and $dU\le LNW$. Combining the bounds,

$$
 |m_0|X+|m|X_0\le\frac{4XX_0+4d(X+X_0)}{W}\le32LN .
$$

Since $LH_*=C_*$ and $R-1\ge2\delta$, this proves (4). $\square$

The rank calculation concerns signed edge counts in comparison groups. No full-rank assumption on the angle equations is needed, so rank-deficient angle systems are included whenever the stated hypotheses hold. For tilings with alternating vertices, (2) alone leaves open a uniform inverse-linear bound when the normalized base difference is large compared with $N^{-1/2}$. The constant in (4) depends on the integer hypotenuse.
