# Ten copies of a three-rotation quadrilateral

[Contents](README.md) · [Orders of congruent tilings](ten-tiles.md) · [The finite reduction](ten-frames.md)

**Theorem.** No nondegenerate parallelogram can be tiled by ten congruent copies of

$$
T_a=[A,B,C,D]=[(0,0),(a,0),(1/3,1/3),(0,1-a)]
$$

in the basis of two unit vectors making an angle of $60^\circ$, where $0<a<1$ and $a\notin\{1/3,2/3\}$. Reflections, partial edge contacts, T-junctions and shared frame corners are allowed.

The proof below is independent of the classification of prototiles and of any enumeration of contact graphs. Even the reduction to seven possible frames uses only inequalities and short lists of boundary lengths. The [two final cases](#5-two-geometric-contradictions) exhibit the actual contacts responsible for failure.

## 1. Angles and frame types

Interchange the basis vectors if necessary to have $0<a\le1/2$. Write

$$
d=1-a,\qquad b=\sqrt{a^2-a+1/3},\qquad P=a+b,\qquad Q=d+b.
$$

The lengths in cyclic order are $a,b,b,d$. The area is $\sqrt3/12$. The angles in degrees are $60,\beta,120,\eta$ with

$$
\eta=180^\circ-\beta,\qquad
\cos\eta=\frac{1/2-a}{b},\qquad \sin\eta=\frac{\sqrt3}{6b}.
$$

For $a<1/2$ we have $30^\circ<\eta<90^\circ$ with $\eta\ne60^\circ$. Also $d>\max(a,b)$, and $a<b$ exactly when $a<1/3$.

Count the true angles meeting at each point. Omit a straight passage at an interior T-junction. Use one straight group at every ordinary wall junction and combine the frame corners into two straight groups by pairing adjacent supplementary angles. Thus all groups have sum $180^\circ$ or $360^\circ$. Each of $A,B,C,D$ occurs equally often in the whole list.

For $a<1/2$, suppose some group contains $j>0$ more $B$ than $D$. After canceling $B,D$ pairs we see that $j\beta$ is a multiple of $60^\circ$. Since $90^\circ<\beta<150^\circ$, we have $j\le3$. For $j=1,2$ only the excluded value $120^\circ$ works. For $j=3$ we also have $3\beta\le360^\circ$, leaving just $100^\circ$ besides $120^\circ$. Thus except at $\beta=100^\circ$, equality of the global counts forces equal counts of $B,D$ in **every** group. At the exception a straight group still has equal counts, by solving $3n_A+5n_B+6n_C+4n_D=9$ in units of $20^\circ$.

The straight words are consequently $AC,BD,AAA$. A word lists sectors with multiplicity. For $a=1/2$ the two right positions $B,D$ may also be repeated in a pair. It follows that the frame angles are either $60^\circ,120^\circ$ or $\eta,\beta$. In the first frame the acute corners are single $A$, the obtuse ones single $C$ or two $A$. In the second frame every corner is single. Each tile edge joins the class $\{A,C\}$ to $\{B,D\}$. At an ordinary wall junction the two sectors along the wall belong to the same class, including the case $AAA$. Since both ends of a wall are in the same class, each wall contains an even number of whole edges.

At $a=1/2$ every wall length has form $R+kb$ with $R$ a nonnegative half-integer, $k$ a nonnegative integer and $b=\sqrt3/6$. In a $60^\circ$ frame both adjacent walls at an acute corner have $R>0$. Their product is $N/6$ for $N$ tiles, so its irrational part forces both $k$ to vanish. The even edge counts give integral wall lengths and $6\mid N$. In a rectangle the product is $N\sqrt3/12$, whose rational part is zero. Each wall must have $R>0$ here too. A wall consisting solely of edges of length $b$ would run from a right corner to a $C$, requiring an $A$ next and hence an edge of length $1/2$. Thus the rational part of the product is positive, impossible. From now on take $a<1/2$.

## 2. Why the other frame angle fails

This argument works for any finite number of copies. Suppose the smaller frame angle is $\eta$. At a corner occupied by $D$ choose the orientation with $DC$ on the horizontal bottom wall, $DA$ on the other wall. In this paragraph use ordinary Cartesian coordinates and write $e_\gamma=(\cos\gamma,\sin\gamma)$. For the first tile,

$$
D=0,\qquad C=b e_0,\qquad B=C+b e_{60^\circ},\qquad
A=d e_\eta=B+a e_{\eta+60^\circ}.
$$

Here $C$ must be an ordinary wall point since the other frame corner is a single $B$. The missing $60^\circ$ requires one $A$. Its edge along the ray $CB$ has length $a$ or $d$. A gap of $60^\circ$ or $\eta$ is always filled by the corresponding single sector, since twice the smaller of those angles exceeds the larger.

If the new edge passes through $B$, then $B$ is interior to the frame. Indeed the line from an ordinary bottom point at $60^\circ$ to the wall cannot be a supporting line. At $B$ the straight passage and $\beta$ leave $\eta$, requiring one $D$. Along the ray $BA$ this $D$ has length $b$ or $d$. Only length $a$ is available before reaching the wall at $A$, and going farther would leave the frame.

* If $a>b$, either initial choice passes through $B$. The $D$ there must use $b$, reaching a $C$ inside $BA$. The missing $60^\circ$ requires $A$ with one edge along the remainder $a-b$. Both incident lengths $a,d$ exceed that remainder.
* If $a<b$, a passage through $B$ already fails since $b,d>a$. The only other possibility is that the first $A$ uses $a$ along $CB$, ending at its $B$ inside $CB$. The straight passage leaves $\eta$, hence a $D$ with one edge continuing toward the original $B$. Both choices $b,d$ exceed $b-a$, so this edge passes through that original $B$ after all.

This proves the frame angle is $60^\circ$. We now use the unit $60^\circ$ basis again.

## 3. Counting complete edges on a wall

Orient a wall from its acute corner. Each tile edge on it is present in full by convexity and the supporting line property. Let $x,z$ count the lengths $a,d$, and let $j=j_{BC}+j_{CD}$ count the two kinds of $b$. All $B,D$ ends are ordinary and paired, giving

$$
x+j_{BC}=z+j_{CD}.
$$

There are $x+z$ ends of type $A$ and $j$ of type $C$. At an ordinary junction they either cancel in pairs or two $A$ are wall ends, the third $A$ touching only at that point. At the two frame corners the wall sees $A,C$ or $A,A$. Thus $x+z\ge j$ and the difference is even. It follows that

$$
n=\frac{x+z-j}{2},\qquad s=\frac{x-z+j}{2},\qquad r=\frac{z-x+j}{2}
$$

are nonnegative integers, and the wall has length

$$
xa+jb+zd=n+sP+rQ
\quad\text{on}\quad 2(n+s+r)\ \text{whole edges}. \tag{1}
$$

Each unit counted by $n,s,r$ will be called a pair in this length formula. The formula alone makes no assertion about the order of the edges.

Let $M$ count the whole edges on all four walls. A tile cannot meet opposite walls along edges because it has no parallel sides. Nor can opposite tile edges lie on adjacent walls. Starting with $AB$ at direction zero the next three directions are $180^\circ-\beta,240^\circ-\beta,240^\circ$. The two differences for opposite sides, $240^\circ-\beta$ and $60^\circ+\beta$, cannot be $60^\circ$ or $120^\circ$ modulo $180^\circ$ in our range. Therefore a tile giving two wall edges must occupy their common corner singly. There are at most four such tiles and $M\le N+4$.

For each pair of opposite walls choose one with fewer edges, breaking ties arbitrarily. These two adjacent walls have positive pair counts whose sum is at most $\lfloor(N+4)/4\rfloor$. For $N=10$ their sum is at most three. Their lengths $X,Y$ obey

$$
XY=5/3,\qquad PQ=1/3+b,\qquad (P-1/2)(Q-1/2)=1/12. \tag{2}
$$

## 4. The seven possible frames

One chosen wall has just one pair. With both walls of one pair, the six unordered choices give only $Q^2=5/3$. Indeed $P<1$ and $Q<1+1/\sqrt3<5/3$, and $PQ=1/3+b<1$. With one and two pairs the eighteen products give the following table. A dash means the product cannot equal $5/3$ for an allowed parameter.

| First length | $2$ | $2P$ | $2Q$ | $1+P$ | $1+Q$ | $P+Q$ |
| --- | --- | --- | --- | --- | --- | --- |
| $1$ | — | — | $Q=5/6$ | — | — | — |
| $P$ | — | — | $b=1/2$ | — | — | — |
| $Q$ | $Q=5/6$ | $b=1/2$ | $Q^2=5/6$ | — | $Q^2+Q=5/3$ | — |

For completeness, $P$ increases strictly from $1/\sqrt3$ to $(3+\sqrt3)/6<4/5$, and $Q$ decreases strictly from $1+1/\sqrt3$ to $(3+\sqrt3)/6$. These follow from $-1<b'(a)<0$. In the first row $1+P$ and $P+Q=1+2b$ work only at the deleted $a=1/3$. In the second row use $P<4/5$, $PQ<1/3+1/\sqrt3$ and $P^2+PQ<5/3$. For $P(1+Q)=a+2b+1/3$ the function $a+2b$ is convex and both endpoint values are below $4/3$. In the last row $Q(1+P)=d+2b+1/3$ and $Q(P+Q)=Q(1+2b)$ decrease strictly through $5/3$ at $a=1/3$.

We need the representations on **all four walls**, since an opposite wall need not minimize its edge count. Each wall has at most four pairs by $M\le14$ and the other three walls have at least one pair each. Here are the five parameters and seven frames. The length expressions in the last column are the unique representations by (1) within that bound.

| Parameter | Further identity | Unordered lengths |
| --- | --- | --- |
| $Q=5/6$ | $a=11/24,\ b=7/24,\ P=3/4$ | $1,2Q$ and $Q,2$ |
| $Q^2=5/3$ | $P=(9+Q)/17$ | $Q,Q$ |
| $Q^2=5/6$ | $P=(4+Q)/7$ | $Q,2Q$ |
| $b=1/2$ | $a=(3-\sqrt6)/6,\ P+Q=2$ | $P,2Q$ and $Q,2P$ |
| $Q^2+Q=5/3$ | $P=(7+Q)/11$ | $Q,1+Q$ |

The identities follow from (2). In the rational row every length is at most two, so three pairs are too long. Compare $9,10,12$ and their two-term sums in twelfths. In the next two rows and the last, the coefficient of the irrational $Q$ in $n+sP+rQ$ forces $s$ divisible by $17,7,11$ respectively, so $s=0$. For $b=1/2$, write $P=1-\sqrt6/6,\ Q=1+\sqrt6/6$. Both the sum $n+s+r$ and the difference $r-s$ are determined, giving uniqueness for each listed pure multiple.

The following wall descriptions are read from the acute corner.

* A wall of length $1$ or $2$ in the first row uses no $b$ and presents $A$ at the obtuse corner, which must then be split.
* A wall of length $P$ starts along $AB$ and continues along $DC$, while one of length $Q$ starts along $AD$ and continues along $BC$. Both present $C$ at the obtuse corner. Indeed the acute end is $A$ and the next junction is a $BD$ pair.
* A wall $2P$ or $2Q$ repeats the corresponding two-edge pattern. For $2P$ all $b$ edges are $CD$ by the endpoint count, and for $2Q$ all are $BC$. After the first pair ends in $C$, the next starts in $A$.

Thus $1,2Q$ and $Q,2$ each require the same obtuse corner to be both single and split. The frames $Q,Q$ and $Q,2Q$ require both edges of the acute corner tile to have length $d$, whereas they have lengths $a,d$.

## 5. Two geometric contradictions

### The repeated wall when $b=1/2$

For the two frames $P,2Q$ and $Q,2P$, let $x$ denote $d$ or $a$ respectively, and $y=1-x$. The doubled wall has length $2(x+b)$ and the other wall has length $y+b$. At the midpoint of **each** doubled wall a $C$ is followed by an $A$. Their edges into the frame lie on the line parallel to the walls of length $y+b$. From $C$ the length is $b$, and from $A$ it is $y$. Together they cover an interval of length $\max(b,y)$ from that midpoint. The opposite midpoint gives the other interval. Since $2\max(b,y)\ge b+y$, the entire middle line across the frame consists of tile boundaries.

No tile can cross this line in its interior. Thus the two halves would be parallelograms of lengths $P,Q$ tiled by five copies each. This already contradicts the [odd parallelogram theorem](parallelograms.md).

Here is also a direct coordinate check, to avoid any reliance on an odd-order theorem. In such a half-frame take the origin at an acute corner with $P$ horizontal and $Q$ on the other axis. Each wall has exactly two edges by the same uniqueness calculation. All four frame corners are single. Each of the four corner tiles supplies two edges, so there is just one other tile. The origin tile $F$ has

$$
A=(0,0),\quad B=(a,0),\quad C=(1/3,1/3),\quad D=(0,d).
$$

The opposite acute tile is $(P,Q)-F$. The functional $u+v$ is at most $d$ on $F$ and at least $2-d>d$ on the opposite tile. At $B$ the neighboring tile begins at its $D$ and runs along the wall by $DC$. Its inward side has length $d>b$ along $BC$, hence passes through $C$. At $D$ the neighboring tile starts at its $B$ with $BC$ on the wall. Its inward side of length $a<b$ ends at

$$
Z=D+\frac{a}{b}(C-D)
$$

strictly inside $DC$. The open segment $ZC$ borders the remaining gap. The neighbor at $B$ is on the other side of the line $BC$ from $D$, the neighbor at $D$ ends its contact with $DC$ at $Z$, and the opposite acute tile is separated as above.

The remaining angle at $Z$ is $120^\circ$ since $F$ passes straight through and the endpoint there is an $A$. At $C$ it is $60^\circ$ since the neighbor passes straight through and $F$ contributes $120^\circ$. The one remaining tile would have to join its $C$ to its $A$ by a side along $ZC$. These are opposite vertices.

### The mixed wall when $Q^2+Q=5/3$

Here $Q=(\sqrt{69}-3)/6<1$, hence $a>1/3$ and $a>b$. Place $1+Q$ horizontally and $Q$ on the other axis. The acute tile $F$ again has the coordinates above. Indeed the $Q$ wall starts along $AD$ and the other wall starts along $AB$.

The long wall has one $a$, two $d$ and one $b$. Its $b$ is a $BC$, since $x+j_{BC}=z+j_{CD}$ with $x=1,z=2$. At $B=(a,0)$ the neighbor must begin at $D$ and use $DA$ along the wall. Its inward $DC$ of length $b$ runs precisely from $B$ to $C=(1/3,1/3)$. At $D=(0,d)$ on the short wall the neighbor begins at $B$ and uses $BC$ along the wall. Its inward $BA$ of length $a$ follows $DC$ and ends at $D+(a/b)(C-D)$, strictly beyond $C$.

Thus at $C$ the first two tiles already supply $120^\circ$ each and the third passes straight through. Their sectors would require $420^\circ$. This excludes the last frame and proves the theorem. $\square$
