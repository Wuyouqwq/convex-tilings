# When the number of targets equals the order of the hole

[Extra rectangles](extra-rectangles.md) · [Five and seven tiles](extra-five-seven.md) · [Four-axis exclusion](extra-quadrilaterals.md)

**Theorem.** For an odd prime $p\ge5$, one regular $p$-gon, exactly $p$ congruent convex targets and any finite number of rectangles cannot tile a rectangle. Consequently an odd number of congruent targets must be at least $p+2$.

The [receiver bound](extra-rectangles.md) gives $N\ge p-1$, and [the two small cases](extra-five-seven.md) handle $p=5,7$. For the remaining primes we first prove two geometric exclusions that apply to all odd $p\ge11$, including composite $p$.

We use right-angle units. Throughout the next two sections $N=p\ge11$ is odd. Set $b=4/p$, so the hole angle is $2-b$. An obtuse angle $2-d$ has **deficit** $d$.

## 1. Four supporting intervals

The [angle budget](extra-rectangles.md) gives $n+a\le7$ for the genuine side count $n$ and the number $a$ of nonobtuse angles. In the two cases considered here $n+a=7$, so the total slack is exactly four. At a point with $k$ acute angles, $h$ obtuse angles and sum $m$ of these angles after deleting the others,

$$
 \rho=k+\tfrac32h-m\ge0 .
$$

Positive slack costs at least $1/2$. In particular some hole vertex has zero slack, since $p/2>4$. A nonempty zero-slack point has exactly two obtuse angles, and either no acute angle or just one. The two deficits sum to one in the first case and to the acute angle in the second.

Delete frame-parallel rectangles and choose one nondegenerate maximal interval on each of the four extreme support lines of the remaining union, as in the geometric chapter. Each endpoint occupies a quadrant and each relative interior point occupies a half-disk. A junction internal to one chosen interval is on no other such interval. An endpoint can be shared by at most two. Charge full slack at interior points and half slack at endpoints. The sum of the four charges is at most four.

## 2. Pentagonal targets are impossible

A pentagon must have exactly two nonobtuse angles, adjacent by the base argument. We consider first two acute angles and then the presence of a right angle.

### Two acute angles

Let $x\le y$ be the acute angles. Every endpoint needs at least two acute angles and costs at least one in slack. The eight endpoint occurrences use at least four distinct vertices, so there are exactly four, each occupied by two acute angles. All other points have zero slack. No remaining genuine corner can occur in an interval interior, since a nonempty zero-slack combination does not fit a half-disk and the targets have no right angles. Hence each interval is one target base. Summing the endpoint angles gives $4(x+y)=4$. The three target deficits also sum to one by the pentagon angle sum.

Outside the four exposed corners the $4p$ obtuse angles, including those of the hole, must form $2p$ pairs. Each of $x,y$ has been used four times. Thus there are eight deficit pairs with sum one, $p-4$ with sum $x$, and $p-4$ with sum $y$, counting the acute labels separately even when $x=y$. A unit sum can only be a hole deficit with a target deficit $1-b$ or two copies of a target deficit $1/2$. Two different target labels cannot sum to one since the third deficit is positive, and two hole corners cannot meet at a point. The possibilities $1-b$ and $1/2$ cannot occur together, as $b<1/2$.

**A deficit $1-b$.** Write the others as $t\le q$ with $t+q=b$. After the eight unit pairs, $p-8$ copies of $1-b>1/2$ remain. They must pair with $t$ or $q$ to give $y$. Hence $x$ equals $t$ or $q$. The smallest deficit $t$ cannot itself be a sum of two deficits, so $x=q$, and producing that sum requires $q=2t$. Thus $x=2b/3$. The remaining hole deficits $b$ must also produce $y$, since $b>x$. Even their largest possible sum is $b+q=5b/3<1-2b/3=y$, a contradiction.

**A deficit $1/2$.** The eight unit pairs use sixteen copies of this deficit, hence $p\ge17$. Write the others as $t\le q$, $t+q=1/2$. Then $b<1/4\le q$. Each remaining copy of $1/2$ must form $y>1/2$, so $x<1/2$. If $q$ ever pairs with $1/2$ then $x=t$. To make a sum of $t$ both summands must be less than $t$, so only $b+b$ could work, impossible. Nor can $q$ pair with $t$, which gives $1/2$.

The $p$ copies of $q$ cannot pair just with themselves by oddness or just with $b$ because one sum would then occur at least $p$ times. Both kinds occur. Thus $2q=y$ and $q+b=x$. Writing $1/2+u=y$ gives $u=1/2-q-b<t\le q$, so $u=b$. Together with $3q+b=1$ this gives $b=1/10$, or $p=40$, a contradiction.

### At least one right angle

Write $x\le1$ for the other nonobtuse angle. The three target deficits sum to $1+x$. At some zero-slack hole vertex the accompanying deficit $A$ is $1-b$ or $x-b$.

We first rule out rational $x$ with reduced denominator $q$ coprime to $p$. In particular this rules out $x=1,1/2$. Write the other deficits as $t,1+x-A-t$. At a junction let $a,d,c$ count the three deficit labels in that order beginning with $A$, and let $e$ indicate a hole vertex. Integrality of the angle sum gives

$$
 q(Db+Lt)\in\mathbb Z,\qquad (D,L)=(e-a+c,d-c).
$$

Every pair $(D,L)$ is a sum of at most three vectors from $(1,0),(-1,0),(0,1),(1,-1)$, since four obtuse angles cannot meet. Any determinant of two basic vectors has absolute value at most one. Thus any determinant of two junction vectors has absolute value at most nine. Eliminating $t$ shows that it is divisible by $p$, since $\gcd(4q,p)=1$. All determinants vanish. The sum of the vectors is $(p,0)$, so every $L$ vanishes, and then $p\mid D$ forces $D=0$. This contradicts the sum.

### One of the deficits equals $x$

Suppose none does. Each of the four supporting intervals costs at least one. If an endpoint splits into acute angles it needs at least three copies of $x$, since $1/2$ was excluded. Even its half-charge is at least one. Otherwise the two endpoints are occupied by target right angles. Starting from either endpoint along the supporting side, the other end of that target side cannot be a right angle, since the tile has only one. Thus we encounter an interior junction with a nonright angle.

If there are only nonobtuse angles at this junction it costs at least one. With one obtuse angle and $k$ acute angles it costs $k-1/2$. In the only case costing less than one, $k=1$, the obtuse angle must be a hole angle, since no target has deficit $x$. The hole then has a whole side on the interval, and its other endpoint is interior as well and costs at least another half.

All four intervals therefore cost exactly one. At most one can contain a hole side. In its absence equality allows a single endpoint split into three acute angles or an interior straight angle made of nonobtuse corners. If this last combination contains a right angle, its two acute angles each have size $1/2$, already excluded. The possibilities give $x=1/3$ or $x=2/3$. If there is a hole side, both its endpoints must cost exactly half, requiring $x=b$, impossible for these values and odd $p\ge11$. Hence all four intervals have the same type. When $x=2/3$ their four interior junctions use twelve acute angles, giving $p\ge13$.

The intervals use all the slack. All hole vertices have zero slack and some target acute angles are already used on the intervals, so at least one hole angle pairs with an obtuse angle alone. This gives a deficit $A=1-b>x$ in both cases. The two other deficits sum to $x+b$, and neither equals $b$, since its partner would equal $x$. Thus every copy of $A$ must pair with the hole. These pairs use up both kinds. The two remaining labels have odd multiplicities, so a pair using both labels must occur. Its sum $x+b$ is neither $x$ nor one, a contradiction.

### Two junctions with a small determinant

The target deficits are now $A,1-A,x$. Denote their multiplicities by $a,d,c$ and the hole multiplicity by $e$, so $h=a+d+c+e\le3$. Let $k$ be the number of acute angles. At a zero-slack hole vertex its partner has deficit $1-b$ or $x-b$. After interchanging the first two labels if necessary, the possibilities are the following three rows. In each row the angle equation at **every** junction gives $Db+Lt\in\mathbb Z$.

| Condition | $t$ | $D$ | $L$ |
|---|---|---|---|
| $A=1-b$ | $x$ | $e-a+d$ | $c-k$ |
| $A=x-b$ | $x$ | $e-a+d$ | $c-k+a-d$ |
| $x=1-b$ | $A$ | $e-c+k$ | $a-d$ |

The sum of $(D,L)$ is $(p,0)$. The slack at a single point is at most four, so $k+3h/2\le8$, giving $|D|,|L|<p$. In particular $L=0$ implies $D=0$. Elimination of $t$ shows that all two-point determinants are divisible by $p$.

In the first two rows $|D|\le3$ and some $D$ is coprime to $p$. Otherwise $3\mid p$ and all nonzero $D$ have absolute value three. There must be at least $p/3\ge5$ such points, each with three obtuse angles and slack at least $1/2$. None lies on a supporting interval. Each interval also costs at least half, by an endpoint split or an interior nonright angle as above. This would exceed four. Thus $x$ in these two rows is rational with denominator divisible by $p$, since $Lt$ at a coprime $D$ has denominator $p$. It follows that $D=0$ also implies $L=0$. In the third row $x=1-b$ already has denominator $p$. In all three rows a point with $h=0,k>0$ is impossible.

Each supporting interval therefore starts and ends with a single right angle. In its interior there must be a junction with $h=1,k\ge1$. Select one per interval, deduct $1/2$ from its slack, and call twice the remaining slack $s$ at each point. We have $s\ge0$ and $\sum s=4$. At selected points $s=2k-2$. Elsewhere $s\ge3h+2k-8$. Thus

| $h$ | 1 | 2 | 3 |
|---|---:|---:|---:|
| Maximum $k$ | 4 | 3 | 1 |
| Lower bound on $s$ at that maximum | 3 | 4 | 3 |

Also $h=2,s\le1$ implies $k\le1$.

In the third row $|L|\le3$ and $|D|\le4$. A value $D=5$ would require $e=1,k=4$, yet the hole angle plus four copies of $x$ gives $6-20/p>4$. If $D=0,L\ne0$ at some point then $p\mid LD'$ for every other point. Choose $D'\ne0$. A nonzero product of an integer of absolute value at most three and one of absolute value at most four has no odd divisor exceeding nine. Thus in the third row as well, $D,L$ vanish together.

There are both positive and negative values of $L$. Some pair with $L_1<0<L_2$ has

$$
 n'=D_1L_2+D_2|L_1|>0 .
$$

Indeed the sum of these expressions over all such pairs is $p\sum_{L_j>0}L_j>0$. We know $p\mid n'$. The following bounds give $n'\le10$.

1. In the first row $D_1\le3$, $|L_1|\le4$, with no simultaneous equality by the table of $k$. Also $L_2\le3$ and $D_2+L_2\le3$. If $D_2\le0$ then $n'\le9$. Otherwise $(D_2,L_2)$ is bounded componentwise by $(1,2)$ or $(2,1)$. The former gives $n'\le10$ and the latter gives the same bound since $D_1,|L_1|$ cannot both be maximal.
2. In the second row $D_1\le3$, $|L_1|\le5$, again without simultaneous equality. Here $L_2\le3$ and $D_2+L_2=e_2+c_2-k_2\le3$. A positive $D_2$ can only be one. Indeed $D_2\ge2$ would require $e_2+c_2=3$ and hence $a_2=d_2=0$, giving $D_2=e_2\le1$. Thus $n'\le10$.
3. In the third row $|L|=1,2,3$ gives respective upper bounds $4,3,1$ on $D$. For $|L|=1$, reaching four requires $h=1,k=4$ or $h=2,k=3$. For $|L|=2$, reaching three requires $h=2,k=3$. For $|L|=3$ we have $a+d=3$, so nonzero $D$ requires $k=1$. Each maximum costs $s\ge3$. If one $|L|=3$, the other point has $s\le1$ and hence either $|L|=1,D\le3$ or $|L|=2,D\le1$. This gives $n'\le10$. When both absolute values are at most two, the crude bounds for $(1,1),(1,2),(2,2)$ are $8,11,12$. The last two cannot attain both $D$ maxima, lowering the bounds to at most ten.

This contradicts $p\ge11$. The pentagon exclusion is proved for every odd $p\ge11$.

## 3. Quadrilaterals with three nonobtuse angles

Two right angles were handled by the [two-marked-angle lemma](extra-rectangles.md). The case of three acute angles was excluded there even for different tile shapes. Suppose there is one right angle, two acute angles $x\le y$ and one obtuse angle $z=3-x-y$. Thus $x+y>1$.

First suppose some endpoint splits into acute angles, or an internal point of a supporting interval uses one right angle and several acute angles. These acute angles sum to one. They must be copies of $x=1/r$ with $r\ge2$, since $x+y>1$. At some zero-slack hole vertex the hole angle must pair with $z$ and possibly an acute angle. Thus $z=1+b$ or one of $x,y$ equals $1-b$, by substituting $z=3-x-y$. Since $z>2-x\ge3/2$, the first is impossible. It follows that

$$
 y=1-b,\qquad z=2+b-1/r,\qquad x>b,\qquad 4r<p .
$$

At any hole vertex let $Y,Z$ count $y,z$. Multiply the angle equation by $pr$ and reduce modulo $p$ to get $p\mid r(Z-Y-1)$. We have $Z\le1$ and $Y\le3$ since $2-b+4y>4$. Therefore $|r(Z-Y-1)|\le4r<p$, giving $Z=1,Y=0$. The hole angle and $z$ total $4-x$, requiring one $x$ at every hole vertex. This leaves none for the assumed split.

All endpoints are thus single target right angles. The angle $z$ cannot meet a supporting interval because $z+x=3-y>2$. From an endpoint follow the boundary side to its other end, necessarily an acute angle in the interval interior. If a hole angle meets that point, one acute angle alone can complete it only if a whole hole side lies on the interval. In this case both ends of that hole side each cost at least $1/2$. Without a hole side, a hole angle at such a point needs at least two acute angles, costing at least $3/2$. A junction of acute angles alone needs at least three, costing at least one. Thus every interval costs exactly one and all slack is spent.

With no hole side on any chosen interval, the four interior junctions use twelve acute angles. Every hole angle pairs with a $z$ at zero slack. Since $2-b+z$ is fixed, they either all require an extra acute angle or all require none. No obtuse angles remain, so the acute count would give $2p=12+p$ or $2p=12$, both impossible.

If there is a hole side, only one interval can have it. Its two ends each consume one acute angle $b$, and the other three intervals consume nine acute angles. The remaining zero-slack hole vertices require $z=1+b$ or an acute angle $1-b$. The latter contradicts $x+y>1$ given one acute angle $b$. The former gives the other acute angle $2-2b>1$. This completes the second exclusion for every odd $p\ge11$.

## 4. Finishing the prime-order argument

Let $p\ge11$ be prime and $N=p$. We have $n+a\le7$ and $a\ge2$, so $n\le5$. Pentagons are excluded by §2. Triangles, trapezoids and parallelograms are excluded by the [triangle and extension theorem](extra-triangles.md), since the common scale is one and $p$ is odd. For quadrilaterals §3 removes the case with three nonobtuse angles. If just two remain they are adjacent by the base argument. Both cannot be right since the other two angles are obtuse. Without parallel sides this is precisely the angle type of the [four-axis theorem](extra-quadrilaterals.md), which excludes even $N\le p+2$ in this branch. All possibilities are exhausted.

Together with the small cases this gives the asserted odd lower bound for every prime $p\ge5$. The geometric parts of §§2–3 did not use primality. The last four-axis argument does, so the same proof does not give the general equal-count exclusion for composite orders.

[Extra rectangles](extra-rectangles.md) · [Paper contents](README.md)
