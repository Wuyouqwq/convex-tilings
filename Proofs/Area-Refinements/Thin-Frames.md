# Area gaps for thin frames and thin right triangles

Let a nondegenerate parallelogram be tiled by an odd number $N$ of similar right triangles. Allow reflections, arbitrary scales, partial edge contacts, T-junctions and multiple vertices. Let $R$ be the largest tile area divided by the smallest. Write $L$ for the longest side of the frame, $H$ for its corresponding altitude, $F=LH$ for its area and $B=L/H$. All logarithms without a base are natural.

**Theorem 1 (fixed rational leg ratio).** For coprime positive integers $a\ge b$ and leg ratio $a:b$,

$$
 R-1\gg_{a,b}\frac1N
 \max\left\{\frac1B,\frac{B}{\log^2(2N)}\right\}
 \gg_{a,b}\frac1{N\log(2N)}.
$$

In particular, $N(R-1)\to0$ requires $B\to\infty$ and $B=o(\log^2 N)$. If $a,b$ are both odd or $c=\sqrt{a^2+b^2}$ is an integer, then $R-1\gg_{a,b}1/N$ for every frame. For unequal odd legs one has $R-1>2/(abN)$, and for integral $c$ one has $R-1\gg_{a,b}(N\log(2N))^{-1/2}$. For $2:1$ one has the explicit bound

$$
 N(R-1)\ge\sin\left(\frac{\pi}{6\log_5(5N/4)}\right),
 \qquad \liminf_{N\to\infty}N\log N\,(R-1)\ge\frac{\pi\log5}{6}.
$$

**Theorem 2 (varying leg ratio).** Let $r$ be the shorter leg divided by the longer, with no rationality hypothesis. Put $h=1-Nr^2/4$. If $h>0$ and $r<10^{-3}h$, then

$$
 N(R-1)\ge10^{-6}h^2.
$$

Thus for each fixed $K<4$ there is a uniform inverse-linear bound throughout $Nr^2\le K$ for all sufficiently large $N$. Along any sequence with $N\to\infty$ and $N(R-1)\to0$ one must have $\liminf Nr^2\ge4$.

## 1. Comparing whole edges

Normalize the scales by $1\le s_i\le t=\sqrt R$, with both extremes attained. On each interior supporting line take connected chains of whole edges, cutting wherever both sides end an edge simultaneously. Do not cut through an edge at a T-junction. Each pair of opposite frame sides also forms one comparison group. Every edge occurs once. If the common actual length in a group is $\ell$, the two lengths $x,y$ obtained by replacing every scale by one belong to $[\ell/t,\ell]$. Call $x\ne y$ a mismatch.

Two groups making angle $\psi$ satisfy

$$
 \ell_1\ell_2\lvert\sin\psi\rvert\le F. \tag{1}
$$

Use either wall for a boundary group. Two nonparallel group segments cannot cross in their relative interiors, since an original edge passes through each interior point of each segment. Thus the line of one segment puts both ends of the other in a common closed half-plane. With the first segment as base and the farther endpoint as apex, twice the triangle area is at least the left side of (1). A triangle in a parallelogram has area at most half its area, as follows by maximizing successively over the vertices of the parallelogram.

For Theorem 1 put $D=a^2+b^2$, $\kappa=1-1/R$, $S=abN(R-1)/2$, $T=H\sqrt\kappa$. When $c$ is irrational, let a prime denote $c\mapsto-c$. Since $x,y\in\mathbb Z_{\ge0}+c\mathbb Z_{\ge0}$, a mismatch gives

$$
 1\le\lvert x-y\rvert\lvert x'-y'\rvert
 \le\lvert x^2-y^2\rvert\le\kappa\ell^2.
$$

For integral $c$, use $1\le\lvert x-y\rvert\le(1-1/t)\ell$. Thus in either case a mismatch making angle $\phi$ with the longest side, and two mismatches making angle $\psi$, satisfy

$$
 \lvert\sin\phi\rvert\le T,\quad \lvert\sin\psi\rvert\le\kappa F\le S,
 \quad T^2\le S/B,\quad S\ge1/(4B). \tag{2}
$$

Here $F=(ab/2)\sum_i s_i^2$, and the last inequality uses one mismatch and $\ell\le2L$. For integral $c$ one may replace $\kappa,S$ throughout by $(1-1/t)^2,abN(t-1)^2/2$.

## 2. Oddness forces independent changes of direction

For $a=b=1$, number the four unoriented axes modulo four in steps of $\pi/4$. If $n_j$ hypotenuses lie on axis $j$, its leg count is $n_{j-1}+n_{j+1}$. Either count being odd forces a mismatch by irrationality of $\sqrt2$. One or three of the $n_j$ are odd, so at least three axes have mismatches. Two are perpendicular, giving $S\ge1$ and $T^2\ge1/2$.

Now let $a>b$, $q=a+\mathrm i b$, $\eta=q/c$, $\theta=\arg\eta$. The Gaussian integers $q,\bar q$ are coprime except for one common factor $1+\mathrm i$ when both legs are odd. Indeed a common divisor divides $2$, and in the odd case $D\equiv2\pmod4$. After cancellation both are nonunits, so $\eta^2=q/\bar q$ is not a root of unity. Propagating directions across positive-length contacts gives each tile, after a common rotation, a unique phase $\mathrm i^r\eta^k$ with $r$ modulo four. The contact graph is connected by paths avoiding vertices.

At leg level $k$ sum $\mathrm i^r$ over orientation-preserving and reflected tiles separately, obtaining $A_k,B_k$. Read the prototype edges $a,\mathrm i b,-q$ counterclockwise, reversing traversal after reflection. The real and imaginary coordinates of $D_k$ below record signed lengths at unit scale along $\eta^k,\mathrm i\eta^k$.

$$
\begin{aligned}
 D_k&=U_k-cV_k,\quad U_k=qA_k-\bar qB_k,\quad V_k=A_{k-1}-B_{k+1},\\
 Z_j&=qA_j+cB_{j+1},\qquad D_k=Z_k-\eta^{-1}Z_{k-1}.
\end{aligned}
$$

Every nonzero coordinate forces a mismatch. Hats denote restoration of the actual scales. Cancellation gives $\widehat D_k=0$, then finite support gives $\widehat Z_j=0$. Let $n_j$ count the tiles in $A_j,B_{j+1}$ together. Subtracting $2\widehat Z_j/(1+t)$ gives

$$
 |Z_j|\le ce n_j,\qquad |Z'_j|\le c n_j,\qquad
 e=(t-1)/(t+1),\quad \sum n_j=N, \tag{3}
$$

with the conjugate estimate needed only for irrational $c$.

If both legs are odd and each $D_k$ has at most one nonzero coordinate, irrationality gives the same property for $U_k$. Since $1+\mathrm i$ divides $U_k$, so does $2$. Reducing $U_k/(1+\mathrm i)$ modulo $1+\mathrm i$ gives $A_k+B_k\equiv0$, contradicting oddness. Thus two perpendicular axes have mismatches. Here $\kappa F<S$ since $R>1$, proving the strict bound.

Suppose now that $D$ is odd. A zero $Z_j$ implies even $n_j$, by irrationality or, for integral $c$, reduction modulo $1+\mathrm i$. Choose a maximal consecutive run $[u,v-1]$ of nonzero $Z_j$ with odd $\sum n_j$. Retain only the corresponding batches of tiles. The recurrence leaves $D_k$ unchanged on $[u,v]$ and zero elsewhere, with $D_uD_v\ne0$ and $\sum\eta^kD_k=0$. The selected tiles need not tile a region.

Suppose all mismatch axes have representatives in an interval of width $\omega<\pi/2$. For each nonzero $D_k$ choose $r_k$ with $k\theta+r_k\pi/2$ in that interval. Write $D_k=\mathrm i^{r_k}d_k$. We claim the points $(k,r_k)$ are not collinear.

Otherwise index them by the primitive step $(d,r)$, $d>0$, filling gaps with zeros. Put $w=\mathrm i^r\eta^d$ and $P(X)=\sum_j d_{u+jd}X^j$. Closure gives $P(w)=0$. Its conjugate root $w^{-1}$ is distinct. In $E=\mathbb Z[1/D,c]$ we have $w+w^{-1}=2\operatorname{Re}(\mathrm i^rq^d)/c^d\in2E$. Monic division therefore gives

$$
 X^2-(w+w^{-1})X+1\mid P(X)\quad\text{in }E[X].
$$

For irrational $c$, write $d_k=u_k-cv_k$ with integral coefficients. Since $P(1)\in2E$ and $D$ is odd, $\sum v_k$ is even. Yet $\sum V_k\equiv1\pmod{1+\mathrm i}$ counts every selected hypotenuse once, a contradiction. For integral $c$, the recurrence gives $\sum kD_k\equiv\sum Z_j\equiv1\pmod{1+\mathrm i}$ since $\eta\equiv1$. But modulo two, $(X+1)^2$ divides $P$, so $\sum k d_k=uP(1)+dP'(1)$ is even. This proves the claim.

## 3. Bounding the gaps between levels

For consecutive nonzero terms $D_k,D_l$ put $m=l-k$. Throughout this gap $Z_{k+j}=\eta^{-j}Z_k\ne0$ for $0\le j<m$. First take irrational $c$, write $Z_k=X+cY$ with $X=qA_k,\ Y=B_{k+1}$, and set $d=\lfloor m/2\rfloor$. Then $q^d$ divides both coefficients. For $m=2d+1$ compare coefficients in $Z_{k+2d}=(\bar q/q)^d Z_k$. For $m=2d$ use

$$
 Z_{l-1}=(\bar q/q)^{d-1}(cX+DY)/q.
$$

The coefficient of $c$ is integral over the Gaussian integers and the constant coefficient is divisible by $q$. Coprimality gives the assertion. Consequently $|Z_kZ'_k|\ge D^d$. Both absolute values are constant throughout the gap, so (3) gives

$$
 mD^{d/2}\le c\sqrt e\sum_{j=k}^{l-1}n_j. \tag{4}
$$

In the first gap $Z_u=D_u$ has one nonzero coordinate under the angular restriction above. Each coefficient is a Gaussian unit times an integer, so $\bar q^d$ also divides both. The left side of (4) improves to $mD^d$.

Put $E_0=DN^2e\ge1$. The first gap $m_0$ and any gap $m$ satisfy $m_0\le1+\log_D E_0$ and $m\le1+2\log_D E_0$. By noncollinearity some step $(m,\Delta r)$ has nonzero integral determinant with the first step. Each satisfies $|m\theta+\Delta r\,\pi/2|\le\omega$. Eliminating $\theta$ gives

$$
 \pi/2\le(m_0+m)\omega,\qquad
 \omega\ge\frac{\pi}{2(2+3\log_D E_0)}. \tag{5}
$$

When $T<1/\sqrt2$ use $\omega=2\arcsin T$ and $E_0\le DN^2$. Larger $T$ already suffices. Thus (2) yields the asserted bound in $B$, and taking the geometric mean gives the second bound.

For integral $c$, put $d'=\lfloor(m-1)/2\rfloor$. The identity for $Z_{k+2d'}$ gives $q^{d'}\mid Z_k$, whence $c^{d'}\le|Z_k|\le ceN$. Again $m\ll_{a,b}\log(2N)$ and the determinant gives $\omega\gg_{a,b}1/\log(2N)$. The stronger version of (2) now gives $N(t-1)^2\gg_{a,b}\max\{1/B,B/\log^2(2N)\}$. Use $R-1\ge\max\{(t-1)^2,2(t-1)\}$.

For $2:1$, $S=N(R-1)$. If $S<\sqrt3/2$, the mismatch axes fit in width $\omega=\arcsin S$. Indeed, lift them within $\omega$ of one axis. The extreme separation is at most $2\omega<\pi-\omega$, hence at most $\omega$ by (2). The two gaps in (5) count disjoint batches. With $x=5^{\lfloor m_0/2\rfloor}$ and $y=5^{\lfloor m/2\rfloor/2}$, (4) gives $x+y\le\sqrt{E_0}$, so $xy^2\le4E_0^{3/2}/27$. Hence

$$
 m_0+m\le2+2\log_5(xy^2)<3\log_5 E_0,\qquad E_0\le5N/4.
$$

This proves the sine bound by (5). For $S\ge\sqrt3/2$ it follows directly from $N\ge3$. The limit follows by $\sin x\sim x$. $\square$

## 4. A varying thin prototile

For Theorem 2 normalize the legs to $1,r$. Write $c=\sqrt{1+r^2}$, $\theta=\arctan r$, $\eta=(1+\mathrm i r)/c$, $\delta=t-1$, $u=N(R-1)$. Suppose $u<10^{-6}h^2$.

We first lift directions to integer levels even if $\theta/\pi$ is rational. At ordinary vertices remove straight angles and count each remaining fan twice. Pair adjacent frame corners in both possible pairings. In every resulting row of angle sum $s\pi$, $s=1,2$, the combined number of right angles and angles $\pi/2-\theta$ is at most $2s$, since $\theta<\pi/10$. Summed over all rows these bounds are attained, as each tile contributes twice. Thus each row has equal counts of the two acute angles. Assign increments $+1,-1$ across the two acute angles in counterclockwise order of traversal, respectively for $\theta,\pi/2-\theta$, and zero across straight and right angles. The sum around each ordinary vertex is zero. Corner increments alternate in sign, and each exterior sector takes the negative of the interior increment. Joining successive subdivided edge midpoints around vertices gives a plane graph. Its face boundaries around vertices, tiles and the exterior all have zero sum and generate all cycles. Integration gives integer levels, constant along a through edge and equal on opposite walls. Level $j$ has axes $\eta^j,\mathrm i\eta^j$ after rotation.

Let $L_g,S_g,H_g$ be the signed counts of long legs, short legs and hypotenuses in group $g$. Put $M_g=L_g+H_g$. Then

$$
 |M_g+rS_g+(c-1)H_g|\le\delta\ell_g,\qquad |M_g|\le\ell_g.
$$

The vector $(L_g,cH_g)/\ell_g$ is the difference of two points in the unit coordinate simplex. Any two vertices of the resulting hexagon have determinant of absolute value at most one. Hence $|L_gH_f-L_fH_g|\le\ell_g\ell_f/c$. Eliminating the length errors and using (1) and $F\le RNr/2$ gives

$$
 M_gS_f\ne M_fS_g\quad\Longrightarrow\quad
 |\sin\psi|\le R\left(\frac{Nr^2}{2c(c+1)}+N\delta\right). \tag{6}
$$

Use the phase sums of Section 2 at these lifted levels. Put $X_j=A_j+B_{j+1}$, $Y_j=A_j+B_j$, $E_j=\eta A_j+B_{j+1}$. Combining the two axial sums as real and imaginary coordinates gives

$$
 M_j=X_j-X_{j-1},\qquad S_j=\mathrm iY_j,\qquad
 Y_j=A_j-A_{j-1}+X_{j-1}.
$$

Actual length cancellation gives $\widehat E_j=\eta^{-1}\widehat E_{j-1}=0$ by finite support. Consequently

$$
 \sum|E_j|\le N\delta\le u/2,\quad
 \sum|X_j|\le rN+u/2,\quad
 A_j=(1/2+\mathrm i Q)(X_j-E_j),\qquad Q=(c+1)/(2r).
$$

Partition the integers into consecutive blocks of $d=\lfloor\sqrt h/(2r)\rfloor\ge0.499\sqrt h/r$ indices. In each choose $k$ with $|X_k|\le1.1(rN+u/2)/d\le9/\sqrt h$ and $|E_k|\le6u/d$. The fractions excluded are at most $10/11$ and $1/12$. Since $|1/(1-\eta)|\le2/r$,

$$
 |A_k-(1/2+\mathrm iQ)X_k|\le25u/\sqrt h. \tag{7}
$$

Between consecutive choices $k<l$ consider levels $k<j\le l$. Groups on first and second axes have cross-class angle sine at least $\cos(2d\theta)\ge1-h/2>R(1-h+u/2)$. Thus (6) forces all cross-class determinants to vanish. Discard zero rows. We prove $X_k\equiv X_l\pmod{2\mathbb Z[\mathrm i]}$ and, when both are even,

$$
 \sum_{j=k}^{l-1}X_j\equiv(X_k-X_l)/2\pmod{2\mathbb Z[\mathrm i]}. \tag{8}
$$

If only one class remains, call its coordinate parallel, choosing either if both are empty. The perpendicular coordinate of $X_j$ is constant and the parallel coordinate of $Y_j$ vanishes. Thus the parallel component of the sum in (8) equals that of $A_k-A_l$, hence that of $(X_k-X_l)/2$ by (7). Indeed the $\mathrm i Q$ term has zero parallel component and the error is less than $1/2$, forcing equality of the integer and half-integer. This proves parity transfer and (8).

If both classes remain, all rows are proportional. If every $M_g$ vanishes then $X_j$ is constant and both claims follow. Otherwise write $S_g=-qM_g$. Choose one row in each class. The shorter group has $1\le\ell_g$ and $\ell_g^2\le RNr/(2-h)$ by (1). Its length equation gives

$$
 |q-Q|\le\frac{c-1}{2r}+\frac{c-1+\delta}{r}\ell_g
 \le0.72\sqrt r+u,
$$

using $r\ell_g/2\le\sqrt{Rr/2}$ and $\delta\ell_g/r\le Ru/(2(2-h)\ell_g)$. Set $W_j=A_j-\mathrm i qX_j$. Then $W_j-W_{j-1}=-X_{j-1}$. At $b=k,l$ we have

$$
 |W_b-X_b/2|\le\frac{25u+9(0.72\sqrt r+u)}{\sqrt h}
 \le34\cdot10^{-6}+6.48\sqrt{10^{-3}}<0.21.
$$

Thus the Gaussian integer $W_k-W_l=\sum_{j=k}^{l-1}X_j$ is within $0.42$ of $(X_k-X_l)/2$ and must equal it. This proves both claims.

Starting outside the support makes every chosen endpoint even. Summing (8) across the support gives $\sum X_j\in2\mathbb Z[\mathrm i]$ by telescoping. Yet $\sum X_j=\sum(A_j+B_j)$ is a sum of an odd number of Gaussian units, a contradiction. $\square$
