# Congruent convex tiles of a triangle or quadrilateral

[Contents](README.md) · [Pentagon obstructions](Pentagon-Obstructions.md) · [The rectangular case](../../Paper/Odd-Congruent-Tilings/pentagons.md) · [Oblique parallelograms](../../Paper/Odd-Congruent-Tilings/oblique-pentagons.md)

**Theorem.** Let a convex triangle or a convex quadrilateral be tiled by finitely many congruent closed convex sets with nonempty interiors. Each tile is a triangle or a quadrilateral.

Tiles have disjoint interiors. Reflections, partial side contacts, T-junctions and several tiles at a frame corner are allowed. Sides are counted after merging consecutive collinear parts. The angles at all genuine vertices of a convex polygon are strictly between zero and a straight angle.

The principal difficulty is to exclude pentagons when the four frame angles need have no special relation. The two tables in [Pentagon obstructions, Section 2](Pentagon-Obstructions.md#2-scope-of-the-real-angle-classification) describe the outcome of the angle argument. We give the reduction for arbitrary real angles and the subsequent metric exclusions here.

Two different questions about supplementary angles enter the proof. We first show that two distinct **positions on the pentagon** have supplementary angles. The **frame** may still have no supplementary pair. If two frame angles are supplementary, so are the remaining two, regardless of their order on the boundary. We call such a frame *paired*. Before any restrictions from the tiles, a paired frame can have four different angles.

### Reading order

1. [Counting genuine corners](#1-counting-genuine-corners) gives the supply of each angle position.
2. [The case without a supplementary pair on the tile](#2-if-no-two-tile-positions-are-supplementary) ends with an [edge calculation for the twelfths](#3-the-twelfths-and-the-first-end-of-a-seam).
3. [The case with a supplementary pair](#4-classifying-the-remaining-real-angles) leads to the [five families and ten frame multisets](#5-the-frame-angles).
4. The [unpaired frames](#6-unpaired-frames) and [paired frames](#7-paired-frames) require separate uses of the actual side lengths.

The following links lead directly to the length arguments once the angles have been determined.

| Angle multiset | Unpaired frame | Paired frame |
| --- | --- | --- |
| A and B | Excluded by the angles | [Lowest endpoint](#a-lowest-endpoint-lemma-for-a-and-b) and [the two area equations](#family-a-and-the-two-residual-area-equations) |
| C outside the sixths and eighths | [Tenths](#tenths-on-an-unpaired-frame) only | [Two incident edges](#family-c-apart-from-the-sixths-and-eighths) |
| Fifths | [Three forbidden contacts](#fifths) | Excluded by the angles |
| Sixths | [Two cycles on every frame](#sixths-two-cycles-excluded-on-every-frame) | The same two cycles and [one more](#sixths-and-a-seam-with-no-predecessor) |
| Eighths | [Three boundary configurations](#eighths-on-an-unpaired-frame) | [Six cycles](#eighths-and-the-six-cycles) |
| Ninths | [Seven boundary edges](#ninths-and-the-seven-boundary-edges) | Excluded by the angles |

## 1. Counting genuine corners

A half-turn about the midpoint of a side of a triangular frame adjoins a second copy of the tiled triangle, making a parallelogram. Thus it suffices to consider a quadrilateral frame.

Each tile is a polygon. Indeed, take closed separating half-planes for each pair of tiles. They exist by weak separation of convex sets with disjoint interiors. Equivalently, shrink each of the two tiles toward an interior point, separate the resulting disjoint compact sets by the perpendicular bisector of a closest pair and take a limit of normalized separating lines. Intersect the frame with the half-planes containing the given tile. The resulting polygon contains that tile and its interior cannot belong to any other tile. Coverage and closedness give equality.

Measure angles in units of $\pi$. At each genuine tile vertex inside the frame omit the straight angle of a side passing through it, if present. At an ordinary wall point the genuine angles sum to one. Combine the four frame corners into a **single** group of sum two. Write $b$ for the number of genuine corners in a group and $m$ for its angle sum. A wall is a whole side of the frame. A tile edge lying along a wall in positive length lies there in its entirety, and its relative interior cannot admit another tile corner. Thus $M$ whole tile edges on the boundary give $M-4$ ordinary wall junctions.

With $N$ congruent tiles of $n$ true sides,

$$
m\in\{1,2\},\qquad 2b\ge3m,\qquad
\sum b=nN,\qquad \sum m=(n-2)N.
$$

The combined corner group has at least four angles and gives strict inequality. Thus $2nN>3(n-2)N$, so $n\le5$.

For the angle reduction assume the tiles are pentagons with one common cyclic order of angles up to reversal. Their lengths may vary independently. Fix the correspondence of the five positions on each tile, keeping different labels for equal angles at different positions. Each position occurs exactly $N$ times. A word such as $a^2bc$ records multiplicities in a group. When we specify a cycle, the letters instead give consecutive positions on a tile. We use $ab$ for the edge joining adjacent positions $a,b$, and also for its length when comparing lengths.

### Triples and positions on the boundary

A *triple* consists of three genuine angles filling a full turn. Their number $T$ satisfies the following count, which uses only that all tiles are pentagons.

$$
\sum(2m-b)=N,\qquad T\ge N. \tag{1}
$$

Only triples make a positive contribution, each giving one. If $T=N$, all ordinary straight groups have size two and all four frame corners are occupied singly. If a position occurs twice in some triple, a triple avoiding that position exists. Otherwise at least $T+1$ occurrences would be needed. A position used on the boundary likewise has to be absent from some actual triple.

A single tile at a frame corner puts both neighbors of its corner label on the boundary. Among two, three or four allowed positions of a five-cycle, at most zero, one or two positions respectively can have both neighbors allowed. In the last case the two eligible positions are adjacent. We will repeatedly use this **neighbor rule**. In particular, if just two positions appear on the boundary, the four frame corners require at least eight occurrences altogether.

Three other consequences will be useful.

* At least four positions participate in triples. Otherwise $3T\le3N$ forces equality and exhausts the three participating positions. The remaining two cannot give single occupants at all four frame corners.
* If all frame corners are single, ordinary wall junctions cannot use just one position. Take a maximal connected arc of the frame covered by one tile. It cannot cover the whole frame by convexity. A change of tile cannot occur at a single corner, so the two distinct ends of this arc would use the same position of one tile twice.
* If no ordinary wall junction exists, at most one frame corner is single. Two adjacent single corners put three consecutive walls on one tile, which by convexity would be the entire frame. At opposite single corners the corresponding tiles contain the two triangles cut out by the other diagonal. Disjoint interiors force those tiles to be exactly the two triangles, unless one tile fills the entire frame. Neither is possible. Thus the corners require at least seven genuine angles in this case.

In particular, if the two angles at the ends of every pentagon side sum to more than $1/2$, some ordinary wall junction exists. Otherwise with no single frame corner the four walls contribute four distinct pairs of end angles, of total sum greater than two. With just one single corner the tile there contributes that corner and the far ends of the two walls, with sum greater than one because its other two angles sum to less than two. The other two walls contribute two further pairs of sum greater than $1/2$ each. Again the total exceeds two. This argument permits different cyclic orders on different tiles.

### Two nonobtuse positions on the boundary

In fact, in any nontrivial polygonal convex tiling of a quadrilateral some tile contributes two distinct nonobtuse corners to the boundary. Suppose no tile does so. Every wall edge has an obtuse end. Write $E$ for the number with both ends obtuse, $r$ for the total number of obtuse sectors at the four frame corners and $s$ for the number of those sectors occupying a corner singly. An ordinary junction supplies at most one obtuse end. A corner sector supplies at most one unless single, when it supplies two. Thus

$$
M+E\le M-4+r+s,\qquad r\le3. \tag{2}
$$

Retain just the wall edges with two obtuse ends. Every single obtuse corner is incident with one of them, since otherwise its tile has two nonobtuse neighbors there. All other boundary vertices have degree at most one in the retained graph. It consists of paths, since a cycle would require four single obtuse corners.

A path with $k$ single obtuse corners has at least $k$ edges unless all its vertices are single obtuse corners. In that exceptional case the whole path, together with the next edge at either end, belongs to one tile. The far ends of these two extra edges are nonobtuse. If distinct, they violate our assumption. If they coincide, the boundary arc closes and the tile contains all four frame vertices, contradicting nontriviality. Consequently $E\ge s$, in conflict with (2).

### An acute position absent from the triples

Suppose $u<1/2$ is an angle position missing from all actual triples. Then

$$
u=2/5\qquad\text{or}\qquad 3u+v=2
\quad\text{for some tile angle }v. \tag{3}
$$

To prove this, suppose neither equality holds. Each group contains at most $2b-3m$ occurrences of $u$. For a straight group only $b=2$ needs checking and $2u<1$. For a full turn the sizes three, four and five are covered respectively by absence from triples and the two excluded equalities. All larger sizes give the bound automatically. Summing the bounds gives $10N-9N=N$, so equality holds everywhere.

An ordinary wall group must now be $u(1-u)$ or $u^3$. The possible combined frame words are $u^2vw,u^4v,u^6$. A second nonobtuse position must occur on the boundary, hence at a frame corner. This excludes $u^6$. In the first word take $v\le1/2$. Then $w>1/2$ and neither $v$ nor $w$ is supplementary to $u$. Each occurs only once on the boundary. In the second word $v$ is again the other nonobtuse position and occurs only once.

Both words have at least two single $u$ corners on different tiles. Each neighbor of $u$ must therefore occur at least twice on the boundary. Both neighbors must be supplementary to $u$. From a single $u$ follow a wall to such a neighbor. It cannot be a frame corner, so the next tile starts at $u$ and ends at another supplement. We can never reach the next frame corner. This proves (3). In particular **every angle at most $1/3$ occurs in a triple**.

### How many obtuse positions?

Each triple contains at least two obtuse angles. If the tile has at most two obtuse positions, it has exactly two, $T=N$ and all their occurrences are used in triples. Each frame corner has one nonobtuse occupant, hence all are right. Ordinary wall junctions likewise consist of two right angles. A single corner and its two neighbors give three consecutive right angles, leaving angles $u,v>1/2$ of sum $3/2$. This is family A below, and the frame is rectangular.

Otherwise there are exactly three obtuse positions by (2). Both other positions occur on the boundary. They cannot both be right, for then all angles would be at least $1/2$, the four frame corners would be single right angles and only those two right positions could occur on the boundary. The neighbor rule excludes this.

## 2. If no two tile positions are supplementary

Suppose that no two **distinct** positions sum to one. Then $T>N$. Otherwise every ordinary wall junction would consist of two copies of the unique possible right position and every frame corner would be single, contradicting Section 1.

A triple cannot use three distinct positions, since the unused two would then sum to one. The repeated position must be obtuse. All three obtuse positions are repeated somewhere, since two positions could supply at most $2N<2T$ such occurrences. For each repeated position select one actual triple in which it is repeated. If $z$ is the third position in that triple, the repeated angle is $F(z)=1-z/2$.

### Five possible chains

If two repeated positions point to the same third position, they have equal values. When the three positions are distinct, taking one of each gives sum two, leaving a supplementary pair. When the third is one of the two, both values are $2/3$. Any cycle under the chosen relations has that value too, since

$$
F(z)-2/3=-(z-2/3)/2.
$$

There can be at most two such positions, since three copies of $2/3$ at distinct positions would leave a supplementary pair. All other positions form two chains starting with the two nonobtuse roots. Include the root in the chain length. If their lengths are $i,j$ and there are $k$ fixed positions, then $i+j+k=5$. Applying $F$ along the chains and using the sum three gives this table. Coordinates list positions, with no prescribed cyclic order.

| $(i,j,k)$ | Angles $(a,b,c,d,e)$ | Range from the two roots |
| --- | --- | --- |
| $(1,4,0)$ | $(3/4-5t/8,t,1-t/2,1/2+t/4,3/4-t/8)$ | $2/5\le t\le1/2$ |
| $(2,3,0)$ | $(1-3t/2,1/2+3t/4,t,1-t/2,1/2+t/4)$ | $1/3\le t\le1/2$ |
| $(1,3,1)$ | $(5/6-3t/4,t,1-t/2,1/2+t/4,2/3)$ | $4/9\le t\le1/2$ |
| $(2,2,1)$ | $(2/3-t,2/3+t/2,t,1-t/2,2/3)$ | $1/6\le t\le1/3$ |
| $(1,2,2)$ | $(2/3-t/2,t,1-t/2,2/3,2/3)$ | $1/3\le t\le1/2$ |

In the first row $t=2/5$ already gives a supplementary pair. The remaining first row and the third row have every angle greater than $2/5$. All four frame corners must be single and ordinary junctions can only repeat the right position. In the fifth row $t=1/3$ gives a supplementary pair and $t=1/2$ again has minimum greater than $2/5$. In between, the minimum exceeds $1/3$ and no position is right. There is no ordinary wall junction, while at most five angles fit the four corners. This contradicts Section 1.

Call the second and fourth rows $U$ and $V$. Removing the values already giving supplementary positions leaves

$$
U:\quad 1/3\le t<1/2,\quad t\ne2/5,\qquad
V:\quad 1/6\le t<1/3,\quad t\ne2/9 .
$$

The two smallest positions are $a,c$. Their sums are $1-t/2$ and $2/3$ respectively. Thus every adjacent pair exceeds $1/2$ and a genuine ordinary wall junction must occur. This forces a straight word actually available to that row.

### The line $U$

In a straight word of length at least three no obtuse position fits. The least obtuse value $e$ satisfies $e+2a>1$ and $e+2c>1$. Mixtures of the two small positions fail because $a+2c=1+t/2>1$ and $2a+c=2-2t>1$. Only $a^2,a^3,c^3$ can be straight, giving $t=1/3$ or $4/9$. Relabel the first of these points in increasing order. The last column gives every possible combined corner word, each of length at least four.

| $t$ | Angles | Straight words | Combined corners |
| --- | --- | --- | --- |
| $1/3$ | $(4,6,7,9,10)/12$ | $a^3,b^2$ | $b^4,abc^2,a^2cd,a^2be,a^3b^2,a^6$ |
| $4/9$ | $(6,15,8,14,11)/18$ | $a^3$ | $ace^2,ac^2d,a^2c^3,a^6$ |

In the first row start with four, five or six copies of $4$ and make up the difference from $24$ by the increments $2,3,5,6$. In the second row the odd entries $b,e$ occur in pairs. A pair involving $b$ leaves too little for two more angles. Two $e$ leave precisely $a+c$. Otherwise solve $3A+4C+7D=18$ in nonnegative counts with at least four occurrences.

In either row the four-letter words demand more distinct single occupants than the neighbor rule permits, even allowing every label in the ordinary straight words. The longer words have at most two positions available on the whole boundary yet fewer than eight corner occurrences. This excludes $U$.

### The line $V$

Here $d+c>1$, $b+a>1$, $b+2c>1$, and a straight $bc$ would give a forbidden supplementary pair. Also $e+a>1$ and $e+2c\ge1$, with equality only at $t=1/6$. Among words using just $a,c$, two $a$ allow only $a^2$ since $2a+c>1$. With one $a$ and $C$ copies of $c$ we need $(C-1)t=1/3$, so $C=3,t=1/6$. Pure powers $c^k$ give $k=4,5,6$. Only $t=1/6,1/5,1/4$ remain.

For $t=1/k$, $k=4,5$, in units of $1/(6k)$ the five values are

$$
(4k-6,\ 4k+3,\ 6,\ 6k-3,\ 4k).
$$

Only $c^k$ is straight. In a combined corner word the odd entries $b,d$ occur an even number of times. Two of them and two more smallest entries exceed $12k$, except for $b^2c^2$ at $k=5$, where the remainder two cannot be filled. Write $A,C,E$ for the remaining counts. Then

$$
(2k-3)A+3C+2kE=6k.
$$

Reduction modulo three gives $A+E\equiv0\pmod3$, and $5(4k-6)>12k$ gives $A+E\le4$. For $A+E=3$ we get $C=A$. Dropping the three-letter word $e^3$ leaves

$$
ace^2,\qquad a^2c^2e,\qquad a^3c^3,\qquad c^{2k}.
$$

The first two allow only one position to be single, yet at least three single corners are required with no position occurring three times. The third has only two positions on the boundary and fewer than eight corner occurrences. The last has just one boundary position, so cannot supply even a single wall edge. Only $t=1/6$ is left.

## 3. The twelfths and the first end of a seam

We now exclude the last point of Section 2 for **arbitrary lengths**. Rename the positions

$$
(a,b,c,d,e)=(2,6,8,9,11)
$$

in units of $15^\circ$. The straight words are $bb,aac,aaab,a^6$. Full words are unions of two straight words or one of

$$
ccc,\quad abcc,\quad bdd,\quad a^3dd,\quad a^2de,\quad aee .
\tag{4}
$$

Indeed the number of odd entries is zero or two, after which the count of $c$ leaves an equation in $2,6$. Write $U$ for the four corners together, of length at least four.

First $a,b$ must be adjacent. Otherwise every wall edge uses at least one of $c,d,e$. Each ordinary point supplies at most one such end. The combined corners have at most two such angles, each supplying at most two ends. Thus $M\le M-4+4$ is tight. Every ordinary point is $aac$, and two large corners are single with neighbors $a,b$. Two single $c$ corners require two different occurrences of $b$, since a $b$ position cannot have $c$ on both sides. Both must lie in $U$, but $2c+2b>24$. If an odd entry occurs, $U$ is $a^3dd$ or $a^2de$ and offers no $b$ at all.

### Sending the negative weights

There are six cycles starting with $ab$ up to reflection. Give each occurrence the indicated weight according to its position. The sum on a tile is zero. Substitution of the short lists above gives just one negative group in each row. At such a point write $xy/zt$ for two tile sides following the same ray, with their starting labels first.

| Cycle | Weights on $a,b,c,d,e$ | Only negative group | Ray to use |
| --- | --- | --- | --- |
| $abdce,abecd,abedc$ | $(2,0,-1,0,-1)$ | $ccc$ of weight $-3$ | $cd/ct$ where $t$ is the other neighbor of $c$ |
| $abced$ | $(2,2,-2,-1,-1)$ | $ccc$ of weight $-6$ | Each $cb$ arm sends two |
| $abcde$ | $(2,0,0,-1,-1)$ | $bdd$ of weight $-2$ | $ba/dc,bc/de,dc/de$ |
| $abdec$ | $(2,2,0,-3,-1)$ | $bdd$ of weight $-4$ | $ba/db,db/de,db/db$ |

In the first row three $cd$ arms cannot pair among themselves. In the last two rows inspect the ray along $ba$. If it does not give the first indicated pair, it meets $de$, and the other two rays give one of the listed pairs. Select one eligible ray, except in the second row where all three $cb$ arms send two each.

Move the deficit to the **first** endpoint reached along the ray, or to the common endpoint for a tie. This raises the source weight to zero and subtracts the amount at the receiver. Unequal edges end the transfer at a T-junction. At most one such unequal ray can end at a given point. The through side is unique, and the directed labels in a row of the table never include both orientations of one side. Thus only one end of that through side could have been the source. In the second row a ray with two $cb$ arms transports **four** units even when only the shorter arm has ended.

### Checking capacities away from the frame corners

1. In the first row $t=a$ or $e$. With unequal lengths only $a$ can arrive first, and any straight word containing it has weight at least three. Equal lengths give $d$ together with $a$ or $e$. The only groups available are $a^2de$ and $a^3dd$, with weights three and six. Each $d$ can receive only once along its $dc$ side.
2. In the second row a $cb/ce$ ray must stop at $b$ first. No straight word has $e$ and no full word has $b,e$ together. An equal $cb/cb$ pair uses two $b$ occurrences, each paying two at its unique $bc$ side. Full words with two or more $b$ have sufficient weight by (4) and the unions of straight words. An unequal arrival uses a $b$ in $bb$ or $aaab$, with weight at least four. Once this $b$ has received the transfer there are fewer than two unused $b$ occurrences, so an equal pair cannot arrive as well.
3. In the third row $c,e$ cannot occur together. Tied arrivals therefore use $a,c$, with a distinct $ab$ incidence paying two each time. Full words containing $a,c$ have no negative-weight position. An unequal arrival uses $a$ or $c$ in a straight word of weight at least four, with room for at most one tied $a,c$ arrival in addition.
4. In the fourth row ties occur at $a,b$ or $b,b$ and use the particular $ab$ or $bd$ incidences of their endpoints. Each pair pays four. In a full word containing such a pair every contributing $a,b$ is available at weight two and can pay only once. An unequal arrival uses $a$ or $b$. Straight words $aac,a^6$ cannot receive a tied pair, $aaab$ can receive one and retain four, and a tie at $bb$ already uses both $bd$ incidences.

### Strictness on the boundary

Only ties can reach the frame. At a frame corner the two endpoint angles of a tie must sum to less than twelve. If $U$ has no odd entry, denote its counts by $A,B,C$. A single $c$ corner would require both $a,b$ as its neighbors in addition to $a,b$ being adjacent, a triangle in a five-cycle. Thus every corner contains $a$ or $b$, and

$$
A+B\ge4,\qquad A+3B+4C=12.
$$

If $C=2$ then $A=4$, and if $C=1$ then $A\ge2$.

For $U=b^4$ follow an $ab$ edge from a single $b$ to an ordinary wall point containing $a$. There is no possible incoming transfer there in rows one and two. In row three $aac$ loses at most two, and in row four $aaab$ loses at most four. Each possible straight word there thus retains positive weight.

For every other $U$ without an odd entry the first two rows have no corner transfers and retain $2A-C>0$ and $2(A+B-C)>0$. The third loses at most $2C$ from $2A$, still leaving a positive amount. In the fourth a tie at a corner must use $a,b$. To exhaust the weight every corner would have to contain such a pair, giving at least $4(2+6)>24$.

If $U$ has odd entries it is $a^3dd$ or $a^2de$. In the first row only the former can receive a corner transfer along an $a,d$ pair. Two such transfers would leave at most three corners from five occurrences. Thus positive weight remains. The second and third rows have positive weight and no possible corner transfer. In the fourth row the corner weight is zero with no transfers, but a single $a$ must bring its neighbor $c$ to an ordinary wall point $aac$, retaining all four units.

The resulting weights are nonnegative everywhere and strictly positive somewhere, contradicting their total zero. This proves the exclusion for the twelfths. Sections 1–3 now show that a pentagon tiling of a convex quadrilateral with one cyclic angle order always has **two distinct supplementary tile positions**.

## 4. Classifying the remaining real angles

We prove that only the following five multisets can occur. The table does not prescribe a cyclic order.

| Family | Angles in units of $\pi$ | Conditions |
| --- | --- | --- |
| A | $1/2,1/2,1/2,u,v$ | $u+v=3/2,\ u,v>1/2$ |
| B | $1/3,1/3,2/3,u,v$ | $u+v=5/3,\ u,v>2/3$ |
| C | $t,1/2,1-t,(1+t)/2,1-t/2$ | $0<t<1/2$ |
| Fifths | $(2,2,3,4,4)/5$ | |
| Ninths | $(2,4,6,7,8)/9$ | |

Family A has been dealt with in Section 1 as far as angles are concerned. In every other case the supplementary pair consists of an acute and an obtuse position. Denote the five positions by

$$
x,z,A,B,C,\qquad
A=1-x,\quad B=1-r,\quad C=1-s,\qquad
0<x<1/2,\quad 0<r\le s,\quad r+s=z\le1/2.
\tag{5}
$$

The letters $A,B,C$ in this section denote the obtuse positions. Both $x,z$ occur on the boundary. Thus some actual triple avoids $z$. A list of numerical triples is used only to bound the possibilities for such an actual group. In particular, repetition in an actual triple requires a different triple avoiding the repeated position.

### Equal acute angles

Suppose $x=z$, with the two positions distinguished as $X,Z$. Then $B,C>A$, and a straight group can only consist of small angles or pair a small angle with $A$.

If $x<1/3$, all three obtuse angles exceed $2/3$. Each group contains at most $m$ obtuse angles. Since there are $3N=\sum m$ of them, every group attains its bound. At the four corners we need two obtuse angles and at least two small ones. The two supplements sum to at most $2x$, with equality only for $AA$. The four corners are therefore single, with at least two distinct single labels among just three boundary positions $X,Z,A$. This violates the neighbor rule.

The value $x=1/3$ gives family B. For $x>1/3$ the four corners contain four or five angles. Three obtuse angles and a small one would exceed two, and two obtuse angles would give the same impossible word as above. With one obtuse angle $W$, exactly three small ones are needed since $1-x+4x>2$. Also $W\ne A$, so $W$ occurs on the boundary just once. With at most four positions on the boundary the three single small corners must have one label, adjacent to $W$ on the tile. They would bring three distinct occurrences of $W$ to the boundary.

Consequently there are five small angles, $x=2/5$, and $T>N$ by (1). If $r<s$, we have $B>4/5>C$ and $A=3/5$. A triple avoiding $C$ cannot be formed. With no $B$ its sum is at most $9/5$, with one $B$ the other two sum to $4/5,1$ or $6/5$, and two $B$ already give too much with a smallest angle. Hence $T\le N$, a contradiction. This leaves $r=s=1/5$, the fifths.

### A right angle at the other nonobtuse position

Let $z=1/2$. A triple using $x$ must be $xBB$ since $x+A=1$ and $2s\ge r+s>x$. It gives $r=x/2$ as desired. Otherwise (3) gives

$$
x>1/3,\qquad x=2/5\quad\text{or}\quad 3x-1\in\{r,s\}.
$$

The supplements of the three obtuse angles in a triple avoiding $z$ must sum to one. Since $x+r+s<1$, $3x>1$ and $2r\le1/2$, only $AAB,AAC,ACC,CCC$ are possible.

The first two require $1-2x\in\{r,s\}$. Unless $x=2/5$, the distinct numbers $1-2x,3x-1$ would sum to $x$ instead of $1/2$. At $x=2/5$ the smaller supplement is $r=1/5$. The word $ACC$ gives $2s=1-x$, again yielding $r=x/2$. If every triple avoiding $z$ is $CCC$, then $s=1/3,r=1/6$. A triple avoiding $C$ would have to be $zAA,zAB$ or $zBB$, requiring respectively $x=1/4,x=1/3$ or $r=1/4$, all impossible. We have proved $r=x/2$, giving family C with $t=x$.

### The smaller acute angle has a supplement, with $x\le1/3$

Assume $x<z<1/2$. By (3) an actual triple uses $x$. As above this can only be $xBB$, so

$$
r=x/2,\qquad s=z-x/2.
$$

An actual triple avoiding $B$ must exist. Substituting the remaining four angles gives

| Triple | Equation |
| --- | --- |
| $AAz$ | $z=2x$ |
| $AAC$ | $z=1-3x/2$ |
| $CCC$ | $z=1/3+x/2$ |
| $AAA$ | $x=1/3$ |

Indeed $ACC,zCC$ would give $z=1/2,z=x$, and $zAC$ would require $r=x$. The second row is already out of range.

**The line $z=1/3+x/2$.** Here $x<1/3$ and $C=2/3$. Except at $z=2x$ we claim that in each group the count of $A$ is at most that of $x$. Two $A$ leave $2x$ and only two $x$ can fill it. Three $A$ exceed two. A single $A$ without $x$ cannot fill a straight angle and needs $1+x$ to complete a turn. Adding $B$ leaves $3x/2<z$, adding $C$ leaves $1/3+x$ strictly between $z$ and $2z$ and smaller than $C$, and using only $z$ fails since $2z<1+x<3z$. Thus the claim holds. The total counts of $A,x$ are equal, whereas the actual triple $xBB$ gives strict inequality.

**The endpoint $x=1/3$.** Here $A=2/3,B=5/6,C=7/6-z$ with $1/3<z<1/2$. No straight group contains $C$. Two $C$ leave $2z-1/3$ strictly between $z$ and $2x$, smaller than any obtuse angle. A single $C$ leaves $5/6+z$ strictly between consecutive multiples $7/6,8/6$ of $1/6$. Thus a group containing $C$ must also contain $z$. Equal global counts force equal counts in every group. Since $z$ is on the boundary and cannot now occur at an ordinary junction, the four corners together contain $zC$. This leaves $5/6$, which can only be $B$ once the counts of $z,C$ agree. Three angles do not suffice.

**The line $z=2x$.** We have $0<x<1/4$ and $C=1-3x/2<A<B$. Unless $x=2/9$, no group can use three obtuse angles. Indeed $A+2C=3-4x>2$, while $3C$ either exceeds two or leaves $0<9x/2-1<x$. The global count forces exactly $m$ obtuse angles in every group. Only $xA$ is straight. The four corners must include $z$, and for the two obtuse positions their remaining sums in units of $x$ are

$$
\begin{array}{c|rrrrrr}
&AA&AB&AC&BB&BC&CC\\ \hline
\text{remainder}&2&3/2&5/2&1&2&3.
\end{array}
$$

Only $xzC^2$ contains $z$ and has length at least four. This requires three single labels with $B$ absent from the boundary. Thus only $x=2/9$ survives, giving the ninths.

### The smaller acute angle has a supplement, with $x>1/3$

Now $1/3<x<z<1/2$. Every triple contains two or three obtuse angles. For a triple with one small angle, the other two supplements must sum to that small angle. For three obtuse angles their supplements must sum to one. Using $r+s=z$, $r<1/4$ and $x+z<1$ gives the whole list.

| Possible triple | Required equation |
| --- | --- |
| $zBC$ | Always |
| $xBB$ | $r=x/2$ |
| $zAB$ | $s=x$ |
| $zBB,zCC$ | $r=s$ |
| $AAB$ | $r=1-2x$ |
| $AAC$ | $s=1-2x$ |
| $ACC$ | $s=(1-x)/2$ |
| $CCC$ | $s=1/3$ |

**If $xBB$ occurs**, then $x/2<s<(1-x)/2$. Only $AAC$ can avoid $B$. Hence

$$
s=1-2x,\qquad z=1-3x/2,\qquad 1/3<x<2/5.
$$

The only straight word is $xA$. The combined corners have counts $(p,q,h,k,l)$ of $(x,z,A,B,C)$, with $q\ge1$ and total count four or five. Write

$$
K=q+h+k,\qquad D=2p-3q-2h-k+4l,\qquad K+Dx/2=2.
$$

For $K=1,3$ this requires $5<2/x<6$ to be an integer. For $K=5$ each summand exceeds $2/5$. For $K=4$ we need $D=-11,x=4/11$. A fifth summand would give $D\ge-10$, so the sole word is $z^3A$. For $K=2$ we have $D=0$. When $q=1$, parity gives $h=0,k=1$, leaving $x^2zB$. When $q=2$ we solve $p+2l=3$, giving $xz^2C,x^3z^2$.

The word $z^3A$ has two single labels among three boundary positions. Each of $x^2zB,xz^2C$ has three single labels among at most four positions. For $x^3z^2$ the only boundary positions are $x,z,A$. A single $z$ would coexist with a single $x$. Otherwise the three single $x$ corners must each bring a $z$ to the boundary since both neighbors of $x$ must occur there. Only two are available.

**If $x$ occurs in no triple**, then (3) gives $x=2/5$ or $3x-1\in\{r,s\}$. Some actual triple avoids $z$, so we need one of the last four rows. Suppose first $x\ne2/5$. The first two of those rows give either $x=2/5$ or $r+s=x$. For the other two, the following are the intersections with the two equations from (3).

| Actual triple | $r=3x-1$ | $s=3x-1$ |
| --- | --- | --- |
| $ACC$ | $s=(1-x)/2,\ 1/3<x<2/5$ | $x=3/7,\ 1/7<r<3/14$ |
| $CCC$ | $s=1/3,\ 1/3<x<7/18$ | $x=4/9,\ 1/9<r<1/6$ |

In each cell $s\ne x$, $r\ne s$, and the two last rows of the triple table cannot hold simultaneously. Hence only $zBC$ can accompany the indicated triple. This contradicts the repetition of $C$.

For $x=2/5$, the option $s=1/5$ would give $z\le2/5$. The options $s=3/10,1/3$ force the same excess of $C$. We are left with

$$
r=1/5,\qquad A=3/5,\quad B=4/5,\quad C=6/5-z.
$$

The only actual triples can be $AAB,zBC$, using one $B$ each. Hence $T=N$, all $B$ are spent, and the four frame corners are single. The straight word $xA$ forces $z$ to a corner. Two $C$ or one $C$ with $A$ give too much since $C>7/10$. Two $A$ leave only two $x$, and four small angles give too little. With one obtuse angle we obtain just $x^2zC$ or $z^3A$ at $z=7/15$ for the latter. Both fail the neighbor rule as before. This finishes $x<z<1/2$.

### The larger acute angle has a supplement

Let $z<x<1/2$. If $x\le1/3$ it occurs in a triple, which must be $xCC$ since $2r\le z<x$ and $r+s<x$. This gives $s=x/2$. In a triple avoiding $C$ only $AAA,AAB$ remain, as $r=z-x/2<x/2$. The latter requires $r=1-2x\ge1/3$. Thus $x=1/3$ and

$$
1/6<z<1/3,\qquad A=2/3,\quad B=7/6-z,\quad C=5/6.
$$

A straight word cannot contain $B$. Two $B$ leave $2z-1/3$ strictly between zero and $z$. One $B$ leaves $5/6+z$ strictly between consecutive multiples $1,7/6$ of $1/6$. As at the earlier endpoint, $B$ requires $z$, and equality of global counts forces equal counts in every group. Then the four corners together have only $BzC$, a contradiction.

Suppose $x>1/3$. We first prove

$$
r=1-2x. \tag{6}
$$

A triple avoiding $z$ must be one of $AAB,AAC,ACC,CCC,xCC$. Here $x+z<1$ excludes $ABC$ and $2r\le z<x$ rules out $xBB$. The first word gives (6). In its absence the last three words would repeat $C$ and require a triple avoiding $C$. Only $zBB$ is then possible. This gives $r=s$, incompatible with $ACC,CCC,xCC$ since they would require respectively $x+z=1,z=2/3,z=x$.

Thus every triple avoiding $z$ is $AAC$, so $s=1-2x$. If $r=s$ we have (6). Otherwise triples using $z$ are all $zBC$, since $x>z$ and $r<s$. Every triple uses one $C$, so $T=N$ and no $C$ remains on the boundary. The position $x$ occurs in no triple. In (3), $v=A,B,C$ would give $x=1/2,z=x,x=2/5$, respectively. Thus

$$
x=2/5,\qquad 1/5<z<2/5,\qquad A=3/5,\quad B=6/5-z,\quad C=4/5.
$$

All ordinary junctions have two angles, necessarily $xA$, and all four corners are single. One of them must use $z$. With $C$ absent there is at most one further single label. Using $x$ alongside $z$ gives too little. Using $A$ requires $k(3/5-z)=2/5$ for an integer $1\le k\le4$, impossible since $1/5<3/5-z<2/5$. Using $B$ gives too much with one or two $z$, too little with three or four. This proves (6).

Since $r<x/2$ we now have $x>2/5$. If $x$ occurs in no triple, (3) would again give $x=1/2$, $x=2/5$ or $z=x$. Thus $xCC$ occurs, $s=x/2$, and we reach the line

$$
(a,b,c,d,e)=(x,z,A,B,C)=(x,1-3x/2,1-x,2x,1-x/2),
\qquad 2/5<x<1/2.
$$

**An integer bound along the last line.** For a group with counts $n_a,\ldots,n_e$ set

$$
\begin{aligned}
S&=2n_a+2n_b+3n_c+4n_d+4n_e,\\
W&=2n_a-3n_b-2n_c+4n_d-n_e,\\
L&=n_b+n_c+n_e.
\end{aligned}
$$

Then $m=S/5+(x-2/5)W/2$ and $S-W=5L$. If the integer $E=5m-S$ is positive, then $0<E<W/4$. Substituting $W=5m-E-5L$ gives $m-L>E$. Hence $m=2,E=1,L=0$. But then $S=9$ and $S=2n_a+4n_d$ is even. Thus $S\ge5m$. Summing over all groups gives $15N$ on each side. Every group has $W=0,L=m$.

For a straight group the sole word is $ac$. For a full turn allocate two occurrences to $b,c,e$ in the six ways $bb,cc,ee,bc,be,ce$ and solve $W=0$ for the rest. The list is

$$
ccd,\quad bde,\quad aee,\quad abbd,\quad aacc,\quad aabe,\quad aaabb.
$$

Only the last four have enough angles for the frame corners. The words $abbd,aabe$ require three single labels among at most four visible positions. The word $aacc$ allows only two on the boundary. For $aaabb$ at least three single corners are required but only one label can supply them, as only $a,b,c$ are visible. The three single $a$ would each bring a $b$ to the boundary, exceeding the two available. This exhausts (5) and proves the five-family assertion.

## 5. The frame angles

We shall obtain just the following **necessary** multisets for the four angles, expressed here in degrees. Angles alone do not assert the existence of any of the tilings.

| Paired | Unpaired |
| --- | --- |
| $45,45,135,135$ | $45,45,112.5,157.5$ |
| $45,90,90,135$ | $45,90,112.5,112.5$ |
| $60,60,120,120$ | $60,60,90,150$ |
| $60,90,90,120$ | $72,72,72,144$ |
| $90,90,90,90$ | $80,80,80,120$ |

Family A gives a rectangle. In B neither of the angles $u,v>2/3$ occurs in a straight group. Two such angles and two more exceed two. One such angle leaves a sum strictly between $1$ and $4/3$, which cannot be supplied in thirds. Thus the whole boundary uses only the two positions of value $1/3$ and the one of value $2/3$. The individual frame angles are $1/3,2/3$ twice each.

### An integral weight in family C

Use letters $a,b,c,d,e$ in the order of the **multiset** in Section 4. For an actual group with counts $A,B,C,D,E$ put

$$
W=2A-2C+D-E,\qquad 2m=B+2C+D+2E+tW. \tag{7}
$$

In particular $tW$ is integral, and the sum of $W$ over the tiling is zero. If $0<t<1/3$, the two negatively weighted positions $c,e$ exceed $2/3$. There can be at most two such angles in a group, so $W\ge-4$. A negative $W$ would give $tW=-1$ and $t=1/4$. If $1/3<t<1/2$, there are at most three such angles and $W\ge-6$. A negative $W$ would give $tW=-1$ or $-2$, possible only at $2/5$ in this interval.

Outside $t=1/4,1/3,2/5$ every group therefore has weight zero. For $E=0,1,2$ in (7) solve $2A+D=2C+E$ and $B+2C+D+2E=2m$. The straight words are $ac,bb$. The full turns are

$$
aee,\qquad bde,\qquad cdd,\qquad a^2c^2,\qquad ab^2c,\qquad b^4.
$$

The last three are the only candidates for the four frame corners. All corners are single and just three positions are visible, so only one can be single. The frame must be a rectangle with four single $b$.

### The five fixed multisets

For the three exceptions in C and the two fixed families, relabel in increasing order, breaking ties once for the whole tiling. Use units of $\pi/q$ for denominator $q$. In the last column digits represent the **four frame angles**, each possibly composed of several tile angles. To obtain it, form the positive sums below $q$ and keep four of total $2q$ in nondecreasing order.

| $q$ | Tile positions $a,b,c,d,e$ | Straight words | Candidate frame angles |
| --- | --- | --- | --- |
| $5$ | $2,2,3,4,4$ | $ac,bc$ | $2233,2224$ |
| $6$ | $2,3,4,4,5$ | $ac,ad,bb,a^3$ | $2235,2244,2334,3333$ |
| $8$ | $2,4,5,6,7$ | $ad,bb,a^2b,a^4$ | $2257,2266,2446,2455,4444$ |
| $9$ | $2,4,6,7,8$ | $ad$ | $2277,2268,2448,2466,4446$ |
| $10$ | $4,5,6,7,8$ | $ac,bb$ | $4466,4556,5555,4448,4457$ |

In family C the parameter values $t=1/4,1/3,2/5$ give the rows $q=8,6,10$ respectively. For instance, in eighths, if the smallest frame angle is at least four then all four are four. Otherwise the first is two, the next two or four, leaving twelve or ten. In ninths the odd value seven must occur twice if at all. In tenths four copies of four leave just four units to distribute.

* In fifths $2233$ needs two distinct single labels among three boundary positions, impossible.
* In ninths $2277$ would have only $a,d$ visible yet all four corners single. Section 6 below eliminates $2268,2448,2466$ by boundary incidences alone.
* In tenths two supplementary pairs can use just $a,b,c$ and all corners are single. This gives only $5555$. The unpaired option $4457$ needs three single labels with $e$ absent, also impossible. The remaining $4448$ already occurs in fifths.

These reductions and the ninths argument below give the ten multisets displayed above. At $t=2/5$ in family C we shall also need the full word containing $d,e$ in tenths. Their sum is fifteen, leaving just five, so only $bde$ works. This follows directly even though (7) need not force every weight to vanish at this parameter.

## 6. Unpaired frames

A **protected** position is one that cannot occur in a straight word. It cannot lie at an ordinary wall junction or end first on a common ray in the relative interior of another edge. A frame corner must be checked separately. We use $xy/zt$ for two whole edges starting on the same ray at the indicated $x,z$ ends. They are *synchronized* if their far endpoints coincide.

First we finish the angle reduction for the ninths. The metric proofs that follow use congruence when passing from an inequality on one tile to an inequality between different tiles. We specify the stronger hypothesis of similarity only where that suffices. Labels of equal angles are fixed throughout each argument, including across reflected copies.

### Ninths and the seven boundary edges

Let $(a,b,c,d,e)=(2,4,6,7,8)$ in units of $\pi/9$. The sole straight word is $ad$. In the unpaired lists there is no $d$ at any frame corner. The possible decompositions are

$$
2:a,\qquad 4:b,aa,\qquad 6:c,ab,aaa,\qquad 8:e,ac,bb,aab,aaaa.
$$

For one whole wall consider the tile angles touching that wall at its two ends. At each intermediate junction there is one $a$ and one $d$. For $J\in\{b,c,e\}$ this gives three rules.

1. The two end angles cannot both be $a$. All edges would be $ad$, yet two extra $a$ would be needed.
2. With ends $a,J$, the $J$ end uses $Ja$. Indeed the numbers of $aJ,dJ$ edges have sum one and difference one. If the tile has no $ad$ edge, this wall consists of just $aJ$.
3. With ends $J,J$ the two numbers have sum two and difference zero. Thus $J$ has neighbors $a,d$. The tile cannot also have $ad$, which would form a triangle in the five-cycle. The wall consists of $Ja$ and $dJ$ in some order.

In particular the same occurrence in a two-sector corner cannot be the end angle on both walls.

**Suppose the tile has $ad$.** Let $J$ be the other neighbor of $a$. From any single $a$ corner the two adjacent corners must both present $J$ on their respective walls.

* For $2268$ the two single $a$ are opposite. Both other corners must present $J$ on both sides. A six can use only one $b$, an eight only one $c$, and a six cannot use $e$.
* For $2448$ only $J=b$ can serve two corners. Write the cycle as $abUVd$ with $U,V$ the two labels $c,e$. At least one adjacent corner is a single $b$. If $U=e$ it brings a single $e$, which brings $c$, with nowhere to go. If $U=c$, the eight must be $ac$, so both corners next to the single $a$ are single $b$. They bring two $c$, with space for only one.
* For $2466$ there is no $e$ on the boundary. If $J=c$ the neighbors of the single $a$ are both single $c$. Their next neighbor on the tile is $e$ or $b$. The latter would require the sole four to be a single $b$, which in turn brings $e$. Thus $J=b$. Again no $b$ can be single since it brings $e$ directly or through a single $c$. The four is $aa$ and the frame order has to be $a,ab,aa,ab$. Each $ab$ faces $a$ on both sides and so would have to present $b$ on both sides.

**Suppose the tile has no $ad$.** From a single $a$ its two distinct neighbors in $\{b,c,e\}$ are reached directly at the adjacent corners.

* For $2268$ the two tiles with single $a$ already contribute at least $2(2+4+6)>18$ to the corners. Occurrences on different tiles count separately even at the same point.
* For $2448$ the neighbors cannot be $c,e$ since both would require the same eight. If they are $b,e$, the single $b$ and single $e$ bring $c$ along the remaining part of the five-cycle. Hence they are $b,c$, giving $ac$ at the eight and a single $b$ at a four. The absence of $e$ from the boundary forbids adjacency of $b,e$, leaving only $abdec$. The $ac$ presents $c$ toward the single $a$, hence $a$ on the other side. The opposite four must also be single $b$. Both single $b$ use $ba$ away from their common wall, on which each must now use $bd$. This violates rule 3.
* For $2466$ the two neighbors are $b,c$. The single $c$ cannot neighbor $e$, forcing $abedc$. Hence $b$ is adjacent to $e$ and cannot be single. The four is $aa$, the other six is $ab$ and the latter again faces $a$ on both walls.

**The remaining frame $4446$.** Denote the four corners in order by $A,B,C,D$, starting with the six. Let $j$ of $B,C,D$ use $aa$. If any two single $b$ are adjacent, rule 3 gives $a,d$ as the neighbors of $b$. If only $C$ uses $aa$, then $b$ neighbors $a$ by rule 2. Its other neighbor cannot be $e$ and cannot be $c$, for both $B,D$ would then bring a $c$ to $A$. If $j=2$, the split corners must be $B,D$ by rule 1, so $A$ can present no $a$ on either wall and must be single $c$. Then $a$ neighbors $b,c$ and neither of the single labels $b,c$ can neighbor $e$. This leaves only $d$ as a possible neighbor of $e$. Finally $j=3$ violates rule 1.

We now know $b$ has neighbors $a,d$, giving just $abdce,abdec$. In either cycle $c$ neighbors $e$ and cannot be single at $A$. Thus only $ab,bd$ are wall edges. Let $m$ count ordinary wall junctions. Each supplies one $d$, and each single $b$ uses a $bd$, so $m\ge3-j$. Every wall edge has one $b$ end. Equating the number of $b$ ends to the number of $a,d$ ends gives

$$
\begin{array}{ll}
A=ab:& 2(3-j)+1=2m+2j+1,\\
A=aaa:& 2(3-j)=2m+2j+2.
\end{array}
$$

The middle $a$ in $aaa$ supplies no end. The bound on $m$ permits only $A=ab,j=0,m=3$. We have exactly seven wall edges. Traversing from the $a$ sector at $A$, the first wall is $ab$ and each of the other three is a $bd$ followed by an $ab$. This completes the angle-only part of Section 5.

For congruent tiles write $x=|ab|,y=|bd|$. Thus $AB=x$ and $BC=CD=DA=x+y$. In triangle $BCD$ the angles at $B,D$ are both $50^\circ$, leaving $30^\circ$ at each in triangle $ABD$. This would give $AB=AD$.

**Arbitrary positive scales.** At every ordinary $ad$ junction the two inward edges end in $c,e$ in some order. Both are protected, hence the edges are synchronized. The following argument also explains the more general obstruction in [Pentagon obstructions, Section 3](Pentagon-Obstructions.md#3-a-synchronized-boundary-excludes-the-ninths-family-at-every-scale).

Consider a convex $n$-gon with one corner split as $a+b$ and the others single $b$, with the same pattern of one $ab$ wall and $n-1$ walls $bd$ followed by $ab$. Suppose the tiles are similar convex polygons with at least four genuine sides, consecutive vertices $a,b,d$, angles $\alpha,\beta,\pi-\alpha$ there, and synchronized inward edges at all $ad$ junctions. Let $x,y$ be the prototype lengths as above and $\eta$ the ratio of the other edge at $d$ to the other edge at $a$. Normalizing the first tile to scale one, synchronization gives successive scales $1,\eta,\ldots,\eta^{n-1}$, including the final $b$ sector in the split corner.

Orient the plane so that this traversal is positive. Put $R$ equal to rotation by $\pi-\beta$ and $v_j=R^jv_0$, with $v_0$ the first unit wall direction. The closed boundary satisfies

$$
\begin{aligned}
V&=xv_0+\sum_{j=1}^{n-1}(y\eta^{j-1}+x\eta^j)v_j=0,\\
0&=V-\eta RV=xv_0+yv_1-\eta^{n-1}(y+x\eta)v_n .
\end{aligned}
\tag{8}
$$

The first two vectors in the last expression give the actual diagonal from $a$ to $d$ on the first tile. Since $\alpha+n\beta=(n-2)\pi$, we have $n(\pi-\beta)=\alpha+2\pi$. Hence $v_n$ is the other edge direction from $a$, and its coefficient on the other side of the equality is positive. A true diagonal must lie strictly between the two edge directions there. This contradiction applies with $n=4$ and excludes the ninths for **all** similar copies, allowing reflections. The hypothesis of at least four tile sides ensures that $ad$ is a genuine diagonal.

### Fifths

Here $(a,b,c,d,e)=(2,2,3,4,4)$ and the frame is $2224$. There is room for at most one large angle of value four on the boundary. If each of the three single twos were adjacent on its tile to such an angle, that one occurrence would have to serve three neighbors. Thus one small position has the other small position and the three as neighbors. Label once so that the cycle is $abcde$. Since $d,e$ are adjacent, either one as a single frame corner would bring the other. Both are absent from the boundary. Only $b$ can supply the three single twos, and the remaining four consists of two small angles.

Taking $ab$ horizontal, the successive edge directions in degrees are $0,108,180,216,252$. Project the closed polygon perpendicular to $bc$ to obtain

$$
|ab|=|cd|+|de|+\frac{\sin36^\circ}{\sin72^\circ}|ea|>|de|.
$$

Congruence permits this comparison across tiles. It rules out three contacts in succession.

1. Edges of types $ab,de$ cannot start on the same ray in either orientation. The large angle at the far end of the shorter $de$ is protected.
2. In $dc/ea$ the angles $d+e$ require one more small angle at the start. Its $ab$ edge would meet one of the two remaining $de$ edges from that point.
3. In $ae/cd$ both far endpoints are protected, so equality of the two lengths is forced. Looking back from the common endpoint gives the forbidden second contact.

An ordinary wall junction using $a$ must pair it with $c$. The wall edges there are $ab,cb$, leaving $ae/cd$ inward. Thus all three distinct $a$ brought to the boundary by the three single $b$ must fit into the remaining four, which has room for only two.

### Sixths, two cycles excluded on every frame

Let $(a,b,c,d,e)=(2,3,4,4,5)$ in units of $\pi/6$. The straight words are $ac,ad,bb,aaa$. In the unpaired case $2235$ the combined corners are $aabe$ or $aaabb$. If $a,b$ were nonadjacent, every wall edge would supply an obtuse end. The $M-4$ ordinary points and at most two ends from the one $e$ supply fewer than $M$. Thus $a,b$ are adjacent. The two single $a$ corners forbid $a,e$ as neighbors since only one $e$ at most can be on the boundary. After a single choice of names for the two equal angles we have $abced$ or $abecd$. For $aaabb$ even $b$ cannot neighbor $e$, leaving only $abced$.

The next two proofs apply also to **paired** frames of the same cycles. In each case an angle of value four or five occurring at a frame corner must be single, since adding the smallest angle would reach or exceed six. The label $e$ is protected.

**Cycle $abced$.** Write the successive lengths starting at $ab$ as $x,y,z,w,v$. The directions $0,90,150,180,240$ degrees give

$$
v=\frac{2y+z}{\sqrt3},\qquad
x=w+\frac{2z+y}{\sqrt3}>\max(z,w). \tag{9}
$$

Whenever $ce$ or $de$ shares a starting ray with an edge from $a$ or $b$, the latter is $ad$ or $bc$, and the edges are synchronized. Indeed $ab$ is too long since $e$ cannot end first. If $ad$ or $bc$ ends first, its end $d$ or $c$ must be supplemented by $a$. The two rays available to this new $a$ go down the remainder toward $e$ and down the other edge of the newly reached $d$ or $c$, also toward $e$. Both lengths are at most $\max(z,w)$. Either way $ab$ would overrun a protected $e$.

Neither $c$ nor $d$ can be a frame corner. It would bring $e$ to another corner, giving a total at least $120^\circ+150^\circ+2\cdot60^\circ=390^\circ$. From a single $a$ corner follow $ad$ to an ordinary $d$. Supply the complementary $a$ there. The inward ray must be $de/ad$ by synchronization, so $w=v$. Its far endpoint has $e,d$ and needs $b$. The new $de$ must meet $bc$, giving $w=y$. The next endpoint has $e,c$ and needs $b$, so $ce/bc$ gives $z=y$. If there is no single $a$ corner, all frame angles are at least $90^\circ$, hence all are single $b$. Following $bc$ to $c$ then gives $ce/ad$ and $z=v$ first, followed by the same $w=y,z=y$. Either way $y=z=w=v$, contradicting $v=\sqrt3 y$ in (9).

**Cycle $abecd$.** Now $x,y,z,w,v$ denote $ab,be,ec,cd,da$ respectively. The directions $0,90,120,180,240$ degrees give

$$
v=z+\frac{2y}{\sqrt3},\qquad
x=w+z+\frac{y}{\sqrt3}. \tag{10}
$$

Here $c$ has a **directional** restriction. It cannot occur at a T-junction with $cd$ along the through line, or at an ordinary wall junction with $cd$ on the wall. Otherwise the necessary $a$ puts $ab$ or $ad$ against $ce$. Both exceed $z$, so $e$ would end first. The case in which $ce$ is on the through line is outside this argument.

A single $c$ corner brings $e$ and is impossible by the same angle sum. A single $d$ corner brings $c$ along $dc$, and this $c$ can be neither a frame corner nor an ordinary point by the directional restriction. If no $a$ were single, the four single $b$ would bring $e$ onto a rectangular boundary. Thus start at a single $a$, follow $ad$ to an ordinary $d$, and supply the complementary $a$ there.

The inward $dc$ cannot meet $ab$, since $x>w$ and then $c$ would be reached along $cd$ on a through line. It meets $ad$ with $v\le w$. If $v<w$, the first $d$ needs another $a$. Its $ab$ edge would exceed either the remainder of the original $dc$ or the new $dc$, again reaching $c$ in the forbidden direction. Consequently $v=w$.

The synchronized $dc/ad$ ends in $c,d$ with four units still to fill. Either $d$ or $aa$ would put an edge of length at least $\min(x,v,w)>z$ against $ce$. Thus $c$ fills the gap, with $ce/ce$ synchronized since its other possible side $cd$ is too long. The two $e$ at the endpoint leave exactly $a$.

Both $ab$ and $ad$ of this $a$ now face $eb$, and (10) with $v=w$ gives $x>v>y$. The first $b$ needs a second $b$. Their inward edges must be $ba/ba$, since a shorter $be$ would end in a protected $e$ inside $ba$. Each of the two rays therefore has a chain $e,b,e$ of length $2y$ facing the edge of $a$. On $ab$ we get $x\le2y$. On $ad$ we now have $y<v<x\le2y$, so $d$ ends inside the second $be$ and needs $a$. Toward $e$ there is only $2y-v<y$ left, shorter than either incident edge of $a$. This last protected endpoint is impossible.

### Eighths on an unpaired frame

Let $(a,b,c,d,e)=(2,4,5,6,7)$ in units of $\pi/8$. The straight words $a^4,a^2b,ad,b^2$ protect $c,e$. For $2257,2455$ the combined corners are $aace,abcc,aaacc$. Here a seven may be $ac$ and a four may be $aa$. The word $abcc$ requires three single labels while $e$ is off the boundary. In $aace$, the two single $a$ cannot bring two $c$ or two $e$. Thus $a$ has neighbors $b,d$, giving $abced$ or $abecd$.

For $aaacc$ suppose $a,b$ are nonadjacent. Every wall edge has at least one obtuse end, and the total available is at most $M-4+4=M$ since only the two $c$ can contribute at frame corners. Equality forces one per edge and an $ad$ at every ordinary point. Thus $b$ is absent from the boundary. Yet at least one $c$ is single and would have to neighbor the two nonobtuse positions $a,b$. Consequently $a,b$ are adjacent. At least one $a$ and one $c$ are single, so $e$ has to neighbor $b,d$. The cycle is $abedc$.

Write the successive side lengths from $ab$ as $w,h,r,s,\ell$ and put $C=\cos(\pi/8),S=\sin(\pi/8),t=\sin(\pi/4)$. To obtain the length columns below set $ab$ horizontal and turn by eight minus the next angle at each step, in units of $\pi/8$. The three direction lists are $(0,4,7,8,10)$, $(0,4,5,8,10)$ and $(0,4,5,7,10)$.

| Cycle | $w$ | $h$ | Weights on $a,b,c,d,e$ |
| --- | --- | --- | --- |
| $abced$ | $Cr+s+t\ell$ | $t\ell-Sr$ | $(1,0,0,0,-1)$ |
| $abecd$ | $Sr+s+t\ell$ | $t\ell-Cr$ | $(2,4,1,-2,-5)$ |
| $abedc$ | $Sr+Cs+t\ell$ | $t\ell-Cr-Ss$ | $(2,0,1,-2,-1)$ |

In each row $w>h+r$ since $C+S>1$. In the first and last rows $w>s$ as well, using $w-h=(C+S)(r+s)$ in the last row.

The weights sum to zero on a tile and are nonnegative on straight words. In a full turn the number of odd entries $c,e$ is zero or two. Fill the balance to sixteen with $2,4,6$. Apart from unions of two straight words, the complete list and weights are

| Full word | $abced$ | $abecd$ | $abedc$ |
| --- | --- | --- | --- |
| $ccd$ | $0$ | $0$ | $0$ |
| $bdd$ | $0$ | $0$ | $-4$ |
| $bce$ | $-1$ | $0$ | $0$ |
| $aee$ | $-1$ | $-8$ | $0$ |
| $abcc$ | $1$ | $8$ | $4$ |
| $aace$ | $1$ | $0$ | $3$ |
| $aaacc$ | $3$ | $8$ | $8$ |

**Cycle $abecd$, corners $aace$.** The only negative word is $aee$. Its $ab$ cannot meet $ec$ since $r<w$ and $c$ is protected. It meets $eb$ with $h<w$, and $b$ ends inside $ab$ in $bb$ or $aab$, each worth eight. Each receiving point identifies its source uniquely by the $a$ end of the through edge $ab$. This pays all deficits. The single $e$ corner brings a $b$ by $eb$ to an ordinary wall point, giving another eight, separate from the interior payments. The corners have weight zero, a contradiction to zero total.

**Cycle $abedc$, corners $aaacc$.** Only $bdd$ is negative. Its $ba$ must meet $de$ or $dc$, each shorter and ending in a protected position. Hence there is no negative word. The corners retain weight eight.

**Cycle $abced$, corners $aace$.** Each $aee$ or $bce$ needs one unit. In the former use $ab$, in the latter $ba$. The opposite edge is from $c$ or $e$ and shorter than $w$. Its endpoint cannot be protected, so only $ed,cb$ remain.

* At the end of $ed$ we have $ad$, worth one. At the end of $cb$, possible only from $bce$, we have $aab$ worth two or $bb$ worth zero.
* In the last case the inward seam of $bb$ must be $ba/ba$, since $bc$ would end first in a protected $c$. Thus facing the original $ba$ we have $cb$ followed by $bc$, of total length $2h$. Protection forces $w\le2h$.
* If $w<2h$, the $a$ of the original $ba$ ends inside the second $bc$. Any straight word containing $a$ pays at least one. If $w=2h$, the endpoint has $a,c$ with nine left. The only completions are $ae,bc,aac$, giving $aace,abcc,aaacc$ of weights $1,1,3$.

We verify that payments do not conflict. A direct receipt at $ad$ or $aab$ lies inside $ab$. Its unique $d$ or $b$ leads back by $de$ or $bc$ to the source. A delayed receipt with $w<2h$ lies inside $bc$. Follow this $bc$ back to the intermediate $bb$. At that point choose the unique $ab$ whose **relative interior** passes through the point, then go to its $b$ end to recover the source. The two $ba$ edges of the inward seam start at the intermediate point and so cannot be mistaken for the through edge. The two types of receipt are disjoint by uniqueness of a through edge at a point with genuine angles.

For $w=2h$ each payment consumes a pair $a,c$ whose $ab,cb$ sides follow one ray back toward the source. Each incidence can be used only once. The capacities in $aace,abcc,aaacc$ are at most $1,1,2$, within their weights. Such a pair cannot occur at a straight point or one of the four single frame corners. The corner weight one therefore remains. This contradicts zero total in the last cycle too.

### Tenths on an unpaired frame

Let $(a,b,c,d,e)=(4,5,6,7,8)$ in units of $\pi/10$. The frame is $4448$. If the eight were a single $e$, the missing $d$ could neighbor neither $a$ nor $e$, so its neighbors would be $b,c$. This would force $a,e$ adjacent in the five-cycle, and the three single $a$ would bring three $e$. Thus the eight is $aa$. Only $a,b,c$ are visible. The neighbors of $a$ are $b,c$, so the cycle is $abXYc$ where $X,Y$ are $d,e$ in some order.

Put $x=|ab|,s=|Yc|,t=|XY|,\ell=|ca|$. The directions are $0,90,144,180,252$ degrees or the same with $126$ in place of $144$. Horizontal projection gives

$$
x=s+t\lambda+\ell\cos72^\circ>s,\qquad
\lambda\in\{\cos36^\circ,\sin36^\circ\}.
$$

Following $ac$ from a single corner leads to an ordinary $c$. At every ordinary $ac$ junction the $c$ uses $ca$ on the wall. If $a$ used $ac$ on the wall as well, the inward $ab$ would overrun $cY$ and the protected $Y$ would end first. Thus $a$ uses $ab$ on the wall and its inward $ac$ gives $\ell\le s<x$.

It follows that a wall edge $ac$ has its $a$ at a frame corner and its $c$ followed by $ab$. Every $b$ must meet another $b$, each using its $ba$ along the wall. Consequently each wall consists of an $ab,ba$ pair extended at either end by at most one edge of length $\ell$.

Starting at the $144^\circ$ corner, let the successive wall lengths be $p,q,r,u$. Projecting the closed frame in directions $0,108,216,324$ degrees gives

$$
q-u=\rho p,\qquad r-p=\rho u,\qquad
\rho=\frac{\sin36^\circ}{\sin72^\circ}=\frac{\sqrt5-1}{2}>\frac12 .
$$

Since $p,u\ge2x$, both $q,r$ are at least $2x+2\rho x$. But their common single $a$ has only one incident $ac$, so at least one of $q,r$ is at most $2x+\ell$. This contradicts $\ell<x$ and finishes the unpaired case.

## 7. Paired frames

Choose two supplementary pairs of frame angles and combine the genuine sectors in **each pair** as one straight group. These are counting groups, regardless of whether the corners are adjacent. A position excluded from all actual straight groups is now excluded from the entire boundary, including the frame corners. The fifths and ninths have already been disposed of. We treat A and B together first, then C, reserving its sixths and eighths for the end.

### A lowest endpoint lemma for A and B

In A three consecutive angles are right. In B the positions $u,v>120^\circ$ do not occur in a straight group. Such a group consists of a $60^\circ$ with a $120^\circ$, or three $60^\circ$. In either case a pair of frame corners includes one single $60^\circ$. Its two neighbors on the tile can only be the other $60^\circ$ and the $120^\circ$.

Thus the first three consecutive angles can be taken to be $90^\circ,90^\circ,90^\circ$ in A and $120^\circ,60^\circ,60^\circ$ in B. Call the other two the *large angles* and their common edge the *cut edge*. The four ordinary edges of each tile differ in direction by integer multiples of $\theta$, where $\theta=90^\circ$ in A and $60^\circ$ in B.

**Lemma.** There is a point $W$ at which the cut edges of two tiles follow the two sides of a $\theta$ angle of a third tile. The two edges incident to that $\theta$ angle are respectively no longer than the cut edges alongside them. This statement uses only the angles and their order.

**Proof.** Each large angle exceeds a straight angle when combined with any one other angle. Thus cut endpoints are interior and do not lie inside another edge. In A every triple uses at least two large angles. The bound $T\ge N$ exhausts the $2N$ large angles, giving precisely two large angles and a right angle at each cut endpoint. In B a single large angle cannot be completed to a full turn by multiples of $60^\circ$. Three large angles exceed a full turn, and two leave strictly between zero and $120^\circ$, hence exactly one $60^\circ$.

Place a supporting wall horizontally at the bottom and choose a lowest cut endpoint $W$. No cut edge meets the open region below the horizontal line through $W$. Every tile whose interior enters this region has ordinary edges in directions that are multiples of $\theta$ from the horizontal. Indeed the part of the frame below the line is convex. From the bottom wall reach any such tile along a polygonal path below the line avoiding all vertices and crossing edges transversely. Both edges along each crossing are ordinary, so the directions propagate.

At least one of the three rays at $W$ points strictly downwards, since otherwise one of the sectors is at least straight. A downward ray cannot be a cut edge. If it bounds the $\theta$ sector, the direction condition forces the other ray of this sector to be horizontal or downward. That tile then lies entirely on or below the horizontal line. A support line through a true vertex cannot contain two more vertices of the same convex pentagon, so at least one cut endpoint of that tile is lower than $W$.

The downward ray is therefore between the two large angles and follows ordinary edges of their tiles. The other two rays carry the cut edges along the two sides of the $\theta$ sector. A cut endpoint cannot stop inside the opposite edge, which proves the length bounds. $\square$

**Family B.** Name the vertices $X,U,V,P,Q$ in order, with the first three angles $120^\circ,60^\circ,60^\circ$. Put $UV$ along the positive horizontal axis and extend $VP$ and $XQ$ to meet at $R$. The direction of $VP$ is $120^\circ$ and that of $PQ$ lies strictly between $120^\circ$ and $180^\circ$. Thus $P$ is strictly between $V,R$, and $Q$ is strictly between $X,R$. The isosceles trapezoid $XUVR$ has base angles $60^\circ$ and

$$
|UV|=|XR|+|VR|=|XQ|+|QR|+|VP|+|PR|>|PQ|.
$$

Every $60^\circ$ angle has $UV$ as an incident edge. The lemma and congruence require the reverse weak inequality.

### Family A and the two residual area equations

A pentagon with three consecutive right angles is a rectangle with one corner cut off. Use coordinates in cyclic order

$$
B=(0,0),\quad A=(w,0),\quad D=(w,c),\quad E=(d,h),\quad C=(0,h),
\qquad 0<c<h,\quad 0<d<w .
$$

Call $BA,BC$ the long edges and $AD,CE$ the short edges, comparing parallel edges in each direction. The cut length is

$$
e=|DE|=\sqrt{(w-d)^2+(h-c)^2}.
$$

At the lowest point $W$ in the lemma the two short edges going vertically down must have equal length. Otherwise the lower end of the shorter one is a right angle on the interior of the other. The remaining right sector there points down along the vertical and out along a horizontal ray. Its tile would have a cut endpoint below $W$.

Whenever an edge following a cut ends in its interior, the two genuine angles there are right angles. A continuation along the cut cannot overrun its endpoint, which carries a large angle. We use these restrictions at both ends of the cut.

**Unequal large angles.** The two large angles at every cut endpoint sum to $270^\circ$, so they are one $D$ and one $E$. The downward equality gives $c=d<\min(w,h)$. Every right angle has at least one long edge, hence $e\ge\min(w,h)>c$ by the lemma. The other incident edge at the right angle of $W$ cannot be short, since its large endpoint would stop inside the cut. Thus this right angle is $B$ and both $w,h\le e$.

If one long edge has length less than $e$, at its endpoint inside the cut the next tile fills a right angle. One edge of that tile follows the first tile's short edge. It must also be short since otherwise the first large angle would end inside it. The equal short edges end together in $D,E$ in some order. Thus the edge continuing down the cut is the long edge of the other type. Their combined length $w+h>e$ is impossible. We obtain $w=h=e$, and with $c=d$ the cut is isosceles, contrary to unequal large angles.

**Equal large angles.** Now $w-d=h-c$. Rescale and exchange axes if needed to obtain

$$
w=1+d\ge h=1+c,\qquad e=\sqrt2.
$$

The downward short edges at $W$ may have the same label, so their equality alone gives no relation between $c,d$.

Suppose the right angle at $W$ is $B$. Then $w,h\le e$, hence $c,d\le e-1<1$. If a long edge stops before the cut ends, the remainder is less than one and can only take a short edge. At the joining right angle its neighbor is a long edge, facing the short edge of the first tile and overrunning its large endpoint. Therefore $w=h=e$ and $c=d=e-1$.

At the far end of either cut from $W$ we already have a large angle and a right one. The two other edges leaving them are short. The third tile filling the remaining large angle places its cut against one of these short edges. If that short edge ends in a large angle, this angle stops inside the cut. Otherwise the cut has length one left, which can take only another short edge. Starting at a right angle, that short edge ends in a large angle strictly inside the cut, again impossible.

It remains that the right angle at $W$ has a short incident edge. This short edge and its accompanying cut must finish together since both ends are large angles. If $c=e$, the neighboring edge has length $w\ge h=1+c>e$. Hence the right angle is $C$ and

$$
d=e,\qquad w=1+e,\qquad h\le e .
$$

If $h<e$, the remainder $e-h<1$ can take only the short edge of length $c$. Its large angle must arrive exactly at the cut endpoint. Thus $e-h=c=h-1$, or $h=w/2$.

Divide all lengths by $w$. The two possible heights $t=h/w$ and the tile area $p$ are

$$
t\in\{1/2,\,2-\sqrt2\},\qquad
p=t-\frac{3-2\sqrt2}{2},
$$

since both legs of the removed triangle now have length $\sqrt2-1$. Only long edges can lie on the frame, and every frame corner is single $B$. Of two adjacent walls at least one contains an edge of length $t$. Area gives

$$
(a+bt)(r+st)=Np,\qquad a,b,r,s\in\mathbb Z_{\ge0},\qquad b+s>0. \tag{11}
$$

At $t=1/2$ the left side is rational while $p=\sqrt2-1$. At $t=2-\sqrt2$ the area is $1/2$ but the coefficient of $\sqrt2$ on the left is $-(as+br+4bs)<0$. Indeed both walls have positive length and at least one of $b,s$ is positive. These contradictions exclude A.

### Family C apart from the sixths and eighths

Return to the order of positions used in (7). For $t\notin\{1/4,1/3,2/5\}$ apply the argument of (7) **again to the paired grouping**. Each group still has $m=1$ or $2$, the bounds on negative weights are unchanged, and the total weight is zero. Thus every new group has weight zero. This proves separately for each pair that the only straight words are $ac,bb$. The only full word containing $d,e$ is $bde$. At $t=2/5$ these same two assertions follow directly from the tenths calculation in Section 5.

Each pair of frame corners now has exactly two genuine angles, so all four corners are single. With only $a,b,c$ visible they must all be $b$ and its neighbors must be $a,c$. Write the cycle as $DBUVE$, with

$$
D=90^\circ,\qquad E=\theta<90^\circ,\qquad B=180^\circ-\theta,\qquad
\{U,V\}=\{90^\circ+\theta/2,180^\circ-\theta/2\}.
$$

Here $D,E,B$ correspond to $b,a,c$. Set $w=|DB|,h=|DE|,e=|UV|$. Only $DB,DE$ can lie on the frame. From a frame corner follow either one to an ordinary junction $BE$. The inward edges $BU,EV$ must end together, as neither $U$ nor $V$ can occur in an actual straight group. Write their common length as $\ell$.

At the common endpoint $W$ the two angles $U,V$ must be joined by one $D$, using the full word just proved. Both $UV$ edges follow this tile's $DB,DE$, so $w,h\le e$. Put $D=(0,0),B=(w,0),E=(0,h)$ and $c=\cos\theta,q=\sin\theta$. Then

$$
U=(w+\ell c,\ell q),\qquad V=(\ell q,h-\ell c).
$$

The vector from $U$ to $V$ has argument $90^\circ+\theta/2$ or $3\theta/2$, strictly between $0^\circ$ and $135^\circ$. Its vertical component and the sum of its components are both positive. Bounding the length by the sum of the absolute components gives

$$
h>\ell(c+q)>\ell,\qquad h-w>2\ell c>0,\qquad
e\le w+\ell|c-q|+h-\ell(c+q)<w+h .
$$

At $W$ follow the edge $DB$ of the right sector. Since $w<h\le e$, its endpoint $B$ lies inside the cut $UV$. The complement is $E$. The remainder $e-w<h$ cannot take $ED$, so the continuation must be $EV$. This puts $ED$ against the previous $BU$. But $h>\ell$, forcing the forbidden endpoint $U$ inside $ED$.

### A boundary adjacency for both remaining families

For the sixths and eighths we claim that $a,b$ are adjacent. Otherwise every wall edge supplies an obtuse end. The $M-4$ ordinary junctions and two paired groups give $M-2$ straight groups, each allowing at most one obtuse angle. Each single obtuse corner supplies one extra end, at most two extras altogether. Thus equality is necessary and every boundary group must contain an obtuse angle. By Section 1 both nonobtuse positions are on the boundary. The right position $b$ cannot occur in any such group. This proves adjacency.

### Sixths and a seam with no predecessor

Up to naming the two $120^\circ$ positions once, adjacency leaves the cycles $abced,abecd,abcde$. Section 6 excluded the first two on every frame. For the last one use capitals $A,B,C,D,E$ for the successive angles $60^\circ,90^\circ,120^\circ,120^\circ,150^\circ$ and write $x,y,z,w,v$ for the successive lengths starting with $AB$. Projection in directions $0,90,150,210,240$ degrees gives

$$
2x=\sqrt3(z+w)+v,\qquad 2y=w+\sqrt3 v-z. \tag{12}
$$

The protected $E$ is absent from the whole boundary. A single $A$ corner would bring $E$ there, so there is no acute frame corner. The frame is rectangular with four single $B$. Follow $BC$ to $C$ and supply $A$ there. The inward edges are $CD,AE$, hence $z\le v$. If $z<v$, the first $D$ needs another $A$. Along the remainder of $AE$ this $A$ must use $AB$, so $x\le v-z$. Its other edge $AE$ then faces $DE$ and both ends are protected, giving $v=w$. But (12) would give $x>v$.

Normalize $z=v=1$ and put $\delta=w-y$. Equation (12) yields

$$
x=2+\sqrt3\,\delta,\qquad w=2\delta+\sqrt3-1,\qquad y=\delta+\sqrt3-1.
\tag{13}
$$

In particular $x>1$, $x>y$ and $x>\delta$ since $w>0$. Consider every oriented seam starting at $A,C$ with the whole $AE$ coinciding with the whole $CD$. We have found one on the boundary. At the far endpoint $P$, the angles $D,E$ need one $B$. The rays $DE,ED$ from $P$ face the two edges incident to that $B$.

**The ray $DE$ cannot face $BC$.** If it did, protection of $E$ would give $y\le w$. For $y<w$, the first $C$ needs $A$. Since $x>\delta$, the continuation along the remainder $\delta$ must be $AE$. Both far ends are $E$, giving $\delta=1$. Equality $y=w$ gives $\delta=0$. In both cases $w<x$ and $w\ne1$.

Under these last two inequalities a $D$ **reached along $CD$** cannot end inside another edge along this same ray. Otherwise $D$ needs $A$ at the T-junction. Its inward $DE$ would meet $AB$, overrunning the protected $E$ because $w<x$, or would meet $AE$, requiring $w=1$. This argument uses $CD$ on the through line and $DE$ pointing inward.

* If $\delta=1$, the $A$ just supplied at $C$ puts $AB$ against $CD$, of length one. This reaches $D$ in exactly the forbidden way.
* If $\delta=0$, the equal $DE,BC$ end in $E,C$, requiring one $B$. Thus $CD$ meets $BA$ or $BC$. The former is longer than one. The latter has length $y=\sqrt3-1<1$ and ends in $C$, which requires $A$. Either edge from $A$ has length at least one, exceeding the remainder $1-y$. Again $D$ is reached in the forbidden way.

**Taking the successor.** We have $DE$ against $BA$, so $w\ge x$ by protection of $E$. Equation (13) then gives $\delta>1$. On the other side $ED$ meets $BC$, whose $C$ ends inside $ED$ and needs $A$. The remainder $\delta$ exceeds one, so $AE$ cannot follow it. This forces $AE$ to coincide with $CD$, giving the next seam.

The map on these seams is injective. From the $C$ of a successor, follow the same tile's $CB$ back to $P$. There $D,E,B$ fill the turn, and the previous seam lies between $D,E$. All successors start in the interior, since their starting $C$ lies inside $ED$ from an interior point. The seam starting on the boundary has no predecessor. This contradicts surjectivity of an injection of a finite set into itself.

### Eighths and the six cycles

Use $(a,b,c,d,e)=(2,4,5,6,7)$ again, with successive lengths $w,h,r,s,\ell$ from $ab$ and $C=\cos(\pi/8),S=\sin(\pi/8),t=\sin(\pi/4)$. Adjacency leaves six cycles. To the three rows of Section 6 add these projections, with directions in units of $\pi/8$.

| Cycle | Directions | $w$ | $h$ |
| --- | --- | --- | --- |
| $abcde$ | $0,4,7,9,10$ | $C(r+s)+t\ell$ | $S(s-r)+t\ell$ |
| $abdce$ | $0,4,6,9,10$ | $t(r+\ell)+Cs$ | $t(\ell-r)+Ss$ |
| $abdec$ | $0,4,6,7,10$ | $t(r+\ell)+Cs$ | $t(\ell-r)-Ss$ |

Every row has $w>h+r$. In $w-h$ the coefficient of $r$ is $C+S$ or $2t$, both greater than one, and the coefficient of $s$ is positive. Recall the straight words $a^4,a^2b,ad,b^2$ and the seven further full words in Section 6. The two labels $c,e$ with odd angle values are absent from the frame. At least one of them neighbors $d$ since otherwise $a,b,d$ form a triangle. Thus $d$ cannot be a single corner and $d+a$ is already straight. In particular neither paired group can be $ad$.

We use the three weight columns of Section 6 by their displayed vectors, now also for some other cycles with these same angles. Their values on each word depend only on the letters of the word.

**Neither $a$ nor $b$ neighbors $d$.** The cycles are $abcde,abedc$. The only wall edge is $ab$, so no corner can be single. Each pair of frame corners needs at least four occurrences and therefore uses $a^4$, two $a$ at each corner.

If $w>s$, use $(2,0,1,-2,-1)$. Only $bdd$ is negative and its $ba$ would meet an edge from $d$ of length $r$ or $s$ ending in a protected position. Both are shorter than $w$. Thus there is no negative word and the paired groups have positive weight.

If $w\le s$, only $abcde$ is possible since $abedc$ has $w-h=(C+S)(r+s)$. From $s\ge C(r+s)+t\ell$ we have $s>\ell$. At a corner the two $ae$ meet along their whole length, ending in $ee$ and requiring $a$. Its $ae$ must face one of the longer $ed$ edges, ending first in a protected $e$.

**The position $d$ neighbors $b$.** The cycles are $abdce,abdec$. We first show $r=\ell$. Otherwise $d$ cannot be on the boundary. At an ordinary $ad$ its inward edge of length $r$ and the inward edge of $a$ of length $\ell$ both end in protected positions, which would force equality. Thus only $ab$ lies on the walls and again all corners are $aa$. The $M$ distinct $b$ ends in $M-2$ boundary groups force an ordinary $bb$. The two inward $bd$ match and end in $dd$, leaving $b$ or $aa$. A $b$ would put $ba$ against an edge of length $r<w$ ending in $c$ or $e$. With $aa$, each side facing such an edge is either too long at length $w$ or has a protected endpoint and so requires $\ell=r$. This proves equality.

With $r=\ell$ the condition $h>0$ leaves just $abdce$. Use $(2,4,1,-2,-5)$. The straight weights at $a^4,a^2b,ad,b^2$ are $8,8,0,8$, so each paired group retains eight if we can pay all deficits in the interior. The only negative word is $aee$ of weight $-8$.

At such a word follow $ab$. If it meets $ea$, the shorter $ea$ ends in an $a$ inside $ab$. If it meets $ec$, protection of $c$ gives $s\ge w>\ell$. The other edge $ae$ of the original $a$ then cannot meet $ec$ since it would end first in a protected $e$. It matches the other $e$'s $ea$. Between the two $e$ sectors there is now an $ea$ against a longer $ec$, again ending in an $a$ on a through edge.

In either case the new $a$ leads back by $ae$ to the original word. If its straight group is $aab$ or $a^4$, take eight there. If it is $ad$, its $ab$ cannot face $dc$ since $r<w$ and $c$ is protected. It faces $db$ with $h<w$. At the resulting $b$ inside $ab$ take eight from $bb$ or $aab$.

To see that two deficits never use the same eight, orient the unique through edge at a receipt from $a$ to $b$ or from $e$ to $c$. Each receipt was reached in that direction. On the incoming side look back along the opposite shorter edge. If it is $ae$, its $e$ recovers the original word directly. If it is $bd$, follow it back to $ad$ and then use the $ae$ there. Thus the source is unique, and the positive weights of both corner pairs remain.

**The position $d$ neighbors $a$.** The cycles are $abecd,abced$. The interior arguments of Section 6 apply without changing the lengths or the weights.

* For $abecd$ use $(2,4,1,-2,-5)$. The $ab$ at $aee$ must meet $eb$ since $ec$ is shorter and ends in $c$. The resulting $b$ inside $ab$ pays eight and the through edge recovers the source. Each pair of corners has weight eight.
* For $abced$ use $(1,0,0,0,-1)$. Neither corner pair is $ad$ or $bb$, since a single $b$ would bring $c$ to the boundary. Both pairs therefore have positive weight. The deficits $aee,bce$ pay one each at the direct or delayed interior points already checked. For a delayed point with $w<2h$ the inverse follows the through $bc$ back to $bb$, then the through $ab$ to its $b$ end. For $w=2h$ the receipt includes $c$ and hence is interior even when the corners are split. The same capacities $1,1,2$ for $aace,abcc,aaacc$ apply. The corner weights remain positive.

Each case contradicts zero total. The six cycles exhaust the paired eighths, completing the exclusion of all congruent pentagons. Section 1 now proves the theorem for quadrilateral and triangular frames. $\square$
