# The two arms of a right angle

**You Wu**

[One convex junction](Seven-Single.md) · [Previous. The binary kernel](Seven-Single-Parity.md) · [Small counts](README.md)

## 7. Actual classes before substitution

We finish the proof for one all-convex interior junction. From [§§3–6](Seven-Single-Parity.md), $p=4$ or $5$ unfixed columns are independent over both $\mathbb R$ and $\mathbb F_2$. A single RN class $h$ is fixed by one or more two-piece walls $h+h$. It occupies $H=1$ or $2$ slots in the six rows. All other columns have nonzero residue. Each of the $H$ vanishing rows contains $h$ and the difference of an RN and a single-colour column in the same residue class. There is one active row of each type $A_1,A_2,A_3,D$ and, when $H=1$, one additional active row repeating a type.

Write $s$ for the number of $h+h$ walls. Recall that $j$ counts all two-piece RN walls and $\ell$ the distinct complementary pairs on them using different names. We have

$$
 1\le s\le j\le3,\qquad j>s\ \Longrightarrow\ \ell\ge1 .
$$

Every retained actual class occurs on a cut seam. In particular the $H$ slots count all appearances of $h$ on cut seams and on walls of at least three pieces together. The two-piece walls contribute a further $2s$.

### 7.1. Counting convex and reflex ends

Restore the distinct actual classes of [§1.2](Seven-Single.md), including the two members of a complementary pair separately. Omit the private variables. Give each actual class $i$ an indeterminate $X_i$. Give each discarded label its own indeterminate. Its edges occur only in whole matches away from marked points, with a common pair of endpoint colours. For every tile angle of $90^\circ$ enter the product of the two incident edge variables, and for every $270^\circ$ angle subtract the product. Let $F$ be the sum over the seven tiles. Correspondence of prototype edges gives

$$
 F\in7\mathbb Z[X_i],\qquad Q_i=\frac{\partial F}{\partial X_i}(\mathbf1).
$$

Thus $Q_i$ counts the R ends in class $i$ with signs $+$ for convex and $-$ for reflex. A genuine edge has $\kappa_i=1$ or $2$ R ends for RN or RR. Consequently $Q_i$ is divisible by seven for RN and by fourteen for RR, since an RR edge of the prototype contributes $0$ or $\pm2$ before replication. NN contributes zero.

Let $b_i,c_i$ count appearances on the boundary and on cut seams respectively, and put $d_i=b_i+c_i$. Write $B_i$ for the signed R count of those appearances and $E_i$ for the contribution from whole matches. Then

$$
 Q_i=B_i+E_i,\qquad E_i\in2\mathbb Z_{\ge0},\qquad
 \sum_i E_i\le10,\qquad \sum_i Q_i=28. \tag{6}
$$

At the end of a whole match the two R ends cancel at an ordinary bend. A positive contribution can come only from the common arm of a straight group of two right angles. Each of the five groups gives at most two, even when the two ends of a single matched edge occur in different groups. The overall count is eight from the square corners and twenty from the five groups.

An RN class has $Q_i\equiv d_i\bmod2$. Boundary ends counted here are convex, so whenever $c_i<7$,

$$
 Q_i\ge-\kappa_i c_i>-7\kappa_i
$$

for RN or RR. Divisibility then gives $Q_i\ge0$. We will establish $c_i<7$ in each case before using this conclusion. With $I=\{i:Q_i>0\}$ we obtain

$$
 \sum_{i\in I} B_i\ge28-10=18. \tag{7}
$$

### 7.2. Restoring a complementary pair

Suppose an unfixed column has $m$ slots. If it represents a single actual class, $B_i\le\kappa_i m$. If it restores two classes used together on $b$ two-piece walls, their total number of occurrences there and in the six rows is $m+2b$. If only one member has positive $Q_i$ and the other has zero, the positive member **still has at most $m$ occurrences**. Indeed the member of net count zero receives $\kappa_i b$ positive ends on those walls and a nonnegative contribution from whole matches. To compensate it needs at least $b$ cut-seam occurrences, taking at least $b$ of the $m$ slots. The other member therefore receives at most $m-b+b=m$. This argument does not apply to the separately fixed $h$.

### 7.3. A bound on negative coefficients

For class $i$ write $n_i$ for the number of its reflex R ends on cut seams. For distinct $i,j$,

$$
 [X_iX_j]F\ge-(n_i+n_j),\qquad [X_i^2]F\ge-n_i . \tag{8}
$$

At an ordinary R bend where both incident rays correspond to whole matches, the convex and reflex terms cancel. At any other such bend an uncancelled negative angle has a ray on which the two edges end at different distances. The shorter edge ends at a T-junction and both edges belong to a cut seam. Charge the negative angle to its own reflex end on that ray. Different negative angles use distinct ends. Designated positive terms at frame corners or straight groups may therefore be added to the right sides of (8).

### 7.4. At least one RR class has positive net count

We will use this observation after proving $c_i<7$ and, for $H=1$, also $s\le2$. If only RN classes had positive counts, (7) would give

$$
 18\le\sum_{i\in I} B_i
 \le\sum_{i\ {\rm RN}} d_i
 =2(g+j-a)\le18 .
$$

The equality counts two RN slots per mixed row, removes the two appearances of each of the $a$ private RN variables and restores the two-piece walls. This count is valid even in the presence of NN slots. Equality requires $g=6$, $j=3$, $a=0$, and every actual RN class to have positive net count. Since each $A_i$ is mixed, at least one of its two slots of class $i$ must be RN. Thus $f\ge3$.

With $H=1$ we have $j>s$ and hence $\ell\ge1$. There would be $f+\ell+1\ge5$ actual RN classes, each contributing at least seven. With $H=2$, the $2s+2$ appearances of $h$ give an even positive net count, at least fourteen. At least three other classes would contribute seven each. Both exceed twenty-eight.

## 8. One fixed slot

### 8.1. How the half lengths meet

Let $H=1$. The sole slot occupied by $h$ is necessarily on a cut seam. Thus every boundary appearance of $h$ is on an $h+h$ wall, whose subdivision is N. Let $P$ count square corners with both arms $h$ and put $K=[X_h^2]F$. Write $p_h,n_h$ for the convex and reflex R ends of the single cut-seam appearance, so $p_h+n_h=1$. Then

$$
 P-n_h\le K\le P+p_h .
$$

The lower bound is (8). An uncancelled positive double-$h$ term at an ordinary bend likewise requires a convex cut-seam end of $h$. Such a term at a straight group requires an outer arm of class $h$ on the straight line. This cannot be on the boundary, since the subdivision on an $h+h$ wall is N. It too uses a convex cut-seam end. The charges use distinct ends.

Now $P$ counts adjacent pairs among at most three $h+h$ walls. Thus $P\le2$. Divisibility by seven forces $K=0$ and $P\le1$, so $s\le2$. If there is no NN slot, [inequality (5)](Seven-Single-Parity.md) strengthens to

$$
 g\ge f+3, \tag{9}
$$

because $j\le2$ or else $j=3>s$ and $\ell\ge1$.

We also have $B_h\le3$. This is immediate for $s=1$. For $s=2$ the half-length walls cannot be opposite. Their weights would cancel in the original equation for class $h$, leaving its single cut-seam occurrence with nonzero weight. Here we use the [length relation before substitutions](Seven-Frontier.md). Hence $P=1$, and $K=0$ forces the cut-seam R end to be reflex, giving $B_h=4-1=3$.

### 8.2. Six slots per column

Each residue class occurs four times among one row of each of the four active types. The repeated type adds at most two more. In the class containing the difference its two columns must each have an active slot, since each occurs in at least two rows. Thus either has at most five active slots and one difference slot. The bound of six holds for all columns and gives $c_i<7$. The conclusion of §7.4 now applies.

If $p=4$, write the split class as $X,x$ with $X$ RN. As in §4.3, $A_2$ forces the third class to be single-colour $z$ and $A_3=zzx$. If the second class is $Y$, then $A_1=XxY$ and $D=XYz$. The contributions to $X$ cancel, since the sums of the weights within these types are equal after normalization. The sole difference would have zero weight. Therefore the second class is $y$ and $D=xyz$ connects all single-colour columns, which are RR. Only the difference and at most two $A_1$ rows can be mixed. This gives $g\le3$ whereas (9) gives $g\ge4$.

### 8.3. Five columns force a large RR class

Suppose $p=5$. There are $2g-1$ unfixed RN slots. Removing private variables and restoring complementary walls changes that total by an even number. There is an actual RN class $k\ne h$ of odd multiplicity. The class $h$ itself has odd multiplicity. Both must have net count at least seven. By §7.4 an RR class $L$ must have net count at least fourteen. These exhaust all twenty-eight.

The complementary member of $k$, if present, has net count zero. Thus $B_k\le6$ by §7.2, and $B_k=7-E_k$ is odd, so $B_k\le5$. If the column of $L$ has $m_L$ slots, (7) gives

$$
 18\le B_h+B_k+B_L\le3+5+2m_L,\qquad m_L\ge5.
$$

Write $b=5-f$ for the number of single-colour columns here and $u=6-g$ for the number of pure rows. Each mixed row has one single-colour slot and each pure row has three. Every column other than that of $L$ has at least two slots. Hence

$$
 6+2u\ge5+2(b-1),\qquad u\ge b-1. \tag{10}
$$

Join single-colour columns appearing in a common pure row. If the graph were disconnected, the pure rows in each component would be independent, since $u\le5$ and any five rows are independent. The number of columns minus the number of pure rows is therefore nonnegative in each component, and at most one in total by (10). Some component must be square and of full rank. Its nonzero residue vector lies in the kernel modulo seven, so it has at least three columns by [§3.1](Seven-Single-Rank.md). Since $b\le4$, there could only be a three-column component and one isolated column, with $f=1$.

Write $X$ for the only RN column. The isolated column could occur in the difference in the same residue class as $X$, or in a mixed row $XXy$ in the next class. These classes differ. Two rows $XXy$ using that same isolated column would be identical after normalization. Thus the isolated column occurs at most once, impossible.

The graph is connected and includes the RR column of $L$. There are no NN slots. Now (9) gives $u\le b-2$, contradicting (10). This finishes the one-slot case.

## 9. Two fixed slots

### 9.1. Four slots per column

There is one row of each active type. Each residue class has four active slots.

For $p=5$ the two difference rows are independent. Within the residue classes they form two disjoint edges or a path of length two. Contracting them leaves one column per class. A leaf needs at least one active slot to occur in a second row. Thus it has at most three active slots and one difference slot. A middle vertex of a path has at most two active slots and two difference slots. An unsplit class already has just four.

For $p=4$ the differences both join the same pair $X,x$. Again the third class is $z$ and $A_3=zzx$. If the second is $Y$, then $A_1=XxY$, $D=XYz$, and each column has four slots. If the second is $y$, then $D=xyz$ connects all three single-colour columns, which are RR. A pure $A_1$ would give $g=2$ with $f=1$, impossible by (5). Thus $A_1=XXy$, again giving four slots in each column.

This last check is needed. Simply counting the active slots and the two differences on the same pair would allow six occurrences of a column.

### 9.2. Three walls with the same complementary pair

We have $c_i<7$ and the conclusion of §7.4. If the total RR net count were fourteen, a single RR class would contribute it. Its $B_i$ is at most eight by §7.2. The remaining fourteen from RN classes could contribute at most eight to the left side of (7), as follows.

* If $h$ is positive, its net count is even, hence fourteen. It has at most $2s+2\le8$ occurrences.
* Otherwise at most two RN classes are positive. A single class or two from distinct columns have at most four occurrences apiece by §7.2. Two from one complementary column have at most $4+2(j-s)\le8$ together.

This gives at most sixteen in (7). Thus RR classes account for all twenty-eight and $Q_h=0$. Since $Q_h\ge2s-2$, we have $s=1$. Both slots of $h$ are on cut seams, their R ends are reflex, and $E_h=0$.

One positive RR class could supply at most eight in (7), and two from different columns at most sixteen. Consequently two actual RR classes $a,a'$ in the same complementary column each have net count fourteen. Let $m\le4$ be the number of slots of this column, and $b$ the number of two-piece walls it supplies. By (7)

$$
 18\le2(m+2b).
$$

Hence $b\ge3$. Exactly three walls use $a,a'$ and the fourth is the $h+h$ wall. Every slot is now on a cut seam, so $c_a+c_{a'}=m$.

### 9.3. Counting pairs of arms

Set $v=n_a+n_{a'}$. The three walls supply six occurrences, so

$$
 E_a+E_{a'}=28-\bigl(2(m+6)-2v\bigr)=16-2m+2v\ge8+2v .
$$

By (6) we have $v\le1$ and all other classes share at most $2-2v$ from whole matches. For any other RR class there is no boundary appearance. Its zero net count gives

$$
 n_i=c_i+E_i/2\le5-v.
$$

For any RN class $d_i\le4$, including $h$, and $n_i=(d_i+E_i)/2\le3-v$. Consequently the bounds in (8) for every coefficient containing $X_a$ or $X_{a'}$ are strictly greater than $-7$. All such coefficients are nonnegative by divisibility.

There are

$$
 M_0=(E_a+E_{a'})/2=8-m+v
$$

straight groups of two right angles whose common arm is a whole match of class $a$ or $a'$. Only two of the five groups can lie away from the three $a,a'$ walls. Each of the at least $M_0-2$ groups on those walls supplies both a square term in $X_a$ or $X_{a'}$ and a product $X_aX_{a'}$. For the sum of the two square coefficients, and separately for the product coefficient, at most $v$ negative terms can remain by the endpoint charge in (8). Therefore

$$
 \begin{aligned}
 [X_a^2]F+[X_{a'}^2]F&\ge M_0-2-v=6-m\ge2,\\
 [X_aX_{a'}]F&\ge M_0-2-v=6-m\ge2.
 \end{aligned}
$$

Some square coefficient is at least seven, and the product coefficient is at least seven. All the other coefficients involving that same variable are nonnegative. Differentiating in that variable at $\mathbf1$ gives a net count at least $2\cdot7+7=21$, contradicting fourteen.

This excludes the last possibility and proves the [one-junction theorem](Seven-Single.md). An [alternative proof of §9](Seven-Single-Flow.md) uses the original weights on the two banks of each seam.

**Result entries.** [T260072](../../Results/Topics/G0140.md#t260072), [T260073](../../Results/Topics/G0140.md#t260073), [D260034](../../Results/Topics/G0140.md#d260034).
