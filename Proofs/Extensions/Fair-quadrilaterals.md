# Fair quadrilateral tilings of the plane

A fair tiling has common positive area $A$, common perimeter $P$ and no two congruent tiles, even after reflection. Set $R=P^2/A$. All quadrilaterals here are strictly convex. T-junctions are allowed.

**Analytic result.** There is a fair tiling for every

$$
8+16/\sqrt3<R<4\sqrt3(1+2/\sqrt3)^2.
$$

The left endpoint is a strict obstruction to any method that groups the tiles into triangles of three tiles apiece. For unrestricted tilings the elementary necessary inequality is $R>16$. The [two supplementary constructions](Fair-ratio-conditions.md) would cover the remaining ratios subject to the explicit finite checks there.

For the elementary inequality, bound the areas of the two triangles in each diagonal dissection using $\sin\theta\le1$. Adding the bounds gives $4A\le(a+c)(b+d)\le P^2/4$ for successive side lengths $a,b,c,d$. Equality requires four right angles and equal opposite-pair sums, hence a square.

## 1. When a triangle subdivision suffices

Label a counterclockwise triangle $V_0,V_1,V_2$ cyclically. Choose $X_i=V_i+t_i(V_{i+1}-V_i)$ with $0<t_i<1$, and $M$ strictly inside the counterclockwise triangle of the $X_i$. The quadrilaterals $Q_i=(V_i,X_i,M,X_{i-1})$ then have strictly positive turns and partition the triangle. Write $\ell_i=|V_{i+1}-V_i|$, $r_i=|X_i-M|$, and $U_i=[MV_iV_{i+1}]/[V_0V_1V_2]$ for area ratios. Equal areas and the perimeters are given by

$$
t_iU_i+(1-t_{i-1})U_{i-1}=1/3,\qquad
P_i=t_i\ell_i+(1-t_{i-1})\ell_{i-1}+r_i+r_{i-1}. \tag{1}
$$

The first system has determinant $\prod t_i+\prod(1-t_i)>0$ and implies $\sum U_i=1$, thus determining $M$.

A subdivision with equal perimeters extends to a fair plane tiling containing that subdivision provided the following tests hold.

1. The three children are pairwise noncongruent and have no nonidentity self-isometry.
2. After eliminating $M$ in (1), the Jacobian of $(P_i)$ in $(t_i)$ is nonsingular.
3. Each reverse derivative $D_i$ defined below is nonzero.

The second test and the implicit function theorem continue the subdivision to nearby labeled triangles of the same area. The first ensures that a congruence between nearby children has the same index and respects all labels. Otherwise a subsequence with a fixed offending vertex permutation would contradict the test in the limit.

For the third test fix the labeled $Q_i$, put $V_i=0$, $j=i+1$, $k=i-1$. With fixed parent area the other vertices can move only to $\lambda V_j,\lambda^{-1}V_k$. The remaining parameter $s=t_j$ satisfies

$$
s(\lambda)=\frac{1/3-(\lambda-t_i)U_i}{1-\lambda U_i-\lambda^{-1}U_k},
\quad \dot s=-\frac{(1-s)U_i+sU_k}{U_j},
\quad \dot X_j=(1-s-\dot s)V_j+(\dot s-s)V_k,
$$

where the dots denote differentiation at one. With $a=\ell_i,b=\ell_k,d=\ell_j$ this gives

$$
D_i=\dot P_j=a+\dot s\,d+s(a^2-b^2)/d+
\frac{(X_j-M)\cdot\dot X_j}{r_j}. \tag{2}
$$

Indeed $X_i$ and $M$ stay fixed. The first term comes from $X_iV_j$ and the derivative of the opposite parent edge length is $(a^2-b^2)/d$. A nonzero derivative gives local uniqueness of the completion, also for nearby input quadrilaterals. The fixed-area constraint determines the second ray length from the first, so this is the one-variable implicit function theorem. Thus congruent children would force congruent **labeled** parent triangles.

## 2. A strip of distinct labeled triangles

We need a plane tiling by equal-area labeled triangles in any prescribed shape neighborhood of a labeled triangle $T$, including $T$ itself once. We use the [double strip of Frettlöh and Richter](https://arxiv.org/pdf/2004.01034#page=3), with a normalization fixing one triangle.

Start from the reference triangle $(-1,0),(1,0),(0,1)$. In the strip $\mathbb R\times[-1,1]$ write $Z_i=(x_i,y_i)$ and $W_i^\pm=(a_i,1),(b_i,-1)$ respectively. For small $s>0$ start at $x_0=0,y_0=s,a_1=1/(1-s),b_1=1/(1+s)$. For $i\ge1$ take

$$
\begin{aligned}
H_i&=a_i+b_i-4i+3,\\
x_i&=x_{i-1}+2-(a_i-b_i)y_{i-1}/H_i,\\
y_i&=(1-2/H_i)y_{i-1},\\
a_{i+1}&=a_i+2/(1-y_i),\quad b_{i+1}=b_i+2/(1+y_i).
\end{aligned}
$$

Reflect by $x_{-i}=-x_i,y_{-i}=y_i,a_{1-i}=-a_i,b_{1-i}=-b_i$. The triangles of type $B_i^\sigma$ have base $W_i^\sigma W_{i+1}^\sigma$ and apex $Z_i$, and those of type $C_i^\sigma$ have base $Z_{i-1}Z_i$ and apex $W_i^\sigma$, $\sigma=\pm1$. Order each base to make the triangle counterclockwise.

Here are details of uniform control. Put $u_i=H_i-1$. Then $u_1=2s^2/(1-s^2)$ and $u_{i+1}-u_i=4y_i^2/(1-y_i^2)$. While $u_i\le1$ we have $|y_i|\le|y_{i-1}|$ and

$$
y_{i-1}^2-y_i^2=\frac{4u_i}{(1+u_i)^2}y_{i-1}^2\ge u_i y_i^2.
$$

For $s$ small each increment is at most $5y_i^2$. Summing the differences of $u_i^2$ therefore gives $u_{j+1}^2\le u_1^2+10s^2+5s^2u_{j+1}$. This precludes a first crossing of one and proves $u_i=O(s)$ uniformly. The increments of $a_i-b_i$ are $4y_i/(1-y_i^2)$, alternating with decreasing absolute value, so $a_i-b_i=O(s)$ uniformly. Induction in the recurrence gives

$$
a_i+b_i-2x_{i-1}=2H_i-(a_i-b_i)y_{i-1}.
$$

Consequently $a_i,b_i=2i-1+O(s)$ and $x_i=2i+O(s)$ uniformly. All vertices are uniformly close to the original grid. The straight triangles tile the strip since consecutive upper and lower vertices interlace the middle vertices in horizontal projection and all triangles retain orientation. Type $B$ has area one by its base length. For type $C$ substitute the last identity into the determinant of the base vector and the vector to $W_i^\sigma$, obtaining absolute determinant two.

Let the actual linear maps from the reference triangle be $\widetilde B,\widetilde C$. Compare shapes using $B_i^\sigma=-\sigma\widetilde B_i^\sigma$, $C_i^\sigma=\sigma\widetilde C_i^\sigma$, which merely removes half-turns. These matrices tend uniformly to $I$. At any fixed index put $q_i=(-1)^i$. The recurrence gives $x_i=2i-2is^2+O(s^3)$, $y_i=q_i s+O(s^3)$ and $a_i,b_i=2i-1\mp q_i s+(2i-1)s^2+O(s^3)$. Taking half the base and the midpoint-to-apex vector as columns yields

$$
B_i^\sigma=\begin{pmatrix}1+\sigma q_i s+s^2&4i\sigma s^2\\0&1-\sigma q_i s\end{pmatrix}+O(s^3),
\quad
C_i^\sigma=\begin{pmatrix}1-s^2&-q_i s+(4i-2)\sigma s^2\\q_i s&1\end{pmatrix}+O(s^3).
$$

Let $L_0$ take the reference triangle to $T$ up to translation. Cyclically relabel if necessary so $G_0=L_0^TL_0$ is nonscalar, restoring labels at the end. Apply $L_s=L_0(\widetilde B_0^+)^{-1}$ and translate to put the chosen triangle exactly at $T$.

For distinct normalized maps $D,E$ their first difference is $s^kK$ at order one or two. At order one the possibilities are $\pm2H,\pm2J,\pm H\pm J$, with $H=\operatorname{diag}(1,-1)$ and $J$ a quarter turn. At order two only the upper right entry differs. Indeed matching both coefficients for distinct signs in the $B$ family would require $i=-j$ and opposite parity, and in the $C$ family $i+j=1$ and equal parity. Neither is possible.

The two transformed Gram matrices differ at that order by $K^TG_0+G_0K$. If zero, $G_0^{1/2}KG_0^{-1/2}$ would be nonzero skew-symmetric and have positive determinant. Only $\pm2J$ qualify, and these would force $G_0$ scalar. Thus the Gram equality is a nonidentity of rational functions of $s$. Each pair rules out only finitely many values. Avoiding countably many values gives the required first strip.

Before applying the same $L_s$ to subsequent strips, shear by $(x,y)\mapsto(x+\mu y,y)$ with $\mu$ uniformly small. This preserves each strip as a set and preserves area. Within a new strip each forbidden equality is polynomial in $\mu$ and fails at zero. Against an old triangle a nonhorizontal edge has squared length with strictly positive quadratic coefficient. Again avoid countably many values, adding strips alternately above and below. Uniform closeness places all parent triangles in the given neighborhood. Applying Section 1 finishes the extension.

## 3. An open interval of perimeter ratios

Use an equilateral parent of side one, all $t_i=t\in(0,1/2)$ and $M$ its centroid. This varies the subdivision parameter in [Frettlöh and Richter, Lemma 11](https://arxiv.org/pdf/2004.01034#page=15). The $X_i$ form an equilateral triangle about $M$ of squared side $1-3t(1-t)>0$. We have

$$
U_i=1/3,\quad r_i=r=\sqrt{t^2-t+1/3},\quad P_i=1+2r,\quad A=\sqrt3/12.
$$

For fixed parent write $u_i=dt_i,w_i=dU_i$. Differentiating (1) and the squared distances gives

$$
\begin{aligned}
tw_i+(1-t)w_{i-1}&=(u_{i-1}-u_i)/3,\\
r\,dr_i&=(t-\tfrac12)(u_i-w_{i-1})+\tfrac{1-t}{2}w_i,\\
dP_i&=u_i-u_{i-1}+dr_i+dr_{i-1}.
\end{aligned}
$$

For the constant mode the perimeter Jacobian has eigenvalue $(2t-1)/r\ne0$. On a remaining cyclic mode $u_{i-1}=zu_i$, $1+z+z^2=0$. Substitute $w_i/u_i=(z-1)/(3(t+(1-t)z))$ to get

$$
r(t+(1-t)z)\lambda_z
=(r+2r^2-1/3)+(r(2-3t)+t^2-1/3)z.
$$

The real constant is positive since $r\ge1/(2\sqrt3)$, and $z$ is nonreal. Thus the Jacobian is invertible. In (2), taking $V_0=0,V_1=e,V_2=f$ with $e,f$ unit vectors at $60^\circ$, we get $\dot s=-1$, $\dot X_1=(2-t)e-(1+t)f$ and $D_i=(1-2t)/r\ne0$ by symmetry.

At the symmetric parent the three children coincide in shape. If $t\ne1/3$ their side order $t,r,r,1-t$ has a unique longest edge with unequal neighbors, so the labels are recoverable. Perturb to any sufficiently close nonequilateral parent of the same area, keeping the three perimeters by the implicit function theorem. Congruent children would now reconstruct the same parent under a nontrivial cyclic relabeling by (2), forcing it to be equilateral. Thus all three tests hold.

At $t=1/3$ instead vary the parent side lengths with distinct derivatives $d_i$ summing to zero, for instance $(1,0,-1)$. Restoring the area by scaling does not change these derivatives by symmetry. With the parameters frozen $X_i-M=(V_i-V_{i-1})/3$, hence the perimeter derivatives are $2d_{i-1}/3$. The nonconstant Jacobian eigenvalues above reduce to $-z$. Therefore the perimeter-preserving solution satisfies

$$
t_i'=2d_i/3,\quad (t_i\ell_i)'=d_i,\quad ((1-t_i)\ell_i)'=0,\quad r_i'=d_{i-1}.
$$

The final identity also follows from $r_i'+r_{i-1}'=-d_i$. The side opposite the unique longest side now distinguishes the three children, and the two adjacent sides have distinct derivatives $d_i,d_{i-2}$. This breaks the individual reflection symmetries as well.

Finally $R=4\sqrt3(1+2r)^2$ strictly decreases across the claimed interval. A common scaling realizes the given $A,P$.

## 4. Why the triangle method has a strict lower endpoint

For a quadrilateral of angles $\theta_i$ use [Lhuilier's inequality](https://www.math.utah.edu/~treiberg/MixedAreaSlides.pdf#page=38), $P^2/A\ge4\sum_i\cot(\theta_i/2)$, with equality only for a tangential polygon. The summand is strictly convex on $(0,\pi)$. For a three-child fan the three parent angles average $\pi/3$, the center angles $2\pi/3$, and the six side division angles $\pi/2$. Apply Jensen's inequality separately to obtain

$$
R\ge4\big(\cot(\pi/6)+\cot(\pi/3)+2\cot(\pi/4)\big)=8+16/\sqrt3.
$$

Equality forces the same ordered angles and common inradius $2A/P$, hence congruence.

For completeness suppose any triangle were divided into three fair quadrilaterals at or below this bound. Every child angle exceeds $\pi/4$, since otherwise convexity applied to the other three gives $R\ge4(\cot(\pi/8)+3\cot(7\pi/24))>8+16/\sqrt3$. Here $\cot(x/2)+3\cot((2\pi-x)/6)$ decreases up to $x=\pi/2$. No parent corner can be split, since four child angles there and at the other two corners would sum to more than $\pi$. One child taking two corners would leave a triangle for two quadrilaterals, impossible since a chord of a triangle cuts off a triangle. Thus each child has one parent corner, two points on its incident sides and one remaining vertex. This vertex must be interior, since on the opposite side it would leave two separate triangles and on either incident side it would cause collinearity. Each interior vertex position requires at least two genuine angles even allowing straight passages. The three interior occurrences must therefore coincide. This gives precisely the fan already excluded.
