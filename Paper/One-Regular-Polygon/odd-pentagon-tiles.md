# Two inward arms of a pentagon

[Odd orders](odd-orders.md) · [Previous. Signed lengths](odd-lengths.md) · [Next. Large orders](odd-large.md)

## 4. The eighteen pentagonal orders

We retain the hypotheses of [§2](odd-lengths.md), including odd integral scale sum and unit polygon side. All surviving pentagons have cyclic angles

$$
 (A,B,C,D,E),\qquad B=90^\circ,\quad C=180^\circ-A,\quad D+E=270^\circ.
$$

In degree notation put $z=\exp(iC)$ and $\eta=\exp(i(90^\circ-D))$, using the indicated angles in the exponential. Factor $z=\phi\omega$ with $\phi\in\mu_4$ and $\omega\in\mu_n$. The table calls $\eta$ outside if it lies in $\mu_{8n}\setminus\mu_{4n}$. Otherwise write $\eta=\beta\tau$ with $\beta\in\mu_4,\tau\in\mu_n$. Interchanging $D,E$ gives both orders for every pair in the table.

| $n$ | $A$ | Unordered pair $D,E$ | $\phi$ | Order of $\omega$ | $\eta$ |
|---:|---:|---|---:|---:|---|
| 5 | 18 | 99, 171 | $i$ | 5 | outside |
| 5 | 36 | 108, 162 | $1$ | 5 | inside |
| 5 | 54 | 117, 153 | $-i$ | 5 | outside |
| 5 | 72 | 126, 144 | $-1$ | 5 | inside |
| 7 | $270/7$ | $765/7,1125/7$ | $i$ | 7 | outside |
| 7 | $540/7$ | $810/7,1080/7$ or $900/7,990/7$ | $1$ | 7 | inside |
| 9 | 60 | 110, 160 | $1$ | 3 | $\tau$ of order 9 |
| 9 | 70 | 120, 150 | $-i$ | 9 | $\tau$ of order 3 |

The elementary angle sums and root orders in this section can be checked by hand after [§1](odd-orders.md). [arms.py](../../Code/Regular-Polygon/arms.py) checks them again, retaining the distinction between a tile angle and a regular polygon angle of equal size.

### 4.1. A rational ratio forced by the frame

Write $t,u,v,T,s$ for the prototile lengths of $EA,AB,BC,CD,DE$, respectively. A frame corner occupied by a single $B$ sends one edge $BC$ along a frame side. Its $C$ end is obtuse and must be at a half turn, where only $A$ can complete it by the table. Except when $A=18^\circ$, all frame corners are occupied by one $B$. Of the last two positions $D,E$, only the $108^\circ$ position when $A=36^\circ$ can enter a half turn.

For the two exceptions $A=18^\circ,36^\circ$, measure angles in units of $9^\circ,18^\circ$, respectively, and score each by its least absolute residue modulo five. The five scores on a tile are $2,0,-2,1,-1$ in some order. The total from the regular polygon is respectively ten or five. At each vertex the score is divisible by five. Each negatively scored angle is at least $144^\circ$, so at most two can occur, and the score is at least $-4$. It must be nonnegative.

When $A=18^\circ$ a split frame corner needs five copies of $18^\circ$ and costs ten. At least three corners are therefore single $B$'s. For $A=36^\circ$ any half turn containing a $108^\circ$ angle has score five, whether that angle belongs to a tile or the polygon. There is at most one such point.

At the resulting $A+C$ points on the frame the ordinary arrangement has $AB,BC$ on the frame and $AE,CD$ on the same ray into the interior. If one arm ended first, its $E$ or $D$ would have to complete a half turn at the interior of the longer arm. This is impossible except at the one exceptional $108^\circ$ point. That point can affect at most one pairing. In fact a tile's $108^\circ$ angle there has a unique incident arm of the indicated type, fixing the starting point. This also accounts for an arm used on the frame in place of $AB$ or $BC$, since its far end must then be that same exceptional point. If the $108^\circ$ belongs to the polygon, no such tile arm ends there.

There are at least three distinct $C$ arrivals, so at least one matched pair exists. If the respective tile scales at $A,C$ are $\lambda,\lambda'$, then

$$
 \lambda t=\lambda'T,\qquad r=t/T=\lambda'/\lambda\in\mathbb Q_{>0}.
$$

For $A=36^\circ,72^\circ,540^\circ/7,70^\circ$, at least three frame sides use only $AB,BC$, with just $B+B$ and $A+C$ junctions and matched arms. For $36^\circ$ omit the side affected by the possible exceptional point. For $72^\circ$ omit a side containing a polygon edge, if present. An odd regular polygon has no pair of parallel or perpendicular edges, and an isolated polygon corner here leaves only $72^\circ$, too little for two frame endpoints. In the other two cases the half-turn sums exclude the other junctions directly. Thus on each of these sides all $A$ and $C$ endpoints are paired. Every such pair contributes $\lambda(u+rv)$, so **both** frame dimensions are positive integer multiples of

$$
 L=u+rv.
$$

For $A=60^\circ$ the frame likewise uses only $AB,BC$, but $A+A+A$ is possible too.

### 4.2. Separating closure into two terms

Turn the prototile so that the five edge directions in the given order are $1,z,iz,-i,\eta$. Set

$$
 R=r-i,\qquad P=RT+\phi(u+iv).
$$

Closure is

$$
 RT(1-\omega)+P\omega+s\eta=0. \tag{5}
$$

Choose $1,i$ as positive representatives in their classes. In the outside rows the final edge occupies a class of its own. Rationality of the signed sums from §2 gives $P\in\mathbb Q(i)$ and $s\in\mathbb Q$. In the inside rows we obtain instead

$$
 G=P+\beta s\in\mathbb Q(i).
$$

For $\phi=\pm1$ each of the two classes forms a single cyclic block, so (3) of §2 gives a rational frame dimension. For $n=5,7$ and $\eta$ inside, this gives $L\in\mathbb Q$. Since

$$
 \operatorname{Re}P+r\operatorname{Im}P=\phi L,\qquad
 \operatorname{Re}\beta+r\operatorname{Im}\beta\ne0,
$$

we again have $s\in\mathbb Q$ and $P\in\mathbb Q(i)$.

For $n=5,7$ multiply (5) by $\bar R$ and add $\omega$ times the conjugate to eliminate $T$. With $B_0=\bar RP$ this reads

$$
 B_0\omega+\bar B_0+s(\bar R\eta+R\omega/\eta)=0. \tag{6}
$$

**Outside.** Let $K=\mathbb Q(i,\mu_n)$. The extension to $\mathbb Q(\mu_{8n})$ has degree two, and $\eta^2\in K$, $\eta\notin K$ since its order is divisible by eight. The parenthesis in (6) lies in $K\eta$ and must vanish separately. Thus $B_0\omega+\bar B_0=0$. Since $\omega\notin\mathbb Q(i)$, this forces $P=0$. If $\phi=-i$ then $\operatorname{Re}P=rT+v>0$. If $\phi=i$, the vanishing parenthesis gives $\eta^2/\omega=-R/\bar R$. This is a root of unity in $\mathbb Q(i)$ with positive imaginary part, hence $i$. But $\eta^2=i\omega=z$ is impossible because $\eta$ lies in the open fourth quadrant and $z$ in the upper half-plane.

**Inside.** Put $B_1=s\bar R\beta$. Then (6) becomes

$$
 B_0\omega+\bar B_0+B_1\tau+\bar B_1\omega/\tau=0.
$$

For prime $n=5,7$ the only independent relation on the $n$th roots over $\mathbb Q(i)$ is their full sum, by the extension degree $n-1$. At most four roots appear here. After combining equal powers, each coefficient must vanish. The case $\tau=1$ puts $\eta$ on a coordinate axis. When $\tau=\omega$, $B_0+B_1=0$ cancels the last two terms of (5) and leaves its first term nonzero. Otherwise if $\tau^2=\omega$ the merged coefficient is $2\operatorname{Re} B_1\ne0$ since $\beta$ is a fourth root and $r>0$. In all remaining cases $B_1$ occurs alone and is nonzero.

### 4.3. The two nonagon rows

Put $K=\mathbb Q(i,\mu_3)$. For a primitive ninth root $\rho$, the elements $1,\rho,\rho^{-1}$ are independent over $K$ since $[K(\rho):K]=3$.

**$A=60^\circ$.** At least one frame length $au+bv$ is rational, where $a,b$ are nonnegative integers not both zero. Here $G=rT+u+i(v-T)+\beta s$. Resolving $u,v$ in the rational length gives

$$
 (b-ar)T-(a\operatorname{Re}\beta+b\operatorname{Im}\beta)s\in\mathbb Q.
$$

The two coefficients cannot both vanish. In fact $b=ar$ would make both $a,b$ positive and $\beta$ is a fourth root. Thus $V=\operatorname{span}_K\{1,T,s\}$ has dimension at most two and is invariant under conjugation. By (5), $P=G-\beta s$ and $\omega\in K$ give $s\eta\in V$. Hence $s,s\eta,s/\eta$ all belong to $V$, contradicting the ninth-root independence for $\tau$.

**$A=70^\circ$.** Now $P=rT+v-i(T+u)$. In the argument for (3) let $\chi$ kill both $1$ and $T$. Since $t=rT$, the class other than that of the last edge has only one possibly nonzero step, which must therefore vanish. The projected area is still zero. Both dimensions are multiples of $L$, so $\chi(L)=0$. From the real and imaginary parts of $G=P+\beta s$ we have

$$
 \chi(L)=(\operatorname{Im}\beta-r\operatorname{Re}\beta)\chi(s).
$$

The coefficient is nonzero. This holds for every such functional, giving $s=x+yT$ with $x,y\in\mathbb Q$. Substituting in (5) gives $V_0+TU_0=0$ with

$$
 V_0=x\eta+(G-x\beta)\omega,\qquad
 U_0=R+y\eta-(R+y\beta)\omega.
$$

As $T$ is real, $V_0\bar U_0$ is real. Comparing the coefficients of $\omega,\omega^{-1}$ over $K$ gives

$$
 (G-x\beta)(\bar R+y\bar\eta)=-x\bar\eta(R+y\beta).
$$

Here $\eta\in K\setminus\mathbb Q(i)$, so the coefficient independent of $\bar\eta$ forces $G=x\beta$. Thus $P=(x-s)\beta$ is real or purely imaginary, contradicting the two nonzero components of $rT+v-i(T+u)$. This finishes Theorem 1.

**Result entries.** [D250085](../../Results/Topics/G0095.md#d250085), [T250162](../../Results/Topics/G0095.md#t250162).
