# Odd components and long chords in tilings by right triangles

Let a nondegenerate parallelogram be tiled by $N=2m+1$ similar right triangles, $m\ge1$. Reflections, partial edge contacts, T-junctions and multiple tiles meeting at one point are allowed. The prototile has coprime integer legs $a\ge b>0$ and hypotenuse $c=\sqrt D\notin\mathbb Q$, where $D=a^2+b^2$. Let $R$ be the largest tile area divided by the smallest, $F$ the area of the parallelogram, and

$$
 K=\frac{\operatorname{diam}(\text{parallelogram})^2}{F}.
$$

The longer diagonal has squared length at least the sum of the squared side lengths, so $K\ge2$. For a rectangle of aspect ratio $\tau\ge1$ we have $K=\tau+1/\tau$.

## 1. Directions, scales and comparison groups

Take a leg of one tile as the horizontal axis. Call a direction $H$ if its unit vector has coordinates in $\mathbb Q$, and $U$ if both coordinates lie in $c\mathbb Q$. Apart from quarter turns, changes of direction within a tile multiply a complex unit vector by $(a\pm\mathrm i b)/c$. Thus all edges have one of these two direction classes, and the hypotenuse has the class opposite to the legs. Indeed, the graph of positive-length contacts is connected, since a polygonal path between tile interiors can avoid all vertices. Classify tiles by their legs.

**Scale lemma.** Ratios of linear scales within either class are rational. Ratios between classes belong to $c\mathbb Q$.

**Proof.** Every edge has rational slope or is vertical. Apply any rational-linear map from the rational span of all vertex coordinates to $\mathbb R$ to both coordinates. Each edge vector remains a scalar multiple of itself. Closure of a triangle forces a common multiplier $\lambda_i$ on its three edges. Let $\mu,\nu$ be the two side multipliers of the parallelogram. Subdivide the seams at all vertices and cancel interior contributions to oriented area. The resulting identity is

$$
 F\mu\nu=\sum_i F_i\lambda_i^2,
$$

where $F_i>0$ is the original area of tile $i$. Collinear subdivisions leave the determinant sum unchanged even when the order of points changes. Thus $\mu=0$ forces every $\lambda_i=0$. These multipliers are real-linear functionals of the map, all equal to one on the inclusion map, so $\lambda_i=\mu$ identically. Any two nonzero coordinates of tile edge vectors therefore have rational ratio, since otherwise a rational-linear map could annihilate just one of them. Comparing a horizontal leg with any other leg proves the claim, using $1/c=c/D$. $\square$

On each interior supporting line cut every maximal connected seam wherever whole edges end simultaneously on both sides. Each resulting segment with its two chains of whole edges is a *comparison group*. Each pair of opposite sides of the parallelogram forms one further group. Orient tiles counterclockwise and give each edge sign $\epsilon_i$ according to a fixed positive direction on its axis. Every group has signed length sum zero. Its two chains have common length $X$ with $X^2\le KF$. For opposite boundary sides $X$ is the length of just one side. Every whole tile edge occurs once.

## 2. A long chord with several scales

**Theorem 1.** Suppose all $H$ tiles have a common scale $s$, with no restriction on the number of $U$ scales. Write the latter as $s_i=scq_i/p_i$ with $p_i,q_i$ positive and coprime. Put

$$
 p=\operatorname{lcm}_i p_i,\qquad g=\gcd(p,D),\qquad
 B_0=\frac{g^2}{\gcd(g^2,D)}=\frac{g}{\gcd(g,D/g)},
$$

using the empty least common multiple one. Then

$$
 \boxed{N(R-1)\ge
 \min\left\{\frac{4N^2}{(N-1)^2},\frac{2D}{abB_0K}\right\}
 \ge\frac4{B_0K}.} \tag{1}
$$

If $g^2\mid D$, then $B_0=1$. In this case a rectangle satisfies $N(R-1)\ge4/(\tau+1/\tau)$, and a square satisfies the sharper $R-1\ge1/m$.

**Proof.** Normalize the largest scale to one and put $t=\sqrt R$. Then $1/t\le s_i\le1$ and $F=(ab/2)\sum_i s_i^2\le Nab/2$. In a group on an $H$ axis put

$$
 L=\sum_{H\text{ legs}}\epsilon_i\ell_i,\quad \ell_i\in\{a,b\},
 \qquad Y=\sum_{U\text{ hypotenuses}}\epsilon_i s_i .
$$

Balance gives $sL+cY=0$ and $Y/s=cM/p$ with $M=\sum\epsilon_i q_i(p/p_i)\in\mathbb Z$ over the hypotenuses. Thus $p\mid DM$, so $M=(p/g)z$ for an integer $z$, and

$$
 y=Y/s=cz/g,\qquad y^2=Dz^2/g^2\in B_0^{-1}\mathbb Z. \tag{2}
$$

Suppose first that every such $Y$ vanishes. Then every $L$ vanishes. For each orthogonal pair of $H$ axes, sum the oriented leg vectors divided by the tile scale over all tiles with legs on that pair. The result is zero. In coordinates on the pair each tile contributes a Gaussian unit times $a+\mathrm i b$ or $a-\mathrm i b$. If both legs are odd, divide all contributions by $1+\mathrm i$ first. In either case each resulting Gaussian integer has odd squared modulus, hence odd sum of coordinates. The number of $H$ tiles on each pair is even.

Thus the number of $U$ tiles is odd. Summing the equalities $Y=0$ partitions their scales into two sets of equal sum, since every $U$ hypotenuse occurs once. The smaller set has $r$ members with $1\le r\le m$, the other at least $r+1$. Hence $r\ge(r+1)/t$, giving $t\ge(m+1)/m$ and $N(R-1)\ge4N^2/(N-1)^2$.

Otherwise choose a group with $Y\ne0$. Let $A,C$ be the sums of the scales of its positive and negative $U$ hypotenuses, reversing orientation if necessary so that $A>C$. Then $Y=A-C$ and $A,C\le X/c$. Let $n$ be the signed number of these hypotenuses. Their two counts lie in $[A,tA]$ and $[C,tC]$, respectively, while $y\in[A-C,t(A-C)]$. Consequently

$$
 n,y\in[A-tC,tA-C].
$$

If the left endpoint is nonnegative, the range of the squaring function on this interval has length $(R-1)(A^2-C^2)$. Otherwise the right endpoint has at least the absolute value of the left, and the range has length $(tA-C)^2\le(t-1/t)^2A^2$. Both bounds are at most $(R-1)A^2$. Since $c$ is irrational and $z\ne0$, (2) gives

$$
 \frac1{B_0}\le |n^2-y^2|\le(R-1)A^2
 \le\frac{R-1}{D}X^2
 \le\frac{R-1}{D}\frac{KNab}{2}. \tag{3}
$$

This proves (1), using $D\ge2ab$.

**The square when $B_0=1$.** Suppose $R-1<1/m$. The branch where all $Y$ vanish already gives a contradiction. In the other branch $R<1+1/m\le2$ and $A^2\le X^2/D\le Nab/D\le m+1/2$. If $C>0$ then $C\ge1/t$. For $A-tC\ge0$ the range of squares has length at most

$$
 (R-1)(m+1/2-1/R)<1.
$$

For $A-tC<0$ the length is at most

$$
 \frac{(R-1)^2}{R}(m+1/2)<\frac{m+1/2}{m(m+1)}<1.
$$

Both contradict (3). Thus $C=0$. Two distinct positive integers $n^2,y^2$ lie in $[A^2,RA^2]$, forcing $A^2\ge1/(R-1)>m$. The larger integer is at least $m+2$, yet $RA^2<(1+1/m)(m+1/2)\le m+2$. This proves the square bound. $\square$

**Sharpness.** Take $a=b=1$ and positive integers $p,q$ with $p^2-2q^2=\pm1$. Bisect a unit square along a diagonal. Subdivide the two halves into triangular grids with $p$ and $q$ equal divisions per side, respectively, and bisect every triangle of the second grid by the altitude to its hypotenuse. The scales are $1/p$ and $1/(q\sqrt2)$. Taking a leg from the second grid as horizontal gives $g=1$ since $p$ is odd. Thus $N=p^2+2q^2$, $m=\min(p^2,2q^2)$ and $R-1=1/m$. Taking $p+q\sqrt2=(1+\sqrt2)^j$ as $j\to\infty$ gives $KN(R-1)\to4$.

## 3. Odd components for two scales

Suppose now that $a>b$, the frame is a rectangle and both classes occur, each at a single scale. Renormalize their scales to $1$ and $t=cq/p$, respectively, with $\gcd(p,q)=1$. Here $t$ may be less than one. Write

$$
 g=\gcd(D,p),\quad D=gh,\quad p=gP,\quad
 A=gP^2,\quad B=hq^2,\quad e=|A-B|,\quad L=hq\sqrt g .
$$

Then $t^2=B/A$, $R-1=e/\min(A,B)$, $L^2=DB$ and $F<(ab/2)N\max(A,B)/A$.

Put $\eta=(a+\mathrm i b)/c$. The orthogonal pairs of unoriented axes are indexed by $G_j=\{\eta^j,\mathrm i\eta^j\}$ for $j\in\mathbb Z$. Indeed, directions propagate as in §1. Distinct indices cannot share an axis. Otherwise $\eta$ would be a root of unity, making $2\cos(2\arg\eta)$ a rational algebraic integer strictly between zero and two, hence one. This contradicts the rationality of $\sin(2\arg\eta)=2ab/D$. Even indices are of class $H$ and odd indices of class $U$. Each tile has legs on one pair and hypotenuse on a neighboring pair.

In each comparison group first pair off as many oppositely signed hypotenuses as possible. They have equal lengths, $ct=hq/P$ on an $H$ axis and $c$ on a $U$ axis. Keep each pair as a separate zero-sum list. Partition the remaining edges arbitrarily into nonempty lists of signed sum zero, allowing one entire remainder. Join tiles occurring in the same list and take connected components. Each component balances separately in every original group, even if it does not form a region. Fix these choices throughout.

**Theorem 2.** Every component with an odd number of tiles has two distinct orthogonal pairs of axes as specified below. On either pair let $\mu_1,\mu_2$ be the maximum absolute signed counts of unpaired hypotenuses of the component met by a line perpendicular to the respective axis, avoiding projected endpoints. Then

$$
 \boxed{N(R-1)>\frac{2De}{abK(\mu_1^2+\mu_2^2)}.} \tag{4}
$$

At least one odd component exists. In particular, if both counts on either pair are at most $J$, then $N(R-1)>2e/(KJ^2)$.

**Proof.** Fix an odd component. For tile $i$ let $w_i$ be the sum of its oriented leg vectors, the negative of its hypotenuse vector. Summing all edge vectors on pairs of index at most $j$ gives zero by balance. Tiles with all three edges included contribute zero. Thus

$$
 W_j=\sum_{\substack{\text{legs on }G_j\\\text{hypotenuse on }G_{j+1}}}w_i
 =\sum_{\substack{\text{legs on }G_{j+1}\\\text{hypotenuse on }G_j}}w_i .
$$

Use the even pair as local coordinates and write the rotation to the odd pair as $\eta^\sigma$, $\sigma=\pm1$. With $\alpha=a+\sigma\mathrm i b$, the two sums, in some order, give

$$
 W_j=\alpha v=(hq/P)u,\qquad u,v\in\mathbb Z[\mathrm i],
$$

where $u,v$ are sums of one Gaussian unit per tile in the respective batches. Since $\gcd(P,hq)=1$, write $u=Pz$. Then $W_j=hqz$ and $v=(q/g)\overline\alpha z$. As $\gcd(q,g)=1$, we have $g\mid\overline\alpha z$. Multiply by $\bar z$ and take real parts. Since $\gcd(a,g)=1$, this gives $g\mid |z|^2$. Thus for an integer $k_j\ge0$,

$$
 |W_j|^2=L^2k_j,\qquad |u|^2=Ak_j,\qquad |v|^2=Bk_j .
$$

The squared modulus of a sum of Gaussian units has the parity of their number. Each tile belongs to exactly one neighboring pair of indices. Hence $(A+B)\sum_j k_j$ is odd, so $e$ is odd and some maximal consecutive run $r\le j\le s$ of positive $k_j$ has odd sum. Allow $r=s$. The total leg vector on $G_j$ is $W_{j-1}+W_j$. Balance therefore makes the total hypotenuse vectors on the two end pairs $G_r,G_{s+1}$ equal to $-W_r,-W_s$, respectively.

Choose either end pair, with corresponding index $j=r$ or $s$, and unit directions $d_1,d_2$. On axis $\nu$ let $I_\nu$ be the projected rectangle, of width $w_\nu$. For each unpaired hypotenuse $f$ parallel to that axis let $I_f$ be its projection and $\sigma_f$ its orientation sign. Then

$$
 b_\nu(x)=\sum_f\sigma_f\mathbf1_{I_f}(x),\qquad
 \mu_\nu=\operatorname*{ess\,sup}_{x\in I_\nu}|b_\nu(x)|.
$$

Within one original group the unpaired hypotenuses have the same sign and disjoint projection interiors, since they belong to a single chain. Thus $\mu_\nu$ is bounded by the number of original groups on that axis with nonzero net hypotenuse count in the component. Paired hypotenuses cancel in the integral, giving

$$
 |W_j\cdot d_\nu|=\left|\int_{I_\nu} b_\nu(x)\,dx\right|\le w_\nu\mu_\nu .
$$

Squaring and adding yields $DBk_j\le w_1^2\mu_1^2+w_2^2\mu_2^2\le FK(\mu_1^2+\mu_2^2)$. Substituting the strict area bound and using $AB=\min(A,B)\max(A,B)$ proves (4) with the additional factor $k_j\ge1$ in its numerator. $\square$

For bounded aspect ratio, a sequence with $N(R-1)\to0$ therefore forces the larger transversal count to diverge at both ends of every such odd run, for every allowed choice of the zero-sum lists.
