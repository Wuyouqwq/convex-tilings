# How far can the oblique edges stay from the frame axes?

[Fivefold and ninefold closure](Five-and-Nine.md) · [Other frequencies](Five-Nine-Other-Frequencies.md) · [Integer certificate](../../Code/Five-and-Nine/signs.py)

For a tiling with at least one oblique edge put

$$
 \mu=\min_{\theta\ \mathrm{oblique}}\operatorname{dist}(\theta,90^\circ\mathbb Z).
$$

Thus $\mu$ measures distance to the nearer frame direction. It does not compare different oblique lines with one another.

| Closure hypothesis | Result |
|---|---|
| Five alone | $\mu<15^\circ$, sharp with four oblique directions |
| Five and nine, at most nine oblique directions | $\mu<9^\circ$, sharp with six directions |
| Five and nine, no restriction on directions | $9^\circ\le\sup\mu\le m_*\approx9.285^\circ$, with $\mu<m_*$ for each tiling |
| Five and nine, the face condition of §5 | $\mu<9^\circ$, sharp without restricting the number of directions |

The [four-direction lemma](Five-and-Nine.md) already proves the first upper bound, since two of its angular distances have sum less than $30^\circ$. We give a common construction before considering the upper bounds specific to the two multipliers.

## 1. An interval of attainable distances

Take $1/3\le p<1$ and choose $t,b$ by the table.

| Required closure | $t$ | $b$ |
|---|---|---|
| Five | $\arctan(p)/3$ | $0$ |
| Five and nine | $\arctan(p)/5$ | $\sqrt{2(1+p^2)}\sin^2(2t)$ |

Let $x=u(t-90^\circ)$, $y=b\,u(-45^\circ)$, $z=u(-t)$, and denote their conjugates by $X,Y,Z$. In increasing angular order they read $x,y,z,Z,Y,X$. Delete letters of length zero. A power on a letter multiplies its length. A power on a parenthesized word repeats it.

For a portion in the middle of a side take the path

$$
 S=X^p\,Y\,Z\,z\,y\,x^p .
$$

For $j\equiv1\bmod4$ its half-displacement after $T_j$ is

$$
 \cos(jt)+p\sin(jt)+b\cos(45^\circ j).
$$

For the first row the first two terms equal $\sqrt{1+p^2}\cos((j-3)t)$, so $j=1,5$ give the same value. For the second row they equal $\sqrt{1+p^2}\cos((j-5)t)$, and the last term makes $j=1,5,9$ agree since $1-\cos4t=2\sin^2(2t)$. Denote the full displacement by $L>0$.

Put

$$
 h=\frac p{1-p},\qquad H=h(1+p),\qquad n=\max(2,\lceil2h^2\rceil),
 \qquad d=n-H-(n-1)p=(1-p)(n-2h^2).
$$

Then $0\le d\le1$. When the maximum forces $n=2$ above the rounded value, $d=2-2p-2p^2/(1-p)\le1$ follows from $p\ge1/3$.

For a corner take

$$
 K=(-x)^p\,X^H\,Y^{2h}\,Z^H\,z^p.
$$

To see its displacement, combine the steps of $S$ and $iS$, cancelling opposite lengths. Multiply what remains by $h$ and reorder by decreasing direction. This gives $K$, using $h(1-p)=p$. The same identity holds after each required redirection, and the displacement is $hL(1+i)$.

On the square of side $(n+2h)L$ put $n$ consecutive copies of $S$ centered on each side and a copy of $K$ around each corner, rotating through a right angle at each new side. An outer face goes forward along the frame and returns along its path in reverse. The strictly ordered oblique steps of the side and corner paths span $180^\circ-2t$ and $90^\circ+2t$ respectively. Including the frame steps gives one strict left turn through a full circle on each face. There are $4(n+1)$ such faces.

### Completing the interior for arbitrary real $p$

The last step of the last $S$ cancels the first step of $K$, and the last step of $K$ cancels the first of the rotated $S$. Cut the remaining walk at the midpoint of each $Y^{2h}$ in a corner, or at its position if that step is absent. A quarter of the remaining boundary is

$$
 W=y^h\,x^H\,(Y\,Z\,z\,y\,x^p\,X^p)^{n-1}
       Y\,Z\,z\,y\,X^H\,Y^h .
$$

As in the [six-chain construction](Five-Nine-Constructions.md), adjacent steps in increasing angular order may exchange places at the cost of one parallelogram. All directions in this word lie in a span less than $180^\circ$. We allow subdivision before an exchange.

Reserve the initial length $d$ of the first $z$ and the final length $d$ of the last $Z$. They occur in this order because $n\ge2$. Let $P$ list the remaining positive-angle steps and $N$ the remaining negative-angle steps, each in its original order. We may transform $W$ into

$$
 P\,z^d\,Z^d\,N .
$$

Indeed a negative-angle step can always let a positive-angle step move past it to the left. The reserved $z$ need pass only $x,y$ among earlier negative steps, and the reserved $Z$ need let only $X,Y$ among later positive steps move to its left. Each such interchange is allowed. Moving successive terms of the desired order into place proves the assertion.

Reversal and conjugation preserve the original word and the reservation rule. Hence $P$ is the reversed conjugate of $N$. Let $\tau$ exchange the letters $x,z$ and preserve $y$ and all length factors. Since $iX=-z$, $iY=-y$, $iZ=-x$, the word $\tau(N)$ cancels precisely against the next quarter's $iP$.

To realize $\tau$, compare cumulative lengths of $x$ and $z$ in each prefix of $N$. At the end of the unreserved part of the $j$th original $z$ the excess of $x$ over $z$ is

$$
 H+(j-1)p-(j-d)=(n-j)(1-p)\ge0 .
$$

These are the only positions where the excess needs testing, and it ends at zero. Merge the finite lists of cumulative breakpoints for the two letters, subdividing both lists at the combined breakpoints. Corresponding pieces now form pairs of equal length with the $x$ piece earlier than the $z$ piece.

For each pair move that $x$ right past the intervening steps and past its $z$, then bring the $z$ left to the old position of the $x$. The intervening order is restored. This is allowed since $x$ is the smallest angle and $z$ the largest in $N$, and exchanging parallel steps has no geometric effect. All pairs can thus be exchanged in finitely many moves, even when their lengths are incommensurable.

The four junctions now cancel. When $d=0$ nothing remains. When $d>0$ the word $z^dZ^d$ and its three rotations bound a centrally symmetric convex octagon. All added pieces are centrally symmetric. Oriented boundary cancellation and winding numbers give a genuine tiling.

### The attained range

For five alone the oblique axes are $\pm t,90^\circ\pm t$. As $p$ increases to one, $\mu=t$ tends to $15^\circ$. At $p=1/2$ one has $5t<45^\circ$, and the cyclic order and antipodes are preserved, so the fivefold image is still convex. For $p=2/3$ one has $5t>45^\circ$ and the first two steps of the side path reverse their angular order relative to the middle two.

For both multipliers add $45^\circ,135^\circ$. Thus six directions attain every distance

$$
 \frac15\arctan(1/3)\le\mu<9^\circ .
$$

For a sequence approaching the upper endpoint it suffices to take $p=j/(j+1)$ for integers $j\ge1$. Then $n=2j^2$, $d=0$, so there is no reservation step. The outer faces begin on the frame with their oblique steps in a half-turn. This observation will give sharpness in §5.

## 2. At least ten directions are needed at nine degrees

Suppose now that $C_5=C_9=0$ on each piece and $\mu\ge9^\circ$. The four extreme directions forced by (2) of the main paper lie in

$$
 [9^\circ,21^\circ),\quad(69^\circ,81^\circ],\quad
 [99^\circ,111^\circ),\quad(159^\circ,171^\circ].
$$

For $27^\circ\le r\le45^\circ$ compare the scalar projection and coordinate

$$
 f_r(\theta)=\sin2\theta\,\sin5(\theta-9^\circ)\sin2(r-\theta),
 \qquad g(\theta)=\sin(153^\circ-\theta).
$$

The product-to-sum formula shows that $f_r$ is a projection of $\mathcal D$ in (1) of the main paper. On the allowed ranges $[9^\circ,81^\circ]\cup[99^\circ,171^\circ]$ the signs disagree exactly on

$$
 (r,45^\circ)\quad\text{and}\quad (117^\circ,90^\circ+r).
$$

Where $g=0$ we also have $f_r=0$, and on the third extreme interval $f_r>0$. The height test therefore requires at least one of these open intervals to contain a direction.

Let $X$ consist of the directions in $(27^\circ,45^\circ)$ and $Y$ of those in $(117^\circ,135^\circ)$ after subtracting $90^\circ$. Taking $r=27^\circ,45^\circ$ shows that both sets are nonempty. Taking $r=\max X$ gives $\min Y<\max X$. A quarter-turn interchanges the sets and gives $\min X<\max Y$. Thus the two original intervals together contain at least three directions. Reflecting across a diagonal gives three more in $(45^\circ,63^\circ)$ and $(135^\circ,153^\circ)$. None of these is an extreme direction. This proves the ten-direction bound.

Together with §1 this makes $9^\circ$ the unattained supremum when at most nine oblique directions are permitted.

## 3. An upper bound without counting directions

Let $u_*$ be the positive solution of $2u(1+u)^2=1$ and put

$$
 \beta_*=\tfrac12\arccos\!\left(-\frac{1+2u_*}{2}\right),\qquad
 m_*=(90^\circ-\beta_*)/2 .
$$

We prove $\mu<m_*$. For $x=2\cos2t$ we have

$$
 f(t)=\sin t\,(x-u_*)^2(x+1+2u_*)
 =\sin7t+\bigl(1+u_*^2(1+2u_*)\bigr)\sin3t .
$$

Expand using $\sin7t/\sin t=x^3+x^2-2x-1$, $\sin3t/\sin t=x+1$ and the equation for $u_*$. Thus

$$
 F(\theta)=\sin2\theta\,f(\theta-90^\circ-m_*)
$$

is a real projection of $\mathcal D(\theta)$.

If $\mu\ge m_*$ then in the first quadrant $t$ ranges from $-90^\circ$ to $-2m_*$. The factor $x+1+2u_*$ changes sign at $-\beta_*$. Hence $F$ is nonnegative up to $\theta=3m_*$ and nonpositive thereafter. In the second quadrant $0\le t\le\beta_*$ and $F\le0$. The comparing coordinate has increment $\sin(3m_*-\theta)$ on a unit step and vanishes only where the projection vanishes in the allowed range.

The bounds $1/4<u_*<1/3$ give $7.5^\circ<m_*<11.25^\circ$ by comparison with $\cos150^\circ,\cos135^\circ$. The first extreme direction of (2) in the main paper satisfies $\alpha<30^\circ-m_*<3m_*$. There $t<-\beta_*$ and $F(\alpha)>0$. This contradicts the height test and proves the strict upper bound.

## 4. A limitation of a single scalar projection

The following ten lines have distance to the nearest axis greater than $9^\circ$. Nevertheless no nonzero real projection of $\mathcal D$ makes all its strictly positive directions on these lines lie in an open semicircle. This is a statement about directions alone.

In increasing angular order, take vectors indexed from zero

$$
 (25,4),(4,3),(3,4),(4,25),(-4,25),
 (-3,5),(-5,6),(-6,5),(-5,3),(-25,4).
$$

The smallest distance is $\arctan(4/25)>9^\circ$, since $609/641<\cos18^\circ$. For $z=a+ib$ the column $\mathcal D(\arg z)$ is a positive multiple of the integer vector

$$
 V=\operatorname{sgn}(a)
  \bigl(\lvert z\rvert^4\Re z^3,\lvert z\rvert^4\Im z^3,\Re z^7,\Im z^7\bigr)^{\mathsf T}.
$$

From each listed set of five columns, delete column $j$ in turn, starting at zero, and multiply the remaining determinant by $(-1)^j$. Here are the signs and the choices of $k$ for which reversing the first $k$ of the original ten lines makes all five coefficients have the same sign.

| Column indices | Signed minors | $k$ |
|---|---|---|
| $0,1,2,3,5$ | $+,+,+,+,+$ | $0,6,7,8,9$ |
| $0,1,2,3,8$ | $-,-,-,-,+$ | $4,5,6,7,8$ |
| $0,1,4,6,9$ | $+,+,-,-,-$ | $2,3,4$ |
| $2,3,4,7,9$ | $-,-,-,-,-$ | $0,1,2$ |

The [integer calculation](../../Code/Five-and-Nine/signs.py) checks these minors and their dependence relations. If a projection worked, perturb the semicircle endpoints slightly to avoid all the given rays while keeping every strict positive ray inside. The chosen orientations then reverse a prefix of the ordered list, up to a simultaneous reversal. Each prefix is covered by a row above. Its five columns span four-space and admit a dependence with all coefficients positive. A functional nonnegative on them must vanish on all five, hence be zero. This proves the assertion. There is no prescribed side order, length list or matching here, so this certificate gives no tiling with $\mu>9^\circ$.

## 5. A sharp nine-degree bound using the order on each face

**Theorem.** Assume every tile is centrally symmetric or admits a starting vertex of zero potential from which its oblique directed sides, read counterclockwise, have increasing arguments in an interval of length at most $180^\circ$. Then any oblique edge implies $\mu<9^\circ$.

A zero vertex here means zero for the two-coordinate potential (1) of the main paper, normalized on the frame. Repetitions due to subdivisions are allowed. The examples in §1 show sharpness.

### Two columns on a directed step

Suppose $\mu\ge9^\circ$. Multiply the two complex coordinates of the potential by $u(-3\pi/4),u(-7\pi/4)$ respectively, then apply

$$
 (z,w)\longmapsto\left((z+w)/2,(w-z)/(2i)\right).
$$

Call the transformed potential $P$ and interpolate it linearly on each step. Its zeros are unchanged. Write the direction of each oblique step uniquely as $45^\circ+t+k\cdot90^\circ$ with $\lvert t\rvert\le36^\circ$, $k$ modulo four. For $x_t=\tan2t$ put

$$
 d_t=e^{5it}(1,x_t),\qquad h_t=i\bigl(x_t(1+e^{-5it}),1\bigr).
$$

Multiply both columns by $i^k\ell\cos^2(2t)$ to get $d(s),h(s)$. Direct substitution gives $d(s)=\Delta_sP$. On frame-parallel steps take both columns zero. Both change sign under reversal.

### A nonnegative alternating expression

With $*$ denoting conjugate transpose define

$$
 K(s,s')=\Im\bigl(d(s)^*h(s')+h(s)^*d(s')\bigr).
$$

It is alternating. For two oblique steps in increasing direction order within a half-turn, $K\ge0$. For distinct directions in the same open quadrant it is strictly positive.

To prove this, two quadrants apart one can reverse the second step and exchange the two steps. This preserves $K$ and reduces to a common quadrant. Discarding positive factors, put $B=d_t^*h_u+h_t^*d_u$. For adjacent quadrants the expression is

$$
 \Im(iB)=4(x_t+x_u)\cos(5t/2)\cos(5u/2)\sin(5(t+u)/2)\ge0 .
$$

Indeed $x_t+x_u$ has the sign of $t+u$, and the sine has that sign or is zero. In one quadrant, equality of the angles gives zero. For $t<u$ put $a=\lvert t+u\rvert$, $b=u-t$, so $a+b\le72^\circ$. Expanding gives

$$
 \begin{aligned}
 \Im B&=(x_t+x_u)(\cos5t-\cos5u)+(x_u-x_t)\cos5(t+u),\\
 \cos2t\cos2u\,\Im B
 &=2\sin2a\,\sin(5a/2)\sin(5b/2)+\sin2b\cos5a.
 \end{aligned}
$$

For $\cos5a\ge0$ the last expression is strictly positive. If the cosine vanishes, $a=18^\circ$ or $54^\circ$ and the first term is positive. Otherwise, when $\cos5a<0$, we have $18^\circ<a<54^\circ$ and $\sin2a>1/2$. Also

$$
 \sin(5b/2)\ge\sin2b\,\sin(5a/2).
$$

For $b\le36^\circ$ use $\sin(5b/2)\ge\sin2b$. For $b>36^\circ$ use $5a/2\le180^\circ-5b/2<90^\circ$. Dividing the expression by $\sin2b>0$ now gives at least

$$
 \sin2a(1-\cos5a)+\cos5a>0 .
$$

This proves the claim.

### Summing over the tiling

Begin a face at $v$, write $m_s$ for the midpoint of step $s$, and order the steps by traversal. Then

$$
 \sum_{s<s'}K(s,s')=2\sum_s\Im\bigl(h(s)^*(P(v)-P(m_s))\bigr). \tag{4}
$$

In fact the sum of the increments after $s$ minus the sum before $s$ is $2(P(v)-P(m_s))$. Expanding the left side and grouping the terms with $h(s)$ gives (4).

For a centrally symmetric face subdivide the two halves symmetrically. The two half-lists are negatives of each other, so the cross sum is zero by alternation and the total is twice the first half's contribution. Thus the left side is nonnegative on every face. It is positive if that face has two distinct oblique axes in the same pair of opposite quadrants. For opposite quadrants use the reversal and exchange at the start of the calculation.

The term with $P(v)$ vanishes by the choice of vertex or by central symmetry. Midpoint contributions are additive under straight subdivision, since $P$ varies linearly and $h$ scales with length. They cancel in opposite pairs on interior steps and vanish on the frame. Thus all the nonnegative sums are zero. Each face contains at most two oblique axes, at most one from each pair of opposite quadrants. The columns (1) for distinct oblique axes are real-linearly independent. Closure forces each oblique side to have an opposite parallel side of equal length.

Choose one oblique axis and an outermost side parallel to it, measured in a fixed normal direction. Across an open part of that side the neighboring tile on the outward side would have a still farther parallel side. This is impossible in a finite tiling. $\square$

### A weaker hypothesis with a common potential value

Write $H_T=\sum_{s\in\partial T}h(s)$. It suffices that a common vector $c$ exist such that each face with $H_T\ne0$ has a starting vertex $v_T$ satisfying the half-turn order and

$$
 \Im\bigl(H_T^*(P(v_T)-c)\bigr)\le0 .
$$

There is no condition on faces with $H_T=0$. Indeed $\sum_T H_T=0$, so subtracting $c$ does not change the global sum of the starting terms. It makes that sum nonpositive.

For $H_T=0$ the left side of (4) is independent of the starting vertex. Split the circular order of all steps at a diameter parallel to none of them. Read first one open semicircle and then the other, and average this reading with the reverse order of the two groups, preserving order within each. Alternation cancels the cross terms and leaves the nonnegative internal sums. Any chosen pair of nonparallel edges can be put in the same open semicircle by a suitable choice of diameter. This retains precisely the strict positivity needed above.

The unrestricted supremum remains between $9^\circ$ and $m_*$. To reach $9^\circ$ a tiling would need at least ten directions and would have to violate this common-potential condition.

[Back to the main theorem](Five-and-Nine.md)
