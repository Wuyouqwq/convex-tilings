# Two conditional extensions of the fair tiling construction

This supplement to [Fair quadrilateral tilings](Fair-quadrilaterals.md) specifies two finite calculations and proves their implications. The calculations are hypotheses here. The unrestricted assertion that every $R=P^2/A>16$ occurs depends on both. Neither construction imposes vertex-to-vertex matching.

## 1. Near the square

Fix $0<x\le1/4$ and put

$$
t=\tfrac12-\frac{x}{1-x^2},\qquad r=\frac{1+x^2}{2(1-x^2)}.
$$

Make a trapezoid of area one with bottom vertices $(-1/(2h)-p/2,-h/2),(1/(2h)-q/2,-h/2)$ and top vertices $(1/(2h)+q/2,h/2),(-1/(2h)+p/2,h/2)$ in that order. Label these $V_i$ cyclically. Set $E_i=V_{i+1}-V_i$, $X_i=V_i+t_iE_i$, $U_i=\det(E_i,M-V_i)$, $L_i=|E_i|$, $Z_i=|X_i-M|$. Use children $(V_i,X_i,M,X_{i-1})$. Impose

$$
\begin{aligned}
t_iU_i+(1-t_{i-1})U_{i-1}&=1/2 &&(i=0,1,2),\\
t_iL_i+(1-t_{i-1})L_{i-1}+Z_i+Z_{i-1}&=1+2r &&(0\le i\le3).
\end{aligned}
$$

These equations give area $1/4$ and $R=16/(1-x^2)^2$. At $p=q=0$ take $h=1,t_i=t,M=0$. Strict convexity persists locally.

### Finite hypothesis for the trapezoid

For the seven residuals in displayed order and variables $(h,t_0,t_1,t_2,t_3,M_x,M_y)$ require the determinant $64x^4/(1-x^2)^3$. The implicit branch $h=H(p,q)$ is symmetric by a half-turn. Require its expansion

$$
\frac{1-H}{a}=p^2+q^2-2\lambda pq+b(p+q)(p-q)^2+
c(p^4+q^4)+d(p^3q+pq^3)+ep^2q^2+O_5
$$

to satisfy $a>0$, $1/2<\lambda<1$ and

$$
Z=-b^2\lambda(\lambda-1)(2\lambda-1)+(1+2\lambda^2)(\lambda c+d)+3\lambda e/2<0.
$$

Also require the two first-order short-side expansions below. Here $O_k$ has total order at least $k$. These tests can all be posed over $\mathbb Q(x)$. For $(p,q)=u(1,0),u(1,1),u(1,-1)$ determine the solution through degree four. At degree $j$ set the unknown coefficient temporarily to zero, take minus the residual coefficient of $u^j$ and solve with the base Jacobian. Evaluate square roots by squaring their series and using the positive constant term. If $h_{ij}[k]=[u^k]\bigl(1-H(iu,ju)\bigr)$, the required coefficients are

$$
\begin{aligned}
a&=h_{10}[2],&\lambda&=1-h_{11}[2]/(2a),\\
b&=h_{10}[3]/a,& c&=h_{10}[4]/a,\\
d&=(h_{11}[4]-h_{1,-1}[4])/(4a),&
e&=(h_{11}[4]+h_{1,-1}[4])/(2a)-2c.
\end{aligned}
$$

Check vanishing linear terms and $h_{11}[3]=0$. Symmetry then fixes all coefficients. To certify signs of reduced numerator and denominator polynomials $f$, separate powers of $x$, orient their signs and test positivity of the coefficients of $(4+4u)^{\deg f}f(u/(4+4u))$, including the leading coefficient for the endpoint.

### Why the finite hypothesis suffices

On a sufficiently small superlevel disk $D=\{H>1-\eta\}$ strict concavity gives nested oval level curves. At fixed $q$ exchange the two horizontal intersections $p,z$ of the level curve, fixing a tangency, then swap the coordinates. The resulting map $T(p,q)=(q,z)$ preserves $H$. The divided difference $(H(p,q)-H(z,q))/(-a(p-z))$ has linear part $p+z-2\lambda q$, so the map is analytic through tangencies by the implicit function theorem. It is a composition of involutions, an orientation-preserving diffeomorphism with derivative at zero having rows $(0,1),(-1,2\lambda)$.

No positive power of $T$ is identically the identity. Otherwise $\theta=\arccos\lambda\in(0,\pi/3)$ satisfies $m\theta\in2\pi\mathbb Z$ for some common period $m$. Put $p=y_{j-1},q=y_j,z=y_{j+1}$ and $(Ly)_j=p+z-2\lambda q$. The quadratic and cubic terms of the divided difference are

$$
\begin{aligned}
&b[p^2+pz+z^2-(p+z)q-q^2],\\
&c[p^3+p^2z+pz^2+z^3]+d[q(p^2+pz+z^2)+q^3]+eq^2(p+z).
\end{aligned}
$$

Start at indices zero and one with $y_j=\varepsilon C_j+\varepsilon^2Y_j$, $C_j=\cos(j\theta)$ and $Y_j=b(\lambda-\cos(2j\theta))/2$. These solve the first two orders since $LC=0$ and $(LY)_j=-b[1-\lambda^2+(4\lambda^2-2\lambda-2)C_j^2]$. The third-order coefficient $W$ must be periodic. Substitution, using $C_{j-1}C_{j+1}=C_j^2-1+\lambda^2$, gives $LW+ZC+\text{constant}\cdot\cos(3j\theta)=0$. The cross term of the quadratic contributes $-b^2\lambda(\lambda-1)(2\lambda-1)$ to the fundamental frequency, and the three cubic terms give the remaining summands of $Z$. Take the inner product with $C$ over a period. Self-adjointness of $L$ and orthogonality of the two frequencies give $Z=0$, a contradiction.

At the base the side order is $t,r,r,1-t$ with $t<r<1-t$. The unique shortest and longest sides identify their common vertex even after reflection. Record its angle and the short side. For children zero and three the records are respectively

$$
\begin{aligned}
F&=(\pi/2-\arctan(p/H),\ t+U(p-q)/2+O_2),\\
G&=(\pi/2+\arctan(p/H),\ t-V(p-q)/2+O_2),
\end{aligned}
$$

where $U=(r+1/2-t)/(2r)>V=1/(4r)>0$. Both records are locally injective. A half-turn gives the other two by composition with $S(p,q)=(q,p)$. In a strip all records therefore have form $F$ or $G$ composed with $S^\sigma T^j$, $\sigma=0,1$, $j\in\mathbb Z$. Two records of the same type cannot agree identically at distinct positions, by injectivity, orientation and the absence of a common period. A cross-type identity would give $F=G\circ B$ for an $H$-preserving diffeomorphism fixing zero. At $(0,q)$ the angle forces $B(0,q)=(0,q')$. Height gives $|q'/q|\to1$ while the side gives $q'/q\to-U/V$, impossible.

Each forbidden pair thus defines a closed analytic set with empty interior. Baire's theorem avoids them all, and each earlier fixed record excludes at most one initial condition per new position by injectivity. For the orbit $(p_j,p_{j+1})=T^j(p_0,p_1)$ of height $h$, join $(j/h-p_j/2,0)$ to $(j/h+p_j/2,h)$. The segments remain ordered at every height, and successive ones enclose the prescribed trapezoids. Stack such strips in both directions avoiding prior records. Heights are uniformly bounded below. This proves the conditional range $16<R\le4096/225$.

## 2. Large ratios

Use the triangle notation and reverse derivatives of the [main argument](Fair-quadrilaterals.md). For $0<h\le61/250$ take parent vertices $(0,0),(1,0),(1/2,h)$, put $l=\sqrt{1/4+h^2}$ and $M=(m,hg)$. For variables $x=(t,m,g)$ set

$$
a=1-m-g/2,\quad b=m-g/2,\qquad
u=\frac{1/3-(1-t)g}{a},\quad v=\frac{1/3-tg}{b}.
$$

The parameters $(t_i)=(t,u,1-v)$ give area coordinates $(g,a,b)$. The change is locally invertible for positive area coordinates by the linear area equations. Write $A_0,B_0,C_0$ for the distances from $M$ to $(t,0),(1-u/2,hu),(v/2,hv)$. With $p=57/50$ let

$$
F=\begin{pmatrix}
t+A_0+C_0+vl-p\\
1-t+A_0+B_0+ul-p\\
(2-u-v)l+B_0+C_0-p
\end{pmatrix}.
$$

**Finite hypothesis for the triangle.** Divide $[0,61/250]$ into 1,024 equal closed subintervals $J$. For each require a center $c$ and matrix $Y$ with $B=c+[-\rho,\rho]^3$, $\rho=10^{-3}$, satisfying the following interval bounds over $B\times J$. All comparisons must use outward enclosures. With $|I|_{\max}$ the largest endpoint magnitude, require for every row

$$
\frac{|(YF(c,J))_i|_{\max}}{\rho}+
\sum_j|(I-Y\partial_x F(B,J))_{ij}|_{\max}<1.
$$

Require also the following geometric conditions throughout each box.

- The split fractions and area coordinates are strictly between zero and one. With height normalized to one, $M$ lies strictly to the left of each directed side of $X_0X_1X_2$.
- $t>1/2$, $2/5<1-t<1/2$, and every other child side is shorter than $2/5$. Further $vl>A_0$, $ul>A_0$, $C_0<(1-v)l<B_0$ and $C_0<(1-u)l$.
- Equation (2) of the main argument gives $D_0>0,D_1<0,D_2<0$.

For any fixed positive height the map $x\mapsto x-YF(x,h)$ then sends $B$ into itself and contracts in the maximum norm. Its fixed point solves $F=0$ because $Y\partial_xF$ is invertible by the same norm bound. The side tests separate the children by their maxima. The first two have unique longest sides with unequal neighbors and the third a unique shortest side with unequal neighbors. Thus the extension tests all hold. The resulting ratio is $6(57/50)^2/h\ge9747/305$, overlapping the analytic interval. Height zero is used only as a limit in the enclosure.

Together these two conditional ranges and the analytic interval cover $R>16$. No conclusion about vertex-to-vertex fair quadrilateral tilings follows.
