# A sweep for the angle bound

[The statements](README.md) · [Directions and balance](denominators.md) · [The final sweep](frontier.md)

We prove Theorem C. The targets are congruent convex pieces, odd in number. A filler can be a rectangle or any centrally symmetric convex polygon whose interior angles are all at least $120^\circ$. The angles of the latter need have no rational relation to a right angle.

The argument has two parts. First we determine what a nonrectangular target would have to look like. It would have a distinguished base with one acute angle and a chain of sides on the other side of that base. We will need at least two sloping sides on each side of the chain's highest part. Then a left-to-right sweep shows that the sloping sides introduced by the first such target can never all be removed.

## 1. Removing strips and following a boundary

Use right angles as units, $e(t)=(\cos(\pi t/2),\sin(\pi t/2))$, $B=\mathbb Z_{(2)}$ the rationals with odd denominator, and $[t]=t+4B$. In particular $[0],[1],[2],[3]$ are distinct. We use [ordinary balance](denominators.md#2-two-entries-in-a-direction-label) on any counterclockwise target. For each label $[t]$, the total length equals that at $[t+2]$. This is where oddness enters.

Suppose there is a counterexample, and take one with as few target sides as possible. A centrally symmetric target gives rigidity by the outermost parallel side argument. Also, [at least five sides](denominators.md#5-why-four-sides-cannot-give-a-counterexample) are required.

No two adjacent target angles are right. Otherwise use the common side as a base and let $h$ be the shorter of the two perpendicular arm lengths. The upper boundary is the graph of a concave function on the base interval, at least $h$ throughout. It is strictly greater than $h$ in the open interval unless the target is a rectangle. Cut off the rectangle of height $h$ along the full base and make it a filler. The remainder is convex, of positive area, and has lost at least one side. A rectangular remainder would make the original piece a rectangle. Performing the same cut on all the targets contradicts minimality.

Temporarily remove the frame-parallel rectangular fillers. The remaining union can have several components and holes. Its boundary uses only horizontal and vertical segments. At a highest point choose a maximal horizontal segment. Both ends are convex turns. Along it lie $p$ whole sides of the remaining pieces. At each of their $p-1$ internal joins at most one endpoint angle is obtuse, and no endpoint angle at the two ends is obtuse. Thus some side has two nonobtuse ends. It belongs to a target. A nonrectangular filler has only obtuse angles and a rectangle with a horizontal side has been removed. At least one end of this target side is acute.

We will use two facts about contacts repeatedly.

* **An outer boundary.** At a point contact follow each of the two boundary branches separately, turning around its own sector. On an outer circuit the number of convex turns exceeds the number of reentrant turns by four, by the total turning angle, or by separating touching branches slightly before counting. Only nonobtuse target angles can fill a convex turn. A rectangle alone filling it would have been removed. If from every convex turn we follow one of the two straight boundary directions to the next turn and always reach a reentrant turn, two paths must reach the same reentrant turn, from different sides. A path cut short in the middle of a whole side contributes a straight angle there. If both paths have obtuse terminal angles when followed to the ends of their sides, both must arrive at the actual endpoints, since a straight and an obtuse angle exceed three. For terminal exterior turns $u,v$ the gap still to fill is $3-(2-u)-(2-v)=u+v-1$.
* **A seam.** Suppose two sides start from the same point along the same ray. If the shorter ends at an obtuse angle while the longer continues straight, the gap to fill is the exterior turn of that obtuse angle. On an unbent part of the boundary the same rule holds. If both sides end together at obtuse angles, the remaining angle is the sum of the two exterior turns. A positive gap smaller than one can be filled only by acute target angles. A zero gap means that the next two sides run along the same ray. These local statements allow arbitrary subdivisions and partial overlaps.

In the boundary arguments below, *meeting along a ray* always means that both sides start at the point being discussed. A path along an exposed side can turn before its endpoint only at a reentrant turn.

## 2. Exactly two nonobtuse target angles

Here is a useful count that shortens the first case. Give each nonobtuse angle weight one, each obtuse angle of a target weight $1/3$, and each angle of a nonrectangular filler its actual exterior turn, at most $2/3$. A straight sector has weight zero.

At a junction with $j$ genuine angles of total $m$, the weight is at most $2j-m$. Indeed $j\ge m$ suffices. The only exception to check is three genuine angles around a full turn. At most one is nonobtuse. Three obtuse angles cost at most two. With one nonobtuse angle $u$, if both others belong to nonrectangular fillers their exterior turns sum to $u\le1$. Otherwise they cost at most $1/3+2/3$.

Every filler costs four. If a target cost at least four, summation over pieces and over vertices would give equality everywhere, since the exterior turns sum to four on each piece. At a join of the highest segment, or one of its endpoints, the removed rectangles have contributed exactly their exterior turns. For the remaining sector of total one or two, equality in $j\le2j-m$ requires $j=m$ and every weight one. All angles in that sector must therefore be right. This gives adjacent right angles on a target, a contradiction. Thus with $k$ nonobtuse angles and $l$ sides we have

$$
k+\frac{l-k}{3}<4. \tag{1}
$$

There are at least two nonobtuse angles. If there are three, the target is a pentagon. If there are two, $l\le7$.

### Excluding three

Assume there are three, denoted $a\le b\le c\le1$, and write $x\le y$ for the exterior turns at the other two corners. Then

$$
x+y=a+b+c-2\le a.
$$

Each of $x,y$ is smaller than the least interior angle $a$. Thus a target obtuse angle cannot be on a straight boundary or share a vertex with a straight sector. It must occur at a full turn of genuine corners. The first side of the highest segment has two nonobtuse ends and at least one acute end. We have $a\le2/3$. Otherwise its initial corner must be right, and the acute angle at the other end is greater than $2/3$. A nonrectangular filler would exceed the available angle there, one nonobtuse angle would be insufficient, and two would be too much.

At a vertex with one target obtuse angle of exterior turn $t$ and no other target obtuse angle, suppose the remaining angles are at least $d_0$. Then

$$
d_0\le 2/3+t. \tag{2}
$$

The remaining sum is $2+t$. If a nonrectangular filler occurs, subtract at least $4/3$ and there must still be another angle. Otherwise at least three angles are needed.

**Case $b<1$.** Now $x+y<a$. If two target obtuse angles meet then $2y\ge a$, so

$$
b=2-a-c+x+y\ge1-a/2+x\ge2/3+x.
$$

If all target obtuse angles occur separately, they occupy $2N$ vertices for $N$ targets. At least one occurrence of the positions $a,b$ has been used on the highest segment. Some obtuse-angle vertex therefore contains neither position. Applying (2) gives $c\le2/3+y$ and hence $b\ge4/3-a+x\ge2/3+x$.

As $b>2/3$, at least one occurrence of $a$ is needed on the highest segment. Otherwise the initial right angle and the next acute angle give the same impossibility as above. Each of the $N$ occurrences of the position $x$ has no other target obtuse corner at its vertex, because $x+y<a$. One of these vertices contains no $a$, so $b\le2/3+x$ by (2). Equality in either lower bound forces $a=2/3$. The initial corner must be $c=1$, and substituting gives $y=1/3$. The other end of the first side must be $a$, since $b>2/3$ cannot be supplemented even by two of the smallest angles.

Choose a reflected picture if necessary to traverse this side from $c$ to $a$ counterclockwise. Make its direction zero. The five directions in order are

$$
0,\quad 2-a,\quad 2+q,\quad 2+v,\quad 3.
$$

The first two labels are zero and the last is three. By balance the two intervening labels must be one and two. If they occurred in that order, all three intervening turns would have label one, impossible since $[y]=[1/3]=[3]$. Thus the labels are $0,0,2,1,3$. The three intervening turn labels are $2,3,2$, so $v-q=1/3$ and $-2/3<q<2/3$.

Project on direction $2+q/2$. The first side cancels against an equal length of the third side. The remaining part of the third side and the second side have positive projections. The last two sides have equal length and their unit projections are

$$
\cos\bigl((q/2+1/3)\pi/2\bigr)>1/2,\qquad
\sin(q\pi/4)>-1/2.
$$

The total is strictly positive, contradicting closure.

**Case $b=c=1$.** Now $x+y=a\le2/3$ and $x\le1/3$. If $x<1/3$, every occurrence of $x$ requires an acute angle at its vertex. Indeed, right angles and angles at least $4/3$ cannot sum to $2+x$. If $2x<a$, two $x$ corners cannot share a vertex. If $2x=a$ then $x=y$ and each such vertex contains at most two of the $2N$ obtuse target corners. In either case all $N$ acute angles would be needed there, leaving none for the highest segment.

This leaves $x=y=1/3$, $a=2/3$. The five turn labels are $1,1,0,3,3$ in some order. On a circle of four positions, two forward steps, two backward steps and a stationary step visit at most three positions. A right angle gives two successive labels, and their opposites are both required. This contradiction excludes three nonobtuse angles.

## 3. The base and its opposite chain

There are exactly two nonobtuse angles. They are adjacent, by the highest segment argument. Start fresh notation. Call their common side the base, of length $L$ and direction zero, and traverse it towards an acute angle $a$. If the other base angle is right, set apart its other arm $D$, of length $H$ and direction three. Otherwise set $H=0$. The intervening sides have lengths $\ell_i$ and directions $2+y_i$ where

$$
-a=y_1<\cdots<y_m=b,\qquad
L e(0)=\sum_{i=1}^m\ell_i e(y_i)+H e(1). \tag{3}
$$

With two acute angles, $b$ is the other base angle. With $D$ present the exterior turn at its far end is $s=1-b$, strictly between zero and one. In either case $0<b<1$. Write $U$ for the first chain side and $P$ for the last, and $p=y_2-y_1$. The negative and positive parts of the chain mean the sides with $y_i<0$ and $y_i>0$, respectively.

Call a side with $[y_i]=0$ a *partner* of the base. Its actual directed label is two. Ordinary balance gives

$$
\sum_{[y_i]=0}\ell_i\ge L,\qquad
\sum_{[y_i]=[-1]}\ell_i\ge H,\qquad
\sum_i\ell_i\ge L+H. \tag{4}
$$

We will prove

$$
a+b\le1,\qquad
\sum_{y_i\le0}\ell_i<L,\qquad
\sum_{y_i\ge0}\ell_i<L,\qquad
\sum_{y_i>0}\ell_i>H. \tag{5}
$$

**First assume $a+b\le1$.** Put $X=\sum_{y_i\le0}\ell_i$, $Y=\sum_{y_i>0}\ell_i$, $c_0=\cos(\pi a/4)>d_0=\sin(\pi a/4)>0$. Project (3) on direction $-a/2$. The nonpositive parameters contribute at least $c_0$ per unit and the positive ones at least $d_0$. Thus

$$
c_0X+d_0Y\le c_0L+d_0H,\qquad X+Y\ge L+H,
$$

so $X\le L$. Equality would give $Y=H>0$ and only parameters $-a,0,1-a$. By (4) their labels must all be zero or minus one. The endpoints differ by one, forcing $[-a]=[-1]$, $[1-a]=0$ and $|U|=H$. The vertical component of the chain is then strictly greater than $-H$, contrary to (3). Hence $X<L$ and $Y>H$.

Project next on $b/2$. The nonnegative parameters contribute at least as much per unit as the base. The negative ones contribute strictly positively, since $a+b/2<1$. This gives the remaining length bound in (5). Notice that this second argument only needs $a+b/2<1$.

By (4) and the strict bounds, each of the negative and positive parts contains a partner. Also, if $|y_i|=2/3$ then $[y_i]=[2]$, so this side has the same directed label as the base. The partners have total length at least $L+\ell_i$. Since the chain has length less than $2L$, we have

$$
2\ell_i<L \quad\text{whenever } |y_i|=2/3. \tag{6}
$$

## 4. Why the spread of the chain is at most a right angle

Suppose instead $a+b>1$. With two acute base angles arrange $a\le b$. A convex boundary turn then uses only copies of $a$, since $b>1/2$ and $a+b>1$. With a right arm $D$, a convex turn can also be occupied by one right angle. In this case $s=1-b<a$, so a path starting along an exposed $D$ cannot end on a straight boundary. It must reach a reentrant turn.

### A convex turn made entirely of acute angles

If such a turn exists then $a=1/k\le1/2$ for an integer $k$. Since $a+b/2<1$, projection on $b/2$ still gives total nonnegative length less than $L$. A negative partner exists. The first side $U$ is not a partner, since $1/k\notin4B$, so $p<a$.

Include $D$ as a final parameter one if present. All parameters lie in $[-1/2,1]$. Projecting on $1/4$ gives

$$
\sum_i\ell_i+H\le
\frac{\cos(\pi/8)}{\cos(3\pi/8)}L
=(1+\sqrt2)L<3L .
$$

Remove a total of $L$ from the partners to match the base. The remaining lengths, including $D$, still balance in opposite labels and have total less than $2L$. Every nonpartner is therefore shorter than $L$.

At a convex turn made of copies of $a$, a side $U$ cannot meet a base along a ray, for it ends first leaving $p<a$. Suppose two $U$ sides meet. They finish together, leaving $2p<2a\le1$. This must be exactly one acute angle. One of the two following sides, say $F$ of parameter $-a+p$, meets the base of this angle. If $F$ is not a partner, it is shorter than the base and still has a negative partner farther along the chain, so its next turn is less than $a$. This is impossible. Thus $F$ is a partner. If $2p=a$ its parameter would be $-a/2\notin4B$.

The only alternative is two acute base angles with $1-a<b=2p<2a$. Thus $a=1/2$ since $a=1/k$. The parameter of $F$ is $q=(b-1)/2\in4B$, so $[b]=[1]$. Project onto $q/2$. The greatest angular separation is at most $(3b+1)/4<1$, and $F$ and the base have equal projection per unit. Thus $|F|<L$. Its next turn must be at least $a$ to fill the gap against the base. The third parameter is positive, so $F$ is the only negative partner. The nonnegative part has total length less than $L$ and contains partners of length at least $L-|F|$. Hence its nonpartner $P$ is shorter than $F$. It meets the other $F$ side and must likewise have last gap at least $a$. These two gaps are distinct because the chain has at least four sides. Yet the sum of all gaps except $p$ is $(1+b)/2<1=2a$. This excludes a meeting of two $U$ sides.

Consequently a convex turn made of copies of $a$ exposes a $U$ on the boundary. Follow it, or follow $D$ from a right turn. Each path ends at a reentrant turn, with terminal exterior turn less than $a\le1/2$ if the whole side is used. Two paths must finish together by §1. Their terminal sectors would have sum greater than three. This is impossible.

### All convex turns are occupied by right angles

The arm $D$ is present. Two paths along $D$ reach the same reentrant turn. They leave $2s-1<s<a$, so the gap is zero. Thus $s=b=1/2$ and $a>1/2$. The two sides $P$ now meet along a ray. Call the preceding side $W$ and the gap between its parameter and $b$ the number $t$. The $P$ sides finish together leaving $2t$, whence $t\ge a/2$.

Remove $P$ from the chain for a projection estimate. All remaining parameters are at most $(1-a)/2$. As $[1/2]$ is neither zero nor minus one, the remaining chain still satisfies the lower bounds (4). The projection of $P$ on $-a/2$ is strictly positive. Writing $Y'$ for the remaining positive length, the first projection argument in §3 gives

$$
c_0X+d_0Y'<c_0L+d_0H,\qquad X+Y'\ge L+H.
$$

Thus $X<L$ and the remaining chain has a positive partner, forcing $t<1/2$. Now $2t<1<2a$ requires exactly one angle $a$. The parameter of $W$ is $w=(1-a)/2$.

Projecting onto $w$, all contributions are positive since $a+w<1$. Thus $|W|<L$. One $W$ side meets the base of the angle just inserted, forcing the preceding turn to be at least $a$. All earlier parameters are negative. Hence $W$ is the only positive partner, so $[w]=0$ and $[a]=[1]$. The first side $U$ is not a partner. Negative partners have total length at least $L-|W|>0$, while $X<L$, giving $|U|<|W|$ and $p<a$. The other $W$ must meet the $U$ of this same acute angle, and $U$ ends first with too small a gap. This last contradiction proves $a+b\le1$ and establishes (5) and (6).

## 5. A single side on one part of the chain is impossible

We show that **at least two parameters are negative and at least two are positive**. With two acute base angles we can interchange the ends, so only the first case below is needed for that shape.

### Only $U$ has negative parameter

Then $[a]=0$ by (4) and (5). The nonnegative side of the chain has length less than $L$ and contains partners of total length at least $L-|U|$. Its nonpartners together are shorter than $U$. If $D$ exists, the length needed to balance $D$ is among those nonpartners, so $H<|U|$ too.

Put $D$ back at the end of the chain when it exists. Call the last side $Z$ and its parameter $\beta$. Thus $\beta=b$ or $1$, precisely the other base angle. Every convex turn of the boundary requires at least one angle $\beta$, and $\beta\notin2B$. Indeed $a\in4B$, so otherwise the sum one would be impossible.

Read the parameters backwards from $Z$ until the first one in $2B$. There is a positive partner, so we stop at a positive parameter. Before the stopping point every side is shorter than both $U$ and the base, and every gap to the preceding parameter is smaller than $\beta$.

**None of these gaps can be filled against a straight side.** Otherwise only copies of $a$ could fill it. Subtracting a multiple of $a$ would leave the preceding parameter still outside $2B$. The side just reached now lies along a base or a $U$ of one of these acute angles. Both are longer, so the next gap would also have to be filled against a straight side. Repeating would prevent us from ever reaching $2B$.

Let $r$ be the last gap. At a convex boundary turn the side $Z$ cannot meet a base or a $U$. If two $Z$ sides meet, then $2\beta\le1$. At their common end the remaining angle satisfies

$$
2r=i\beta+ja<2\beta,\qquad i\in\{0,1\},\quad j\ge0 .
$$

If $\beta-r\in2B$, then $(2-i)\beta=2(\beta-r)+ja\in4B$, which would give $\beta\in2B$. Hence the penultimate side is still before the stopping point in the backwards reading. At least one of the two penultimate sides meets an arm of an $a$ angle or the base of the unique $\beta$ angle. It must fill its next gap against a longer straight side, which we have excluded.

Every convex turn therefore exposes a $Z$, and following it leads directly to a reentrant turn. At a common arrival the gap $2r-1<\beta$ must be $ja$ for an integer $j\ge0$. Thus $\beta>1/2$. A convex turn gives $\beta+ka=1$ for some $k\ge0$, so $\beta\in B$, whereas $2r=1+ja$ implies $r\notin B$.

If $j>0$, the penultimate parameter $\beta-r$ is outside $2B$ and its side meets an arm of the acute angle, again forcing the impossible straight completion. If $j=0$, the two penultimate sides coincide. The preceding gap $t$ is smaller than $\beta-1/2$, since there is still a positive partner ahead in the backwards reading. The gap $2t<\beta$ can be filled only by copies of $a$, giving $t\in2B$. The preceding parameter $\beta-r-t$ is still outside $2B$ and the same obstruction applies.

### There is a right arm and only $P$ has positive parameter

Equations (4) and (5) now give

$$
[b]=0,\quad [s]=[1],\quad H<|P|<L,
\qquad
\sum_{\substack{y_i\le0\\ [y_i]\ne0}}\ell_i<|P|. \tag{7}
$$

If $[a]=0$, every convex turn is occupied by a right angle. Following $D$ could end on a straight boundary only if $s=ka$. Otherwise two such paths reach the same reentrant turn, giving $2s-1=ja$. Both equations are impossible on taking labels.

Thus $[a]\ne0$. The side $U$ is a nonpartner shorter than $P$, with a negative partner still to come. In particular $p<a$. Hence $U$ cannot meet $P$ or the base along a ray. When $a\le1/2$, two $U$ sides cannot meet either. Their common end would leave $2p=a$, and the next parameter $-a/2$ is still a nonpartner. Its side is shorter than the base and its next gap less than $a$, yet one of the two such sides must meet the base filling the gap.

At a convex turn filled by acute angles we have $a\le1/2$, and can follow an exposed $U$ to a reentrant turn. At a convex turn occupied by a right angle follow $D$. If its endpoint is on a straight part of the boundary then $s=ka$. The acute angle meeting $P$ must put its base there, since $U$ cannot meet $P$. If $k\ge2$ then $a<1/2$ and the other arm $U$ must meet the next acute angle's base or its $U$, both impossible. Thus $s=a$ and the arm $U$ of this one angle continues straight along the boundary. Follow it to a reentrant turn, as $p<a$.

Two paths reach the same reentrant turn. We distinguish their final sides.

1. **Two copies of $D$.** The gap is $2s-1=ja$. Zero is impossible since $[s]=[1]$. With $j=1$ both $P$ sides would have to meet the base of the same acute angle. For $j\ge2$ we have $a<1/2$. After the first acute angle places its base against $P$, its $U$ cannot meet either arm of the next acute angle.
2. **One $D$ and one $U$.** The gap $s+p-1=p-b<a$ must be zero, hence $p=b$. The second side after the base has negative parameter $-a+b$ with label $[-a]\ne0$. It is shorter than $P$ by (7) and its next gap is less than $a$, since a negative partner still follows it. It cannot meet $P$.
3. **Two copies of $U$.** The gap $2p-1<p<a$ must vanish. Thus $p=1/2$ and $a>1/2$. These $U$ sides can occur only as continuations of $D$ at a straight boundary point. Hence $s=a$ and $[a]=[1]$. The second side has negative parameter $1/2-a$ with nonzero label. A negative partner still follows, so the next gap $t$ is smaller than $a-1/2$. The two second sides coincide, leaving a gap $2t<2a-1<a$, impossible.

This proves the required assertion about the two signs. We now return all the temporarily removed rectangles to the picture. The [final sweep](frontier.md) will use only (3), the bounds (5) and (6), the existence of a partner of each sign, and the presence of at least two sides of each sign.
