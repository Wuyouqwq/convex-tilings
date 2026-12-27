# Appendix A. An alternative proof by hand using multiplicities in place of angle slices

[Angle reduction](01-angle-reduction.md) · [Version notes](README.md)

The two parts of this appendix replace the quadrilateral and pentagon slices, respectively, in Section 4 of [the angle reduction](01-angle-reduction.md). The main proof retains the integer table. Equation numbers refer to that chapter.

## 1. Six lines for quadrilaterals

This section replaces the quadrilateral computation in Section 4 of the angle reduction. It uses only (1) and (4), with no conditions on the frame corners. The test-point argument applies the coordinatewise condition in (4) before the first reduction in dimension, so it also covers denominators whose largest power-of-two divisor is exactly four even when some angle fractions are unreduced.

Put $x=\theta/2=(a,b,c,d)$, with least common denominator $L$. By (4), $8\mid L$, every $2x_j$ has even denominator in lowest terms, and $0<x_j<1/2$. If $L=8$, the positive integers $8x_j$ are at most three and sum to eight. Four twos would violate minimality of the denominator, and two ones and two threes would force supplementary adjacent angles. Only $(1,2,2,3)$ remains.

Suppose $L>8$. The actual rows satisfy $rx=1,\ |r|\ge3$. By (1) and the singleton condition, for every $y\ne x$ with coordinate sum one there is an actual row with $ry<1$. Taking $y=\mathbf1/4$ gives a row of length three. Three distinct positions would sum to less than one, and three occurrences of one position would give an actual angle with denominator three. Thus after relabeling,

$$
                  2a+b=1,\quad c+d=a,\quad 1/4<a<1/2 .
$$

Next take $y=(2,2,1,1)/6$. This gives a row $q=ijkl$ with $2(i+j)+k+l\le5$. Up to interchanging $c,d$, only the six lines in the table remain. To see this, for $i+j=0,1,2$ it suffices to take $k+l$ from $3$ to $5$, from $2$ to $3$, and equal to $1$, respectively, placing the smaller of $k,l$ first. The rows $0003,0005$ give odd denominators, and $c,d<a,\ 2a<1$ directly exclude the other omitted rows. The last two entries in the first column may be interchanged independently for each row. The second column always states the relation in terms of $c$.

| Row $q$ up to interchange of the last two entries | Relation | $w$ | $B$ | Upper bound |
|---|---|---|---|---:|
| $0023,1012,2001$ | $c=b$ | $(2,1,1,1)$ | $(1,-2,-2,3)$ | 12 |
| $0004$ | $4c=1$ | $(3,2,2,1)$ | $(4,-8,0,4)$ | 28 |
| $0013,1002$ | $a+2c=1$ | $(3,1,2,1)$ | $(2,-4,-1,3)$ | 24 |
| $0014,1003$ | $a+3c=1$ | $(2,1,1,1)$ | $(3,-6,-1,4)$ | 24 |
| $0103$ | $3c=2a$ | $(3,2,2,1)$ | $(3,-6,2,1)$ | 21 |
| $0201$ | $c=4a-1$ | $(2,3,1,1)$ | $(1,-2,4,-3)$ | 24 |

In each row $w/\sum w$ lies on the indicated line and differs from $x$. Choose an actual row $r$ such that $rw\le \sum w-1$. The column of signed minors of the first three equations $\sum x_i=2a+b=qx=1$ is $\pm B$, using the first listed row $q$ and ordering the last two entries as in the second column. Hence Cramer's rule gives

$$
       L\mid |rB|,\qquad 0<|rB|\le(\textstyle\sum w-1)\max_j |B_j|/w_j.
$$

The bounds in the last column allow only $L=16,24$.

If $L=24$, none of the $24x_j$ can be divisible by four, so $24a=7,9,11$. The third row requires $24a$ to be even. The fourth allows only $24a=9$ but then gives $24d=4$. The last row gives $4\mid24c$. In the second row, $r=ijkl$ must satisfy $|i-2j+l|=6,\ 3i+2j+2k+l\le7$. The only possibilities are $0006$ and $0300$, both giving odd denominators.

Thus $L=16$. The upper bound already excludes the first row. Substitute $16a=5,6,7$ in the second column of the remaining five rows, requiring $16c,16d$ to be positive integers and the four entries not all even. From top to bottom the lists of pairs $(16a,16c)$ are

$$
 \varnothing,\quad(5,4),(7,4),\quad(6,5),\quad(7,3),\quad
 \varnothing,\quad(5,4).
$$

Thus the only actual angle multisets with denominator eight are $(1,4,5,6)/8$ and $(2,3,4,7)/8$. We can proceed directly to Section 5.2 of the [angle reduction](01-angle-reduction.md).

## 2. Direct classification of pentagons by straight-angle groups on the frame and multiplicities

The following argument replaces all the pentagon slices and the final filter in Section 4 of the angle reduction. It uses only (1) and (5), with no assumption that the angles are rational, that the angle equations have full rank, or that $\Delta<1$. In (5) use only straight-angle groups actually occurring on the frame, including every pair of adjacent frame corners. The proof of (5) applies unchanged. Positions with equal angles still carry separate labels.

Divide the actual angles by $\pi$ and order them as $a\le b\le c\le d\le e$. The actual rows $r$ satisfy $r\theta=2,\ |r|\ge3$, and the weighted mean of the multiplicity $r_s$ of each angle position is $2/3$. We repeatedly use positivity of the weights. If a linear form is strictly below its mean on one row, it must be strictly above its mean on another. In particular,

* For any test column $T$ with coordinate sum three, the mean of $rT$ is two.
* Both $C=r_c+r_d+r_e$ and $H=r_d+2r_e$ have mean two.
* A straight-angle group $w$ on the frame gives the actual row $2w$. If some such group contains more copies of $a$ than of $s$, some actual row satisfies $r_s>r_a$.

By (5) some frame group contains at least two angles other than $a$, so $b\le1/2$. If $c\le1/2$, take $T=(1/2,1/2,1/2,3/4,3/4)$. Only a row of length three with at least two angles from the first three positions could give a value below two, but its actual sum would be less than two. Thus equality holds everywhere. A frame group can then consist only of two angles from the first three positions, contradicting the requirement in (5) that the number of positions plus the maximum group length be at least six. Write

$$
       c=1-x,\quad d=1-y,\quad e=1-z,\qquad
       1/2>x\ge y\ge z>0,\qquad x+y+z=a+b .
$$

Call $a,b$ the small angles and $c,d,e$ the large angles. We refer to $d,e$ as the last two angles. Juxtaposition, as in $de,ee$, denotes two angles occurring in the same group. A frame group containing a large angle can add only a single $b$ or one or more copies of $a$, since the required supplement is less than $a+b\le2b$. Of $x,y,z$, only $x$ can equal $b$.

### 2.1. The case $b<1/2$ and $x\ne b$

Some frame group uses only small angles and contains at least two copies of $b$. Hence $a\le1/3$, and the mean of $C$ forces three large angles to occur together in some group, so $x\ge1/3$. If $x>b$, then $y+z<a$ and $d,e$ are both greater than $2/3$. Neither $de$ nor $ee$ can be completed to two. Thus $H\le2$, contradicting $H=0$ for the indicated frame group and the mean of $H$.

If $x<b$, then $b>1/3$. The indicated frame group contains exactly two copies of $b$, and $a+2b\le1$. Thus $2x+y<a+b+x<1$, or $2c+d>2$, so $d>2/3$. Take

$$
                 T=(0,1/3,2/3,1,1).
$$

The indicated group gives $rT<2$, so some row has $rT>2$. Ignoring $a$, distinguish cases according as $d,e$ occur a total of zero, one, or two times. With zero occurrences we need $r_b+2r_c\ge7$, but $7b,5b+c,3b+2c,b+3c,4c$ all exceed two. With one occurrence, $4b+d,2b+c+d,2c+d$ also all exceed two. Thus we need two occurrences together with a $b$. Since $2y<x+y+z=a+b$, the supplement required by these two angles is exactly $b$. Also $y+z=a+b-x<b$, so only $2y=b$ is possible.

Now $2z=2a+b-2x<a$, since $a+b\le1-b<2/3$. The mean of $H$ forces $de$ to occur together. The required supplement $a+b-x$ lies strictly between $a$ and $b$, so it must be at least $2a$. Hence

$$
           x-b/2<a\le b-x,\qquad x-b/2<a\le1-2b .
$$

Since $x\ge1/3$, these give $b>4/9$ and $b<4/9$, respectively, a contradiction.

### 2.2. The case $b<1/2$ and $x=b$

Here $c=1-b,\ y+z=a$. Only $a,b,c$ are available on the frame, so some frame group has length at least three, and $a\le1/3$.

If $b\le1/3$, take $T=(1/3,1/3,2/3,5/6,5/6)$. No row can have $rT<2$. Indeed, without $d,e$, the actual sum is at most $5b,1+2b,2-b$ for zero, one, or two copies of $c$, respectively. With one $d$ or $e$, one can add at most three small angles or a $c$ and one small angle, in either case falling short of two. With two occurrences no further angle can be added. Thus every frame group attains equality on $T$ and consists of either three small angles or a $c$ and one small angle. The former must occur, giving $b=1/3$. If $a<b$, only the positions $b,c$ would be available, contrary to (5). Thus

$$
           a=b=1/3,\quad c=2/3,\quad d+e=5/3,\quad d,e>2/3 .
$$

Suppose $b>1/3$. Put $h=1-2b,\ g=3b-1$, so $h+g=b>a$. A frame group of length at least three must use $a$ and contains neither $d$ nor $e$. We first prove

$$
          z\in\{h,g\},\qquad y\in\{h,g,b/2,c/2\}.                \tag{I}
$$

If $y>z$, take a row with $r_e>r_a$. Two copies of $e$ cannot be completed to two, and $de$ must be paired with $a$. Thus this row contains just one $e$ and neither $a$ nor $d$. Only $2c$ or $3b$ can supply the remaining sum, giving $z=h$ or $g$. The same argument applies to $r_d>r_a$, with the additional possibilities of two copies of $d$ paired with $b$ or $c$, since $a<2y<2a$. If $y=z$, take instead a row with $r_d+r_e>2r_a$. Any two of the last two angles, allowing repetitions, can only be paired with $a$. Hence a single occurrence again gives $z=y=h$ or $g$. If $z=g$, then $2z\le a<b=g+h$ gives $g<h$, so there is indeed a row consisting of one of the last two angles and $3b$.

If $z=g$, then $g<a$, and $y$ can only be $g$ or $b/2$, since $g+h=b$ and $g+c/2>b$. The row with $3b$ just obtained has $C=1$, so some group must contain three large angles. Yet $3c$ falls short by $g<a$, and pairing $2c$ with one of the last two angles requires its supplement to be $h$ because the discrepancy is less than $a$, whereas $y,z\le b/2<h$. One $c$ together with two occurrences of the last two angles already exceeds two. This is a contradiction.

Hence $z=h$. If $y=h$, then $a=2h<b$. Take $T=(0,1/2,1/2,1,1)$. A frame group of length at least three has value less than one on $T$, since $2b+a>1$. But $5b,3b+d,b+2d,3d$ all exceed two, so no row can have $rT>2$. Also $y\ne g$, leaving $2y=b$ or $c$. Thus $a=h+y>1/4,\ 2a+b>1,\ 2b+a>1$, and the only possible frame group of length at least three is $3a$. Substitution of $a=1/3$ gives

$$
       (3,4,5,7,8)/9,\qquad(5,7,8,11,14)/15 .
$$

Since $e=2b$ in both cases, put $J=2r_b+r_c+2r_d+4r_e$. Its mean is six, and the frame group $3a$ gives zero. Thus some row has $J\ge7$. Multiplying the row equation by twice the denominator gives, respectively,

$$
   36=4J+6(r_a+r_c+r_d),\qquad
   60=7J+10r_a+9r_c+8r_d .
$$

Hence $r_a+r_c+r_d\le1$. But in the original integer equations modulo four and modulo seven, respectively, the required residue is two in both cases. At most one occurrence of $a,c,d$ can give only the residues $\{0,3,1\}$ and $\{0,5,1,4\}$, respectively, a contradiction.

### 2.3. The case $b=1/2$

By (5), $2b$ must occur on the frame, and another group must use $a$. The mean of $C$ gives $x\ge1/3$. If $a>1/3$, every frame group has length two, so at least four positions occur on the frame. This forces $x=y=a,\ z=1/2-a$. But $3c<2<3c+a$ and $2c+e>2$, so no group contains three large angles, a contradiction.

If $a=x$, then $a=x=1/3,\ y+z=1/2$. If $y<1/3$, then $1/6<z\le y<1/3$. The frame group $2b$ forces a row with $r_d+r_e>2r_b$. Since both of the last two angles exceed $2/3$, this row contains no $b$. Yet for any one or two occurrences of the last two angles the remaining sum is never an integer multiple of $1/3$. Thus $y=1/3$, giving $(2,3,4,4,5)/6$.

Henceforth $a<x$. Put $p=1/2-x$. Then

$$
   0<p\le1/6,\qquad c=1/2+p,\qquad y+z=a+p<1/2 .
$$

For each $s=d,e$, some frame group contains more copies of $a$ than of $s$. Otherwise the only frame group using $a$ would be $a+s$, which together with $2b$ is insufficient for (5). Taking a row with $r_s>r_a$ for each of the two choices gives

$$
       z\in\{p,2p,a/2\},\qquad
       y\in\{p,2p,1/4,c/2,1/3\}.                               \tag{II}
$$

To justify the possibilities, a row containing $de$ needs a remaining sum of $a+p<1/2$. Only copies of $a$ can supply it, precluding the required strict inequality. If $s$ occurs once, the remaining angles can only be $b+c$ or $2c$, giving $1-s=p$ or $2p$. If it occurs twice, then $2(1-s)\le2y<a+1/2$, and only a single $a,b,c$ can accompany the pair. Since $2z<1/2$ and $2y\ge a+p$, this gives only $2z=a$ or $2y=b,c$, respectively. Three occurrences can only be $3d$, and $3y<3(a+1/2)/2<1+a$ leaves no room for another angle.

First exclude $y=1/3$. In this case $z=a+p-1/3\le p$ and $z<a/2$, since $a<x=1/2-p\le2/3-2p$. Thus $z=p,\ a=1/3,\ 0<p<1/6$. Then $r_e\le r_b$ on every row. Indeed, two copies of $e$ cannot be completed, while one $e$ without $b$ still requires $1+p$. After subtracting zero or one copy of $c$, the remainder is not an integer multiple of $1/3$, and two copies of $c$ already exceed the required sum. The frame group $2b$ gives strict inequality, a contradiction.

By (II) we now have $y<1/3$, so every row has at most two occurrences of the last two angles. The frame group $2b$ and the mean of $H$ force $de$ or $ee$ to occur together. Thus $a+p$ or $2z$ is a positive integer multiple of $a$. If $z=2p$, then $a=y+p\ge3p$, leaving only $2z=a$. If $z=p$, then $a=y\ge p$, leaving only $2z=a$ or $a=p$. In the latter case $y=z=p=a$. Every row then satisfies $r_d+r_e\le r_a+r_b$, since a single occurrence of one of the last two angles cannot be accompanied solely by copies of $c$, and two occurrences require $2a$. The frame group $2b$ gives strict inequality, a contradiction.

Thus $z=a/2,\ y=p+a/2$. By (II) only the following cases remain.

$$
         \text{Case A}\quad a=2p,\ y=a,\qquad
         \text{Case B}\quad a=1/2-2p,\ y=1/4 .
$$

Indeed, $y=c/2$ gives $a=x$, while $y=1/3$ gives $a\ge x$.

**Case A.** Take $T=(0,1/2,1/2,1,1)$. Among frame groups only $2b,a+d$ can attain one on $T$. All others fall below one, so (5) forces a row with $rT>2$. Since $5b,3b+d,3d$ all exceed two, this row must use two occurrences of the last two angles and one $b$ or $c$. Since $y+z<1/2$, the pair must be two copies of $d$. Also $2y<a+1/2$, so $4p=b$ or $4p=c$. The latter gives $p=1/6,\ a=x$, leaving only $p=1/8$.

**Case B.** We have $1/6\le a<1/2$ and $x=(a+1/2)/2,\ y=1/4,\ z=a/2$. A frame group using $a$ requires one of $1,1/2,x,y$ to be a positive integer multiple of $a$, giving directly

$$
           a\in\{1/3,1/4,1/5,1/6\}.
$$

For $a=1/3$ only $3a,2b$ are available, contrary to (5). For $a=1/5$ the angles are $(4,10,13,15,18)/20$, and every row satisfies $r_c+r_e\le2r_a$. Indeed, in the absence of $a$, reduction modulo five gives $5\mid r_c+r_e$, forcing the sum to be zero. In the presence of $a$ the claim follows from $a+3c>2$. The frame group $5a$ again gives strict inequality, a contradiction.

Thus Cases A and B together leave only $(2,4,5,6,7)/8$ and $(2,6,8,9,11)/12$.

### 2.4. Returning to the direction labels

For the last three isolated angle multisets, use the actual angles directly as the rational test column. On the segment, if some actual row contains different numbers of $d,e$, there are at most two occurrences of these angles in total, and the remaining angles sum to an integer multiple of $1/3$. A single occurrence is impossible. Two occurrences of the same position force its angle to be $5/6$, giving the midpoint. Thus away from the midpoint we may take the homogeneous column $(0,0,0,1,-1)$ and use the midpoint as the rational test column. At the midpoint itself use the actual angles. The rest of the argument follows Section 5.3 of the [angle reduction](01-angle-reduction.md) directly, without determining the dimension of $P_*$.
