# Appendix B. Alternative Proofs by Hand of Three Local Lemmas in the Acute Case

[The acute case](04-acute.md) · [Computational proofs](07-acute-checks.md) · [Verification and scope](README.md)

Each section uses its own notation. Sections 1 and 2 replace the two leaf uniqueness checks in [07, §1](07-acute-checks.md). Section 3 replaces the check in [07, §3.1](07-acute-checks.md) for two axial arms in the same comparison group. Throughout, degree-one targets are defined in the original tiling.

## 1. Uniqueness of the leaf of a three-term group

**Proposition.** In the acute case $(1465)$, under the contrary assumption $\Delta<1$, each three-term group has at most one leaf, that is, a degree-one target with no registration whose sole comparison in a group with $q_G>0$ belongs to the given group. This includes the $AAB$ vertices designated by pairs of equal perpendicular arms.

**Proof.** Put

$$
\begin{gathered}
 a=\sqrt2-1,\qquad b=1-a,\qquad 0<w<a,\qquad \ell=a-w,\\
 M=m^2=b(1+w)^2,\qquad F=1+w^2,\qquad R=M/F,\qquad G=M/F^2.
\end{gathered}
$$

We need only the valuations $V(w,\ell,M,F,2)=(0,1,4,2,4)$ and the fact that $w$ has two distinct real conjugates over $\mathbb Q(\sqrt2)$ in $(0,a)$. All ratios below are positive monomials, and each equality holds at both conjugates. Thus, for each fixed pair of ratios, it suffices to show that the equation has at most one solution.

### 1.1. Three types of equations and six families of fan ratios

If a three-term group has two leaves, each term is incident with a leaf. Thus no sum or difference term in the group carries a registration. One long term balances two short ones. The only comparison between terms of the same sign occurs at the non-$BB$ interior T-junction where the short terms meet. If a leaf is at an interior T-junction, its axial comparison must be active, since otherwise it would carry a registration on the short perpendicular arm. This axial comparison is therefore its only comparison in a group with $q_G>0$. Hence a T-leaf must lie where the short terms meet, and each full-vertex leaf must lie where a short term meets the long one.

Take the term shared by the two leaves as denominator. Traverse each leaf fan from the numerator term to the denominator term, multiplying the ratios of incoming to outgoing arm labels. Write $p$ for the ratio at an ordinary full vertex of type $ADD$ or $DDDE$, and $q$ for the ratio at an interior T-junction of type $AEE$ or $DE^3$. Put

$$
 \mathcal A=\{w/\ell,2w/\ell,F/(w\ell)\}^{\pm1},\qquad
 \mathcal D=\{m/\ell\}^{\pm1},\qquad
 \mathcal E=\{1/m,F/m\}^{\pm1},
$$

where the superscript $\pm1$ adjoins the reciprocals. Multiplying the factors corner by corner gives

$$
 p\in\mathcal A\mathcal D^2\cup\mathcal E\mathcal D^3,\qquad
 q\in\mathcal A\mathcal E^2\cup\mathcal D\mathcal E^3.
$$

Both ratios have odd valuation. At a designated $AAB$ vertex the two tiles contributing $A$ have the same scale, so the ratio is $w$ or $1/w$. It has valuation zero and cannot equal $2$ or $1/2$. All these ratios differ from one. If the group has a leaf, its three terms must have pairwise distinct lengths, since any equality would force the proportions $1:1:2$. With two leaves, either the ratios at two full vertices sum to one, or the ratio at a full vertex minus that at a T-junction equals one. We treat designated vertices separately.

Both $p+p'=1$ for two ordinary full vertices and $p-q=1$ for an ordinary full vertex and an interior T-junction require the two ratios to have the same negative valuation. To simplify the calculations, put

$$
\begin{gathered}
 d=\ell/w,\qquad u=w/\ell,\qquad P=1/\ell,\qquad
 x=\ell/F,\qquad L=\ell/R=x/G,\qquad t=\ell/M,\\
 I=\ell^3/M,\qquad J=I/F,\qquad H=M/(2w\ell),\qquad C=\{1,G,1/G\}.
\end{gathered}
$$

Multiplying the three kinds of corner factors above and collecting the products by valuation gives the following table. Comma-separated entries denote a union, and in a product of sets one chooses one element from each factor. We omit $\mathcal T_{-7}$ because no full-vertex ratio has valuation $-7$. Taking reciprocals gives the entries for positive valuations.

| Valuation $v$ | Ordinary full vertices $\mathcal M_v$ | Interior T-junctions $\mathcal T_v$ |
|---|---|---|
| $-1$ | $P,I,x,L,u,wx,H,I/w,L/w$ | $\{P,x\}C\{1,w\},\ \{P,x\}\{1,1/G\}/w,\ x/G^2,\ 2u/M,\ d\{F,R\}/2$ |
| $-3$ | $J,J/G,wJ,t,wt,d/2$ | $P\{1,1/G\}\{1,w\}/F,\ P/(wFG),\ tC,\ wt\{1,G\},\ t/w,\ dC/2$ |
| $-5$ | $I/(2w),I/M$ | $P/M,\ t\{1,1/G\}/F,\ d\{1,1/G\}/(2F),\ u/M,\ wt/F$ |

The numbers of entries in the two columns are respectively $(9,20)$, $(6,14)$ and $(2,7)$.

We shall repeatedly use $b\le G\le R<1$, $w\ell\le a^2/4$ and $b^2=2a^2$. The functions $M,F,R,G$ are increasing, and their logarithmic derivatives with respect to $\log w$ are all less than one. Also,

$$
 (w/R^2)'>0,\qquad (w/F^2)'>0,
$$

since the signs of the derivatives are those of $1-3w+5w^2+w^3$ and $1-3w^2$, respectively. Two further useful facts are

$$
 2w/M<b+w,\qquad G=b+w\ \text{has at most one solution}.
$$

The first follows because $M(b+w)/(2w)$ decreases to $\sqrt2$. For the second, clearing denominators and dividing by $w$ gives $1-2b+bw+2w^2+bw^3+w^4=0$.

### 1.2. Designated vertices

If both vertices are designated, the ratios cannot sum to one because $2w<1<1/w$. For a designated vertex paired with an ordinary full vertex, the required ratio $p=1-w$ has valuation one. Thus some entry of $\mathcal M_{-1}$ must equal $1/(1-w)$. Each decreasing entry gives at most one solution. We have $P>1/(1-w)$, $wx<1$ and $H>1/(1-w)$, the last inequality following from $2w\ell/M\le a^2/(2b)<b$. The remaining equation $u=1/(1-w)$ is equivalent to $w(1-w)=\ell$ and has at most one solution.

For a designated vertex paired with an interior T-junction, the required ratio $q=1/w-1$ also has valuation one. Thus some entry of $\mathcal T_{-1}$ must equal $w/(1-w)$. Each entry containing $P$ is at least $wb/\ell>w/(1-w)$, since $b(1-w)>\ell$. The entry $2u/M$ is also too large. All remaining entries decrease after division by $w$. In particular, $xG$ decreases since $G'/G\le2<1/\ell$. Again there is at most one solution.

### 1.3. The sum at two ordinary full vertices

Both entries in the $-5$ row decrease. In the $-3$ row all entries except $wJ,wt$ decrease. These two small terms are at most $a^2/(4b)$ each. If either occurs in a sum equal to one, the other summand must be $d/2$, since $J,J/G,t\le a/b$. But $(d/2)'\le-1/(2a)$, and the derivatives of the two small terms are at most $a/b$, so the sum still decreases.

In the $-1$ row discard $P,H$, both greater than one. All remaining entries except $u,wx$ decrease.

* We have $wx\le a^2/4$. Apart from $u$, the only possible complements of $wx$ to one are $I/w,L/w$, since $I,x,L\le a/b$. On the interval where either of these exceeds $1-a^2/4$, its derivative is at most $-(1-a^2/4)/w$. Since $(wx)'\le x$, the sum decreases.
* Both $u+wx$ and $u+x$ increase, since $u'\ge1/a$ and $\lvert x'\rvert\le1+a^2/2$. Both $u+I$ and $u+L$ are strictly convex and are less than one at $w=0$. Indeed, $I$ and $L$ are each products of positive decreasing convex functions, with $F/M=b^{-1}[1-2w/(1+w)^2]$ itself decreasing and convex. Also, $2u$ increases and $u+L/w>u+1/u$.
* Only $u+I/w$ remains. Here we use the geometry of the shared term. Both fans must be of type $ADD$, since no monomial in $\mathcal E\mathcal D^3$ has a nonzero formal exponent of $w$. The ratio $I/w$ requires entering $A$ along $AD$ and leaving along an unmodified $AB$, and entering both $D$ corners along $DA$ and leaving along $DE$. The last arm is an unmodified $AB$ or $DE$. Its far endpoint is $B$ or $E$, neither of which can belong to the other $ADD$ fan.

Whenever we identify exponents, we use the original word of the chosen fan. Equality of real values is never used to infer formal equality.

### 1.4. The difference between an ordinary full vertex and an interior T-junction

The equation $p-q=1$ requires $p>1$. The only possible entries for $p$ in the full-vertex column are

$$
 I/w,\qquad I/(2w),\qquad d/2,\qquad L/w,\qquad u,\qquad P,\qquad H.
$$

The first four decrease. For each of these, consider $q/p=1-1/p$ in the corresponding row. The right-hand side is strictly decreasing.

* For $p=I/w,I/(2w)$, multiplying the corresponding T-junction entries by $wM/\ell^3$ gives increasing functions throughout. In particular, $x/G^2$ in the first row gives $wF/(G\ell^2)$, and $t/(FG)$ in the third gives $w/(R\ell^2)$, both increasing.
* For $p=d/2$, the entry $t/w$ gives $q/p=2/M>1$, and $dC/2$ gives $1,G,1/G$, of which only the increasing function $G$ need be retained. All other ratios increase. In particular, $tC$ gives $2w/M,2w/F^2,2w/R^2$, and $P/(wFG)$ gives $2/(\ell^2R)$.
* For $p=L/w$, multiplication by $wR/\ell$ gives nondecreasing functions throughout. For example, $xC$ gives $w\{1,G,G^2\}$, $x/G^2$ gives $w/G$, and $d\{F,R\}/2$ gives $\{M,R^2\}/2$.

For $p=u$, the right-hand side $1-d$ increases. All entries of $\mathcal T_{-1}$ outside $uC$ decrease after division by $u$, including $2u/M$. For $uC$ only $G=1-d$ needs consideration, and $G'\le2b<1/a\le(1-d)'$.

For $p=P$, the right-hand side $1-\ell=b+w$ increases. Multiply the entries of $\mathcal T_{-1}$ by $\ell$ and consider them in the order of the table.

* For $PC$ only $G=b+w$ needs consideration. The entries $wPC$ give at most $w/b<b+w$. Both $xC\{1,w\}$ and $x/G^2$ give at most $a^2/b^2=1/2$.
* The entries $P\{1,1/G\}/w$ give values greater than one, while $x\{1,1/G\}/w$ give decreasing functions. The entry $2u/M$ gives $2w/M<b+w$, and the last two entries give the decreasing functions $\ell^2\{F,R\}/(2w)$.

For $p=H$, the ratio $q/p$ must lie in $(1-a^2/(2b),1)$. The entries $P\{1,1/G\}/w$ give values greater than one. The entries $PC\{1,w\}$ give at most $2w/R^2\le 2a<1-a^2/(2b)$, and $2u/M$ gives $(2w/M)^2<1/2$. Every remaining $q$ is at most $L/w$, since $G>w$ and $M<2$. But

$$
 \frac{1+L/w}{H}
 =\frac{2\ell(wM+\ell F)}{M^2}
 <\frac{2a^2F}{M^2}<1.
$$

This rules out the last case as well. Each of the equations above has at most one admissible real root, a contradiction. $\square$

## 2. Uniqueness of the leaf of a double mark

**Proposition.** In the acute case $(1465)$, under the contrary assumption $\Delta<1$, at most one marked position of each double mark is a degree-one target.

**Proof.** The argument replaces all $1184$ pairwise cross-multiplications in the double-mark uniqueness check. It requires no choice of the smallest root, no $2$-adic slope test, no count of sign changes on intervals and no factorization over finite fields. We use just two arithmetic facts.

* Let $c=\sqrt2$ and $K=\mathbb Q(c)$. The number $w$ has two distinct real conjugates over $K$ in $(0,c-1)$, including $w$ itself.
* Put $a=c-1$, $b=2-c=1-a$, $\ell=a-w$, $m^2=b(1+w)^2$ and $F=1+w^2$. Then $V(w,\ell,m^2,F,2)=(0,1,4,2,4)$.

Both facts follow from [03, §§1 and 3](03-quadrilaterals.md). Throughout this section, “at most one solution” refers to $0<w<a$. When we eliminate $k$ from the degree-one conditions at two positions of the same double mark, the resulting equality holds at both real conjugates. We are applying embeddings to rational functions, so there is no need to assume that the embeddings preserve the geometric ordering of lengths. All the inequalities we need follow anew at each conjugate from the equality and positivity.

### 2.1. Preliminaries

Put $d=\ell/w$, $Z=\ell^2/m^2$, $R=m^2/F$ and $G=m^2/F^2$. We have

$$
 0<Z<1,\qquad b\le G\le R<1,\qquad w\ell\le a^2/4.
$$

Both $R$ and $G$ increase. Indeed, $R=FG$, $R(a)=1$ and

$$
 G'=2b(1+w)(1-2w-w^2)/F^3>0.
$$

The logarithmic derivatives of $F,m^2,R,G$ with respect to $\log w$ all lie in $(0,1)$, as follows directly from $w<a$.

At a double mark let $i,j$ be the indicators that the long and short perpendicular arms, respectively, are $BA$, and put $r=w^{2(j-i)}$. The multipliers and angle codes of the four registrations are

$$
\begin{array}{c|cccc}
 &\mathrm S&\mathrm L&\mathrm U&\mathrm O\\ \hline
 \eta&k-1&1-1/k&1+rk&1+1/(rk)\\
 \text{Angle code }(A=1,E=0)&j&i&1-j&1-i
\end{array}
$$

A degree-one target can only be an interior T-junction at the short perpendicular position or an ordinary full vertex at one of the other positions. We call these a short-arm leaf and a full leaf, respectively. Indeed, an interior T-junction with all comparisons static must carry a registration on a short perpendicular arm, by [04, §1](04-acute.md), and a designated $AAB$ carries no registration. At a full leaf the registered arm faces a $D$ corner. If both axial positions were full leaves, the single term facing the axial sum in its static group would have $D$ at both ends. This is impossible, since the only arms starting at $D$ are the unmodified $DA,DE$.

The full-leaf multiplier $y$ follows immediately from the fans $ADD,DDDE$.

$$
\begin{array}{c|cccc}
 V(y)&-1&1&3&5\\ \hline
 A& dZ&d&d/Z&\\
 E& \ell Z&\ell&m^2/\ell&m^4/\ell^3
\end{array}
\tag{1}
$$

Every entry is positive. The short-arm leaf multiplier $s$ also has odd valuation. For corners $A$ and $E$, respectively, we have

$$
 s_A\in d\,\mathcal E^2,\qquad
 s_E\in m\big(\mathcal A\mathcal E\ \cup\ \mathcal D\mathcal E^2\big),
$$

where $\mathcal E=\{1/m,F/m\}^{\pm1}$, $\mathcal A=\{1/d,2/d,F/(w^2d)\}^{\pm1}$ and $\mathcal D=\{m/\ell\}^{\pm1}$. The superscript $\pm1$ adjoins reciprocals, and a square denotes the set of all products of two independently chosen elements. These expressions follow by omitting the sole registration from the fans $AEE,DE^3$ and taking the incoming-to-outgoing ratio at each corner. We need only the five cases below. For ease of comparison, we first divide the multiplier by the positive quantity indicated in each row. Direct multiplication of the three small sets above and collection by valuation give the table.

| Corner | $V(s)$ | Quantity | Possible values |
|---|---:|---|---|
| $A$ | $1$ | $s/d$ | $1,G,1/G$ |
| $A$ | $3$ | $s/d$ | $F,R$ |
| $E$ | $1$ | $s/d$ | $w\{1,G,1/G\},\ w\{F,R\}/\ell^2,\ 1,\ F/\ell^2,\ m^2/2,\ w^2\{1,G\},\ w^2\{F,R\}/\ell^2$ |
| $E$ | $-1$ | $s$ | $1/\ell,\ \ell/F,\ \ell/R,\ d\{F,R\}/2,\ 1/d,\ w\ell/F$ |
| $E$ | $3$ | $s/(d/Z)$ | $w\{1,G,1/G\},\ 1,\ 1/G,\ 2w^2/m^2,\ w^2,\ \{1,w\}\ell^2\{1/R,1/F\},\ w^2\ell^2/F$ |

### 2.2. Two full leaves

We need only consider $\mathrm L$ together with one axial position. At $\mathrm L$ we have $y<1$, so only the first two columns of (1) are possible.

If $V(y)=-1$, then $V(k)=1$. Of the two axial multipliers, only that at $\mathrm O$ has odd valuation, namely $-1$. Since $\ell Z<1$, the corner at $\mathrm O$ must be $A$. Thus $i=0$, $y=\ell Z$, and we require

$$
 y/w=1+(1-y)/r.
$$

If $r=1$, this becomes $y(1+1/w)=2$, whose left-hand side is strictly decreasing. If $r=w^2$, it becomes $wy=w^2+1-y$, whereas $y<\ell<a$ gives $wy<1-y$.

If $V(y)=1$, both axial multipliers have valuation one, since $V(1+r)\ge2$. The axial endpoint must be $A$ and $d>1$, so $i=0$ and $y=\ell$. At $\mathrm U$ we have $j=0$ and require $w=\ell(1-\ell)/(2-\ell)$, whose right-hand side is strictly increasing in $\ell$. At $\mathrm O$ with $r=1$ we require $d=2-\ell$, which has at most one solution. With $r=w^2$ we require $w\ell=w^2+1-\ell$, which is impossible.

### 2.3. A short-arm leaf and a full leaf on the long perpendicular arm

Here $s=y/(1-y)$, so $0<y<1$ at both real conjugates. If $V(y)=-1$, then $V(s)=0$. Hence $V(y)=V(s)=1$.

If $y=d$, then $s/d=1/(1-d)$ is strictly decreasing in $w$. In the two rows with $V(s)=1$, every candidate on the right is nondecreasing except $1/G$. This exception requires $G=1-d$, but $G'\le2b<1/a\le(1-d)'$, so again there is at most one solution.

If $y=\ell$, then $s/d=w/(1-\ell)<a$, smaller than every entry in the $A$ row. For the $E$ row we consider instead

$$
 s/\ell=1/(1-\ell).
$$

The right-hand side is strictly decreasing and lies between $1$ and $1/b$. After division of the entries by $w$, the values $1,G,w,wG$ are too small, the values $\{F,R\}/\ell^2,1/w,F/(w\ell^2)$ are too large, and $w\{F,R\}/\ell^2$ increase. The value $m^2/(2w)$ is also too large, since $(1+w)^2(b+w)/w$ decreases up to $w=a$ and its endpoint value after multiplication by $b/2$ is $c$. The remaining value $1/G$ requires $G=b+w$, or equivalently

$$
 1-2b+bw+2w^2+bw^3+w^4=0,
$$

which has at most one solution.

### 2.4. A short-arm leaf and an axial full leaf

Put $s=k-1$. The axial multiplier exceeds one at both real conjugates. The fact that $V(1+r)$ is $2$ or $4$ rules out the incompatible columns directly. Indeed, $\mathrm U$ requires $s=(y-1-r)/r$, while $\mathrm O$ requires $s=(1+r-ry)/[r(y-1)]$. Thus $\mathrm U$ requires $V(y)<V(1+r)$, and $\mathrm O$ requires in addition that $V(y)>0$. Both give $V(s)=V(y)$.

**Axial endpoint $E$.** By (1) only $i=j=1$, $y=m^2/\ell$, $V(s)=3$ remains. Both possible values $s=dF,dR$ are strictly decreasing. At $\mathrm U$ we have $s=m^2/\ell-2$, giving at most one solution. At $\mathrm O$ we have $y=1+1/(1+s)<2$. Hence $\ell>b/2$ and $d>1+c$, so $s\ge dR>c$. It follows that $y<1+1/(1+c)=c$, contradicting $m^2/\ell>b/a=c$.

**Axial endpoint $A$ with $i\ne j$.** At $\mathrm U$ we would have $r=w^{-2}$ and $y\le d<1/w^2$, which is impossible. At $\mathrm O$ we have $r=w^2$, $y=d$ and $s/d\le1/b$. But then

$$
 1=w^2(d-1)(1+s)<w\ell+\ell^2/b\le a^2/4+a^2/b<1.
$$

**Axial endpoint $A$ with $i=j=0$.** Here $r=1$ and the short perpendicular arm ends at $E$.

* At $\mathrm U$ we require $s/y=1-2/y$. For $y=d$ or $dZ$ the right-hand side is strictly decreasing and every candidate on the left is nondecreasing. For $y=d$ this follows directly from the table. For $y=dZ$ it follows term by term on multiplying the $-1$ row by $wm^2/\ell^3$. For $y=d/Z$ the right-hand side lies strictly between $1-a^2/(2b)$ and one. Apart from $1,1/G$, every entry in the last row is at most $\max(a/b,2a^2/b,a^2/b)<1-a^2/(2b)$.
* At $\mathrm O$ we require $1<y<2$, so $y=d$. Put $u=w/\ell$. The logarithmic derivative of $s=(2-d)/(d-1)$ with respect to $\log u$ is $d/[(2-d)(d-1)]>4$. Each candidate for $s$ in the $E$ row of valuation one has logarithmic derivative at most three with respect to $\log u$. Indeed, the logarithmic derivatives of $w,\ell,F,R,G,m^2$ each have absolute value at most one, and restoring the factor $d$ subtracts one. Again there is at most one solution.

Every case is incompatible with the two distinct real conjugates. $\square$

## 3. Two axial arms in the same active three-term group

**Proposition.** First remove the designated $AAB$ vertices. Then, as in [04, §4](04-acute.md), delete each three-term group with a leaf whenever the fan at its leaf or at one of its $W$ edges contains a static comparison of $DA$ with $DA$. The two positions $\mathrm U,\mathrm O$ of a single double mark cannot then both be joined by $W$ edges to the same active axial group.

The deletion here uses only static comparisons of $DA$ with $DA$. The argument for a common group requires no polynomial enumeration. When the axial arms are joined to different groups, the check of three positions in [07](07-acute-checks.md) still applies.

### 3.1. The three fans

**Proof.** Put $c=\sqrt2$, $g=c-1$, $0<w<g$, $\ell=g-w$, $h=1+w$, $M=m^2=(2-c)h^2$ and $F=1+w^2$. All monotonicity statements below refer to $w$. On the open interval we have

$$
 \ell<M<F,\qquad 2\ell^2<M,\qquad
 \ell F\ \text{strictly decreasing},\qquad
 w^2/M^2\ \text{strictly increasing}.
$$

The last assertion follows from the strict increase of $w/h^2$. In passing a length identity to a real conjugate, we need not assume that the ordering of the lengths is preserved. We use only the two distinct admissible real roots from [03, §3](03-quadrilaterals.md) and the valuations

$$
 V(w,\ell,M,2,F)=(0,1,4,4,2).
$$

Suppose the three positions of the group are the two axial endpoints and an ordinary leaf. The term shared by the two axial endpoints is the sum of the lengths of the two original axial arms. Denote the other two terms by $p,q$, respectively. At each endpoint traverse the fan from the registered original arm to the other term. Write $a,b$ for the respective products of incoming-to-outgoing ratios with the registration multipliers omitted. Since all other comparisons are static, the actual lengths of the two original axial arms are $ap,bq$. Traverse the leaf fan from $p$ to $q$, giving the ratio $t=p/q$. All three fan ratios have odd valuation. None of the three positions is the endpoint of a short perpendicular arm, so exactly one is an interior T-junction. Assign sign $+1$ to a full vertex and $-1$ to an interior T-junction, and let $\sigma,\tau$ be the signs at the two axial endpoints. The signs of the three terms give

$$
 (a-\sigma)t+(b-\tau)=0,\qquad
 \min(V(a),0)+V(t)=\min(V(b),0).
$$

Thus exactly one of $V(a),V(b)$ is positive and the other is negative. We discard any row that fails at the original real root. For every other row it suffices to prove that the equation has at most one root on the whole interval.

At a full vertex the axial fan starts with $AB$ or $EB$, followed by two or three $D$ corners. Give a $D$ corner sign $+$ if entered along $DA$ and sign $-$ if entered along $DE$. Since static comparisons of $DA$ with $DA$ have been eliminated, all plus signs precede all minus signs. This gives the **complete list** of ratios below. Parentheses indicate the last arm. The four columns of ratios have valuations $1,-1,-3,-5$, respectively.

| Initial corner | No plus signs | One plus sign | Two plus signs | Three plus signs |
|---|---|---|---|---|
| $A$ | $wM/\ell^3$ ($DA$) | $w/\ell$ ($DA$) | $w\ell/M$ ($DE$) | |
| $E$ | $M/\ell^3$ ($DA$) | $1/\ell$ ($DA$) | $\ell/M$ ($DA$) | $\ell^3/M^2$ ($DE$) |

### 3.2. The leaf is at a T-junction

Interchange the two axial endpoints if necessary so that $V(b)>0$. Then $b=sM/\ell^3$ with $s\in\{1,w\}$, and the last arm is $DA$. Hence the last arm of the leaf is $AD$. The leaf fan is $AEE$ and can only start at $E$, forcing the last arm at the other full vertex to be $DE$. Consequently,

$$
\begin{gathered}
 a\in\{w\ell/M,\ell^3/M^2\},\qquad t=\frac{wH}{\ell}\,J,\\
 H\in\{1,2,F/w^2\},\qquad J\in\{f/e,M/(ef)\},\qquad e,f\in\{1,F\}.
\end{gathered}
$$

Here the leaf is read in the order $E,E,A$, entering the first $E$ along $ED$ and the last $A$ along $AB$. The equation becomes

$$
 1=\frac{\ell^3}{sM}+\frac{wH}{s}\frac{J}{M}\ell^2(1-a).
$$

If $s=1$ and $H\in\{1,2\}$, the right-hand side is at most $g^3(1+2F)/(2-c)<1$. In every other case the right-hand side is strictly decreasing. Indeed, $J/M$ is nonincreasing and the logarithmic derivative of $wH/s$ with respect to $w$ is less than one. Also $0<a\le g/2$ and $-\ell a'\le(3+4g)a$, so

$$
 \frac{-\ell a'}{1-a}\le\frac{(3+4g)g}{2-g}<3/2.
$$

Taking the logarithmic derivative of the second term and multiplying by $\ell$ gives a quantity less than $g-2+3/2<0$.

### 3.3. One axial endpoint is at a T-junction

Let $a$ be the ratio at the T-junction. The other endpoint and the leaf are both full vertices. We have

$$
 b+t+ta=1.
$$

Hence $b,t$ are both less than one. If $V(b)<0$, then $V(a)>0$ and $V(t)=V(b)$. If $V(b)>0$, then $V(t)>0$.

The last arm of the leaf is the reverse of the last arm of the fan for $b$. Let $j$ be the number of positive $D$ corners in the leaf fan. All its $D$ corners are consecutive, with the positive ones first. Thus

$$
 t=\begin{cases}
 (wH/\ell)(\ell^2/M)^{j-1},\quad 0\le j\le2,
       &\text{if the fan for }b\text{ ends in }DA,\ \text{leaf order }D,D,A,\\
 (eM/\ell^3)(\ell^2/M)^j,\quad 0\le j\le3,
       &\text{if the fan for }b\text{ ends in }DE,\ \text{leaf order }D,D,D,E.
 \end{cases}
$$

Here $H,e$ are as in §3.2. The valuations in the two rows are $1-2j$ plus $V(H)$ or $V(e)$, respectively. When $j>0$, the first arm of the leaf is $DA$, so the last arm at the T-junction is $AD$. Reading from $EB$ to $AD$ gives

$$
 a=(wH'/\ell)\,J',\qquad
 H'\in\{1,2,F/w^2\},\qquad
 J'\in\{1/f,f/M\},\qquad f\in\{1,F\}.
 \tag{1}
$$

**Case 1. $V(b)>0$.** Since $b<1$, only $b=wM/\ell^3$ remains. In the first row for the leaf ratio, retaining positive valuations and discarding $t\ge1$ leaves only

$$
 \begin{array}{c|ccc}
 j&0&1&2\\ \hline
 t&b,\ 2b&2w/\ell&2w\ell/M
 \end{array}
$$

For $j=0$, the product $ba$ is strictly increasing. For $AEE$, the exponents of $w,\ell,m,F$ in $a$ are respectively at least $-1$, at most $1$, at least $-2$ and at least $-2$, as one sees corner by corner. After multiplication by $b$, the exponents of $w,m$ are nonnegative and that of $\ell$ is at most $-2$, enough to offset two factors of $F^{-1}$. For $DE^3$ there is no factor of $w$ in $a$, the exponent of $m$ is at least $-4$, and that of $F$ is at least $-2$ because the fan starts at a registered $E$. After multiplication by $b$, the extra factor of $w$ suffices to offset $m^{-2}$.

For $j=1,2$ use (1). If $H'=F/w^2$, then even the smaller value $t=2w\ell/M$ gives $ta\ge 2/M>1$. Otherwise $ta$ is strictly increasing, by the strict increase of $w^2/(MF)$ and $w^2/M^2$. The sum $b+t$ is also strictly increasing. Only $t=2w\ell/M$ needs checking, and then $t'\ge-2w/M$ while $b'\ge M/\ell^3>2w/M$. Each equation therefore has at most one root.

**Case 2. $V(b)<0$.** Applying $V(t)=V(b)$ to the two rows for the leaf ratio and discarding $b\ge1$ leaves only

$$
\begin{array}{c|c}
 b & t\\ \hline
 w/\ell & w/\ell,\ \ell F/(wM)\\
 \ell/M & w\ell/M\\
 w\ell/M & \ell/M,\ \ell^3 F/M^2\\
 \ell^3/M^2 & \ell^3/M^2
\end{array}
$$

In all cases $j>0$. In the first row $w<\ell$, so the second value of $t$ exceeds one. For the first value of $t$, its product with $a$ in (1) exceeds one if $H'=F/w^2$ and is strictly increasing otherwise.

For the last three rows, imposing $V(a)>0$ in (1) leaves only

$$
 a=a_*=\frac{F}{w\ell}
 \qquad\text{or}\qquad
 a\in\{2w/\ell,2w/(\ell F),2wF/(\ell M)\}.
$$

In the latter family $a\le 2wF/(\ell M)$. Since $2\ell^2<M$ and $F<2$, we have $b+t\le\ell h/M$ and $t\le\ell/M$. Thus

$$
 b+t+ta\le\ell h/M+2wF/M^2<1.
$$

For the last inequality put $r=2-c$ and $x=2w/(rh)$. Since $(1-w)h^2-F=w(2-h^2)>0$, we have

$$
 \ell h/M+2wF/M^2<(1-x)/c+x(1/r-x)=1/c+x-x^2\le1/c+1/4<1.
$$

If $a=a_*$, either $t=w\ell/M$ or $t=\ell/M$ gives $ta\ge F/M>1$. The remaining possibilities are $t=\ell^3F^n/M^2$ with $n\in\{0,1\}$. Here $t$ is strictly decreasing, and $ta=\ell^2F^{n+1}/(wM^2)$ decreases at a rate greater than $2ta/\ell$, since $F^{n+1}/M^2$ is nonincreasing. If $b=w\ell/M$, then $b'\le\ell/M<2ta/\ell$. Otherwise $b$ itself is strictly decreasing. Again there is at most one root. $\square$
