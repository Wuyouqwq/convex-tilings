# All least denominators for a fixed rectangle in a square

A unit square is tiled by mutually similar rectangles with rational areas $a_i$, using rotations and arbitrary positive scales. No fillers occur. We prescribe the tile aspect ratio $r\ge1$ and ask which positive integers $D$ can be the **least** common denominator. Neither the number of tiles nor the individual areas are prescribed.

For reduced rational $r=p/q$ the answer is $D=pqu^2$, $u\ge1$, as in the [rational shortcut](Rational-Shares.md). This includes square tiles by the same basic-size argument. If $r>1$ and both orientations are required, take $u\ge2$.

## Theorem 5. The irrational spectrum

Take coprime positive integers $a<b$ with $B=b^2-a^2$ nonsquare, and coprime positive integers $m,n$. Set

$$
D_0=2ab^2(a+b),\qquad c=n/m,\qquad
r_*=\frac nm\frac{b+\sqrt B}{a},\qquad r=\max(r_*,1/r_*).
$$

These are exactly the possible irrational aspect ratios. For each such ratio the complete list of least denominators is

$$
D=D_0mn\,d\,e^2,\qquad d\mid\operatorname{sf}(B),\qquad d,e\in\mathbb Z_{>0},
$$

where $\operatorname{sf}(B)$ is the squarefree part. Every such $D$ is divisible by four and at least $24$. For example, $r=2+\sqrt3$ gives $24e^2$ and $72e^2$.

### Step 1. Two projections of the smaller class

By [Theorem 2](Square-Fields.md) the irrational ratio has a positive conjugate and norm a positive rational square. Of $r,1/r$ choose $r_*$ larger than its own conjugate $r_*'$. Set

$$
c=\sqrt{r_*r_*'},\qquad z=c/r_*\in(0,1),\qquad
s=\frac{2}{z+1/z}.
$$

Then $z'=1/z$, $s$ is rational and $z<s<1$. Reducing $s=a/b$ and $c=n/m$ uniquely gives the parameters in the theorem, since $1/z=(b+\sqrt B)/a$. Conversely these parameters meet Theorem 2.

Call ratio $r_*$ orientation $H$ and its transpose $V$. Enlarge the square to side $1+z$. An $H$ tile has dimensions $(c\xi,z\xi)$ and area share $c\xi^2/(2+z+1/z)$, so $\xi^2$ is rational. Hence $\xi'=\xi$ or $\xi'=-\xi$. Since $(1-sz)'=-(1-sz)$, the two possible types are

$$
X:\ (c\alpha,z\alpha),\qquad
Y:\ (c(1-sz)\beta,(s-z)\beta),\qquad
\alpha,\beta\in\mathbb Q_{>0}.
$$

Use the transposes in orientation $V$. Here $z(1-sz)=s-z$. On returning to unit side the coordinate conjugates preserve the signs of the dimensions of $X$ and negate those of $Y$. By Theorem 2 the total share of $Y$ is $\eta=(1-s)/2$.

Every coordinate in the enlarged figure is $u+zv$ with rational $u,v$. Project both axes first by $u+zv\mapsto u$ and then by $u+zv\mapsto v$. In each projection $X$ collapses in one dimension. The $Y$ tiles alone tile unit squares with respective dimensions in orientation $H$

$$
(c\beta,s\beta),\qquad (cs\beta,\beta),
$$

again transposed for $V$. In the second projection both directed intervals reverse.

To justify coverage without assuming that either map preserves order, for a directed interval $[l,r]$ use $\mathbf1_{x<r}-\mathbf1_{x<l}$. Apply this after projecting endpoints. On the original common grid the products of the two interval functions telescope inside each tile and inside the frame. The resulting identity equates the sum over tiles to the indicator of the projected unit square. Collapsed tiles contribute zero and reversing both intervals preserves the positive indicator. This proves exact coverage off endpoint lines, and closure finishes the argument.

### Step 2. Positive integers from the boundary and the projections

Return to the original unit square and write $q=1/(1+z)$, $p=z/(1+z)$. Thus

$$
q+p=1,\qquad pq=\frac{a}{2(a+b)},\qquad q'=p.
$$

Within each type the area ratios are rational squares. Write the integer numerators as $Da_i=g x_i^2$ for $X$ and $Da_i=h y_i^2$ for $Y$, with $g,h$ squarefree positive integers. Their gcd is one by minimality of $D$. Put $V_0=\sum_Y y_i^2$.

The dimensions of $X$ have the form $(x_i q/M,x_i p/N)$ or the transpose, where

$$
N/M=c,\qquad MN=Dpq/g.
$$

Here $M,N$ are rational since $x_i$ is proportional to the rational $\alpha$ within type $X$. By the [boundary sign test](Coordinate-Fields.md), only $X$ occurs on the upper side. Comparing the coefficients of $q,p$ in its width sum gives $M,N$ as the two sums of $x_i$ along that side. They are positive integers since $q,p$ are linearly independent over $\mathbb Q$.

In each projected square the area of tile $i$ is $y_i^2/V_0$, because both projected areas are $cs\beta^2$ and the original $Y$ areas are proportional to $\beta^2$. Write the dimensions as $(y_i/M_j,y_i/N_j)$ or the transpose. Then

$$
M_1N_1=M_2N_2=V_0,\qquad N_1/M_1=c/s,\qquad N_2/M_2=cs .
$$

All four parameters are positive integers. Indeed the integral of $\exp(2\pi\mathrm i M_j(x+y))$ vanishes on each tile because one side is $y_i/M_j$. Its integral on the unit square is the square of the corresponding interval integral, forcing $M_j$ integral. The same holds for $N_j$. Hence $M_1/M_2=N_2/N_1=a/b$, so

$$
M_1=aU,\qquad M_2=bU,\qquad N_1=bW,\qquad N_2=aW,\qquad
V_0=abUW,\qquad W/U=c
$$

for positive integers $U,W$.

### Step 3. Divisibility

The equation $hV_0/D=\eta$ yields $D(b-a)=2hab^2 UW$, so $ab^2\mid D$. Also $MN=Da/(2g(a+b))$ gives $a+b\mid D$. These divisors are coprime. Write $D=ab^2(a+b)L$. Then

$$
MN=\frac{a^2b^2L}{2g},\qquad UW=\frac{BL}{2h}.
$$

If $a,b$ are both odd the first equation makes $L$ even. Otherwise $B$ is odd and the second does so. Write $D=D_0 T$. From $N/M=W/U=n/m$ set $M=mj,N=nj,U=mk,W=nk$ with positive integers $j,k$. We get

$$
gmn j^2=a^2b^2T,\qquad hmn k^2=BT.
$$

Since $\gcd(ab,B)=1$, $mn\mid T$. Put $T=mnL_0$. Thus $g=\operatorname{sf}(L_0)$ and $h=\operatorname{sf}(BL_0)$. Their coprimality means every prime of odd exponent in $L_0$ has odd exponent in $B$. Equivalently $L_0=de^2$ with $d\mid\operatorname{sf}(B)$. This proves necessity. Since $ab(a+b)$ is even and $b\ge2$, $4\mid D_0$ and $D_0\ge24$.

### Step 4. Realizing every parameter

Use the [node construction of Theorem 3](Rational-Shares.md) with its $u=q$, $v=p$ and its two integer node counts equal to $a,b$ respectively. Indeed $(u+v-2uv)/(2uv)=b/a$. The dimensions there become

$$
\alpha=q/a,\qquad\gamma=p/a,\qquad
\beta=p/b,\qquad\delta=q/b.
$$

The first and third families have ratio $q/p$ and the second $p/q$. Direct multiplication gives

| Family | Count | Area multiplied by $D_0$ |
|---|---:|---:|
| $H$ | $a(a+b)$ | $b^2$ |
| $V$ | $b(a+b)$ | $a^2$ |
| $G$ | $ab$ | $B$ |

For example, $H$ has $a(b-1)$ ordinary columns and $a(a+1)$ columns on the two extended boundaries together. The coprime numerators $a^2,b^2$ give the exact denominator $D_0$. Taking $a=1,b=2$ produces eleven tiles with numerators $4,4,4,3,3,1,1,1,1,1,1$ over $24$.

Subdivide each $H,G$ into $m$ columns and $n$ rows, and each $V$ into $n$ columns and $m$ rows. The ratios become $r_*,1/r_*$ and the denominator becomes $D_0mn$. Next set

$$
\ell=\prod_{\substack{\pi\mid d\\ \pi\text{ prime}}}
\pi^{(\nu_\pi(B)+1)/2}.
$$

Subdivide each descendant of $G$ into an $\ell\times\ell$ grid. The untouched $H,V$ families already force a multiple of $D_0mn$, while $B/\ell^2$ has reduced denominator exactly $d$. Finally subdivide every tile into an $e\times e$ grid, multiplying the least denominator by $e^2$. This completes the construction. $\square$

[Index](README.md)
