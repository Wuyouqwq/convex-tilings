# 10. Mirrored staircases

[Contents](README.md) · [Previous — The long seam](08-diameter.md) · [Next — Choosing the integers](10-parameters.md)

We construct the thin frames of Theorem 3. The basic operation is to remove a staircase from each half of a rectangle, then translate one remainder until the two staircases meet. Divisibility is needed to make the cut out of *whole tiles*. We give the cutting argument before choosing the parameters.

## 10.1. Two matching cuts

Take $a>b$ coprime positive integers, $D=a^2+b^2$ and $p^2-Dq^2=1$ with $p,q$ positive integers. Let $0<U<V$ be integers, $z=V-U$, and suppose

$$
a\mid pU,\qquad b\mid pV,\qquad ab\mid qz. \tag{1}
$$

Let $K\to\infty$ with $a/b$ in a fixed compact subinterval of $[1,\infty)$ and

$$
\delta=\frac Va+\frac Vb+\left|\frac UV-\frac12\right|=o(1/K),
\qquad \min(p,q)>100(a+b)ab(K+1)^2. \tag{2}
$$

Set $J_0=E_0=0$ and, for $1\le i\le K$, define

$$
J_i=\left\lfloor\frac{ia}{(K+1)V}\right\rfloor,\qquad
E_i=\left\lfloor\frac{(i+1/2)b}{(K+1)V}\right\rfloor.
$$

Rounding the cumulative positions keeps the error at each cut within one step. Put $H=J_KV$, $w=a-H$. For $0\le i\le K$ let

$$
\begin{array}{ll}
X_i=J_iU,&X_{2K-i}=H-J_i z,\\
y_i=E_i z,&y_{2K+1-i}=b-E_iU .
\end{array} \tag{3}
$$

The two definitions of $X_K$ agree. For $h=1/(2K+2)$ the formulas give

$$
\begin{aligned}
X_i/a&=ih+O(\delta) &&(0\le i\le2K),\\
y_i/b&=(i+\tfrac12)h+O(\delta) &&(1\le i\le2K),\\
w/a&=2h+O(\delta).
\end{aligned}
$$

The endpoints are $X_0=y_0=0$, $X_{2K}=H$, $y_{2K+1}=b$. Both sequences increase strictly. For every internal cut

$$
X_i<ay_i/b<w+X_{i-1}\qquad(1\le i\le2K). \tag{4}
$$

Indeed both margins divided by $a$ are $h/2+O(\delta)$. In particular the central layer has positive height $b-E_KV$.

Divide $[0,a]\times[0,b]$ along $x=ay/b$. Grid the lower right triangle to order $q$ and the upper left to order $p$. In layer $y_{i-1}<y<y_i$, $1\le i\le2K+1$, remove the portion $x>w+X_{i-1}$ on the lower right and $x<X_{i-1}$ on the upper left. Translate the upper left remainder by $(w,0)$. The horizontal sections are now

$$
[ay/b,w+X_{i-1}],\qquad [w+X_{i-1},ay/b+w].
$$

By (4) the lengths are positive inside the layer. Taking closures gives the oblique parallelogram $0\le y\le b$, $ay/b\le x\le ay/b+w$, without gaps or interior overlaps.

## 10.2. Cutting with whole cells

Use local coordinates $(a-x,y)$ on the lower right and $(x,b-y)$ on the upper left, magnified by $q$ and $p$ respectively. A full triangular grid consists of $a$ by $b$ cells split along diagonals parallel to the large hypotenuse, plus triangular half-cells along that hypotenuse. The initial counts are $q^2,p^2$ triangles.

Each proposed deletion is a decreasing staircase against the two local axes. Enlarge it by moving vertical walls right and horizontal walls up. We will finish with a staircase made of full cells, and each swept rectangle separately tileable by full cells, possibly rotated. Remove the final staircase and put back the swept rectangles. This changes the triangle count by an even number on each side.

### The lower right cut

The width to remove in layer $i$ is $H-X_{i-1}$. After magnification, the first $K$ heights are multiples of $ab$ by $ab\mid qz$. The remaining deletion widths are multiples of $ab$ by (3). Move each of the first $K$ vertical walls right by an integer in $[ab,2ab)$ to put it at a multiple of $ab$. All horizontal lengths are now multiples of $ab$. Move each horizontal wall up by a distance in the same range to align its height.

Each swept rectangle has a dimension divisible by $ab$ and another dimension $l\ge ab$. Choose $0\le j<a$ with $jb\equiv l\pmod a$. Then $l=ia+jb$ with $i,j\ge0$. Splitting into strips of these widths tiles the rectangle with the required cells.

### The upper left cut

Before magnification the relevant coordinates are

$$
P_i=J_iU,\quad S_i=H-J_{i-1}z,\qquad
Q_i=E_iU,\quad T_i=b-E_i z,\quad 1\le i\le K.
$$

For the rest of this step multiply all four sets by $p$, and take $P_0=Q_0=0$. By (1)

$$
P_i\equiv Q_i\equiv0\pmod a,\qquad
S_i\equiv P_{i-1}\pmod b,\qquad T_i\equiv Q_i\pmod b.
$$

From bottom to top the vertical walls are at $S_1,\ldots,S_K,P_K,\ldots,P_1$. The transition heights are $Q_1,\ldots,Q_K,T_K,\ldots,T_2$, and the staircase returns to the vertical axis at $T_1$.

First move each $S_i$ wall right and each $T_i$ wall up by a positive multiple of $b$ at most $ab$, putting its coordinate at a multiple of $a$. Their lengths are $Q_i-Q_{i-1}$ and $P_i-P_{i-1}$ respectively, multiples of $a$. No wall of one moving family touches a wall of the other.

Next, for $i=K,K-1,\ldots,1$, perform these two operations in order.

1. Move all vertical walls in $P_i,\ldots,P_K,S_{i+1},\ldots,S_K$ right by one common multiple of $a$ in $(0,ab]$, so that their coordinates become $P_{i-1}$ modulo $b$.
2. Move all horizontal walls in $Q_i,\ldots,Q_K,T_i,\ldots,T_K$ up by one common multiple of $a$ in $(0,ab]$, so that their coordinates become $Q_{i-1}$ modulo $b$.

At the start of a vertical move the affected abscissas agree with $P_i$ modulo $b$ and all their endpoint heights agree with $Q_i$ modulo $b$. Initially this follows from $T_K\equiv Q_K$. After the move the adjacent outside walls at $S_i$ and $P_{i-1}$ have the same residue as the moved walls. Thus all lengths to be moved horizontally along their normals in the second operation are divisible by $b$. The second operation restores the invariant for the next index, using $T_{i-1}\equiv Q_{i-1}$ when $i>1$. Coprimality gives each common displacement. All swept rectangles have one dimension divisible by $a$, the other by $b$. At the end both coordinates of each corner are divisible by $ab$.

### Clearance

No coordinate moves more than $2(K+1)ab$. Before magnification every nonzero wall length is at least one, and at every outer corner $(\xi,\eta)$ of the cut, $ab-b\xi-a\eta\ge1$ by integrality and (4). Magnification multiplies those margins by $p$ or $q$. Condition (2) therefore preserves strict order and keeps the changes clear of the diagonal. Walls of the same family may be moved one at a time. The swept rectangles have disjoint interiors because each enlarges the deletion. The final boundary is on grid lines and no half-cell is removed. Split each rotated replacement cell along a diagonal perpendicular to the original hypotenuse. Thus all hypotenuses in either grid lie along $(a,b)$ or its perpendicular in the original coordinates.

## 10.3. Refinement, rectangular caps and the limit

In every surviving triangle on the $q$ side drop the altitude to its hypotenuse. Grid the children, whose relative scales are $a/(q\sqrt D)$ and $b/(q\sqrt D)$, to orders $a,b$ respectively. This replaces each triangle by $D$ triangles of scale $1/(q\sqrt D)$. The $p$ side has scale $1/p$. Both occur. Their two leg pairs are the coordinate axes and the directions of $(a,b)$ and its perpendicular. The count has the parity of $p^2+Dq^2$, hence is odd.

For a rectangle, take the bounding rectangle oriented along $(a,b)$. Under the orthogonal map

$$
(x,y)\longmapsto (ax+by,bx-ay)/\sqrt D
$$

the four corners are $(0,0),(aw,bw),(D+aw,bw),(D,0)$ divided by $\sqrt D$. Each missing cap is a copy of scale $w/\sqrt D$. Gridding both to order $qw$ adds $2(qw)^2$ triangles of the second size with no new leg pair.

In both cases $L^2=D+2aw+w^2$. The areas are $bw$ and $bw(1+aw/D)$ respectively. The two tile areas are $ab/(2p^2)$ and $ab/(2Dq^2)$, so $R-1=1/(Dq^2)$ and

$$
\frac{2F}{ab}<N(R-1)<\frac{2F}{ab}\left(1+\frac1{Dq^2}\right). \tag{5}
$$

Consequently $N(R-1)\asymp 1/K$ while $N\to\infty$. The diameter expression is $L^2/D\to1$ and (5) yields $(L^2/F)N(R-1)\to2(\Lambda+\Lambda^{-1})$ if $a/b\to\Lambda$. This proves all geometric claims subject to (1) and (2).
