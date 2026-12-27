# 3. Which shapes require a geometric estimate?

[Contents](README.md) · [Previous — Boundary identities](01-boundary.md) · [Next — Triangles](03-triangles.md)

We prove that the nonzero polynomial of Part 2 always exists. We also isolate every case for which we still need a real estimate beyond the norm identity (3). Angles here are in units of $\pi$ unless another unit is specified. A string denotes a cyclic order up to reversal and cyclic shift.

## 3.1. Triangles

Three lengths satisfying strict triangle inequalities cannot cancel as formal signed monomials. If the edge polynomial vanishes at a two-power phase specialization, the three resulting vectors close. Uniqueness of a triangle from its sides forces the actual angles to have power-of-two denominators. Indeed at any root where the Laurent polynomial vanishes identically we can specialize all remaining variables to one. If the rows of Part 2 have rank below three, a nonconstant pattern of three heights has a singleton, giving (3).

Write $\theta=x/M$ in lowest common terms with $M$ a power of two. In full rank the rows $v$ have $vx=2M$ and positive weighted mean $(2,2,2)$. Some row has sum at most five, since otherwise all would have sum six, forcing equilateral angles by rank. Partitioning sums three through five leaves a right angle, or $v=310,410,320$ after reordering. A single position appearing three or five times alone is impossible, and $311$ forces a right angle.

For a right angle take $v=200$ with $vx=M$. Put $d=(v_2-v_3,v_3-v_1,v_1-v_2)$. There are actual rows $w$ with $dw^{\mathsf T}$ of both signs by rank and the positive mean. Cramer's rule applied to $\mathbf1,v,w$ gives $M\mid dw^{\mathsf T}$. For either sign bound the corresponding terms using $wx=2M$.

* For a right angle choose the sign supported by the larger acute angle. The bound is $4M/\max(x_2,x_3)\le16$, with equality only for equal acute angles.
* For $310$, put $k=x_3$. Then $x_1=(M+k)/2$, $x_2=(M-3k)/2$. For $k\le M/5$ use the negative sign, giving $6M/x_2\le30$. Otherwise the positive bound is $\max(2M/x_1,4M/k)\le20$.
* For $410$, put $j=x_2$. Then $x_1=M/2-j/4$, $x_3=M/2-3j/4$. For $j\le2M/5$ the positive bound is $\max(2M/x_1,6M/x_3)\le30$, otherwise the negative bound is $8M/j\le20$.
* For $320$, put $k=x_3$. Then $x_1=2k$, $x_2=M-3k$. The negative bound for $k\le M/5$ is $6M/x_2\le15$, and otherwise the positive bound is $2M/k\le10$.

Thus $M\le16$. At $16$ only $310$ with $k=2,4$ and $410$ with $j=4,8$ remain, with the second value in each pair imprimitive. At $8$ the partitions $116,233$ have no such short row. The surviving lists are

$$
(1,1,2)/4,\quad(1,2,5)/8,\quad(1,3,4)/8,\quad
(2,5,9)/16,\quad(4,5,7)/16.
$$

## 3.2. Quadrilaterals

First $f$ cannot vanish formally. A class of terms in the same position up to sign has direction ratios in $\pm\mu_{\rm odd}$, where $\mu_{\rm odd}$ is the group of odd-order roots. Cancellation would give either two equal opposite signed pairs in these classes or one class of four. If the two pairs correspond to opposite edges of equal length the tile is a parallelogram. If they are adjacent pairs, the tile is a kite. Each angle between paired edges has even numerator and odd denominator since the directed ratio is the negative of an odd-order root. The other two angles are equal, so they too have odd denominator. The single-class case also has odd denominators. For a proper trapezoid the two parallel edges combine to a nonzero difference forming a triangle with the remaining edges, which rules out formal cancellation.

In the remaining odd-denominator case the signed sum of the four lengths is zero. We use the [spatial area vector argument in the angular reduction](../Dyadic-Areas/01-angle-reduction.md), specifically the argument for four distinct odd-order direction representatives. It uses only that the two frame directions are distinct odd-order representatives and that each tile closes after lifting $\lambda u$ to $\lambda(u,1)$. Here the representatives propagate along all contacts. A rectangular frame cannot have odd-order representatives on perpendicular axes. For an oblique frame the argument applies directly, independently of any valuation hypothesis. It rules out this last cancellation.

If the angle rows lose rank, add the height variable. Unless there is a singleton the four edges have two pairs of heights. Vanishing identically at any root forces equal lengths in each pair, identical free exponents and opposite phases there. Each root is primitive, so the two pairs would already cancel formally. Thus (3) follows.

In full rank write $x=\theta/2$ and let $n$ be the least common denominator of $x$. Then $\sum x_i=1$, $0<x_i<1/2$ and all rows satisfy $vx=1$, with positive mean $\mathbf1$. A denominator not divisible by eight leaves at most two projected positions. Distinct positions have nonreal ratio at each root, giving (3). We give the finite reduction for $8\mid n$ explicitly, since no arithmetic restriction on scales can be imposed here.

For any trial point $y\ne x$ of sum one there is a row with $vy<1$ by the positive mean and rank. Using the uniform point gives a row of length three, since $x$ is not uniform. It repeats a position. If $2x_1+x_2=1$, write $x=(s,1-2s,s-u,u)$ with $1/4<s<1/2$, $0<u<s$. Try $(2,2,1,1)/6$. For the resulting row $ijkl$ interchange the last two positions so $k\le l$. Substitute $2i+2j+k+l\le5$, $i+j+k+l\ge3$ into $(i-2j+k)s+(l-k)u=1-j$. The lines meeting the open region are as follows.

| Line | Rows | Next trial numerator $w$ | Bound |
|---|---|---|---:|
| $3u=1$ | 0003 | see next case | |
| $5u=1$ | 0005 | 7634 | $95/3$ |
| $4u=1$ | 0004 | 3212 | 28 |
| $s+2u=1$ | 0013, 1002 | 3112 | 24 |
| $s+3u=1$ | 0014, 1003 | 2111 | 24 |
| $2s+u=1$ | 0023, 1012, 2001 | 2111 | 12 |
| $2s=3u$ | 0103 | 3212 | 21 |
| $4s-u=1$ | 0201 | 2311 | 24 |

For $as+bu=c$ try $y=w/\sum w_i$ on this line. If $x=y$ read the denominator directly. Otherwise the new row $v$ gives a nonzero determinant divisible by $n$,

$$
J=|b v_1-2b v_2+(a+b)v_3-a v_4|
\le(\sum w_i-1)\max_j\frac{|(b,-2b,a+b,-a)_j|}{w_j}.
$$

The table gives this upper bound. The line $5u=1$ would need $40\mid n$. At $n=16$ substitute $16s=5,6,7$ and retain primitive integral coordinates. At $n=24$, $J=24$ is possible only on the lines $4u=1,s+2u=1,s+3u=1,4s-u=1$. The rows allowed by the bound are respectively $3e_2$ or $6e_3$, $6e_2$, $4e_2$, $6e_4$. In each case some coordinate is $1/3$ or $1/6$.

If $x_1=1/3$, then $24\mid n$. Try $(3,2,2,2)/9$, so $3i+2(j+k+l)\le8$. Ordering $j\le k\le l$ and substituting $x_2+x_3+x_4=2/3$ gives the next table. The determinant column lists a signed multiple of $n$ obtained by substitution of the next row $v$. Its absolute value is bounded as before.

| Line | Rows | $w$ | Multiple | Bound |
|---|---|---|---|---:|
| $x_4=1/3$ | 0003, 0112, 1002, 2001 | 2112 | $3(v_2-v_3)$ | 15 |
| $x_4=1/4$ | 0004 | 8556 | $12(v_2-v_3)$ | 48 |
| $x_3+2x_4=1$ | 0012 | 4125 | $3(v_2-2v_3+v_4)$ | 33 |
| $x_3+3x_4=1$ | 0013 | 4233 | $3(2v_2-3v_3+v_4)$ | 33 |
| $x_3+x_4=1/2$ | 0022 | 4233 | $6(v_3-v_4)$ | 18 |

The sole larger candidate $48$ requires $v=4e_2$ or $4e_3$ on the second line and actually gives denominator $12$. At $24$ the angle $1/3$ or $1/6$ in full turns makes its incident edges project to one axis. The three-position argument of Part 2 applies. At $8$ it applies unless all four axes are different, leaving only the order $1232$ in units $\pi/4$. The primitive lists at $16$ are $1456$ and $2347$ in units $\pi/8$. Neither has supplementary adjacent angles. Their cyclic orders are

$$
1456,\quad1465,\quad1546,\qquad2347,\quad2374,\quad2437.
$$

## 3.3. Pentagon classification

Here we supply the counting argument for both kinds of frame. Use one pairing of adjacent corners at a time. A group of $b$ angles totaling $m$ straight angles contributes $2m-b$, and the sum is $N$. Only a full turn with three true angles contributes positively. Call it a triple. Their number $T$ is at least $N$, strictly larger if a straight group contains more than two angles. When $T=N$ every frame corner is occupied by a single tile. When $T>N$ there is a triple avoiding any chosen position.

Two distinct nonobtuse positions occur at the boundary. Indeed if no wall edge joins two nonobtuse ends, each of the $L$ wall edges has an obtuse endpoint. The $L-2$ boundary straight groups count at most $L-2$ obtuse angles, with at most two extra endpoint incidences from single corner occupants. Thus all inequalities are equalities. A sole obtuse corner occupant then has two distinct nonobtuse neighbors. If exactly two positions are nonobtuse and one is right, this equality case is impossible since every boundary group contains an obtuse angle. The two positions are then adjacent. Also, among any three positions of a pentagon at most one has both neighbors among them.

An acute position $u$ missing from all triples must satisfy $u=2/5$ or $3u+v=2$ for some angle $v$. Otherwise its multiplicity in each group is at most $2b-3m$. For $m=2$ only groups of sizes three, four and five need checking, precisely the exclusions just made. For $m=1$ use $2u<1$. These upper bounds sum to $N$, forcing equality everywhere. Boundary groups could only be $u$ with an obtuse supplement or three copies of $u$, contrary to two nonobtuse positions on the boundary. In particular every $u\le1/3$ occurs in a triple.

Every triple uses at least two obtuse angles. With at most two obtuse positions all of their copies are used in triples and $T=N$. Only right angles remain on the boundary. A sole corner occupant gives three consecutive right angles, leaving two angles $u,v>1/2$ of sum $3/2$ (**family A**). Otherwise there are exactly two nonobtuse positions and at least one is acute. Two right positions alone could not supply a sole corner occupant and both neighbors.

### No supplementary pair of distinct positions

Let the small angles be $x\le y\le1/2$ and the others $P=1-p,Q=1-r,S=1-s$. A boundary group containing $x$ has at least three angles, so $x\le1/3$ and $T>N$. Every triple repeats an obtuse position, since three distinct positions would leave a supplementary pair. All three obtuse positions must be repeated somewhere by the count $2T>2N$. Thus $2p,2r,2s$ are tile angles and we may take $p=x/2$.

One of $2r,2s$ equals $y$. Otherwise neither equals $x$, since two distinct complements $x/2$ give a triple with three distinct positions. If both double values lie in $\{Q,S\}$ then $r=s=1/3$. If $2r=P$, then $r\ge5/12$ and $s$ is $r,1/3$ or $(1-r)/2$. But $r+s=x/2+y\le2/3$, and the sole possible equality gives $x=1/3$ supplementary to $Q$. Thus take $r=y/2$, $s=(x+y)/2$ and $x<y$. Now $2s$ equals $P,Q$ or $S$, giving $3x+2y=2$, $2x+3y=2$ or $x+y=2/3$.

A boundary group containing $y$ uses only small angles since $p,r,s<y$. The first relation forces $x=1/3,y=1/2$ and only $xxx,yy$ boundary groups, so some corner has a sole occupant with only two boundary positions available. In the second, $y=1/2$ gives a supplementary pair, otherwise $2x+y,x+2y,3y$ all exceed one. In the last, $1/6\le x<1/3<y$ and the number of $x$ needed with one or two copies of $y$ is $1+1/(3x)$ or $2-1/(3x)$. Integrality forces $x=1/6,y=1/2$, giving **Q12**, $(2,6,8,9,11)/12$.

### A supplementary pair

Write the angles as $x,z,P=1-x,Q=1-r,S=1-s$ with $0<x<1/2$, $0<z\le1/2$, $0<r\le s$ and $r+s=z$. A boundary group with $z$ cannot contain $Q,S$.

If $x=z\ne1/3$, the only straight groups are $xP$ or $zP$. For $x>1/3$ this is immediate. For $x<1/3$ all three obtuse angles exceed $2/3$, so a group of sum $m$ has at most $m$ of them, with equality everywhere by totals. All corners now have sole occupants and only three boundary positions are available. The same position would have to occupy all four corners, requiring a right angle. Thus $x=z=1/3$, giving **family B**, $1/3,1/3,2/3,u,v$ with $u+v=5/3$, $u,v>2/3$. The acute frame corners force the consecutive positions $2/3,1/3,1/3$, up to reversal.

If $x<z<1/2$, the straight group with $z$ uses only small angles, so $x<1/3$ and $T>N$. The triple with $x$ must be $xQQ$, giving $r=x/2$. A triple avoiding $Q$ is now only $PPz$ or $SSS$, giving $z=2x$ or $z=1/3+x/2$. In the first case $1/x$ is integral and $x<1/4$, so $x\le1/5$. All obtuse angles exceed $2/3$, impossible for the straight group with $z$. In the second case $S=2/3$, $P,Q>2/3$. Every group has at most as many $P$ as $x$. Indeed two $P$ need two $x$ since $z\ne2x$. A single $P$ without $x$ needs $1+x$ in a full turn. This lies between $2z$ and $3z$, and adding $Q$ or $S$ leaves $3x/2<z$ or $x+1/3$ strictly between $z$ and $2z$. Totals require equality, contradicted by $xQQ$.

If $z<x$, the straight group with $z$ gives $T>N$ and $z\le1/3$. When $x\le1/3$, its triple can only be $xSS$, so $s=x/2>r$. A triple avoiding $S$ must be $PPP$, hence $x=1/3$. Now $S=5/6$ and $0<r<1/6$. Every $Q$ needs $z$, since two $Q$ leave $2r<z$, $QS$ leaves $z$, and $1+r$ is not a multiple of $1/3$. Totals force every $z$ to meet $Q$, impossible on the boundary. When $x>1/3$, take a triple avoiding $S$ if $r<s$, or avoiding $z$ if $r=s$. The only possibility, interchanging equal positions when necessary, is $PPQ$, so $r=1-2x$ and $x\ge5/12$. The missing-acute-position exceptions fail, since $r=3x-1$ gives $x=2/5$ and $s=3x-1$ gives $z=x$. Thus $xSS$ occurs, $s=x/2$ and $z=1-3x/2>1/4$. Only $zzz$ can be straight with $z$, yielding $(x,z,P,Q,S)=(4,3,5,8,7)/9$. In these units every straight group uses an odd number of odd angles and every full turn uses at least two, since $4,8$ cannot sum to $18$. Totals force one per straight group, contradicting $zzz$.

Finally $z=1/2$. If $x$ occurs in a triple it is $xQQ$, giving $r=x/2$. Otherwise $x>1/3$ and $x=2/5$ or $3x-1\in\{r,s\}$. Since $z$ occurs on the boundary a triple avoids it. The possible words are $PPQ,PPS,PSS,SSS$. The first two require $1-2x\in\{r,s\}$, forcing $x=2/5$ since the two distinct candidates sum to $x<1/2$. This gives $r=x/2$, as does $PSS$. If only $SSS$ occurs without $z$, then $s=1/3,r=1/6$ and the only triple with $z$ is $zQS$. That uses more than $N$ copies of $S$ in total. We obtain **family C**

$$
(a,b,c,d,e)=(x,1/2,1-x,(1+x)/2,1-x/2).
$$

The parameters $1/3,1/4$ give **Q6** and **Q8**, respectively.

## 3.4. Pentagon edge polynomials

In A or B with $u\ne v$ label $u,v$ by $1,-1$ and all other positions by zero. In A every triple uses exactly one of each and exhausts them. In B at most two such angles enter any group and a single one cannot be completed by thirds. A pair must sum to $5/3$, hence uses one of each. Their common edge has a singleton height. For equal $u,v$ in A, cancel the parallel parts of the sides of the rectangle with an isosceles right corner cut off. The three remaining positions give (3) by Part 2. In B with equal angles take the edge between the $60^\circ$ angles first. The exponents in units $\pi/6$ are $0,4,6,7,8$, with the fourth edge alone imaginary on projection to $i$.

In C use labels $(2,0,-2,1,-1)$. For each group the label sum $W$ satisfies $xW\in\mathbb Z$. Below $1/3$ the negative positions $c,e$ exceed $2/3$, giving $W\ge-4$. Above $1/3$ they exceed $1/2$, giving $W\ge-6$. Negative weights are therefore impossible except at $1/4,1/3,2/5$. Else all weights vanish by the global sum. Heights with successive differences of absolute values one and two take at least three distinct values, hence have a singleton. The straight groups are $ac,bb$ by setting $W=0$ and summing angles. At $2/5$ the same straight groups follow directly. Hence in all these cases $b$ lies between $a,c$ in the cycle, since sole corner occupants can only use the middle of these three boundary positions.

For each remaining order start at the unique acute angle and walk toward the right angle, which is adjacent by the endpoint argument. Write $\ell_j$ for the lengths.

* In Q6 the direction exponents are $(0,3,5,7,8),(0,3,5,6,8),(0,3,4,6,8)$ in units $\pi/6$. At $i$ the first has real part $\ell_1+\ell_5$, the third imaginary part $-\ell_2$. The second has real part $\ell_1-\ell_4+\ell_5>0$ by actual horizontal closure.
* At $x=2/5$ the two lists are $(0,5,9,12,14)$ and $(0,5,9,11,14)$ in units $\pi/10$. At $i$ the first has imaginary part $\ell_2+\ell_3$. Vanishing of the second requires $\ell_1=\ell_5=w$ and $\ell_4=\ell_2+\ell_3$. Actual closure gives $kw=2\ell_3+\ell_2$, $k\ell_2=w$ with $k=(1-\sin18^\circ)/\cos18^\circ<1$, impossible.
* In Q12 the list is $(0,6,6+\alpha,14-\gamma,14)$ in units $\pi/12$, with $(\alpha,\beta,\gamma)$ a permutation of $(4,3,1)$. Modulo four the first position is unique and the second and fifth coincide. Either one more joins them, or the two middle positions coincide. Part 2 applies.
* In Q8 the list is $(0,4,4+\alpha,10-\gamma,10)$ in units $\pi/8$, with $(\alpha,\beta,\gamma)$ a permutation of $(3,2,1)$. The second edge is alone at position four modulo eight. Thus $f\ne0$. For the real estimate keep all orders.

This completes Theorem 1. Outside the five triangle lists, seven quadrilateral orders and Q8, it also proves the inequality in Theorem 2. No conclusion about a valuation has been used to shorten those lists.
