# Pentagons with two nonobtuse angles. The angle table

[Classification](triangle-pentagons.md) · [The geometric exclusions](triangle-arms.md)

We assume exactly two nonobtuse positions $A\le B$ and three obtuse positions

$$
 X=180-x,\quad Y=180-y,\quad Z=180-z,\qquad
 90>x\ge y\ge z>0,\qquad x+y+z=A+B.
$$

Angles are in degrees and $H=60$ is a corner of the one equilateral triangle. When lettering angles at a junction, repetitions indicate multiplicities with no claim about their cyclic order.

**Angle lemma.** Necessarily $B=90$ and $A=a<90$. The possibilities are confined to the following list.

1. A family $(a,90,180-a,120,150)$ in which the positions $a$ and $180-a$ occur equally often at **each** junction. We call this the paired family.
2. The lists $(a,90,180-a,90+t,180-t)$ for

$$
 (a,t)=(40,20),\ (75,30),\ (75,37.5),\ (80,30),\ (80,40).
$$

3. The following six lists, specified by the supplements of the obtuse angles.

| $a$ | $(x,y,z)$ |
| --- | --- |
| $30$ | $(60,30,30),\ (60,45,15),\ (75,30,15)$ |
| $45$ | $(60,45,30),\ (75,45,15)$ |
| $60$ | $(60,60,30)$ |

The lists of numerical values can overlap. In particular the paired family includes a requirement on how the actual junctions are filled.

## 1. Two lower bounds on the supplements

The positions $A,B$ are adjacent by the [wall count](triangle-case.md#1-the-number-of-sides). Let $J,I$ be the counts of half-turn and full-turn junctions after omitting straight sectors. Summing angles gives $J+2I=3N-1$. There are $3N$ obtuse angles. A half-turn holds at most one, so some full turn holds three, giving $x\ge60$.

We will use the deficits repeatedly. A single obtuse angle in a half-turn leaves its supplement. A single one in a full turn leaves 180 plus its supplement. Two in a full turn leave the sum of the two supplements, and three leave the sum of the three supplements minus 180. At most one $H$ can appear at a junction.

**First, $x\le B$.** Otherwise $B<90$. A frame corner without $H$ gives $A\le45$. We have $y+z<A$, so a half-turn cannot contain $Y,Z$, and neither $ZY$ nor $ZZ$ can occur in a full turn, since their deficits are below the smallest available angle. Nor can $YYY$ fit. Giving $Y,Z$ weights one and two respectively yields $3N\le2I$, impossible.

**Next, $y\ge30$.** If $y<30$, replace the five readings $(A,B,x,y,z)$ formally by

$$
 (0,b,b,0,0),\qquad
 b=\begin{cases}60&B\le75,\\90&B>75.\end{cases}
$$

Leave $H$ unchanged. Each tile still has total 540. We show that every junction sum weakly decreases and some decrease strictly.

* For $b=60$, $X$ increases by at most 15 and $Y,Z$ each increase by less than 30. The other angles do not increase. At a full turn containing three obtuse angles at least two are $X$, since $X\ge105$ and $Y,Z>150$. Hence the increase is strictly less than 60 at every full turn or half-turn. Since the new sums are multiples of 60 they cannot exceed the original sums. At a frame corner at most one of $B,H$ can occur since $B\ge x\ge60$. Its new sum is at most 60.
* For $b=90$, every tile angle with positive new value originally exceeded five sixths of that value. The new tile sum at a point is a multiple of 90. If capacity $C=90,180$ or 360 were exceeded, the original sum would exceed $5(C+90)/6$ without $H$, or $5C/6+60$ with $H$. Both bounds are at least $C$. Also every junction with $H$ has new sum congruent to 60 modulo 90 and must decrease strictly.

This contradicts preservation of the total angle sum.

## 2. Forcing a right angle

Assume $B<90$. Since $x\ge60,\ y\ge30$, we have $A+B>90$. A frame corner without $H$ must use only copies of $A$, so $A=90/n$ with integral $n\ge2$. A frame corner with $H$ cannot use $B$ either. Give $A$ one point and $H$ two points. The four corners each take at least two, leaving at most $N+6-8=N-2$ points elsewhere. We seek an obtuse position whose multiplicity at every junction is at most the number of points there, contradicting its $N$ occurrences.

At least one wall has relative interior missing the triangle, as proved in [the wall test](triangle-angles.md#3-the-fixed-systems). It contains an $AB$ side. Its $B$ end is at an open division and the other angles there are all tile angles. If an obtuse angle occurs, its supplement is at least $B$ and at most $x\le B$, hence $x=B$. When $B=60$ we already have $x=B$. For $B>60$ with no obtuse angle we have $180=B+jA$ or $180=2B+jA$. The former makes $B$ an integral multiple of $A$ strictly between $90-A$ and 90. In the latter $0<180-2B<2A$, so $B=90-A/2$.

### Case $x=B$

Here $A=y+z>30$ and thus $A=45$, $0<z\le15$. Count $Z$ first. A half-turn cannot hold it and $ZZ$ is impossible. The deficits of $XZ,YZ$ cannot be made from $B$ alone. With just one obtuse angle, $180+z$ can be a multiple of $B$ only if $180+z=3B$. With three including $Z$, only $XXZ$ could fit and the gap is less than 45, so $2B+z=180$. These are the only ways for an occurrence of $Z$ to escape its point.

In the first alternative $60<B\le65$. The only possible triple of obtuse angles is $XXX$, leaving $3B-180=z$, too little to fill. In the second alternative $B=90-z/2\ge82.5$. Count $Y$ instead. A triple including $Y$ cannot occur, since $XXY$ leaves $y-z\in(0,45)$ and the other such triples already exceed a full turn. The deficits $y,180+y,x+y,y+z,2y$ are not multiples of $B$. Moreover $45<2y<B$, so a pair $YY$ cannot use just one point. This gives the contradiction.

### Case $x<B$

Here $B=90-A/2\ge67.5$ and $z\le A/2$, because $x+y\ge90$. We have $2x+y=x+A+B-z<180$, so the only possible triple is $XXX$. Also $y+z\le30+A/2<B$. Counting $Z$, the only possible failures are

$$
 2z=A,\qquad x+z=B,\qquad 180+z=3B.
$$

Indeed a pair $ZZ$ leaves at most $A$, a pair $XZ$ can use only one $B$ if no points are spent, and a lone $Z$ at a full turn could use three $B$'s. The last equality forces $2z=A$ as well, by $z\le A/2$ and $A\le45$. The first gives $x+y=90$, hence $y=30$. The second gives $y=A$, which adds only $y=A=45$ because $A=90/n$ and $y\ge30$.

Count $Y$ now. We have $y<B,\ y+z<B,\ B<x+y<2B$. The value $180+y$ cannot be a multiple of $B$. For $y=30$ the only possible multiple would be $3B=210$, giving $A=40$, and for $y=A=45$ we have $B=67.5$. Also $2y$ is 60 or 90, exceeds $A$ and is neither a multiple of $B$ nor $A$ plus a multiple of $B$. Thus a single $Y$ needs at least one point and two need at least two. This eliminates $B<90$.

Hence $B=90$. If $A=90$, every frame corner is occupied by one right angle and leads along one wall to an obtuse angle. A half-turn containing it requires $H$. The four required occurrences are distinct by the wall argument in [the three-angle case](triangle-pentagons.md#1-three-nonobtuse-angles), impossible. Henceforth $A=a<90$.

## 3. An acute angle below 30

Suppose $a<30$. Then $z\le a$. If $z=a$, we have $x=60,y=30$. At every junction there are at least as many $A$'s as $Z$'s. The deficits $z,180+z,x+z,y+z$ cannot be formed from $B,H$ alone, $ZZ$ requires two $A$'s, and a triple containing $Z$ cannot fit. Equality of the global counts now forces equality at every junction, as required for the paired family.

Let $z<a$. Then

$$
 60<x+z<90,\qquad y+z<60,\qquad 2x+z<180 .
$$

In this paragraph give **one point each** to $A,H$. The total is $N+3$. We will charge one point for every occurrence of a chosen obtuse position while forcing four additional points at the frame.

A single $Z$ at a junction requires at least one point, since none of the relevant deficits $z,180+z,x+z,y+z$ is a multiple of 90. A triple with $Z$ cannot fit. For $ZZ$ the gap $2z<2a<60$ cannot be filled unless $2z=a$. Thus except in that case we may count $Z$.

If $2z=a$ then $x+y=90+a/2$ and $30\le y\le30+a/2$. A triple with $Y$ cannot fit since $2x+y\le150+a<180$. If $y=30$ the required triple $XXX$ would leave $3a/2$, impossible to fill. Hence $y>30$. Now count $Y$. None of $y,180+y,x+y,y+z$ is a multiple of 90. For $YY$ we have $60<2y<90$, so at least two points are necessary. This includes the endpoint $2y=60+a$, where one $H$ and one $A$ give exactly two points.

In either count, each split frame corner consumes at least two points without the counted obtuse position. A single $B$ at a frame corner leads along a wall to a uniquely associated obtuse angle. That half-turn costs at least one point beyond its charge. In the first count it cannot be $Z$ since $z<a$. In the second, if it is $Y$, its deficit $a<y<45$ requires at least two $A$'s. All other obtuse positions require at least one point and carry no charge. The four frame corners therefore force at least $N+4$ points, impossible.

## 4. Three special angles

### $a=30$

If $z=30$ we have $(x,y,z)=(60,30,30)$. Suppose $z<30$. A lone $Z$ at a half-turn or a full turn cannot be completed modulo 30, and $2x+z=120+x-y<180$, so each $Z$ meets exactly one other obtuse angle.

Unless $z=15$ we cannot have $ZZ$. The possibilities $XZ$ and $YZ$ require $y=30$ and $x=60$ respectively by divisibility by 30 and $x+y+z=120$. They cannot both hold. Only $XZ$ would consume all $X$'s, leaving no possible triple. With only $YZ$, each pair leaves 60. Count $A,H$ as one and two points. These pairs use $2N$ points. Each split frame corner uses three more, and each single $B$ leads on a wall to the only available obtuse type $X$, costing two more. This requires $2N+8>N+6$.

Thus $z=15$ and $x+y=105$. A triple is $XXX$ or $XXY$. The gaps $3x-180$ and $2x+y-180$ give $x=60,70$ or 75. With $x=70,y=35$ only $XXX$ is possible, and $Y$ alone or with any other obtuse angle fails divisibility by 30. The two other possibilities are the remaining two listed rows for $a=30$.

### $a=45$

If a supplement is 45, it is $y$ and $x+z=90$. The required triple is $XXX$ or $XXY$. For $XXX$, the deficit $3x-180<90$ can be $0,45,60$, giving $x=60,75,80$. For $XXY$, $2x-135<45$ forces $x=67.5$. The last value makes every tile angle a multiple of $22.5$, impossible at a junction with $H$. For $x=80$ we have $z=10$ and each $Z$ can only meet one $X$, consuming all $X$'s and preventing any triple. This leaves the two listed possibilities.

Suppose no supplement equals 45. Let $c$ frame corners be single $B$'s. The others are $AA$, so $N\ge8-2c$. Each single $B$ leads to a wall angle whose supplement is 60, using $H$. For either position $Y,Z$ with supplement different from 60, some copy occurs without $H$, since the remaining $3-c$ filler corners can accommodate at most $2(3-c)<N$ such copies. A triple containing $Y$ or $Z$ has supplement sum at most $2x+y=135+x-z<225$, leaving no room for $H$.

Without $H$ an obtuse angle cannot stand alone. Nor can two different obtuse positions be paired, since the remaining supplement would be a multiple of 45. Thus $Z$, whose supplement is less than 60, can only occur without $H$ as $ZZ$ or $XXZ$. The deficits give $z=22.5$ or $x-y=45$. In the first case $30\le y\le52.5$ and in the second $30\le y<45$. Consequently $Y$ also occurs without $H$, and cannot pair with itself. A triple $XYY$ would require $y-z=45$, impossible in both ranges. Only $XXY$ remains, forcing $x-z=45$. If $z=22.5$ this gives $y=45$, excluded. Otherwise $x-y=x-z=45$ gives $y=z=30$. Every occurrence of $Y,Z$ without $H$ then consumes two $X$'s. This gives $2N\le N/2+2(3-c)$, contradicting $N\ge8-2c$.

### $a=60$

All frame corners are single $B$'s. The obtuse angle reached on the wall must have supplement 60. The other supplements are $90-t,t$ with $0<t\le45$. If $t\ne30$, the position of supplement $t$ cannot stand alone or in a triple. Its only pairing uses supplement $90-t$ and an additional $B$. When $t=45$ count the two equal positions together. The required pairs exhaust the $N$ copies of $B$, leaving none for the frame. Hence $t=30$.

## 5. A supplementary pair for all other angles

Assume $30<a<90$ with $a\ne45,60$. Every frame corner consists of one $B$. In the cyclic order $B$ has exactly one obtuse neighbor. The four copies of this neighbor reached along the frame include at least one completed without $H$, so its supplement is $a$ or $2a$.

Suppose no supplement equals $a$. Then $30<a<45$, $x=2a$, $y+z=90-a$ and $z\le60-a<a$. The four $X$'s on the walls each require two $A$'s, since $0<2a-60<a$ prevents using $H$. Count $A,H$ as one and two points. Outside these four junctions fewer than $N$ points remain.

Try to charge each $Z$ one point. A lone $Z$ cannot be completed by $B$ alone. Neither can $XZ$ or $YZ$, since $x+z\ne90$ and $y+z<60$. The only possible failures are $2z=a$ for $ZZ$, or $2x+z=180$ for $XXZ$. Other triples containing $Z$ exceed a full turn, and $2x+z-180\le3a-120<a$ leaves no room for a positive gap. The two alternatives give respectively

$$
 y=90-3a/2,\qquad y=3a-90.
$$

In either case $30\le y<45$. No triple containing $Y$ is possible. Indeed $x+2y<180$, and $2x+y-180$ is respectively $5a/2-90$ or $7a-270$. Both are less than $a$ in the indicated ranges, and zero is possible only in the first at $a=36$, giving the excluded $y=a$. Now count $Y$. We have $90<x+y<135$, $y+z<60$ and $a<2y<90$. Thus one $Y$ needs a point and two need two, contradicting the remaining total. A supplement $a$ must exist.

## 6. A short congruence table

For this section only label the remaining three angles by value, independently of cyclic order,

$$
 P=180-a,\qquad Q=90+t,\qquad R=180-t,\qquad 0<t\le45 .
$$

We have $t<a$. Indeed if $a<60$, the largest supplement is at least 60 and forces $t\le30$. The four frame corners use four $B$'s, leaving just $N-1$ occurrences of $B,H$ combined.

Two $R$'s together leave $2t\le90$, possible only for $2t=a,60,90$. Otherwise some $R$ occurs without $B,H$. It cannot be in a half-turn. Paired with a single different obtuse angle, it would leave $a+t$ or 90, neither a multiple of $a$. In a triple only $PPR$ is possible. Its deficit $2a+t-180$ is less than $a$ and 60 and must vanish. A lone $R$ at a full turn requires $ma=180+t$ with $3\le m\le6$. Thus at least one of the five conditions below holds.

At each junction put

$$
 h=\#A-\#P,\qquad k=\#Q-\#R,\qquad
 ha+kt\equiv30\delta\pmod{90},
$$

where $\delta$ is one if $H$ is present and zero otherwise. The sums of $h$ and $k$ over all points vanish separately. Whenever the left side reduces modulo 90 to $w\lambda$ with $w$ an integral combination of $h,k$, some $w$ is nonzero by the presence of $H$. Hence $w$ takes both signs.

**1. $t=30$.** If $h=0$ at every point, we are in the paired family. Otherwise choose $h=-j<0$. Then $ja$ is a multiple of 30. For $j=1,2$ only $a=75$ remains. For $j=3$ the point contains three $P$'s and no $A$. The deficit $3a-180<90$ must be a single $H$, giving $a=80$.

**2. $t=45$.** Here $a>60$ and $Q=R=135$. At most two such angles occur together, so among $2N$ copies some occurrence is at a point without $B,H$. The previous deficit analysis gives $2a+45=180$ or $ma=225$, hence $a=67.5$ or 75. The first puts all angles on the $22.5$ grid, impossible with $H$. For the second, the possible triples $PPP,PPQ$ leave 45 and 15, neither fillable.

**3. $2t=a$.** Take $2h+k=-j<0$. Since there are at most three obtuse angles, $1\le j\le6$. We need $jt$ congruent to zero or 60 modulo 90. In $15<t<45$ with $22.5,30$ removed, the candidates are

| $j$ | 1 | 2 | 3 | 4 | 5 | 6 |
| --- | --- | --- | --- | --- | --- | --- |
| $t$ | none | none | 20 | 37.5 | 18, 36 | 25, 40 |

For $t=18,36$ the tile angles are multiples of 18, incompatible with $H$. For $j=6$ only $PPP$ gives that negative weight, forcing $a=80$ as in case 1. We retain $(40,20),(75,37.5),(80,40)$.

**4. $2a+t=180$.** We may take $t\ne45$, so $67.5<a<90$. Take $w=h-2k>0$. Since $R=2a$, $wa\le360$, giving $w\le5$. The residues zero and 30 allow only $a=70,75,72$. The last two occur in the preceding cases. For $a=70,t=40$ take $w=-j<0$. Negative contributions arise only from $P,Q$, and $Q=130$ occurs at most twice. Thus $1\le j\le5$, yet none of $70j$ has residue zero or 60.

**5. $ma=180+t$.** Exclude the preceding cases. Take $h+mk=-j<0$. Two $R$'s cannot meet, and at most one $P$ accompanies $R$, since the $PPR$ case has been removed. Hence $j\le m+1$. We have $ja\le180+t+a<315$ with residue zero or 60. Substitute $ja=60,90,150,180,240,270$ and $t=ma-180$ for $3\le m\le6$, retaining $0<t<45$ and $t\le30$ if $a<60$. After excluding earlier cases this gives the table.

| $m$ | $j$ | $(a,t)$ | Gap after $QQQ$ | Gap after $PQQ$ |
| ---: | ---: | --- | ---: | ---: |
| 3 | 4 | $(67.5,22.5)$ | | |
| 4 | 3 | $(50,20)$ | 30 | 10 |
| 4 | 5 | $(48,12)$ | 54 | 24 |
| 5 | 4 | $(37.5,7.5)$ | 67.5 | 22.5 |
| 6 | 7 | $(240/7,180/7)$ | $90/7$ | $-120/7$ |

The first row is again excluded by the $22.5$ grid. In the others only $QQQ,PQQ$ need testing as triples, with respective gaps $90-3t,a-2t$. None can be completed by copies of $A,B$ and at most one $H$. This proves the angle lemma. $\square$

[Eliminating the remaining lists by following sides](triangle-arms.md)
