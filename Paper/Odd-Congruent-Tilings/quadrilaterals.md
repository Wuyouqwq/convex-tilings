[Contents](README.md) · [Two-color lemma](seams.md) · [Pentagons](pentagons.md)

# Appendix B. A quadrilateral needs two right angles

**Theorem B.** If finitely many congruent convex quadrilaterals tile a rectangle, the quadrilateral has at least two right angles.

For a square this gives the necessary condition proposed in [Rao, Ren and Wang, Question 1](https://dmtcs.episciences.org/articles/6596/download#page=16). We use the group notation and seam lemmas of [Appendix A](seams.md). Assume throughout that there is at most one right angle. Each wall has an edge with two small ends, so at most two angles are obtuse. Write $S,T$ for the frame dimensions and $F$ for the tile area, with $ST=NF$.

## Reduction of the angle list

In right-angle units the four corners have sum four, so $\sum(r-m)=0$. More generally assign trial values of sum four to the four positions. If one group sum differs from $m$, some group sum exceeds $m$. We call such a group excessive.

With exactly one right angle $R$, a two-angle half turn must be $RR$. Two different supplementary nonright positions would make the other two supplementary too. Everywhere on the frame $r\ge m$, strictly somewhere. With no right angle this is strict at corners. With one, equality everywhere would put $R$ at the corners and $RR$ at the joints, requiring two right ends on a wall edge. A negative term is therefore needed, necessarily a three-angle full turn. Three distinct positions sum to less than four, leaving

$$
3K=4\qquad\text{or}\qquad 2X+Y=4
$$

with $X,Y$ distinct positions in the second relation.

**Claim.** The following are the only possible multisets in degrees. The right column omits the single right angle.

| No right angle | One right angle |
| --- | --- |
| $30,45,120,165$ | $15,120,135$ |
| $45,60,105,150$ | $45,105,120$ |
| $30,60,120,150$ | $90t,90(1+t),180(1-t)$ with $0<t<1$, $t\ne1/2$ |

First exclude a single obtuse angle of size at most $3/2$. Each other angle exceeds $1/2$, so a frame corner requires $R$ alone. The two remaining angles $P\le Q$ satisfy $P+Q\ge3/2$. At least one wall neighbor of the corner angle is at least $Q$. It can fit neither a frame corner nor a half turn, since only $RR$ is a two-angle half turn and $Q+2P>2$.

### Only the triple repetition is available

Temporarily use $60^\circ$ as unit, with group targets $3/2,3,6$ and trial total six. If no distinct positions satisfy the second relation, write the angles

$$
a\le b\le3/2,\qquad K=2,\qquad O=4-a-b>3/2.
$$

For a right angle $b=3/2$ gives $a<1$. Otherwise the frame corner gives $a\le3/4$. We have $\delta=a+b-2<\min(a/2,b/3)$ by $a<1$, $b\le3/2$, $a+b<5/2$. Also $\delta\ne0$, since otherwise $2K+O=6$.

Set $\beta=\lfloor b\rfloor$ and try $(0,\beta,2,4-\beta)$. A frame corner has nonintegral target so an excessive group exists. Only $O$ increases, by $a+(b-\beta)$. With just one $O$ and any $a$ or $b$ the net increase is less than one, insufficient to exceed the integer target $3$ or $6$ by an integer trial sum. Completing with $K$ alone forces $O=2$. Hence an excessive group contains $u\ge2$ copies of $O$ and is a full turn.

If it has only two obtuse angles, its $x$ copies of $a$ and $y$ of $b$ give

$$
(2-x)a+(2-y)b=2.
$$

Since $a<1$ we have $y\le1$. If $y=1$, $b<2$ gives $x\le1$. If $y=0$, excess requires $2(4-\beta)>6$, hence $b<1$ and again $x\le1$. Both counts one force $\delta=0$, and both zero require $O=3$. Exactly one remaining angle gives the forbidden second relation.

With three obtuse angles the remainder $u\delta<\min(ua/2,b)$ is nonzero. This forces $u=3$ and a single $a$. Thus $2a+3b=6$. The bounds above leave $b=3/2,a=3/4$, giving $45^\circ,90^\circ,105^\circ,120^\circ$.

### Splitting into three pairs

Return to right-angle units. Among all relations $2X+Y=4$ with distinct positions, realized or otherwise, minimize $X$. If the other positions are $P\le Q$, then $X=P+Q>1$. Split $X$ into $P,Q$ and $Y$ into two copies of $H=Y/2$ for counting only. Each tile has two each of $P,Q,H$. Group counts $p,q,h$ satisfy

$$
P+Q+H=2,\qquad pP+qQ+hH=m,\qquad 2\mid h.
$$

If $Q=1$ we obtain the displayed family with $t=P$. The value $1/2$ gives a second right angle.

**Case $Q<1$.** Here $Y\ne1$ by the excluded single obtuse angle $X=3/2$. Since $Q>1/2$, $P+Q>1$ and $P+Y>1$, a frame corner repeats the smaller of $P,Y$. Order $P,H$ as $A<C$. Then

$$
A=1/k,\quad k\ge2\text{ integral},\quad Q+C=2-1/k,\quad Q,C>1-1/k.
$$

Indeed if the corner uses $P$, then $P\le1/2<H$. If it uses $Y$, then $H\le1/4<P$.

Let $c$ count $C$. The trial sum $n=q+c$ is deficient at frame corners, so some group has $m<n<2m$, giving $\min(Q,C)\le4/5$. In it $q\ne c$, since otherwise $n$ is even and $n\le4m/3$, impossible. For every group $(q-c)kQ$ is integral. Thus $kQ\in(k-1,k)$ has reduced denominator $d\ge2$ dividing every $q-c$. The differences sum to zero and take both signs. Consequently

$$
1-\frac{d-1}{kd}\le Q,C\le\frac4d.
$$

If $d\ge5$, both are at most $4/5$, forcing $k=2$, hence $C=H$ and $c$ even. A group with $q<c$ has $c\ge6$, so $C\le2/3$, contrary to $Q+C\ge3/2$. Thus $d\le4$. The lower bound and $\min(Q,C)\le4/5$ then give $k\le3$, still with $C=H$.

For even $d$ the excessive group has even $n$, forcing $m=4,n=6$. Since $q-c=6-2c\equiv2\pmod4$, we get $d=2$, giving $Q=C\ge3/4$, too large for six angles. Thus $d=3$. Since $3\mid q-c$ and $c$ is even, $q+c/2$ is a multiple of three. Its total is $3N$ and its frame corner values zero. Some group has $q+c/2>3m/4$, hence at least $3m/2$ for $m=1,2,4$. As $2C>1$, we get $Q\le2/3$. The lower bound forces $k=2,Q=2/3$, giving $45^\circ,60^\circ,105^\circ,150^\circ$.

**Case $Q>1$.** Both $X,Q$ are obtuse, so $Y\le1$ and $H\le1/2$. The trial sum $2q$ is deficient at frame corners and forces a full turn with $q=3$. Such groups satisfy

$$
2=(3-p)P+(3-h)H,\qquad P+H<1.
$$

As $P+3H<2$, we have $p\le1$. If $p=1$, then $2P+H<2$ forces $h=0$, so $2Q+X=4$ contradicts minimality of $X$. Hence $p=0$ in every such group.

If one has $h\ge2$, then $3Q+2H\le4$, so $Y<1$ and $P\ge(2-H)/3>1/2$. Frame corners require $Y\le1/2$, giving $P\ge7/12$, $X\ge7/4$. Now $L=p+2q$ totals $6N$ and vanishes at frame corners. Some group has $L>3m/2$, hence $L\ge7m/4$. It cannot have $q=3$, so $q\le m/2$, $p>q$. This contradicts

$$
m\ge(p-q)P+qX\ge7L/12\ge49m/48.
$$

We are left with $3Q=4$. Put $\tau=3H$. Then

$$
(p-h)\tau=2p+4q-3m.
$$

At a frame corner the right side is odd, giving $\tau=A/B$ in lowest terms with odd $A$. In each group $mB\mid p-h$. First $B\mid p-h$. For even $m$ the quotient is even, making $p$ even, and for $m=4$ the right side is then divisible by four. The differences $p-h$ sum to zero and are nonzero at frame corners. Both signs occur, giving groups with $p\ge mB$ and with $h\ge mB$. Thus $BP,BH\le1$. The numbers $2B-A=3BP$ and $A=3BH$ are positive odd integers at most three. Hence $\tau=1/2,1,3/2$. Substitution in $P=(2-\tau)/3$, $Y=2\tau/3$ gives the other three lists. This proves the claim.

## Restricting the one-parameter family

Write $R=1,\ U=t,\ V=1+t,\ W=2-2t$. We prove that only $t=1/4,1/3,3/4$ can remain.

Let $r_0,u,v,b$ count these positions in a group and put $d=u+v-2b$. Then

$$
\sum d=0,\qquad dt=m-r_0-v-2b,\qquad -d(1-t)=m-r_0-u-2v.
$$

If a nonzero group exists, both signs occur. A positive group gives $d(1-t)\ge1$ and $dt\le4$, so $t\le4/5$. For $t<1/4$ we would have $W>3/2$, and a negative group would give $1\le-dt\le2bt\le4t<1$. Thus a nonzero group puts $t$ in $[1/4,4/5]$.

A shared frame corner or a half turn mixing $R$ with nonright angles requires a nonright sum of one. For $t<1/2$ only $U$ can be used. A half turn containing $V$ can likewise only be completed by $U$. In either event $d>0$ and $1/t$ is integral, leaving $1/4,1/3$. For $t>1/2$ the remainder $2-V$ is smaller than every angle, while $2U,U+W>1$. Only $W$ can make one, yielding $d<0$, and $W\ge2/5$ forces $W=1/2$.

Set aside the three indicated parameters. Every frame corner is now $R$ alone, every half turn with $R$ is $RR$, and $V$ cannot occur in a half turn. A corner tile must therefore have cyclic order $RUVW$. Set $R=(0,0)$, $U=(x,0)$, $W=(0,y)$, $z=|UV|$, $w=|WV|$, $\alpha=\pi t/2$. Comparing coordinates of $V$ and the diagonal $UW$ gives

$$
\begin{aligned}
x&=z\cos\alpha+w\sin2\alpha, &y&=z\sin\alpha-w\cos2\alpha,\\
y+w&=x\tan\alpha, &x^2+y^2&>z^2+w^2.
\end{aligned}
$$

An edge ending at $V$ cannot be the shorter of two edges starting together along the same ray, since $V$ cannot be at a half turn.

**At the wall end $W$.** If $t<2/3$, the only half turn there is $WUU$. The remainder is $2t$. A second $W$ would leave $4t-2<t$ and nonzero, and neither $R$ nor $V$ fits. The other wall tile uses $x$ from $U$ along the wall. The middle $U$ has arms $x,z$ against $w,z$ in some order. Its $z$ must equal the edge facing it, and $x$ cannot exceed its opposite. In either order $x\le w$. Since $y+w=x\tan\alpha$, this implies $t>1/2$. Thus henceforth $t>1/2$ in all cases.

**The two inner strings.** Opposite $UV,WV$ are strings of whole edges. Nothing can pass the frame endpoint or $V$. Together they cannot contain both $x,y$, since even using them in separate strings would imply $z^2+w^2\ge x^2+y^2$. Reading from the wall, $z,w$ can occur only last and then give another $V$ at the inner endpoint. The two terminal tiles are distinct since convex tiles cannot share two noncollinear segments.

If a second $V$ occurs there, the remainder $W<1$ can only be one $W$, since $2U>1$. At $t=2/3$ interchange the equal positions $U,W$ globally if necessary. The two terminal angles are $V,W$. A string ending at $W$ must finish with $y$ since otherwise $V$ occurs on the frame or inside a string. It cannot be a single $y$, since its wall end $R$ would share a half turn with a nonright angle. With $x$ excluded, it uses at least two $y$ edges. If there is no second $V$, both strings consist entirely of $x$ or entirely of $y$.

Thus when $y$ occurs, $2y\le z+w$. The identity

$$
2y-z-w=(2\sin\alpha-1)z-(2\cos2\alpha+1)w
$$

implies $t<2/3$. In $WUU$ the middle $U$ cannot put $x$ against $w$ since the strings use no $x$, forcing $z=w$. Yet for $45^\circ<\alpha<60^\circ$, $x/w=\cos\alpha+\sin2\alpha>1$, contradicting $x\le w$.

**Both strings use only $x$.** Then $x\le\min(z,w)$, giving $\cos\alpha+\sin2\alpha\le1$. Up to $67.5^\circ$ above $45^\circ$ the left side is at least $\cos67.5^\circ+\sin135^\circ>1$, so $t>3/4$. Both strings start at $U$ since $R$ can share a half turn only with $R$. At the corner tile's $U$, two copies of $U$ leave $W<U$, filled by $W$ with $y$ on the wall. The middle $U$ therefore puts $z$ against $w$, again giving $z=w$.

Both strings have the same number of edges. Joints have matching ends $RR$ or $UU$, so the terminal angles agree. Two $R$ with $V$ leave $1-t$, smaller than every corner. Two $U$ leave $3(1-t)<t$, which cannot be made from $W=2(1-t)$. This proves the restriction.

## Eliminating the lists without a right angle

We will use an area observation twice. Put $\rho=\sqrt3$. If all lengths have nonnegative rational coefficients in $1,\rho$ and every wall uses a common edge type, the rational coefficient of $ST$ is positive, already from the square of that common length. Then $F$ cannot be a rational multiple of $\rho$.

Name each row in increasing order $A,B,C,D$. Only $A,B$ are small. Thus they are adjacent and every wall contains $AB$.

**First two lists.** Extend the other arms of $A,B$ to make a triangle enclosing the tile. Its apex angle is respectively $105^\circ,75^\circ$, larger than both base angles. The unique longest side $AB$ gives the only pair realizing the diameter, by expressing any two points as convex combinations of the vertices. Every other edge is strictly shorter.

For the first row, in units of $15^\circ$ the angles are $2,3,8,11$. Give them weights $2,1,0,-3$. Frame corners have positive weight. The half turns $A^6,A^3B^2,B^4,A^2C$ have weight at least four. In a full turn with one $D$, the remainder thirteen requires both $A,B$, since a $C$ leaves five and without $C$ thirteen is divisible by neither two nor three. The only negative group is $ADD$, of weight minus four. Follow $AB$ from its $A$ there. The shorter opposing arm of $D$ ends at an interior T-junction. Its through edge and that edge's $A$ end are unique, so distinct negative groups have distinct compensating half turns. The positive frame corners contradict zero total weight.

For the second row the angles are $3,4,7,10$ in the same units. Frame corners are $AA$ and half turns $A^4,B^3$. Thus only $AB$ lies on a wall. At a wall $B$ the group is $B^3$. The outer two $B$ corners send short arms inward toward obtuse corners, while the middle one sends the longer $AB$ along one of those arms. This places an obtuse angle inside a whole edge, impossible by the half-turn list.

**Third list.** The angles are $30^\circ,60^\circ,120^\circ,150^\circ$. Three-angle full turns are $CCC,BDD$. Two- and three-angle half turns are respectively $AD,BC$ and $AAC,BBB$. With exactly $B,C$ mixed or all four mixed, Lemma A.2 supplies a pure contrast whose strings have joints only of types $AD,BC$.

For cyclic order $ABDC$ take $|BD|=1$, $|DC|=t$. With $AB$ to the right and the tile above, the other directed sides have angles $120^\circ,150^\circ,210^\circ$, giving $|AB|=2+\rho t$, $|CA|=\rho+t$. Color $BD,DC$ black. A black string cannot continue at $D$ since $A$ has no black arm. It can join at most once at $B,C$ with length at most $1+t$, shorter than either white edge.

For order $ABCD$ take $|BC|=1$, $|CD|=t$. Projection gives

$$
|AB|=t+2,\qquad |DA|=\rho,\qquad 2F=\rho(t+1).
$$

Color only $BC$ black. Equality of strings gives $n=i(t+2)+jt+\ell\rho$ with positive integer $n$ and nonnegative integers $i,j,\ell$. Irrationality gives $i+j>0$, so $t\in\mathbb Q(\rho)$ with nonpositive $\rho$ coefficient. Now color $AB,CD$ black. The white string can repeat only a single edge type, since each supplementary pair joins only one white type. A sum of $t+2,t$ is a positive integer or a positive integral multiple of $\rho$. Hence the coefficient is nonnegative as well. Thus $t$ is rational, contrary to the area observation.

## One right and two obtuse corners

Write $R,A$ for the right and acute angles. Every wall contains $RA$. Use cyclic order $R,A,P,Q$ with lengths $x,z,w,y$. Put $RA$ rightward and $RQ$ upward. Coordinates of $P$ give

$$
x=z\cos A+w\sin Q,\qquad y=z\sin A+w\cos Q.
$$

The list and parameter restriction leave four acute angles.

**Angles $15^\circ,22.5^\circ$.** The obtuse angles are $B=135^\circ-A$, $D=135^\circ$. Color $x,z$ black and $y,w$ white. The mixed positions are $R,P$. A white string has no acute end and can join only at $RR$, giving lengths $y,2y,w$. Since $Q\ge90^\circ+A$, we have $0<y\le(z-w)\sin A$, so $z>w$. Also $\tan A<1/2$, and

$$
2y<z\cos A<x,\qquad x>w(\cos A+\sin Q)>w.
$$

Every black edge exceeds every possible white string. Thus no pure contrast occurs.

Take $L=1$ for $P=B$, $L=3$ for $P=D$. Set $a=A/90^\circ$ and give $R,A,B,D$ weights

$$
0,\quad La,\quad \tfrac12-La,\quad -\tfrac12.
$$

They total zero. A group's weight is $Lm$ minus the sum of the corresponding integers $L,0,(3L-1)/2,(3L+1)/2$. The odd entries are precisely $R,P$. At half and full turns the weight has the parity of the mixed count. The weight of $B$ is at least $-1/4$. At most three obtuse angles fit, and two $D$ leave no room for $B$, so full-turn weights are at least $-1$. In a half turn with $B$ or $D$ the rest are $A$, giving weights $(L+1)/2$ or $(L-1)/2$. Frame corner and half-turn weights are nonnegative. Parity now gives the bounds of Lemma A.1.

Every frame group therefore has zero weight and no mismatch. Besides $R,RR$ only $L=1$ with $D$ and some $A$ could occur. But then $D=Q$ has only white arms and $A$ only black ones, forcing a mismatch. Using just $R,RR$ would require two right ends on a wall edge.

**Angle $30^\circ$.** Now $P=Q=120^\circ$. Color only $w$ black. Three-angle full turns have only obtuse angles and two-angle half turns are $RR$. Lemma A.2 gives a pure contrast. The black string is one $w$. Both $z=2y+w$ and $x=\rho(y+w)$ exceed $w$. The white string thus uses only $y$, joined only at $RR$, giving $w=y$ or $2y$. Set $y=1$. Splitting along $RP$ gives $2F=(xz+\rho w)/2$, contrary to the area observation.

**Angle $45^\circ$.** The obtuse angles $105^\circ,120^\circ$ occur in no half turn. Only $x$ lies on walls, so $F/x^2$ is rational. The only three-angle full turn uses three $120^\circ$ corners. Normalize $w=1$. By Lemma A.3 the other arm at $120^\circ$ is rational. For $Q=120^\circ$ we have $x=y+(1+\rho)/2$. For $P=120^\circ$ we have $\sqrt2 x=z+(1+\rho)/2$. Extending $AP,RQ$ gives an isosceles right triangle. Subtract the small triangle on $PQ$ to get

$$
2F=x^2-\frac{\sin P\sin Q}{\sin45^\circ}=x^2-\frac{3+\rho}{4}.
$$

Thus $3+\rho$ is a rational multiple of $x^2$, itself a rational multiple of a square in $\mathbb Q(\rho)$. Its norm is six, which is not a rational square.

## The final three cyclic orders

Only $W=45^\circ$, $U=67.5^\circ$, $R=90^\circ$, $V=157.5^\circ$ remain. Three-angle full turns are $VVW$, so Lemma A.3 gives a rational ratio of the arms at $W$. Write the cyclic order $W,X,Z,Y$ and scale to $|WX|=a\sin Z$, $|WY|=b\sin Z$ for positive rational $a,b$.

Set $T_H=\sin(W+H)/\sin H$. Project the difference of the vectors from $X,Y$ to $Z$ onto the normals of $YZ,XZ$ to get

$$
|XZ|=(b-aT_Y)\sin Y,\qquad |YZ|=(a-bT_X)\sin X.
$$

Splitting along $WZ$ gives

$$
2F=\sin X\sin Y\sin Z\,(2ab-a^2T_Y-b^2T_X).
$$

Let $k=1/\sqrt2$, $c=\cos U=\sin V$, $s=\sin U$. Then

$$
(T_U,T_R,T_V)=(1,k,-1),\qquad sc=k/2,\quad
s^2=(1+k)/2,\quad c^2=(1-k)/2.
$$

The norm of $c^2$ in $\mathbb Q(k)$ is $1/8$, not a rational square, hence $c\notin\mathbb Q(k)$. On the rational span of $1,k,c$ choose a rational-linear functional $\lambda$ with $\lambda(1)=\lambda(c)=1$, $\lambda(k)=0$. The product of the three sines is $k/2$ and only $T_R$ contains $k$ in the parentheses. Thus $\lambda(F)\le0$, with equality only for $Z=R$.

No wall edge can end at $V$ since it fits no half turn. If $Z=V$, only $WX,WY$ occur on walls. Otherwise reverse the order to make $Y=V$, allowing only $WX,XZ$. Each such length is a positive rational multiple of $\sin Z$ or $c$. Their pairwise products have nonnegative images under $\lambda$, since $\lambda(s^2)=\lambda(c^2)=1/2$ and $\lambda(sc)=0$. For $Z=R$ all those images are positive. Multiplying the sums on adjacent walls gives $\lambda(ST)\ge0$, strictly when $\lambda(F)=0$, contrary to $ST=NF$. This proves Theorem B. $\square$
