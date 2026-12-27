# Two area fractions in a fixed nonsquare rectangle

**Theorem.** Fix a right triangle with leg ratio $476:197$ and a rectangle of aspect ratio $398189:54963$. For infinitely many odd integers $N$, the rectangle admits a tiling by $N$ triangles similar to this prototile, with exactly two tile areas. If $R$ is the larger area divided by the smaller, then

$$
\boxed{R-1<\frac{2}{N-1}.}
$$

The legs of all the triangles lie along just two pairs of perpendicular directions. Both the rectangle and the regions occupied by the two area classes can be held fixed throughout the sequence.

The [staircase construction](../../Paper/Area-Gaps/09-staircases.md) treats a different question in which the frame and the prototile may vary. Here a single explicit tiling suffices. Odd powers of a quadratic unit will give all subsequent refinements.

## 1. The two scales and the cuts

Take a prototile with legs $a,b$ and set

$$
\begin{gathered}
a=476,\qquad b=197,\qquad D=a^2+b^2=265385,\\
h=197,\qquad j=85,\qquad w=a-h=279,\\
p=2776172,\qquad q=5389,\qquad
p^2=7707130973584,\qquad Dq^2=p^2+1.
\end{gathered}
$$

The two linear scales will be $1/p$ and $1/(q\sqrt D)$. The corresponding areas are $ab/(2p^2)$ and $ab/(2Dq^2)$, so their ratio satisfies

$$
R-1=\frac{1}{p^2}.
$$

We use the following elementary subdivision repeatedly. Divide each side of a triangle into $k$ equal parts and draw the parallels to the other sides through the division points. The resulting triangular grid consists of $k^2$ congruent triangles of linear scale $1/k$ relative to the original triangle.

Cut $[0,a]\times[0,b]$ along the diagonal from $(0,0)$ to $(a,b)$. Use local coordinates $(\xi,\upsilon)=(a-x,y)$ in the lower right half and $(\xi,\upsilon)=(x,b-y)$ in the upper left half. Each half is described by

$$
\xi,\upsilon\ge 0,\qquad \frac{\xi}{a}+\frac{\upsilon}{b}\le 1.
$$

At the right angle of the lower right half remove a rectangle of width $h$ and height $j$. At the right angle of the upper left half remove a rectangle of width $h$ and height $b-j$. The inequalities

$$
h<\frac{aj}{b}<w
$$

place both cuts strictly inside the hypotenuse at their far corners. We tile the two remainders separately, keeping all boundaries by taking closures. Subdivisions on opposite sides of a common edge need not agree.

## 2. The lower right half

Multiply the local coordinates by $p$ and start with the triangular grid of order $p$. The full rectangular cells have width $a$ and height $b$, with diagonals parallel to the hypotenuse. Along the hypotenuse the grid also has half cells.

At the right angle take a rectangle of width $5833ab$ and height $2517ab$. Its outer corner is inside the triangle since

$$
5833b+2517a=2347193<p.
$$

Its boundary follows grid lines. Replace its $a\times b$ cells by $b\times a$ cells and bisect each new cell along the diagonal perpendicular to the original hypotenuse. Both arrangements use two triangles per area $ab$, so the replacement preserves the count. All cells outside this rectangle retain their original subdivision.

In the new grid the prescribed cut has dimensions

$$
hp=2776172b,\qquad jp=495745a.
$$

It lies within the regridded rectangle and consists of whole cells. Removing them and undoing the dilation leaves

$$
n_p=p^2-2\cdot2776172\cdot495745=4954584197304
$$

triangles of scale $1/p$, with legs parallel to the original coordinate axes.

## 3. The upper left half

Set $X=q\xi$, $Y=q\upsilon$ and change coordinates by

$$
u=aX-bY,\qquad v=bX+aY.
$$

The latter map is a rotation followed by dilation by $\sqrt D$. Thus a triangle with legs $a,b$ in the $(u,v)$-plane gives a tile of scale $1/(q\sqrt D)$ in the original plane. The cut has width and height in the $(X,Y)$-plane given by

$$
H=qh=1061633,\qquad T=q(b-j)=603568.
$$

In the $(u,v)$-plane the hypotenuse is the horizontal line $v=abq$. The lower boundary of the remainder is the polygonal chain through the following five points in order of increasing $u$:

$$
\begin{gathered}
(-b^2q,abq),\qquad (-bT,aT),\qquad
(aH-bT,bH+aT),\\
(aH,bH),\qquad (a^2q,abq).
\end{gathered}
$$

Over each of the four consecutive horizontal intervals, fill the region between the segment of the chain and the horizontal line through its higher endpoint. These four regions are right triangles. Their legs are $a,b$ in some order multiplied respectively by

$$
bq-T=458065,\qquad H=1061633,\qquad
T=603568,\qquad aq-H=1503531.
$$

Use each multiplier as the order of the corresponding triangular grid. The two outer triangles reach $v=abq$, while the two inner ones reach the common height $bH+aT$. The only region left is the rectangle over $[-bT,aH]$ with dimensions

$$
\begin{aligned}
aH+bT&=624240204=6657ab,\\
abq-bH-aT&=8897239=40a+45067b.
\end{aligned}
$$

Partition it into $40$ horizontal strips of height $a$ and $45067$ of height $b$. Give their cells widths $b$ and $a$, respectively. The common width is divisible by both cell widths. Bisecting every cell gives $118457840046$ triangles. Including the four triangular grids, we obtain

$$
\begin{aligned}
n_q&=458065^2+1061633^2+603568^2+1503531^2+118457840046\\
&=4080245809545.
\end{aligned}
$$

Undoing the coordinate changes gives the required second scale. Since $(\xi,\upsilon)=(x,b-y)$ here, the two leg directions in the original plane are parallel to $(a,b)$ and $(b,-a)$.

## 4. Joining the halves and adding the end caps

Translate the upper left remainder to the right by $w$. For $0<y<j$ the horizontal sections of the lower right and translated upper left remainders are respectively

$$
[ay/b,w],\qquad [w,ay/b+w].
$$

For $j<y<b$ the corresponding sections are

$$
[ay/b,a],\qquad [a,ay/b+w].
$$

The inequalities in Section 1 ensure that none of these intervals is reversed. Taking closures at the layer boundaries yields a tiling of the parallelogram

$$
0\le y\le b,\qquad 0\le x-ay/b\le w
$$

by $N_0=n_p+n_q=9034830006849$ triangles.

To enclose it in a rectangle, use the coordinates

$$
U=ax+by,\qquad V=bx-ay.
$$

This orientation-reversing similarity has scale $\sqrt D$. The vertices of the parallelogram become

$$
(0,0),\qquad (aw,bw),\qquad (D+aw,bw),\qquad (D,0).
$$

Inside $[0,D+aw]\times[0,bw]$ the two remaining triangular end caps have the following vertices.

| End cap | Vertices |
|---|---|
| Upper left | $(0,0),(0,bw),(aw,bw)$ |
| Lower right | $(D,0),(D+aw,0),(D+aw,bw)$ |

Both caps have legs $aw,bw$. Subdivide each by a triangular grid of order $qw=1503531$. Under the inverse map

$$
(x,y)=\big((aU+bV)/D,(bU-aV)/D\big)
$$

each new triangle has scale $1/(q\sqrt D)$ and the same leg directions as in Section 3. Each cap contributes $1503531^2=2260605467961$ triangles. The rectangle in the original plane has side lengths $(D+aw)/\sqrt D$ and $bw/\sqrt D$, hence aspect ratio

$$
(D+aw):bw=398189:54963.
$$

Its area is $F=bw+abw^2/D$. Indeed, the two remainders have areas

$$
\frac{n_pab}{2p^2}=\frac{ab}{2}-hj,\qquad
\frac{n_qab}{2Dq^2}=\frac{ab}{2}-h(b-j),
$$

and each cap adds $abw^2/(2D)$. The final count and area ratio satisfy

$$
\begin{aligned}
N&=N_0+2(qw)^2=13556040942771=2m+1,\\
m&=6778020471385,\\
R-1&=\frac{1}{7707130973584}<\frac{1}{m},\qquad m(R-1)<0.880.
\end{aligned}
$$

## 5. Infinitely many refinements in the same rectangle

For each integer $r\ge 0$, define positive integers $p',q'$ by

$$
p'+q'\sqrt D=(p+q\sqrt D)^{2r+1}.
$$

Taking norms gives $p'^2-Dq'^2=-1$. Both $p'/p$ and $q'/q$ are odd integers. Indeed, after factoring out $p$ and $q$ from the even and odd terms of the binomial expansion, respectively, both quotients are integer polynomials in $p^2,Dq^2$. Since $p^2$ is even and $Dq^2$ is odd, only the last term of each survives modulo two. The surviving coefficients are $2r+1$ and $1$.

Refine every tile of the first class by a triangular grid of order $p'/p$, and every tile of the second class by a grid of order $q'/q$. The new scales are $1/p'$ and $1/(q'\sqrt D)$. Each tile contributes an odd number of triangles, so the new count $N'=2m'+1$ is odd. Both area classes retain their original regions and leg directions.

Write $c_p=n_p$, $c_q=n_q+2(qw)^2$, and put $\ell=p^2$, $\ell'=p'^2$. The area identity gives

$$
C=\frac{c_p}{p^2}+\frac{c_q}{Dq^2}
=\frac{2F}{ab}\le\frac{N}{\ell}<2,
$$

where the last inequality follows from $m<\ell$ and integrality. The two original denominators $\ell,\ell+1$ both increase by $\ell'-\ell$. Consequently

$$
\begin{aligned}
N'&=c_p\frac{p'^2}{p^2}+c_q\frac{q'^2}{q^2}
=N+C(\ell'-\ell),\\
N'-2\ell'&=N-2\ell+(C-2)(\ell'-\ell)\le -1.
\end{aligned}
$$

Thus $m'<\ell'$ and

$$
R'-1=\frac{1}{\ell'}<\frac{1}{m'}=\frac{2}{N'-1}.
$$

As $r\to\infty$, both $\ell'$ and $N'$ tend to infinity, and $m'(R'-1)\to C/2=F/(ab)$. This proves the assertion for infinitely many odd counts in the same nonsquare rectangle.
