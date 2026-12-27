# Rational shares with both orientations present

Fix the physical frame ratio $R>0$ and the long-to-short tile ratio $r>1$. As in [Theorem 1](Coordinate-Fields.md), rescale the axes independently so that the frame is the unit square. The two normalized tile ratios are

$$
P=r/R,\qquad Q=1/(rR).
$$

Here the tiles are all similar in the **physical** frame. There are no fillers. Both orientations must occur. The number of tiles may vary.

## Theorem 3. Existence and an explicit construction

A tiling with all area shares rational exists if and only if one of the following holds.

- $P,Q$ are both rational.
- $P,Q$ generate the same real quadratic field. With a prime denoting its involution, $P',Q'>0$, both $PP',QQ'$ are squares of positive rational numbers, and
  $$
  (P-P')(Q-Q')<0 .
  $$

**Necessity.** By Theorem 1 each normalized ratio generates the coordinate field $F$ over $\mathbb Q$. In the quadratic case $T=w^2/a$ for a tile of normalized ratio $T$, width $w$ and rational share $a$. Hence $T'>0$ and $TT'=(ww'/a)^2$. The two absolute width multipliers under conjugation lie on opposite sides of one, so the ratios move in opposite directions.

**Rational construction.** Divide the square into two equal vertical strips. Each strip can be tiled by a grid of any prescribed positive rational ratio. Use one ratio per strip.

**Quadratic construction.** Exchange the labels $P,Q$ if necessary so that $P>P'$ and $Q<Q'$. Define

$$
x=\sqrt{P'/P},\qquad y=\sqrt{Q'/Q},\qquad
u=\frac{y-1}{y-x},\qquad v=xu.
$$

Here $x=\sqrt{PP'}/P$ and $y=\sqrt{QQ'}/Q$, so $x'=1/x$, $y'=1/y$. Consequently

$$
0<v<u<1,\qquad u'=v,\qquad 1-v=y(1-u).
$$

The ratios $u/v$ and $(1-u)/(1-v)$ are $P/\sqrt{PP'}$ and $Q/\sqrt{QQ'}$, respectively. We first realize these two ratios. Choose positive integers $m,n$ with

$$
\frac nm=\frac{u+v-2uv}{2uv}.
$$

The right side is positive and fixed by the involution, hence rational. Put

$$
\alpha=u/m,\quad \gamma=v/m,\quad
\beta=(1-u)/n,\quad \delta=(1-v)/n .
$$

The number $n/m$ is the arithmetic mean of $(1-u)/u$ and $(1-v)/v$. Thus $\alpha>\beta$ and $\delta>\gamma$, and the choice gives

$$
\frac{\alpha-\beta}{\delta-\gamma}=\frac uv.
$$

For $0\le i\le m$, $0\le j\le n$ use the nodes

$$
X_{ij}=(m-i)\alpha+j\beta,\qquad
Y_{ij}=i\gamma+j\delta .
$$

In each row below $X,Y$ denote the indicated node. Place the indicated closed rectangles.

| Piece | Range | Horizontal interval | Vertical interval |
|---|---|---|---|
| $H_{ij}$ | $i<m,\ j\le n$ | $[X-\alpha,X]$ | $[Y,Y+\gamma]$ |
| $V_{ij}$ | $i\le m,\ j<n$ | $[X,X+\beta]$ | $[Y,Y+\delta]$ |
| $G_{ij}$ | $i<m,\ j<n$ | $[X-\alpha+\beta,X]$ | $[Y+\gamma,Y+\delta]$ |

Extend $H$ to the left boundary when $j=0$ and to the right boundary when $j=n$. Extend $V$ to the right boundary when $i=0$ and to the left boundary when $i=m$. Cut each extended $H$ into columns of width $\alpha$ and each extended $V$ into columns of width $\beta$. The node formulas give integer column counts.

**Coverage.** At an interior node the terminating pieces $G_{i,j-1},V_{i,j-1},H_{i-1,j}$ cover in order

$$
[X-\alpha,X-\beta],\quad[X-\beta,X],\quad[X,X+\alpha].
$$

The starting pieces $H_{ij},V_{ij},G_{i-1,j}$ cover

$$
[X-\alpha,X],\quad[X,X+\beta],\quad[X+\beta,X+\alpha].
$$

Thus the coverage count does not change across the node. Substitution of the boundary extensions gives the following common support of terminating and starting pieces.

| Nodes | Support |
|---|---|
| $i=0,\ 0<j\le n$ or $j=n,\ 0<i<m$ | $[X-\alpha,1]$ |
| $i=m,\ 0\le j<n$ or $j=0,\ 0<i<m$ | $[0,X+\alpha]$ |

At $(0,0)$ the starting pieces cover $[0,1]$, and at $(m,n)$ the terminating pieces do so. At coincident heights add the indicator identities for all nodes. This proves single coverage away from the finite set of edge lines, and the closed rectangles cover the whole square.

**Areas and ratios.** Conjugation exchanges $\alpha,\gamma$ and exchanges $\beta,\delta$. The three areas

$$
\alpha\gamma,\qquad \beta\delta,\qquad
(\alpha-\beta)(\delta-\gamma)
$$

are rational. The $H,G$ tiles have ratio $u/v$ and the $V$ tiles have ratio $(1-u)/(1-v)$. If a target ratio is $k/l$ times the present ratio with positive integers $k,l$, subdivide the tile into $k$ rows and $l$ columns. Use the rational factors $\sqrt{PP'}$ and $\sqrt{QQ'}$ on the respective families. All new shares remain rational. Stretch the horizontal coordinate by $R$ to restore the physical frame. $\square$

## Theorem 4. Testing an exact least denominator

Suppose the shape pair passes Theorem 3. For each orientation $T=P,Q$ form a list of rational class representatives

$$
\begin{cases}
T,&T\in\mathbb Q,\\
T+T'+2\sqrt{TT'},\quad T+T'-2\sqrt{TT'},&T\notin\mathbb Q .
\end{cases}
$$

For $q\in\mathbb Q_{>0}$ let $\operatorname{sf}(q)$ be the unique positive squarefree integer in its rational square class. For a proposed positive integer $D$ and each pair $(T_j,g_j)$ of orientation and representative, form

$$
d_j=\operatorname{sf}(Dg_j),\qquad
w_j=\sqrt{T_jd_j/D},\qquad h_j=\sqrt{d_j/(DT_j)}.
$$

Then $D$ occurs as the **least** common denominator if and only if the unit square admits a tiling by these at most four fixed, oriented sizes with both orientations used and

$$
\gcd\{d_j:j\text{ is used}\}=1 .
$$

**Proof.** For rational $T$ all widths and heights are rational by Theorem 1. For quadratic $T$ put $c=\sqrt{TT'}$. A tile of rational area has $w'/w=\pm c/T$. The solutions of each sign equation form a rational line generated by $T+c$ or $T-c$, since the quotient of two nonzero solutions is fixed. Dividing the squared widths by $T$ gives exactly the listed area classes. They are distinct within an orientation since their product $(T-T')^2$ is a rational nonsquare. Classes from different orientations can coincide.

If $Da_i$ is integral it is $d_j n_i^2$ for an integer $n_i>0$. Subdivide that tile into $n_i$ rows and $n_i$ columns to get the listed basic size. Any common divisor of the new numerators would divide every old numerator. The original least denominator forces the latter gcd to be one, since the numerators sum to $D$. Conversely a tiling by the listed sizes has shares $d_j/D$, so the gcd condition makes $D$ exact. $\square$

**Finite implementation.** Every vertical edge coordinate belongs to

$$
X=\left\{\sum_j m_jw_j: m_j\in\mathbb Z,\quad
0\le m_j\le\lfloor1/w_j\rfloor\right\}\cap[0,1],
$$

by a horizontal slice. Use the analogous $Y$ for heights. List all placements with endpoints in $X\times Y$ and require each open cell of the grid to be covered exactly once. Check both orientations and the gcd of the used types. Comparisons require only rational arithmetic or comparisons in one real quadratic field. The procedure is finite, with no efficiency assertion.

If a **specific list** is prescribed, keep its original rectangles and their multiplicities in this placement test, allowing compatible orientations. The gcd then involves the original numerators $d_jn_i^2$. An arbitrary basic tiling need not regroup into the requested larger tiles.

## Arithmetic shortcut when both normalized ratios are rational

After the gcd test, clear the denominators of the basic dimensions by a common scaling. Write $W,H$ for the resulting frame dimensions and $(a,b),(c,d)$ for the two oriented integer sizes. Call a type sufficient alone if its width divides $W$ and its height divides $H$. Put $L_x=\operatorname{lcm}(a,c)$ and $L_y=\operatorname{lcm}(b,d)$.

- If at least one type is sufficient alone, both types can occur exactly when $W\ge L_x$, $H\ge L_y$ and $(W,H)\ne(L_x,L_y)$.
- If neither is sufficient alone, both can occur exactly when one of the following holds for positive integers $m,n$,
  $$
  \begin{aligned}
  &b\mid H,\quad d\mid H,\quad W=ma+nc,\\
  &a\mid W,\quad c\mid W,\quad H=mb+nd.
  \end{aligned}
  $$

The ordinary two-size strip criterion is due to [Bower and Michael](https://doi.org/10.1080/0025570X.2006.11953371). Here requiring both types makes the first case important.

**Proof.** If the first type suffices, a generic horizontal slice through a second-type tile contains a positive total width of that type divisible by both $a$ and $c$. This forces $W\ge L_x$. Vertical slices give $H\ge L_y$. At equality in both dimensions one such horizontal slice consists entirely of the second type. Every generic vertical slice then meets the second type and must consist entirely of it. Conversely, replace an $L_x\times L_y$ corner in the first-type grid by a second-type grid. Strict inequality in at least one dimension leaves a first-type tile.

If neither type suffices, integrate $\exp(2\pi\mathrm i(x/a+y/d))$ over the frame. Each tile contributes zero, so $a\mid W$ or $d\mid H$. Exchanging the types gives $c\mid W$ or $b\mid H$. If $a\nmid W$ then $d\mid H$, $c\nmid W$ and $b\mid H$. A horizontal slice expresses $W$ as the stated sum with both coefficients positive, since a zero coefficient would give a sufficient type. If $a\mid W$ then $b\nmid H$, $c\mid W$ and $d\nmid H$, and vertical slices give the second alternative. In either case one full cut followed by two grids realizes the data. $\square$

**Square frame.** For a reduced rational $r=p/q>1$ the two classes coincide. Their basic numerator must be one, hence $D=pq u^2$ for an integer $u>0$. Scaling by $pqu$ gives oriented sizes $(p,q),(q,p)$. The shortcut gives exactly $u\ge2$ for mixed orientation. Allowing one orientation adds $u=1$.

## Nine tiles attaining all four classes

Set $s=\sqrt6$ and use the following normalized dimensions,

$$
\begin{aligned}
a&=(9+2s)/19,&c&=(9-2s)/19,\\
b&=(5-s)/19,&d&=(5+s)/19,\\
e&=(4+3s)/38,&f&=(-4+3s)/38,\\
g&=(-6+5s)/38,&h&=(6+5s)/38 .
\end{aligned}
$$

| Lower left corner | Width and height | Share multiplied by 38 |
|---|---|---:|
| $(0,0)$ | $(a,c)$ | 6 |
| $(a,0)$ | $(2b,2d)$ | 8 |
| $(2b,2d)$ | $(a,c)$ | 6 |
| $(0,c)$ | $(2b,2d)$ | 8 |
| $(2b,c)$ | $(e,f)$ | 1 |
| $(2b+e,c)$ | $(g,h)$ | 3 |
| $(2b+g,c+h)$ | $(e,f)$ | 1 |
| $(2b,c+f)$ | $(g,h)$ | 3 |
| $(2b+g,c+f)$ | $(b,d)$ | 2 |

Indeed $a+2b=c+2d=1$. The first four tiles leave $[2b,a]\times[c,2d]$. The identities $e+g=a-2b$, $f+h=2d-c$, $e-g=b$, $h-f=d$ give precisely the five remaining tiles inside. The ratios are

$$
a/c=e/f=(35+12s)/19,\qquad b/d=g/h=(31-10s)/19.
$$

Stretch the horizontal coordinate by $R=(11\sqrt3-\sqrt2)/19$. The physical shape is $r=\sqrt3+\sqrt2$. The four numerator classes are represented by $1,2,3,6$ and the least denominator is $38$. Here $F=\mathbb Q(\sqrt6)$ while $E=\mathbb Q(\sqrt2,\sqrt3)$, attaining both degree bounds.

[Exact denominators in the square](Square-Denominators.md) · [Index](README.md)
