# Excluding pentagons from oblique parallelograms

[Contents](README.md) · [The rectangle case](pentagons.md) · [Oblique frames](oblique-frames.md)

**Theorem P.** No nonrectangular parallelogram admits a finite tiling by congruent convex pentagons with five genuine vertices.

Reflections, T-junctions, partial edge contacts and several tiles at one frame corner are allowed. The count can be even or odd. Together with [Theorem C](pentagons.md), this excludes pentagons from all parallelograms.

We pair the frame corners before counting angles. The assumption that the frame is oblique removes a continuous family and most of the possible cyclic orders at the exceptional angles. The remaining arguments use a lowest vertex, two projections of the edge vectors, and cancellation along subdivided edges.

## 1. Counting angles with the frame corners paired

Use a straight angle as unit. Every angle is strictly between zero and one. Label the five positions of the prototile separately, even at equal angles. Each position occurs $N$ times, where $N$ is the number of tiles. Words such as $xQQ$ denote multisets of positions unless a cyclic order is specified.

At a vertex inside the frame count the genuine angles. If a whole edge passes through the point, it occupies a half-disk and the genuine angles on the other side form a group of sum one. Otherwise the group has sum two. A point in the interior of a wall gives a group of sum one. Pair the four frame corners into two adjacent pairs. In each pair all the tile angles together form one group of sum one. This last grouping is only for counting. The two corners are distinct points.

For a group with $b$ genuine angles and angle sum $m$ we have

$$
m\in\{1,2\},\qquad b\ge m+1,\qquad
\sum b=5N,\qquad \sum m=3N .
$$

Call a full turn with three genuine angles a *triple*, and let $J$ count the triples. Since $\sum(2m-b)=N$ and only triples contribute positively,

$$
J\ge N. \tag{1}
$$

A straight-angle group with at least three angles forces $J>N$. If $J=N$, all straight-angle groups have exactly two angles, so every frame corner is occupied by a single tile angle. When $J>N$, some triple avoids any prescribed position. The same is true when $J=N$ if that position occurs on the boundary.

### Two nonobtuse positions on the boundary

An edge in a wall has no other tile vertex in its relative interior, since its own tile fills the interior half-disk there. If $M$ whole edges cover the walls there are $M-4$ ordinary boundary vertices, hence $M-2$ boundary groups including the paired corners.

If a wall edge has two nonobtuse ends, we have two different nonobtuse positions on the boundary. Otherwise every wall edge has an obtuse end. Each boundary group allows at most one obtuse angle. An obtuse angle can count for two edge ends only if it occupies a frame corner alone, which happens at most twice. Thus there are at most $(M-2)+2=M$ obtuse ends. Equality holds throughout. In particular a lone obtuse corner has two nonobtuse neighbors on its tile, both on the boundary. This again gives two different nonobtuse positions.

If there are just two nonobtuse positions and one is right, they must be adjacent on the tile. Indeed the second case above puts an obtuse angle in every boundary group, leaving no room for the right angle that must occur there.

We will also use the following consequence of the five-cycle of positions. A tile occupying a frame corner alone brings both its neighboring positions to the boundary. If only three positions can occur there, at most one of them has both neighbors among the three. If only two positions can occur there, no tile can occupy a frame corner alone.

### An acute angle missing from the triples

Suppose an acute position $u$ is absent from every triple. Then

$$
u=2/5\qquad\text{or}\qquad 3u+v=2
\quad\text{for some tile angle }v. \tag{2}
$$

Indeed, if neither holds, the multiplicity of $u$ in each group is at most $2b-3m$. For straight angles only $b=2$ needs checking, and $2u<1$. For full turns use absence from triples when $b=3$. Exceeding the bound at $b=4,5$ gives exactly the exceptions in (2), and $b\ge6$ is immediate. The bound sums to $N$, so equality must hold in every group. All straight-angle groups then consist of $u$ and an obtuse supplement, or three copies of $u$. This leaves only one nonobtuse position on the boundary, a contradiction. In particular every position of value at most $1/3$ occurs in a triple.

Each triple uses at least two obtuse angles. If there are at most two obtuse positions, (1) forces exactly two, both used up in the triples, with $J=N$. All straight-angle groups would consist of two right angles, forcing a rectangle. Thus there are exactly three obtuse and two nonobtuse positions. Both nonobtuse positions occur on the boundary. They cannot both be right since the frame has an acute angle.

## 2. The angle reduction

We show that only the following four lists need checking. Their entries give angle values, with the cyclic order still to be determined.

| Case | Values in straight angles |
| --- | --- |
| B | $1/3,1/3,2/3,u,v$ with $u,v>2/3$ and $u+v=5/3$ |
| 6 | $(2,3,4,4,5)/6$ |
| 8 | $(2,4,5,6,7)/8$ |
| 12 | $(2,6,8,9,11)/12$ |

### No two distinct positions are supplementary

Write $x\le y\le1/2$ for the two nonobtuse positions. If $x>1/4$, an obtuse angle cannot enter a straight-angle group. It would need at least two other angles and their sum would exceed $1/2$. Thus only $x,y$ occur on the boundary. Each pair of frame corners contains at most three angles, so at least one corner is singly occupied, impossible with only two available positions. Hence $x\le1/4$.

The boundary group using $x$ has at least three angles, giving $J>N$. Every triple repeats an obtuse position, since three distinct positions would leave a supplementary pair. All three obtuse positions must occur repeated, because two positions alone cannot supply $2J>2N$ occurrences. Write them as

$$
P=1-p,\quad Q=1-r,\quad R=1-s,\qquad p+r+s=x+y .
$$

Each of $2p,2r,2s$ is a tile angle. By (2) the position $x$ participates in a triple, say $xPP$, so $p=x/2$.

One of $2r,2s$ must equal $y$. Otherwise neither can equal $x$, since two equal obtuse positions of value $1-x/2$ together with $x$ would leave a supplementary pair. If both $2r,2s$ belong to $\{Q,R\}$ the four choices give $r=s=1/3$. If $2r=P$ after exchange, then $r\ge7/16$ and $s$ equals $r,1/3$ or $(1-r)/2$, giving $r+s>2/3$. Both alternatives contradict $r+s=x/2+y\le5/8$.

Take $r=y/2$, so $s=(x+y)/2$. Equality $x=y$ would give $x+R=1$. Since $x<y$, the angle $2s=x+y$ must be $P,Q$ or $R$. The first requires $3x+2y=2$, impossible. The second requires $2x+3y=2$, forcing $x=1/4,y=1/2$ and $x+Q=1$. Hence $x+y=2/3$ and $1/6\le x\le1/4$. All three supplements are smaller than $y$. A boundary group containing $y$ therefore has one or two copies of $y$ and respectively

$$
1+\frac1{3x}\quad\text{or}\quad 2-\frac1{3x}
$$

copies of $x$. Integrality forces $x=1/6$, giving case 12.

### A supplementary pair

Now write the angles as

$$
x,z,P=1-x,Q=1-r,R=1-s,\qquad
0<x<1/2,\quad 0<r\le s,\quad r+s=z\le1/2. \tag{3}
$$

No straight-angle group containing $z$ can use $Q$ or $R$.

**Equal small angles.** If $x=z>1/3$, straight-angle groups consist of $P$ and a small angle. The same holds for $x=z<1/3$. Indeed all three obtuse angles then exceed $2/3$, so a group of sum $m$ contains at most $m$ obtuse angles. Their global number is $3N=\sum m$, forcing equality everywhere, and the supplements of $Q,R$ are too small to fill. In either case the boundary uses just three positions and all frame corners are singly occupied. They would all have the same angle, contrary to obliqueness. Thus $x=z=1/3$, case B.

**The range $x<z<1/2$.** The boundary group containing $z$ uses only small angles, at least three. Hence $x<1/3$ and $J>N$. A triple containing $x$ must be $xQQ$, since the other pairs of supplements sum to more than $x$. Thus $r=x/2$, $s=z-x/2$.

A triple avoiding $Q$ must be $PPz$ or $RRR$. Indeed with two obtuse angles the required small angles for $PP,PR,RR$ are $2x,z+x/2,2z-x$. Among three obtuse angles $PPP,PPR,PRR$ would require $x=1/3$, $z=1-3x/2>1/2$, $z=1/2$, respectively. The two remaining possibilities give

$$
z=2x\qquad\text{or}\qquad z=1/3+x/2.
$$

In the first case a straight-angle group using $z$ forces $1/x$ integral. Since $x<1/4$ this gives $x\le1/5$. All three obtuse angles exceed $2/3$, so every straight-angle group needs an obtuse angle, a contradiction.

In the second case $R=2/3$ and $P,Q>2/3$. We can assume $z\ne2x$. Each group uses at most as many $P$ as $x$. Two $P$ leave $2x$, fillable only by two $x$. One $P$ without $x$ cannot occur in a straight angle. In a full turn it leaves $1+x$, strictly between $2z$ and $3z$. Adding $Q$ leaves $3x/2<z$ and adding $R$ leaves $x+1/3$ strictly between $z$ and $2z$. Thus the asserted inequality holds throughout and is strict at $xQQ$, contradicting equal totals.

**The range $z<x$.** A straight angle containing $z$ needs at least three entries. If it includes $P$ then at least two copies of $z$ make up $x$. Otherwise it is all small angles. In either case $z\le1/3$ and $J>N$.

First suppose $x\le1/3$. Its required triple is $xRR$, so $s=x/2>r$. In a triple avoiding $R$, two $Q$ leave $2r<z$, and $PQ,PP$ leave more than either small angle. Three obtuse angles can only give $PPP$, so $x=1/3$, $R=5/6$, $0<r<1/6$. Every $Q$ now requires a $z$. It cannot occur in a straight angle, two $Q$ leave too little, $QR$ leaves $z$, and $1+r$ cannot be filled from $1/3,2/3$. Equal totals force as many $Q$ as $z$ in every group, impossible on the boundary.

Suppose instead $x>1/3$. If $r<s$, take a triple avoiding $R$. The same two-obtuse test rules out a small angle. Of the remaining triples only $PPQ$ works, since $3x>1$ and $x+2r,3r<1$. If $r=s$, take a triple avoiding $z$. Two angles from $Q,R$ leave just $z<x$, and again the only possibilities are $PPQ,PPR$. Thus $r=1-2x$ and $x\ge5/12$ since $r\le z/2\le1/6$.

If $x$ misses the triples, (2) forces $r$ or $s$ to equal $3x-1$. This would give $x=2/5$ or $z=x$. Hence $xRR$ occurs, and

$$
s=x/2,\qquad z=1-3x/2,\qquad 1/4<z\le1/3.
$$

Since $z<x<2z$, a straight angle using $z$ cannot include $P$. Also $2x+z,x+2z>1$, so only $zzz$ remains. Thus $z=1/3$, $x=4/9$ and the values in ninths are $4,3,5,8,7$. Each straight angle uses at least one odd entry and each full turn at least two, since $4,8$ cannot sum to $18$ with repetitions. There are $3N=\sum m$ odd entries in total, so equality is required in every group. The group $zzz$ violates it.

**The remaining case $z=1/2$.** If $x$ occurs in a triple it must be $xQQ$, giving $r=x/2$. Otherwise $x>1/3$ and either $x=2/5$ or $3x-1\in\{r,s\}$ by (2). Some triple avoids $z$ because $z$ occurs on the boundary. It consists of three obtuse angles. Their supplements must sum to one, leaving only $PPQ,PPR,PRR,RRR$ by (3).

For $PPQ,PPR$ we have $1-2x\in\{r,s\}$. Unless $x=2/5$, the two distinct numbers $1-2x,3x-1$ must sum to $1/2$, whereas their sum is $x$. Thus $x=2/5$ and $r=1/5$. For $PRR$ we get $2s=1-x$, again giving $r=x/2$. If only $RRR$ occurs among triples avoiding $z$, then $r=1/6,s=1/3$. The only triple using $z$ is $zQR$. Every triple would consume an $R$ and at least one would consume three, exceeding the supply.

Consequently the five positions can be labeled

$$
(a,b,c,d,e)=\big(t,1/2,1-t,(1+t)/2,1-t/2\big),\qquad 0<t<1/2.
$$

Give them weights $(2,0,-2,1,-1)$. The weights sum to zero per tile. With capital letters for multiplicities and $W$ for the group weight,

$$
2m=B+2C+D+2E+tW .
$$

Thus $tW$ is integral. Negative weight can come only from $c,e$. A single negative entry cannot suffice since $-2\le W<0$ would give $-1<tW<0$. Two negative entries allow $W=-4,-3$, requiring $t=1/4,1/3$ respectively. Three negative entries must be $ccc$ or $cce$, as $cee,eee$ exceed a full turn. Their remainders $3t-1,5t/2-1$ are each smaller than the smallest angle $t$, so must vanish. This gives $t=1/3,2/5$.

Outside these three values every group has weight zero. For a straight angle $B+2C+D+2E=2$ and $2A-2C+D-E=0$ then give only $ac,bb$. At $t=2/5$ the values in tenths are $4,5,6,7,8$, again allowing just $ac,bb$ at a straight angle. Thus all four frame corners would be singly occupied with only three positions visible on the boundary. This forces a rectangle. We are left with $t=1/3,1/4$, cases 6 and 8, completing the reduction.

## 3. Case B and the lowest endpoint

The angles are $60^\circ,60^\circ,120^\circ$ and two angles strictly larger than $120^\circ$. Call the latter two large. A straight angle can contain only $60^\circ+120^\circ$ or three angles of $60^\circ$. In particular each pair of frame corners includes a singly occupied $60^\circ$ corner. Its two neighbors must be the other $60^\circ$ and the $120^\circ$ position. Write the cyclic order as $XUVPQ$, starting with $120^\circ,60^\circ,60^\circ$.

Call $PQ$ the cut edge. The other four edges have directions differing by multiples of $60^\circ$. A large angle cannot occur on the boundary or in the interior of another edge. At a full turn one large angle alone cannot be completed by multiples of $60^\circ$, and three exceed the turn. Two leave less than $120^\circ$, so they must occur with a single $60^\circ$ angle.

Place a wall horizontally at the bottom and choose a lowest endpoint $W$ among all cut edges. Below its height there are no cut edges. Every tile meeting this open strip in its interior has all four ordinary edges directed at multiples of $60^\circ$ to the horizontal. Indeed a path in the strip from a bottom tile to the given tile, avoiding vertices, crosses only ordinary edges.

Of the three rays separating the sectors at $W$, at least one goes strictly downward since all three sectors are smaller than a straight angle. A downward ray cannot be a cut edge. If it bordered the $60^\circ$ sector, the other ray of that sector would be horizontal or downward by the direction restriction. Convexity would put this entire tile at or below the height of $W$. Its two cut endpoints would then both have to be on that same supporting line, impossible with $W$ a third genuine vertex. Thus the downward ray separates the two large angles. The other two rays carry their respective cut edges, facing the two sides of the $60^\circ$ tile. Since a large endpoint cannot lie inside another edge, both those sides have length at most $|PQ|$.

Yet every $60^\circ$ position is incident to $UV$, and $|UV|>|PQ|$. To see this, take $UV$ horizontal from left to right with the tile above it. Extend $VP$ and $XQ$ to meet at $R$. The direction of $PQ$ lies strictly between $120^\circ$ and $180^\circ$, since the exterior turns at $P,Q$ are positive and sum to $60^\circ$. Thus $P$ lies between $V,R$ and $Q$ between $X,R$. The trapezoid $UVRX$ has base angles $60^\circ$, so

$$
|UV|=|XR|+|VR|=|XQ|+|QR|+|VP|+|PR|>|PQ|.
$$

This excludes case B.

## 4. The exceptional angles and contacts along a ray

For cases $q=6,8,12$ use $\pi/q$ as unit and label positions $a,b,c,d,e$ in the order of the numerical lists in §2. The positions $a,b$ are adjacent by §1. A position absent from all straight-angle words cannot occur on the boundary, even at a frame corner, or in the interior of a whole edge. We call such a position *protected*. The possible straight-angle words are obtained by summing to $q$.

| $q$ | Positions | Straight-angle words | Protected |
| --- | --- | --- | --- |
| 6 | $2,3,4,4,5$ | $ac,ad,bb,aaa$ | $e$ |
| 8 | $2,4,5,6,7$ | $a^4,aab,ad,bb$ | $c,e$ |
| 12 | $2,6,8,9,11$ | $a^6,aaab,aac,bb$ | $d,e$ |

When two edges start at the same point on the same ray, with the two tiles on opposite sides, the shorter edge ends in the interior of the longer one. The genuine angles there must make a straight angle. In particular a protected endpoint cannot arrive first. We write $ij$ for an edge directed from position $i$ to position $j$. When two edges end together their endpoint angles can instead be part of a full turn.

In cases 6 and 8 the smaller frame angle $\phi$ is necessarily $2$ in the indicated units, since it is positive and strictly below $q/2$. It is occupied by a single $a$. Hence both neighbors of $a$ must be visible on the boundary. In case 6 we can exchange the two equal labels $c,d$ once throughout the tiling. In both cases the only cyclic orders, up to reversal, are therefore

$$
abced,\qquad abecd .
$$

Indeed the neighbor of $a$ other than $b$ must be $d$ after that choice of labels.

## 5. Case 6

Write $x,y,z,w,v$ for the five side lengths in cyclic order starting at $ab$. Taking the directed edge $ab$ horizontal to the right and the next edge vertical upward gives the following projections.

### Order $abced$

The edge directions are $0,90,150,180,240$ degrees, hence

$$
v=(2y+z)/\sqrt3,\qquad x=w+(2z+y)/\sqrt3>\max(z,w).
$$

Whenever $ce$ or $de$ faces an edge starting at $a$ or $b$ on the same ray, the two edges must end together. In fact the opposing edge cannot have length $x$, since $e$ is protected. It must be $ad$ or $bc$. If its $d$ or $c$ ended first, an $a$ would be required to fill the straight angle. One incident side of this $a$ would continue toward the original $e$ and the other would face the new edge to an $e$ from $d$ or $c$. Both distances are at most $\max(z,w)$, too short for the side of length $x$.

From a singly occupied acute frame corner follow $ad$ along the wall. Position $d$ cannot occupy the next frame corner, since its angle is already $120^\circ$ and occupying it alone would bring $e$ to the boundary. At the ordinary wall point it meets $a$. The inward edge $de$ therefore meets $ad$ and ends with it, giving $w=v$. The two terminal angles $e,d$ leave exactly $90^\circ$, filled by $b$. The remaining edge from $d$ toward $e$ must meet $bc$, giving $w=y$. At that endpoint $e,c$ again leave $b$, and now $ce$ meets $bc$, giving $z=y$. Thus $v=w=y=z$, contradicting $v=\sqrt3\,y$.

### Order $abecd$

Here the directions are $0,90,120,180,240$ degrees, giving

$$
v=z+2y/\sqrt3,\qquad x=w+z+y/\sqrt3 .
$$

In particular $x,v>z$ and $x>w$. A $c$ reached along $dc$ cannot end in a straight-angle group with $dc$ on the straight line. The required $a$ would put one of its two longer sides against $ce$, forcing $e$ to end first. We use this restriction only for an arrival along $dc$.

Position $c$ cannot occupy a frame corner alone because it would bring $e$ to the wall. A singly occupying $d$ would bring $c$ along $dc$ to the wall, which has just been excluded. Thus following $ad$ from the acute frame corner again leads to an ordinary wall point with $d,a$.

The inward $dc$ cannot face $ab$ since $x>w$. It meets $ad$, with $v\le w$. If $v<w$, the first $d$ to arrive needs an $a$. Its $ab$ must run either along the remainder of the old $dc$ or against the new $dc$ starting there. Either way $x>w$ forces the forbidden arrival of $c$. Therefore $v=w$.

At the common endpoint of $dc,ad$ the remaining $120^\circ$ could be $c,d$ or $aa$. The latter two options would put a side longer than $z$ against $ce$, so we need $c$, with $ce$ against $ce$. At the two coincident $e$ endpoints a single $a$ remains. Its sides $ab,ad$ now face two copies of $eb$.

We have $x>v>y$. On either side the first $b$ ends inside the longer edge and needs another $b$. The two sides meeting off that line must both be $ba$, since $be$ would put a protected $e$ inside $ba$. The continuation on the line is therefore $be$. Each of the original sides of lengths $x,v$ now faces a chain of length $2y$ ending at $e$. The longer one gives $x\le2y$. On the other side $y<v<x$, so $d$ ends inside the second edge of the chain. The required $a$ must extend toward $e$ across a remaining distance $2y-v<y$, too short for either of its sides. This excludes case 6.

## 6. Case 8

Put $C=\cos(\pi/8)$, $S=\sin(\pi/8)$ and $t=1/\sqrt2$. Write $w,h,r,s,l$ for the five side lengths starting at $ab$. With the first two directions as before, the next three are $157.5^\circ,180^\circ,225^\circ$ in the first order and $112.5^\circ,180^\circ,225^\circ$ in the second. Thus

| Order | $w$ | $h$ |
| --- | --- | --- |
| $abced$ | $Cr+s+tl$ | $tl-Sr$ |
| $abecd$ | $Sr+s+tl$ | $tl-Cr$ |

In both cases $w-h=(C+S)r+s>r$ and $w>s$. The two protected positions are $c,e$. A $d$ cannot singly occupy the obtuse frame corner, since its other neighbor besides $a$ is protected. Since the acute corner consists of $a$, each paired group of frame corners is $aab$ or $a^4$.

We assign integer weights to the five positions with sum zero. The total over all groups is then zero. To see which groups can have negative weight, the full turns in addition to unions of two straight-angle words are

$$
ccd,\quad bdd,\quad bce,\quad aee,\quad abcc,\quad aace,\quad aaacc.
$$

Indeed the odd entries $c,e$ occur zero or twice. With neither, solve $A+2B+3D=8$ in multiplicities. With two, the remaining angle is $6,4$ or $2$.

### Order $abecd$

Use weights $(2,4,1,-2,-5)$ in alphabetical order. Only $aee$ is negative, of weight $-8$. At such a vertex follow $ab$. Across it $ec$ is impossible because $r<w$ and $c$ is protected. Thus $eb$ lies opposite, and $b$ ends inside $ab$ since $h<w$. Its straight-angle group is $bb$ or $aab$, both of weight eight.

Assign the deficit to this group. It is used at most once. The unique edge passing through the point is $ab$, and tracing it back to its $a$ end recovers the source. The paired frame groups have positive weight and receive no deficit. This contradicts total weight zero.

### Order $abced$

Use weights $(1,0,0,0,-1)$. Only $aee,bce$ are negative, each of weight $-1$. From $aee$ follow $ab$ and from $bce$ follow $ba$. The opposing edge is shorter by the projections. Its endpoint cannot be $c$ or $e$. This leaves $ed$ or $cb$, the latter possible only from $bce$.

* If the endpoint is $d$, assign the deficit to the straight-angle group $ad$, of weight one.
* If the endpoint is $b$ in $aab$, assign it to that group, of weight two.
* If it is $b$ in $bb$, continue as follows. The other side of the arriving $b$ is $ba$. Against it the new $b$ must also use $ba$, since $bc$ would end at a protected $c$ too soon. Along the original line we now have $cb,bc$ of total length $2h$ facing $ba$ of length $w$. Therefore $w\le2h$.

In the last case, if $w<2h$, the original $a$ ends in the interior of the second $bc$. Assign the deficit to the straight-angle group there, which contains $a$ and has weight at least one. These assignments cannot conflict with either of the first two kinds, where the edge passing through was $ab$. For those first assignments the unique $d$ or $b$ of the receiving group identifies the incident $de$ or $bc$ leading back to the source. For the deferred assignment go back along the edge passing through the receiving point to its $b$ end. At that intermediate $bb$ the unique edge passing through is the original $ab$. Its $b$ end gives the source. The two other copies of $ba$ at the intermediate point start there and cannot be mistaken for that edge.

If $w=2h$, the arriving $a,c$ share an endpoint. A straight angle cannot contain both. The full turn there must be $aace,abcc$ or $aaacc$, of weights $1,1,3$. Each assignment uses one $a$ with its own $ab$ and one $c$ with its own $cb$ on a common ray. That ray of the specified pair determines the source at distance $w$. Thus there can be at most $1,1,2$ assignments, respectively.

All deficits can be charged within the available positive weights. No receiving point is a frame corner, so both paired frame groups retain positive weight. This completes case 8.

## 7. Case 12 by cancellation at the ends of each segment

For this case change labels to

$$
(x,y,A,B,C)=(2,6,11,9,8)
$$

in units of $\pi/12$. Positions $A,B$ are protected, and $x,y$ are adjacent. The straight-angle words are $yy,Cxx,yxxx,x^6$. In particular the two frame pairs each contain $x$, since $yy$ as a pair of frame corners would require two right angles.

Subdivide all whole edges at tile vertices. At each end of each small segment, look along the segment away from that end. On each side record the directed label $ij$ of the **whole** tile edge in the direction of sight. This also applies when the starting point is in the middle of that edge. A T-junction thus gives two mutually reversed labels from its passing edge. Write $ij/kl$ for an unordered pair of labels on a ray.

In addition to weights on true corners, give some label pairs integer weights. In every rule below the pair obtained by reversing both labels has the negative weight. All unlisted pairs and all wall segments have weight zero. Thus the two endpoint weights on each small segment cancel. The corner weights also cancel since their sum is zero on each tile. The total must be zero.

We show that the contribution at every vertex is nonnegative, grouping the frame corners in pairs as before, and strictly positive at those pairs. At an ordinary vertex the contribution includes each outgoing ray once. At a T-junction include both rays of the passing edge, counting only genuine corners for the corner weights. A full turn containing $A$ or $B$ must be one of

$$
xAA,\qquad xxAB,\qquad xxxBB,\qquad yBB. \tag{4}
$$

Indeed the odd entries occur in pairs, and the remaining angles after two such entries are $2,4,6$. Starting with adjacent $x,y$ leaves six orders up to reversal. We group them by the needed weights.

### Orders $ACBxy$, $ACByx$, $ABCxy$

Give $x,A,C$ the weights $2,-1,-1$ and the other positions zero. Write $Z$ for the neighbor of $C$ other than $B$. Give $CB/CZ$ weight three, hence $BC/ZC$ weight minus three. Here $Z$ is $A$ or $x$.

The corner weights of the four groups in (4) are $0,3,6,0$. The numbers of possible negative pairs are at most $0,1,2,0$ respectively, since each needs a $B$ and a $Z$. Other full turns have no negative pairs. If such a turn has $u$ copies of $x$ and $j$ of $C$, then $u+j$ is divisible by three by the angle sum. For $j\le2$ this gives $2u\ge j$. For $j=3$ the turn is $CCC$. Its three $CB$ labels cannot all pair among themselves, so at least one $CB/CZ$ contributes three.

At a T-junction a negative pair needs $BC$ from the passing edge, possible only once. The group $yy$ cannot supply $ZC$, and the other straight-angle groups have corner weight at least three. On the boundary there is no negative pair and the paired frame corners have strictly positive weight.

### Orders $ABxyC$, $ABCyx$

Give $x,A,B$ weights $4,-2,-2$ and the other positions zero. Give weight minus four to the following pairs, and plus four to their reversals.

| Order | Negative pairs |
| --- | --- |
| $ABxyC$ | $AB/Cy,\ xB/Cy$ |
| $ABCyx$ | $AB/CB,\ AB/Cy,\ xy/CB$ |

Groups (4) contain no $C$, so none has a negative pair. Their corner weights are $0,4,8,-4$. At $yBB$ in the first order the ray $yC$ meets $BA$ or $Bx$, giving four. In the second order, if the two $B$ angles meet as $BA/BC$ we already have four. If they meet as $BA/BA$, one remaining $BC$ meets $yx$. If they meet as $BC/BC$, one remaining $BA$ meets $yC$. Each gives four.

In other full turns every negative pair uses a distinct $x$. At a straight angle $yy$ no negative pair is possible. At $Cxx$ there is at most one negative pair between true angles, since it needs the particular side $Cy$ or $CB$ of the single $C$ in the respective order. The passing edge can give at most one more since the negative list contains no label together with its reverse. At $yxxx$ or $x^6$ only a passing edge can give a negative pair, again at most once. This proves nonnegativity. At paired frame corners the passing edge is absent, so every pair retains strictly positive weight.

### Order $AByxC$

Keep the same corner weights. Mark $By,yB$ in black. A black label meeting $BA$ or $yx$ gives four, and one meeting $AB$ or $xy$ gives minus four. This respects reversal.

The first three groups of (4) have respectively zero, one and two black labels, covered by the corresponding corner weights. At $yBB$ the three black labels cannot all pair among themselves. One meets a remaining label $BA$ or $yx$, giving four. In every other full turn a negative pair uses a distinct $x$.

If the passing edge at a T-junction is black, every negative pair still needs a distinct $x$, since $A$ is protected. Otherwise all black labels come from true $y$ corners, at most one except for $yy$. In $Cxx$ there is none, and $yxxx$ has more than enough weight. At $yy$, if a black label loses four against a passing $AB$ or $xy$, the opposite ray of that edge is $BA$ or $yx$. The other black label must face either that opposite ray or the first tile's remaining $yx$. Either choice restores four. On the boundary a negative pair needs both $y$ and $x$, hence can occur only once in $yxxx$ and never in the other straight-angle words. The frame pairs again retain positive weight.

This contradicts cancellation in all six orders. Cases B, 6, 8 and 12 are exhausted, proving Theorem P.
