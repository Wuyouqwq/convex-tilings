# 5. The quadrilateral with angles 45°, 90°, 135°, 90°

[Contents](README.md) · [Previous — Triangles](03-triangles.md) · [Next — Sixteen directions](05-sixteen-directions.md)

Write $r=\sqrt2$. Up to similarity the tile is

$$
P_h=\left((0,0),((h+1)/2,(h+1)/2),(1,h),(0,h)\right),\qquad
1<h\le1+r.
$$

Exchanging the two right corners replaces $h$ by $(h+1)/(h-1)$, giving this range. Denote the acute, right and obtuse corners by $A,B,C$ respectively. Consecutive lengths and area are

$$
a=(h+1)/r,\quad b=(h-1)/r,\quad 1,\quad h,\qquad
f=(h^2+2h-1)/4=(a^2-1)/2.
$$

Call the edges at $A$ low and those at $C$ high. At a right corner the pairs are $(a,b),(h,1)$. Each tile uses all four axes. Suppose the scales lie in $[1,t]$, with $t^2\le1+4/(N-1)^2$, and put $\delta=t-1$. We derive a contradiction.

## 5.1. Endpoint rules

Count angles in units of $\pi/4$. A chain of whole edges containing $U$ low and $V$ high edges, with end angles $\alpha,\beta$, satisfies

$$
3U+5V\le4(U+V-1)+\alpha+\beta.
$$

Hence $V\le U+2$, and $V\le U$ if both end angles are at most right. In particular a nonempty chain in the latter situation contains a low edge.

For $h>t$, call an end of an interior high edge small if the immediate opposite tile has a true angle there at most right. An edge passing straight through the end does not count.

* Both ends cannot be small. The opposite chain would contain a low edge of length at least $h$ on a segment of length at most $t$. Likewise two high edges extending oppositely from a common right corner on the same side, with small outer ends, have total length at least $h$. The opposite chain may pass through the common point.
* At an interior $C$ at least one incident high edge is small there. Without a through edge the two neighbors are distinct and together use at most $225^\circ$. With a through edge only one acute angle remains. At a wall $C$, the inward high edge is small there. Thus if a high edge is small at $B$, its other endpoint is internal and the companion high edge is small at $C$.
* If the opposite side passes straight through the $B$ end of a low edge, the companion high edge is small there by the remaining right angle. The same holds for an inward high edge starting at a wall $B$. In particular a low edge with its companion small at $C$ cannot be passed through at $B$.

If a low edge of length $L$ lies on a wall and its $B$ lies inside that wall, the perpendicular high edge of length $g$ is small at $B$. Its $C$ is interior, since the other right angle is at height $(L+g)/2>g$. The inward low edge therefore faces a complete chain, by the last two rules.

## 5.2. The oblique frame

The acute frame corner is $45^\circ$ and is occupied by one $A$. Both low edges follow walls. If $h>t$, the two high edges are small at their wall ends. Neither $B$ can reach a $135^\circ$ frame corner with its companion high edge along the next wall since that turn would have to be right. The remaining $45^\circ$ there also makes the inward edge small. The rules at $C$ contradict two small wall ends. Thus $h\le t$.

Temporarily replace $a,b,1,h$ by $r,0,1,1$. On either side of a comparison of length $X$ the formal sum is $x=p+qr$ with $p,q\ge0$ integral. Nonzero formal edges grow by a factor at most $t^2$, and each zero edge by at most $t(t-1)/r$. There are at most $U+2\le x+2$ high edges. Thus with $c=t/(r(t+1))$,

$$
0\le X-x\le(R-1)((1+c)x+2c).
$$

At least three axes have a discrepancy. Indeed if $n_j$ counts tiles with $b$ on axis $j$ modulo four, the numbers of $r$ and unit formal lengths on axis $k$ are $n_{k+2}$ and $n_{k-1}+n_{k+1}$. An odd total gives one or three odd $n_j$, forcing discrepancies on at least three axes. For two distinct formal sums $x<y$ on such a comparison the quadratic norm gives

$$
1/(2X)\le y-x\le(R-1)((1+c)x+2c).
$$

At least two discrepant axes are not parallel to the longest wall. Their comparison lengths are bounded by the shorter wall by projecting normal to the longest. Thus

$$
X^2\le rNt^2(t^2+2t-1)/4.
$$

For $N\ge13$ this is below $4N/5$ and $c<3/8$. We obtain $1\le8(11N/10+3\sqrt N/4)/(N-1)^2<1$. For $N=7,9,11$ the respective length bounds are $2r,3,3$, strictly. Below three the formal values are $0,1,r,2,1+r,2r$ so a discrepancy is at least $r-1$. At seven $x\le2$ gives at most $7/18$. At nine and eleven $x<5/2$ gives at most $(55/16+3/4)/16$. Both are too small.

At five $X<1+r$. On at least one of these two axes there are at most two $b$ edges. The smaller sum $x=0,1,r$ then gives actual length at most $2tb,t(h+2b),t(a+2b)$, respectively. These are strictly below $1,a,2$ for $1<h\le t\le\sqrt5/2$, by substitution at the upper endpoints. The opposite side needs at least those lengths. Three tiles with no parallel sides are excluded in [Part 8](07-equality.md).

## 5.3. Rectangles with at most seven tiles

A frame corner is single ($B$) or double ($AA$). At three tiles there must be one double corner, as each single corner needs a different tile and each double needs two acute angles. Its two tiles occupy both adjacent corners singly. Their high edges on the other walls end at two $C$ requiring two further $A$, impossible.

At five and seven we use only $t\le\sqrt5/2$ and $2h>ta$, $2a>t(1+a)$, $a>t$, $h>tb$. Each tile has one horizontal and one vertical edge, adjacent. A tile with both on the walls occupies a single corner. Let $d$ count double corners. There are $4-d+j$ high wall edges, $j\ge0$, each using a $CA$ joint. At most three acute angles remain after these and the doubles. Other wall joints are $BB$ and permutations of $AAB$. Let $p,q$ count the latter with middle angle $B,A$, respectively. Counting acute angles and then wall incidences gives

$$
d+j+2p+2q\le N-4,\quad
I=N-4-d-2j-2p-q,\quad \#BB=d+j+p .
$$

Here $I$ counts tiles with no wall edge. Indeed $2d+j+2p+q$ tiles touch only along a low edge and $j$ only along a high edge. Their perpendicular inward edges pair at $BB$ except for $q$ edges. Unequal paired high edges consume an additional interior $A$ at the short $C$, distinct for each pair. A wall with only $CA$ joints has a high and a low edge between singles, one low edge between unlike corners, and cannot join doubles, since every edge has a $B$ end.

**Five.** The counts force $j=p=q=0$. With $d=0$ a lone interior tile has no partner for its frame-parallel edges. Thus $d=1,I=0$, and the two high edges at the unique $BB$ coincide. Its wall adjoins the double, since otherwise the opposite wall is one low edge against at least two. Place the double at the origin on this bottom wall. In order the wall has low lengths $L,M$ and a high edge of the bottom right corner tile. The common perpendicular has length $g<\min(L,M)$. At $(L,g)$ the two obtuse angles need a right angle. The inward diagonals from the origin and $(L+M,0)$ each carry two remaining right angles and miss this point, so the top right tile supplies it. The other right corners of the low-edge tiles are at heights $(L+g)/2,(M+g)/2$, both below the crossing of the diagonals. Only right angles remain and each requires a partner. Thus the second coincides with the inner right corner of the bottom right tile. The matched low and high edge force the low type $h$ with $h\le t$. The second wall edge is $a$ with companion $b$. Since $tb<1$ the first is also $a$, contradicting $2a>t(1+a)$.

**Seven.** Now $t\le\sqrt{10}/3<1.055$. The count leaves the following possibilities.

| $(j,p,q)$ | $d$ | $I$ | $\#BB$ |
|---|---|---|---|
| 000 | 0,1,2,3 | $3-d$ | $d$ |
| 100 | 0,1 | $1-d$ | $1+d$ |
| 010 | 0,1 | $1-d$ | $1+d$ |
| 001 | 0,1 | $2-d$ | $d$ |

In these checks an unmatched length must be filled by the remaining whole edges on that axis. This uses the complete count of unused edges.

* For 000 and $d=0$, the three interior tiles need at least two pairs of contacts on each frame axis, exceeding three pairs. For $d=1$ the two interior tiles match on the axis parallel to the $BB$ wall and cannot touch again. They fill the difference of the two unequal high edges, starting with $A$ at the short $C$. Length below $t$ forces $h,b$, whose perpendicular partners $1,a$ cannot match. For $d=2$ the sole interior tile needs differences on both axes, costing two interior acute angles with only one left. For $d=3$ the single corner tile reaches a double along its low edge against at least two lows on the opposite wall.
* For 100 or 010 at $d=0$, one interior tile lacks a partner parallel to the $BB$ wall. For 010 at $d=1$ every tile has a low wall edge and no interior $A$ remains. The middle $B$ at the triple joint lies on the opposite wall from its low edge since its height is $(L+g)/2$ with foot interior to that edge. Type $a$ gives wall distance at most $th/r<h$ although each wall contains a low edge. Type $h$ leaves the other high edge $b$ against a longer low, requiring an interior $A$.
* For 001 at $d=1$, no interior $A$ remains, so the $BB$ high edges match. One edge from the triple joint cannot match both axes of the interior tile. For $d=0$ the middle $A$ belongs to an interior tile. Between perpendicular high $g$ and low $L$ the second interior tile fills the difference. If $g>L$ this forces $h,b$ and incompatible perpendicular partners. If $g<L$ the second tile starts at the short $C$ with $A$. The two interior low edges end together at right angles whose perpendicular partners extend oppositely.
* For 100 at $d=1$ there is no interior tile. One $BB$ has a low and a high inward edge, the other two highs. A short high in the former pair would need the latter difference and cost two interior acute angles with one available. Hence the former pair has types $1,h$ with $h\le t$. On the same wall the two joints force $3h+1\le t(1+a)$. On adjacent walls $2h(h+1)\le7t^2 f$ would give $h^2-34h+35\le0$, impossible. On opposite horizontal walls the wall with $h,1$ needs another low, giving width at least $2h+1$ and height at most $7t^2 f/(2h+1)<r$. The vertical walls are therefore $h$ and $h,b$. The three corner tiles supply two $1$ and one $a$ on horizontal walls. According as the double is on the wall with two lows or with $h,1$, comparison gives $h+2+a\le t(2a+1)$ or $2h+2\le t(h+1+a)$. Both fail for $1<h<1.055$, $r<a<1.454$.

## 5.4. Three parameter intervals

Take a least odd rectangular counterexample. Now $N\ge9$, $t\le\sqrt{17}/4<1.031$, $\delta<2/(N-1)^2$. A rectangular strip of six tiles extending across a whole wall is impossible, since removing it leaves a smaller odd rectangle with no greater ratio.

At a single corner follow its high edge to a wall $C$ and the next tile's $A$. Call this wall short if the next low reaches the next corner. That corner is single. A cycle of four short walls would give $F\le t^2(1+h)^2$, so $N\le8t^2<9$. Indeed the nominal same-type lengths are $1+h,a+b\le1+h$, and the mixed transitions $1+a,b+h$ occur equally often with product $(2+2r)f\le(1+h)^2$. Thus if there is a single corner one leads to a nonshort wall.

Write $X\sim2$ for $2/t\le X\le2t$. We claim

$$
h\le t(1+b)\quad\text{or}\quad h\sim2\quad\text{or}\quad a\sim2. \tag{1}
$$

Suppose $h>t(1+b)$. Then $b>\delta/(r-t)\ge(1+r)\delta\ge a\delta$ and $ta<\min(1+h,2h)$. A complete chain facing a low edge and starting with a high has at most one low. Without a low it must consist of two $1$ edges by the chain count and $h>t(1+b)$. With a low it can only be $h$ and some $b$ against $a$, by $b>a\delta$. In particular when $ta<2$ **no such chain starts with type $1$**.

At a double corner with neither neighboring wall a single edge, the inward lows on the bisector cannot be passed through at their far ends by the endpoint rules. Hence they coincide. Their high partners together have small outer ends and length at least $h$, forcing two $1$ edges. The inward lows have type $h$ at equal scale and both wall edges are $a$. The opposite chain contains exactly one low and at most one high, necessarily $b$ if present, since $2h>2t$ and $h+1>2t$. If $ta\ge2$ then $h\ge2r/t-1>1.74$ and $h+b>\max(ta,2t)$. A nonshort single wall or, when all corners are double, this joined pair now forces a low compared with two $1$ edges. This gives (1).

It remains to exclude $ta<2$.

**A single corner.** At a nonshort wall the next tile has inward low $OT$ of type $a$, from wall $A$ to right $T$. It faces $h$ and some $b$, starting with the corner tile's $b$ from its wall $C$ at $O$ to right $J$. Take $OT$ to the right with the chain above. The corner tile's $JE$ is vertical of type $a$ ending on the neighboring wall. If the $h$ immediately following $J$ starts at a right angle, its $1$ starts a complete chain along $JE$, forbidden. A second $b$ can only run from right to obtuse and then meet $A$. Thus the $h$ of tile $K$ starts at $A$ and ends at a right angle $S$.

The companion $b$ of $K$'s other low $a$ is small at $C$. To see this, its $1$ is diagonal and interior. If $S$ precedes $T$ this $1$ is small at $S$. If $S=T$, it joins the host's $b$, already small at its far end. An opposite true vertex must give $C$ against the host and $A$ against $K$. If there is a through edge, the two outer ends cannot both be small by $t(1+b)<h$. In every case the $1$ is not small at its far end, proving the assertion.

With two preceding $b$ edges the second $C$ meets $K$'s $A$ on a through edge. Then $K$'s $a$ faces a complete chain starting with the second tile's $1$, forbidden. With only one preceding $b$, another $A$ fills the gap at $J$ between the corner tile's $B$ and $K$'s $A$. Its tile $K'$ has a low along $JE$ and one on the same ray as $K$'s $a$. The first must stop at or before the wall, making its high partner small at the right end. This high is diagonal and interior. Therefore the other high is small at $C$. Neither common-ray low can be passed through at its end, so they coincide. Their high partners have small outer ends but combined length at most $t(1+b)<h$.

**All corners double.** Across the joined pair of $1$ edges there must be a low and a $b$. The outer ends are small, so the $b$ has right end outside and $C$ at its joint with the low's $A$. On the low's tile $K$ let its right end be $P$ and the other right end $Q$. The other low starts against the $1$ of the $b$ tile. Hence it must be passed through at $Q$. Thus $QC$ is small at $Q$ and $PC$ small at $C$.

Place the double at the origin with the wall nearest $P$ horizontal. For double scale $s$, tile scale $k$, low types $X,Y$ at $P,Q$ and high partners $x,y$, the positions are

$$
P=(sa,sb),\quad A=P+kX(-1,1)/r,\quad Q=A+(kY,0),\quad
C=P+kx(1,1)/r,\quad Q=C+(0,ky).
$$

At $P$ the perpendicular $b$ from the wall is small at its wall end. Besides the existing obtuse and right angles the remaining $135^\circ$ therefore forms one $C$ of a tile $J$. Its high toward the wall must be $b$ and reach the wall since $bt<1$ and two $b$ lengths differ by less than the shortest edge. Its other high $1$ runs along $PC$ and cannot pass $C$. Hence $PC$ is also $1$ and matches exactly since $\delta<b$. Thus $X=h$, $QC$ is $b$. At $C$, $QC$ is not small, so the gap after the obtuse and right angles is a single obtuse angle. Its high toward $Q$ cannot pass the through edge there, hence is $b$. Its other high $1$ starts a complete chain along $J$'s low to the wall, the forbidden situation. This proves (1).

## 5.5. The two intervals near two for 9 through 19 tiles

If $h\sim2$ or $a\sim2$, then

$$
1.74<h<2.062,\quad 2b>t,\quad bt<1,\quad
h>t(1+b),\quad h+b>\max(ta,2t),\quad h\delta<b.
$$

We shall mark one outgoing wall per corner. Actual lengths are used when scales are displayed.

At a single corner leading to a nonshort wall the next tile $H$ has its inward low $X$ facing two $1$ edges. The corner tile $G$ has wall types $b,a$. Let $Y$ be the wall low of $H$ and $x,y$ the high partners of $X,Y$. Set the scale of $G$ to one and its $C$ at the origin, with the wall to the right and frame above. Its corner, other right and acute vertices are $(-b,0),J=(1/r,1/r),E=(-b,a)$. The second $1$ starts at $J$ with the right angle of $K$. Both $h$ edges run from $J$ toward $E$. Neither can cross the wall and their difference is below a shortest edge, so they coincide. Thus $K$ has unit scale too and $G,K$ supply two acute angles at $E$. At scale $k$ for $H$ we have $kX=2$. The inward right of $H$ is $P=(r,r)$, the obtuse of $K$, whose other right is $(r,a)$.

The obtuse corner of $H$ is $Z=(kY,ky)$ and its wall right is $D=(kY,0)$. The edges $PZ,DZ$ are small at $Z,D$ respectively. At $P$ the remaining $135^\circ$ must form a single obtuse angle of $L$ since $PZ$ cannot be small at $P$. The facing high cannot pass $Z$ or stop short by a whole edge, since high lengths differ by at most $t-b<b$ in the global normalization. Thus it matches exactly. At $Z$ the remaining gap beside the obtuse and right corners is again one obtuse angle of $M$, since $DZ$ is not small there. Its high matches to $D$. Consequently $L,M$ have scale $k$, and the outgoing wall starts with

$$
b,\quad kY,\quad kY. \tag{2}
$$

At the inner end of the common perpendicular from $D$, the remaining right angle has its **high** edge toward the original corner. The other high of $L$ runs vertically up from $P$ with length $ky$. There is no short wall. Otherwise the last short wall before a nonshort one would put an obtuse angle against $G$'s acute angle at $E$, already occupied by two acute angles.

At a double with neither neighboring wall a single edge, the joined two $1$ edges face exactly one low. Mark the wall on its right-angle end as outgoing. There, as in the all-double argument, the remaining $135^\circ$ is one obtuse angle and its perpendicular $b$ matches to the wall. The outgoing wall starts with

$$
sa,\quad sa. \tag{3}
$$

At the inner end of the common perpendicular the remaining right angle has its **low** edge toward the corner. At the other wall the first $sa$ instead has its perpendicular high ending against the acute angle of the tile facing the joined pair.

Two arrangements force a removable strip.

1. A one-edge wall necessarily joins a single and a double and is $G$'s $a$. Then $E$ is a corner and $(r,a)$ lies on the opposite wall. The vertical high of $L$ from $P$ must match $K$'s $b$ to that wall. Hence $y=b,k=1,X=h=2$. In units of $b=1/r$, translating the single corner to zero, the five forced tiles and the sixth are as follows, in acute, right, obtuse, right order.

| Tile | $A$ | $B$ | $C$ | $B'$ |
|---|---|---|---|---|
| $G$ | $(0,3)$ | $(0,0)$ | $(1,0)$ | $(2,1)$ |
| $H$ | $(1,0)$ | $(4,0)$ | $(4,1)$ | $(3,2)$ |
| $K$ | $(0,3)$ | $(3,3)$ | $(3,2)$ | $(2,1)$ |
| $L$ | $(6,3)$ | $(3,3)$ | $(3,2)$ | $(4,1)$ |
| $M$ | $(7,0)$ | $(4,0)$ | $(4,1)$ | $(5,2)$ |
| $J$ | $(7,0)$ | $(7,3)$ | $(6,3)$ | $(5,2)$ |

At $(5,2)$ the right corner of $M$ lies inside a low edge of $L$. The remaining right sector and the wall end $(6,3)$ require a complete opposite chain on this segment of actual length one. It fits only one type $1$ edge. Its companion $h$ must reach $(7,0)$, forcing $J$.

2. If two outgoing chains on a wall share their joint of right angles, the common perpendicular ends at two obtuse angles and one right. Its low and high distinguish the two sides in (2) and (3), so one corner is single and one double. In the single notation $M$ is a double-corner tile, $Y=a,X=h$. The low $kX$ of $L$ from $Z$ matches two $1$ edges of scale $k$, so $X=2,k=1$. The other double-corner tile is $J$ in the same table.

All six tiles lie in a $7b$ by $3b$ rectangle and have total area $6f=21b^2$. In the first situation the height spans a wall, in the second the width does. This contradicts minimality.

Each marked end thus accounts for at least $2a$ of wall, since $b+2h\ge2a$, and each unmarked end for at least $a$. These allocations cannot overlap. Overlapping wall edges must coincide. Two outgoing chains sharing a low would share its unique right endpoint, already excluded. Their initial highs cannot coincide. Two unmarked ends would give a single-edge wall. A marked and an unmarked end sharing the last low would require a double at the latter end, with an acute angle at the end of its perpendicular where the outgoing pattern already has two obtuse angles and a right angle.

A wall with $j$ marked ends has length at least $(2+j)a$. Either all have one or one has two, giving $F\ge8a^2$. Since $a\le(2t+1)/r<2.17$,

$$
N\ge\frac{16a^2}{t^2(a^2-1)}
>\frac{16(2.17)^2}{(17/16)((2.17)^2-1)}>19 .
$$

## 5.6. A short comparison with an odd coefficient

For a comparison write $v=(A,B,O,H)$ for signed counts of $a,b,1,h$ and $\mathcal L=(a,b,1,h)^{\mathsf T}$. These capital letters now denote integers. In each range write $g v\mathcal L(h_0)=P+rQ$ according to the table.

| Range | $h_0$ | $g$ | $P$ | $Q$ |
|---|---|---|---|---|
| $h\le t(1+b)$ | $1$ | $1$ | $O+H$ | $A$ |
| $h\sim2$ | $2$ | $r$ | $3A+B$ | $O+2H$ |
| $a\sim2$ | $2r-1$ | $1$ | $2A+2B+O-H$ | $2H-B$ |

Modulo two $P$ counts a pair of perpendicular edge types. On each perpendicular pair of axes the totals of this count agree, and selecting one axis from each pair gives total $N$. Hence two perpendicular comparisons have $P$ odd. Choose the shorter, switching signs as needed. Part 2 gives

$$
P\text{ odd},\quad Q\ge0,\quad X\le\sqrt F\le t\sqrt{Nf}.
$$

The nominal sums on the two sides lie in $[X/t,X]$. By affinity in $h$, for $|h-h_0|\le c\delta$,

$$
\sigma=(A+B)/r+H,\qquad |P+rQ|\le g\delta(X+c|\sigma|). \tag{4}
$$

**Near one, $9\le N\le19$.** Here $h-1\le\delta/(1-t/r)$. The following are strict upper bounds. Use the least count for $t,h$ and the largest for $X$, retaining $\sqrt{17}/4$ before rounding for nine.

| $N$ | $t$ | $h$ | $X$ | Error in (4) |
|---|---:|---:|---:|---:|
| 9 | 1.031 | 1.114 | 2.44 | .63 |
| 11,13,15 | 1.020 | 1.072 | 3 | .408 |
| 17,19 | 1.008 | 1.028 | 3.2 | .21 |

Use $|\sigma|\le k+(k+2)/r$ from the chain counts with $k=2,2,3$, and $Q\le X/r$. In the second and third rows $Q=1$ misses any odd integer by at least $r-1>.408$. Only $(P,Q)=(-3,2)$ remains, requiring three $1,h$ on one side. This contradicts $X<3$ in the second row. In the third the positive side has two $a$ and no room for another low or a $1$, giving length at most $t(2a+4b)<3$. In the first row only $(-1,1)$ remains. There $X<a+1$ by $X/(a+1)\le t\sqrt{9(a-1)/(2(a+1))}$. Hence the positive side has one $a$ and no $1,h$. The negative side has one $1,h$ and at most three $b$, of length at most $t(h+3b)<r\le a$.

**All three intervals, $N\ge21$.** Write $D=d\sqrt N$. The table gives $h\ge l$, $X\le D$, $|h-h_0|\le c\delta$ and $Q\le M$ by $t<1.005$ and $V\le U+2$.

| $h_0$ | $l$ | $d$ | $c$ | $M$ |
|---|---:|---:|---:|---|
| $1$ | 1 | .724 | 3.46 | $D/r$ |
| $2$ | 1.99 | 1.34 | 2 | $2D/l$ |
| $2r-1$ | 1.81 | 1.24 | 2.829 | $3D/l+2$ |

For $k=\lfloor D/l\rfloor$, $|A|,|H|\le k$, $|O|,|B|\le k+2$ and

$$
|A+B|\le(rD+2)/l,\qquad
|\sigma|\le S=\frac{(1+1/r)D+r}{l+(l-1)/r}.
$$

Indeed on either side with counts $(i,j,o,u)$ the nominal length $L$ evaluated at $l$ is at most $D$ and $j\le i+u+2$. Now $l(i+j)=rL+j-i-r(o+lu)\le rD+2$ and

$$
(l+(l-1)/r)((i+j)/r+u)\le(1+1/r)L+(j-i-u)/r.
$$

Set $E=2g(D+cS)/(N-1)^2$ and $T=E(E+2rM)$. Then $|P+rQ|<E$ and $1\le|P^2-2Q^2|<T$. Both bounds decrease since $D,S,M$ are affine in $\sqrt N$ with nonnegative coefficients. Substitution using $1.41421356<r<1.41421357$ gives

| $h_0$ | $E(21)$ below | Cutoff | $E(27)$ below |
|---|---:|---|---:|
| $1$ | .140 | $T(21)<.95$ | |
| $2$ | .107 | $T(59)<.61$ | .0706 |
| $2r-1$ | .095 | $T(59)<.92$ | .063 |

For the last two rows only $21\le N\le57$, $Q\le17$ remain. Now $|12P+17Q|<12(.107)+17(17-12r)<2$. Reducing modulo 24 and using odd $P$ and $17^{-1}\equiv17$ leaves $Q\equiv5,12,19$, hence $(-7,5)$ and $(-17,12)$.

For $(-7,5)$, $5r-7>.071$ restricts $N$ to $21,23,25$ and $k\le3$. Keep the chain bounds on each side separately.

* At $h_0=2$, $3A+B=-7$, $O=5-2H$, so $A=-1,-2,-3$ and $0\le H\le3$. For $A=-1$ the four negative highs need two lows, giving $a+4b+h>6.70\ge D$. For $A=-2$, $H=0$ would need five positive highs and three lows, so $|\sigma|=|H-3/r|<1.13$. For $A=-3$, $H=3$ requires $3h+2b>D$, leaving $|\sigma|=|H-1/r|<1.30$. Now (4) gives error below $r(.005)(6.70+2\cdot1.30)<.066$.
* At $h_0=2r-1$, $B=2H-5$, $O=3-2A-3H$, $0\le H\le3$. Zero requires $3h+5b>6.20\ge D$, and $H=3$ requires $A\le-1$. From $\sigma=H+(H-7-O)/(2r)$ and $|O|\le5$ obtain $|\sigma|\le3$. The error is below $2(1.24\sqrt{21}+2.829\cdot3)/20^2<.0709$.

For $(-17,12)$, $M(57)<12$ in the middle row. In the last $2H-B=12$ requires $k\ge4$, while $k(33)=3$ and $E(45)<.028<17-12r$. Thus $35\le N\le43$, $k=4$, $|A+B|\le7$, $3\le H\le4$, $A+H\le4$ by the low count. Hence $3-7/r\le\sigma=H+(A+2H-12)/r\le4-4/r$, so $|\sigma|<2$. The final error is below $2(1.24\sqrt{35}+2.829\cdot2)/34^2<.023<17-12r$. This exhausts (1) including the proposed equality.
