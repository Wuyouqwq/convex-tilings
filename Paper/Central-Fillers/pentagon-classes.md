# The two axis classes of a pentagon

[Interior holes](holes.md) · [Alternating classes](alternating.md) · [Two holes in contact](touching.md)

Here the targets are congruent convex pentagons. The arguments through Section 3 apply to both Theorems D and E. Sections 4 and 5 finish the first cyclic order for D. The [contact argument](touching.md) gives another way to finish that order for E.

## 1. A test for independence of three lengths

By [balance](holes.md#1-direction-labels-and-the-sides-on-a-wall) there are exactly two axis classes on the prototile. Denote the class occurring twice by $A$, the class occurring three times by $B'$. The $A$ lengths are $h,h$. The $B'$ lengths are $z,d,z+d$, with the last label opposite to both of the first two. There are only two cyclic patterns, $AAB'B'B'$ and $AB'AB'B'$.

Let $\Delta$ be the difference of the two classes, with either choice of sign. In this paragraph angles are in right angles. Passing through the target corners at a frame corner from the horizontal to the vertical gives $j\Delta=1$ modulo $2\mathbb Z_{(2)}$ for an integer $j$. Thus $\Delta$ has finite order. The group has no nonzero element of odd order, since odd factors cancel in $\mathbb Z_{(2)}$. The order is a power of two, at least two. All target direction differences are rational multiples of $\pi$.

Take horizontal as class zero. All axes in the tiling belong to $\langle\Delta\rangle$. For separated holes the remaining region is path connected. Join an interior point of any target to an open wall by a polygonal path missing the holes, perturbing it to avoid vertices and to cross seams transversely. Propagate the classes across the positive contacts. For two holes allowed to meet, a ray from the given interior point can be chosen to miss both holes and all junctions. Each hole subtends a closed angle strictly less than $\pi$, so some open set of directions is available. In either setting at least one of each pair of opposite hole sides has positive contact with a target. In the two-hole case the other hole cannot meet both sides along segments, since two convex pieces with disjoint interiors meet in at most a line. This proves the assertion for the hole axes too.

**Independence lemma.** We always have $h\notin\mathbb Qz+\mathbb Qd$. If the neighbors of the longest $B'$ side are in different classes, the three lengths $h,z,d$ are linearly independent over $\mathbb Q$.

**Proof.** Identify the plane with $\mathbb C$. Rotate the unit direction of the longest $B'$ side to $-1$. The two shorter sides have unit directions $w,t$ of odd order. The $A$ directions are $ru,-rv$, where $u,v$ have odd order and $r$ has order a power of two at least four. These forms follow by separating the odd and power-of-two parts of a root of unity. The two $A$ directions have opposite labels, and neither belongs to the axis class of $1$.

The three points $w,t,1$ are distinct. Equality $w=t$ repeats a directed side direction. Also $u=v$ is impossible since $|zw+dt|<z+d$. If $w=1$ or $t=1$, a difference of distinct odd-order roots is parallel to $r(u-v)$. For distinct unit complex numbers $a,b$,

$$
 \frac{a-b}{\overline{a-b}}=-ab .
$$

Taking this ratio on the two parallel vectors forces $r^2$ to have odd order, a contradiction.

Put the odd-order roots into a common cyclotomic field $K=\mathbb Q(\zeta_q)$, $q$ odd. Closure gives

$$
 (z/h)(w-1)+(d/h)(t-1)=-r(u-v).
 \tag{1}
$$

Together with its conjugate this is invertible in $z/h,d/h$, since $w,t,1$ are noncollinear. There is a cyclotomic automorphism fixing $K$ and sending $r$ to $-r$. If $r$ has order $2^a$, take the exponent congruent to one modulo $q$ and to $1+2^{a-1}$ modulo $2^a$. It negates both right sides, and therefore both ratios. A rational combination of these ratios cannot equal one. This proves the first assertion.

Suppose now that $z/d$ is rational and rescale so that both lengths are rational. Then $W=z(w-1)+d(t-1)$ satisfies

$$
 W/\overline W=-r^2uv\in K .
$$

The field $K$ does not contain $i$, since an exponent one modulo $q$ and three modulo four fixes $K$ and exchanges $i,-i$. Hence $r$ has order four. The ratio $W/\overline W$ has odd order, and multiplication by a suitable odd-order root makes $W$ real. Indeed squaring permutes a cyclic group of odd order. Denote the rotated $B'$ directions by $w',t',-s'$ with all three letters of odd order.

For an odd-order root $a$ let $J(a)$ be the vector of imaginary parts of its images under all automorphisms of a common odd-order cyclotomic field, with the mean inner product. The mean of the conjugates of a root of order $\ell$ is $c(a)=\mu(\ell)/\varphi(\ell)$. This follows by inclusion and exclusion on the primitive roots, each of which occurs equally often. For a nontrivial odd-order root we have $-1/2\le c(a)\le1/8$. A positive nonzero value requires at least two distinct odd primes in $\ell$, hence $\varphi(\ell)\ge8$. Consequently

$$
 \begin{aligned}
 \langle J(a),J(b)\rangle&=\tfrac12\bigl(c(a/b)-c(ab)\bigr),\\
 \|J(a)\|^2&\ge7/16\quad(a\ne1),\\
 \langle J(a),J(b)\rangle&\le5/16\quad(a\ne b).
 \end{aligned}
$$

Reality is preserved by the automorphisms since they commute with conjugation. Thus

$$
 (z+d)J(s')=zJ(w')+dJ(t').
$$

Taking the inner product with $J(s')$ forces $s'=1$. Now $zJ(w')=dJ(\overline{t'})$. Both vectors are nonzero. If the roots differed, taking the two inner products would give $7z\le5d$ and $7d\le5z$. Thus $w'=\overline{t'}$ and $z=d$. The equal-length $A$ vectors also have a nonzero real sum, so they are reflected into one another in the real axis. The full directed side list in angular order is invariant as a set under this reflection. The longest $B'$ direction is fixed and its two neighbors exchange places, hence have the same class. This proves the lemma. $\square$

**Changing lengths in a direction sum.** Under independence we may keep the longest $B'$ side and one specified shorter side, with weight one each, and set all other lengths to zero. We may also keep just the two $A$ sides with weight one. In either case the weighted sides of all targets together balance opposite **actual directions**. Indeed, take the corresponding rational coefficient functional on the span of the three lengths and extend it linearly over $\mathbb Q$ to the finite-dimensional span including all elementary segment lengths. Apply it to the cancellations in each actual direction separately. The opposite sides of every hole and the frame cancel independently, even with unrelated subdivisions. The functional keeping just $h$ also exists without independence of the two shorter lengths.

## 2. The pattern with two consecutive runs

Write the vertices in boundary order as $L,C,D,R,T$, using the same letters for their angles. Put $TL=TR=h$ and $LC=x,\ CD=y,\ DR=z$. One of $x,y,z$ is the sum of the others. In the geometry we now use radians. Labels are still measured in right angles. Only $L,R$ change class, and $T$ has label zero. A frame corner needs a change of class. A half-turn composed of target angles cannot have exactly one change of class.

Place $LR$ horizontally to the right and $T$ above it. Let $\alpha$ be the base angle of the isosceles triangle $LTR$. Denote the directions of $LC,CD,DR$ by $-\lambda,\kappa,\rho$. Convexity gives $0<\alpha<\pi/2$, $0<\lambda,\rho<\pi$ and $0<\lambda+\kappa,\rho-\kappa<\pi$. We have

$$
 \begin{aligned}
 T&=\pi-2\alpha,& L&=\alpha+\lambda,& R&=\alpha+\rho,\\
 C&=\pi-\lambda-\kappa,& D&=\pi+\kappa-\rho,\\
 2h\cos\alpha&=x e^{-i\lambda}+y e^{i\kappa}+z e^{i\rho}.
 \end{aligned}
 \tag{2}
$$

### The middle side cannot be longest

If $y=x+z$, then $T,C,D$ all have label zero. Put $\theta=\min(L,R)$. On a wall with $m$ segments add the actual angles at the two ends of each segment and an extra $\theta$ for each end without a class change. The sum is at most $m\pi$. Indeed an interior division needs at least two changing angles, since none would have total label zero and one is impossible. A frame corner needs at least one. The uncounted changing angles pay for the extra terms out of the available $(m-1)\pi+2(\pi/2)$.

On the right of (2) group the equal lengths into two pairs, with resultant directions $(\kappa-\lambda)/2$ and $(\kappa+\rho)/2$. These differ by less than $\pi$ and have positive real resultant, so the first is negative and the second positive. Together with convexity this gives $|\kappa|<\min(\lambda,\rho)$. Now every segment contributes more than $\pi$. The estimates for $TL,TR$ and the three other sides follow from

$$
 \begin{aligned}
 T+2\theta&>\pi,\\
 L+C+\theta&=\pi+\alpha-\kappa+\theta>\pi,\\
 R+D+\theta&=\pi+\alpha+\kappa+\theta>\pi,\\
 C+D+2\theta&=2\pi-|\lambda-\rho|+2\alpha>\pi .
 \end{aligned}
$$

This contradicts the wall sum.

### The first position of an end side

Reverse the naming if needed so that $x=y+z$. The labels of $T,C,D,L,R$ are now $0,0,2,s,-s$ with $s\ne0,2$. The strict inequality $|2h\cos\alpha-xe^{-i\lambda}|<x$ gives $\lambda<\pi/2$. The imaginary part of (2) expresses $\sin\lambda$ as a positive weighted mean of $\sin\kappa,\sin\rho$. The boundary case $\kappa=\lambda,\rho=\pi-\lambda$ gives $R-L=C$, hence $2s=0$, impossible. Since $-\lambda<\kappa<\pi-\lambda$ and $\kappa<\rho$, the other cases are

$$
 -\lambda<\kappa<\lambda<\rho<\pi-\lambda
 \quad\text{or}\quad
 \lambda<\kappa<\pi-\lambda<\rho .
$$

In both, $L<R$.

In the first case $C+D>\pi$ and $C+2L>\pi$. A target-only half-turn cannot contain $C$. Without $D$ it would need at least two class changes. A frame corner cannot contain $C$ either, as $C+L>\pi/2$. Likewise $T+L>\pi/2$ excludes $T$ from frame corners. Since $T+2L>\pi$, if $T$ occurs on a wall at a division, the half-turn there must contain $D$. Then $T+D\le\pi$, so $R+L\ge\pi+\lambda+\kappa>\pi$. This prevents $R$ anywhere on the frame, for on an open wall it needs another change of class. Only $TL$ can be a wall side. Every frame corner then uses at least two $L$ ends, and each $T$ end must join another $T$ end because $T+2L>\pi$. Thus $2L\le\pi/2$ and $2T\le\pi$, contrary to $L>\alpha$.

If $T$ is absent from the walls, only $DR$ remains. Mixed ends $D,R$ cannot meet on the boundary. We have $R+D>\pi/2$ and $R+D+L>\pi$, and a division with $R$ needs another class change. Thus the two end types only meet their own type, implying $2R,2D\le\pi$. Now $D+L>\pi-\rho>\pi/2$, so a frame corner must use two $R$ ends. Hence $R\le\pi/4$. But $\lambda<\rho<\pi/4$ implies $D>\pi-\lambda-\rho>\pi/2$, a contradiction.

## 3. The surviving position and all boundary angles

We are left with $\lambda<\kappa<\pi-\lambda<\rho$. Introduce the positive angles

$$
 t=2\alpha,\qquad r=\pi-R,\qquad
 d=\pi-D=L+C-t-r,\qquad
 \eta=L-t-r=\rho+\lambda-\pi .
$$

Here $d$ is an angle, distinct from the length variable in Section 1. We have $t+r<L$, $d=C+\eta>C$, $D>\alpha+\kappa>L$, and $x>y>h$. Indeed $\alpha<\lambda$ since $\alpha+\rho<\pi$, and

$$
 2h\cos\alpha=y(\cos\lambda+\cos\kappa)+z(\cos\lambda+\cos\rho)
 <2y\cos\alpha.
$$

The inequalities $R+L>\pi$, $T+2L>\pi$ and $T+D>\pi$ exclude $R,T$ from every target-only half-turn. For $T$ we use again that a half-turn with no $D$ requires at least two changes of class. Also $T+L>\pi$ and $R>\pi/2$, so neither occurs at a frame corner. The only possible sides on a wall are $LC,CD$, each with one $C$ end. Therefore $C\le\pi/2$, since otherwise there would be too few interior divisions to accommodate these ends. Equality is impossible by the zero label. Also $D+L=\pi-C+t+r>\pi/2$. Every frame corner thus uses only $L,C$ and at least one $L$. A single $L$ would put $LT$ on a wall. Hence $L<\pi/2$ and every frame corner uses at least two angles.

We claim that $L+C\le\pi/2$. Otherwise each frame corner consists of $k_0\ge2$ copies of $L$, with $k_0L=\pi/2$. Thus $(k_0-1)L<C<k_0L$, in particular $C>L$. A division containing $C,D$ has no $L$ since $D+C+L>\pi$, and at most one $D$ since

$$
 2D+C=2\pi-2L-C+2t+2r>\pi
$$

by $2L+C\le\pi$. Yet $C<d<2C$ makes a single $D$ with copies of $C$ impossible. Without $D$ we need $aL+bC=2k_0L$ with $b\ge1$. For $b=1$ this makes $C/L$ integral. For $b\ge2$ it forces $a<2$, while $a=0,1$ both fail the label condition. There is nowhere on the frame to put $C$, proving the claim.

We have established

$$
 L+C\le\pi/2,\qquad T,R,D>\pi/2,\qquad D=\pi-L-C+t+r.
 \tag{3}
$$

A target-only half-turn contains at least three angles. Only $L,C,D$ are available, with $D+C<\pi$, $2D>\pi$, and $D+L$ of label different from two. Two acute angles do not suffice.

A full turn of three genuine target angles can only be $TTT$ or $TTC$. Indeed if all three or just one were from $L,R$, the labels would imply $s=0$ or $3s=0$, both impossible. With exactly two, the only candidates are $LR$ with $T,C$, or $LL,RR$ with $D$. But $T+L+R>2\pi$, $C+L+R<2\pi$, $2L+D<2\pi$ and $D-2r=\pi-L-C+t-r>0$, giving $2R+D>2\pi$. With none, either all angles are from $T,C$ or we have $DD$ with $T,C$. Here $C+2D<2\pi$ by $d>C$, $T+2D>2\pi$ by (3), and $2C+T,3C<2\pi$. This leaves precisely the two stated candidates.

The boundary restrictions to this point have used no separation between different holes. Theorem E can now pass to the [argument with acute hole corners](touching.md).

## 4. A lower bound from odd rotations

Assume now strict separation. The deviations of $CD,DR$ from the direction opposite to $LC$ are $C,\eta$ in absolute value. Both are rational multiples of a full turn with odd denominator by equality of the opposite labels. The longest $B'$ side is $LC$, with neighbors in different classes. Apply the independence lemma to keep this side and one specified shorter side with unit weights.

Let $\xi$ be the rotation for the chosen deviation, of odd order $q$. On each target we can order the two retained unit directions as $v,-\xi v$, exchanging their order if necessary after reflection. In the free signed direction table take one generator for each actual unoriented direction, with $[-v]=-[v]$. Then

$$
 M=\sum_{\text{targets}}[v],\qquad M=\xi M .
$$

The second identity follows from cancellation in each actual direction. As $N$ is odd, $M\ne0$. Each orbit of actual unoriented directions has size $q$, because no power of an odd-order rotation is a half-turn. Thus at least $q$ targets are needed in an orbit with nonzero coefficient. On each wall a good side must occur, and only $LC$ is good. The two horizontal and the two vertical wall sides lie in two different orbits. Exchanging the order in the definition of $v$ does not change its orbit. At least one of those two orbits lies outside the chosen nonzero orbit, whence

$$
 N\ge q+2 . \tag{4}
$$

Since $C+\eta<\pi/2$, the smaller deviation is less than $\pi/4$ and has order at least nine. In particular $N\ge11$. Keeping only the two sides of length $h$ in the same argument gives an odd rotation through $\pi-t$, of order $q_t\le N$. Thus $t/\pi$ is a positive odd integer divided by $q_t$.

## 5. An upper bound from junctions

Use the notation $b_v,m_v,P,k$ of the [corner count](holes.md#2-counting-genuine-corners), so $m_v$ is measured in right angles. Define

$$
 F=\sum_v\max(b_v-m_v,0),\qquad
 Z=\#\{\text{genuine hole corners at junctions with }m_v=2\}.
$$

The sum of $b_v-m_v$ is $-N-P+4k$ by counting on each piece. Its only negative terms are $-1$ at meetings of three genuine angles forming a full turn. Write $X$ for the number of these made up of targets alone. At most $P-Z$ other meetings have a negative term. Therefore

$$
 N\le4k-F-Z+X. \tag{5}
$$

### Contributions forced by the frame

Let frame corner $i$ have $l_i\ge1$ copies of $L$ and $j_i$ of $C$. Let $J$ count the corners with $l_i=1$. The four corners contribute $\sum_i(l_i+j_i-1)$ to $F$. At each of the $J$ corners the side $LT$ goes into the interior and meets a side from a $C$ of length $x$ or $y$, both greater than $h$. At its short end $T$ the longer side continues straight. No target-only half-turn contains $T$, so a genuine hole corner is present. These give $J$ distinct contributions to $Z$. A half-turn can contain only one obtuse angle, and the $TL$ of that target recovers the frame corner.

Each open-wall division gives two further units of $F+Z$. If at least four genuine angles occur, $F$ gives both. For exactly three the only possibility is $DCC$. Indeed a mixture of $L,C$ alone falls short by (3), and three identical copies of either fail the label test. Also $D+L+C>\pi$ and $D+2L$ has the wrong label. Now $DCC$ implies $d=2C$ and $\eta=C$. The imaginary part of (2) gives

$$
 \frac zy=\frac{\sin(\lambda+C)-\sin\lambda}
                 {\sin\lambda-\sin(\lambda-C)}<1
$$

by strict concavity of sine. The side $DR$ goes into the interior beside a side of length $x$ or $y$ starting at $C$. The short end $R$ again forces a genuine hole corner at a half-turn. The straight side has a unique $C$ end, so these contributions to $Z$ are distinct. They do not coincide with the previous ones because $R,T$ cannot both fit alongside a straight sector.

There are at least two open-wall divisions in all. To see this, write the imaginary part of (2) in the general case as

$$
 \frac yx=
 \frac{\sin\lambda-\sin(\lambda-\eta)}
      {\sin(\lambda+C)-\sin(\lambda-\eta)}
 >\frac{\eta}{C+\eta}.
$$

Here $0<\lambda-\eta<\lambda<\lambda+C<\pi$, the denominator is positive by closure, and we used strict concavity again. Let $q_*$ be the larger of the orders for $C,\eta$. Then $\min(C,\eta)\ge2\pi/q_*$. The triangle $LCD$ lies in the target and gives

$$
 \operatorname{area}(\text{target})
 \ge xy\sin(C)/2
 > \frac{x^2 C\eta}{\pi(C+\eta)}
 \ge \frac{x^2}{q_*}.
$$

By (4) the frame area exceeds $x^2$. Any undivided wall must be $LC$, since $D$ cannot be at a frame corner. With at most one division there would be two adjacent undivided walls and area $x^2$, impossible.

The corner and wall contributions to $F+Z$ are therefore at least twelve. Indeed $l_i+j_i-1$ together with the contribution to $J$ is at least two per corner, except possibly for $l_i=2,j_i=0$. If this happens then $L=\pi/4$ and $2s=1$ in the label group. At any other corner $l_i s=1$ implies $l_i=2$ since $1\le l_i\le2$. Thus every wall has an $LC$ at both ends starting with $L$, so every wall has a division. We still obtain at least $4+2\cdot4=12$.

### Extra junctions forced by triple meetings

If $TTT$ occurs, then $t=\pi/3$ and $TTC$ cannot occur since it would require $C=T$. Thus $3X\le N$, and (5) gives $N\le6k-18$. But $C+\eta=L+C-t-r<\pi/6$, so the smaller deviation is below $\pi/12$, of odd order at least 25. This implies $N\ge27$, impossible for $k\le6$.

It remains that every meeting counted by $X$ is $TTC$. Follow the two sides $CL,CD$ of the target supplying $C$. Each meets an arm of length $h$ from a $T$. Since $h<y<x$, two short ends give T-junctions with that same target continuing straight. At a short end the angle is $L$ or $R$. A hole corner there contributes to $Z$. Otherwise the half-turn needs at least three targets and contributes at least one to $F$.

These $2X$ junctions are all distinct. The straight side is unique and only one of its ends is $C$, determining the starting triple meeting and the adjacent short arm. They cannot be among the forced junctions from the $J$ frame corners, since $T+L,T+R>\pi$. They cannot occur on a wall. The $C$ end of the straight side belongs to the full triple meeting, excluding any overlap with a contribution forced by a wall division of type $DCC$. Hence

$$
 F+Z\ge12+2X,\qquad N+X\le4k-12 .
$$

For $k\le6$ this leaves $N\le12$. Oddness and (4) give $N=11$. Both rotation orders in (4) are at most nine, so $C,\eta$ are each at least $40^\circ$. Also $t\ge\pi/11$ by the order $q_t$. This contradicts $t+C+\eta<L+C\le\pi/2$ and finishes the consecutive pattern for Theorem D.

[Continue with alternating classes](alternating.md)
