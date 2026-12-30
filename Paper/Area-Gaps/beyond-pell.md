[Contents](README.md) · [The sharp bound and equality](pell.md)

# Beyond the Pell equality counts in a square

Let $F(N)$ be the smallest possible ratio $R$ of largest to smallest tile area in a tiling of a square by exactly $N$ isosceles right triangles. Allow arbitrary sizes, reflections, partial contacts and T-junctions. Let $F_2(N)$ impose the additional restriction of at most two distinct areas. Write

$$
R_0(N)=\frac{N+1}{N-1},\qquad
a_j+b_j\sqrt2=(1+\sqrt2)^j,\qquad M_j=a_j^2+2b_j^2\quad(j\ge1).
$$

The [equality theorem](pell.md) gives $F(N)\ge R_0(N)$ for odd $N\ge3$, with equality precisely at the Pell counts

$$
\mathcal P=\{M_j:j\ge1\}=\{3,17,99,577,3363,\ldots\}.
$$

Indeed the positive integral solutions of $|a^2-2b^2|=1$ come from these powers. Dividing $a+b\sqrt2$ by $1+\sqrt2$ replaces $(a,b)$ by $(2b-a,a-b)$, decreasing $a+b$ and keeping the coordinates nonnegative until $(1,0)$.

## Results

**Theorem A.** For every odd $N\ge5$ outside $\mathcal P$,

$$
F(N)>R_0(N)+\frac{1}{100N^{3/2}} .
$$

**Theorem B.** The exact lower limit, with no restriction on sizes, is

$$
\boxed{\displaystyle
\liminf_{\substack{N\to\infty\\ N\ \mathrm{odd},\ N\notin\mathcal P}}
 N^{3/2}\big(F(N)-R_0(N)\big)=4\sqrt2.}
$$

The limit is attained along $N=2(a+1)^2-1$ with $a^2-2b^2=1$ and $a,b>0$. On another explicit subsequence of non-Pell counts the same scaled excess tends to infinity, as shown in [§9](#9-what-happens-at-every-odd-count).

**Theorem C.** With at most two areas, the record under an odd-count budget improves precisely at the Pell counts. For any integer $N$ with $M_j\le N<M_{j+1}$,

$$
\boxed{\displaystyle
\min_{\substack{3\le n\le N\\ n\ \mathrm{odd}}}F_2(n)
=\frac{M_j+1}{M_j-1}.}
$$

Thus the last theorem concerns a minimum over counts. At an individually prescribed odd count the estimates in [§9](#9-what-happens-at-every-odd-count) leave open whether $F(N)-1=O(1/N)$.

The arguments below prove A and B together with the geometric restrictions behind them. [The proof of C](#8-records-with-at-most-two-areas) uses only the initial counting facts and the Pell construction.

## 1. Counts on a square

Both minima exist for each $N\ge2$. Start with the two halves of the square and bisect a largest tile by its altitude to the hypotenuse at each step. This increases the count by one and keeps at most two areas, in ratio two when both occur. In a minimizing sequence on the unit square with $R\le C$, every tile has area at least $1/(NC)$. Pass to a subsequence on which all labeled vertices converge. No triangle degenerates and an interior overlap in the limit would persist by continuity of strict barycentric inequalities. The total area is one and the finite union is closed, so the limit covers the square. Having at most two distinct areas is also closed, and the ratio is continuous here.

Normalize the shortest leg to one, the longest to $\rho=\sqrt R$, and let $W$ be the new side of the square. Write $s_i$ for the leg lengths. Then

$$
N\le S=\sum_i s_i^2=2W^2\le 1+(N-1)R . \tag{1}
$$

As in [Part 13, §1](pell.md#1-four-directions-and-two-readings-of-a-seam), propagation across positive-length contacts leaves just the two axial and the two diagonal directions. A tile of class $\mathrm A$ has axial legs. One of class $\mathrm B$ has diagonal legs.

Compare the two lists of whole edges along an internal straight seam. Split wherever both lists end edges at the same point, keeping a passing edge intact at every T-junction. Compare each pair of opposite walls as well. We call each comparison a group. Every whole tile edge is counted once. Two nonparallel internal groups cannot cross in both relative interiors, since a passing edge at such a crossing would obstruct a transverse ray. This convention is important in §4.

A group has common actual length $L$. Count a leg as $1$ and a hypotenuse as $\sqrt2$, and order the resulting formal lengths as

$$
U=u+\sqrt2 v\ge V=u'+\sqrt2 v',\qquad
(m,n)=(u-u',v-v'),\qquad g=U-V=m+\sqrt2 n .
$$

The four counts are nonnegative integers, and $L/\rho\le V\le U\le L$. A group is *mismatched* if $g>0$ and *pure* if one list consists of legs and the other of hypotenuses. For a mismatch,

$$
1\le |m^2-2n^2|\le U^2-V^2,\qquad
g\ge\frac1{|m-\sqrt2 n|}>\frac1{2U}. \tag{2}
$$

Indeed $|m-\sqrt2 n|\le U+V$. If the group is impure, then

$$
U+V-|m-\sqrt2 n|=2\min(u+\sqrt2 v',u'+\sqrt2 v)\ge2 .
$$

It follows that $U^2-V^2>1+1/U$ in this case.

### A pair with odd determinant

Let $n_{\rm A},n_{\rm B}$ be the class counts, with an extra subscript for the direction of the hypotenuse. The sums of the difference vectors in each direction, reduced modulo two, are

$$
\begin{array}{c|cccc}
 &\mathrm{horizontal}&\mathrm{vertical}&+&-\\ \hline
 &(n_{\rm A},n_{{\rm B},h})&(n_{\rm A},n_{{\rm B},v})&
 (n_{\rm B},n_{{\rm A},+})&(n_{\rm B},n_{{\rm A},-}).
\end{array} \tag{3}
$$

If $n_{\rm A}$ is odd, one diagonal sum is $(0,1)$ and both axial sums have first coordinate one. If $n_{\rm B}$ is odd the roles reverse. By bilinearity there is an axial group and a diagonal group whose difference vectors have odd determinant. Order the pair so that $D=m_1n_2-m_2n_1>0$. Put

$$
c_1=U_1-m_1=\sqrt2 v_1+u'_1,\qquad
c_2=V_2+m_2=\sqrt2 v'_2+u_2,\qquad
E=\frac S2(1-1/R)-1 .
$$

Both $c_i$ are nonnegative. Since the axial length is at most $W$ and the diagonal length at most $\sqrt2 W$,

$$
\begin{aligned}
\sqrt2 D+c_1g_2+c_2g_1
&=m_1g_2-m_2g_1+c_1g_2+c_2g_1\\
&=U_1U_2-V_1V_2\\
&\le U_1U_2(1-1/R)\le\sqrt2(1+E).
\end{aligned} \tag{4}
$$

In particular $E\ge0$, and the two loss terms sum to at most $\sqrt2 E$.

### Distances from the walls

An interior tile vertex lies at least $1/\sqrt2$ from each wall, by [Part 13, §4.1](pell.md#41-distance-from-a-wall). The proof also applies to any supporting line of a triangular half of the square once its bounding diagonal is a seam. An edge leaving the vertex toward that line has normal projection at least $1/\sqrt2$. If there is no such edge, a tile passing straight through the vertex must fill the open half-disk on that side. Its altitude to its passing edge gives the same bound. On a wall a genuine division point is at least one from the adjacent corners, since the intervening edges are whole.

Consequently a nonspanning axial group has length at most $W-1/\sqrt2$, or at most $W-\sqrt2$ with both ends interior. A diagonal group other than a complete diagonal has length at most $\sqrt2 W-1$. Indeed an interior endpoint loses at least $1/\sqrt2$ in horizontal projection. With both endpoints on the walls, a diagonal chord missing the corners loses at least one in projection. Opposite-wall comparisons always have length $W$.

## 2. A finite exclusion interval

Write $p=(N+1)/2$, $q=(N-1)/2$, $\delta=1/(100N^{3/2})$. Suppose $N\ge5$ is odd and $R\le p/q+\delta$. Equation (1) gives

$$
S<N+2+\frac1{100\sqrt N},\qquad
E\le\frac1{N+1}+\frac1{200\sqrt N}. \tag{5}
$$

For the second estimate, the function $(1+(N-1)r)(1-1/r)/2-1$ has value $1/(N+1)$ at $p/q$ and derivative at most $N/2$ for $r\ge1$. In particular

$$
2\sqrt S\,E<
2\sqrt{1+2.01/N}\left(\frac{\sqrt N}{N+1}+\frac1{200}\right)<1 ,
$$

since the right side decreases from its value at five.

Take the pair from (4). We have $D=1$. Every mismatched axial group is pure, since $U^2-V^2\le W^2(1-1/R)=1+E$ and impurity would give $U^2-V^2>1+1/W$. For the diagonal member of the pair, (2) on its axial partner gives $c_{\rm diag}\le2\sqrt S\,E<1$, hence $c_{\rm diag}=0$. Similarly $c_{\rm axis}\le2\sqrt{2S}\,E<\sqrt2$. On a pure group the corresponding $c_i$ is either zero or the sum of the two formal lengths, so $c_{\rm axis}=0$ as well.

Thus for positive integers $a,b,c,f$,

$$
(U_1,V_1)=(a,\sqrt2 b),\qquad (U_2,V_2)=(\sqrt2 c,f),\qquad ac-bf=1.
$$

Put $P=ac$, $Q=bf=P-1$. Then $P\le S/2<p+1$, so $P\le p$. With $x=a/(\sqrt2 b)$ and $y=\sqrt2 c/f$,

$$
R\ge\max(x^2,y^2)=xy+\max(x,y)|x-y|,\qquad xy=P/Q\ge p/q .
$$

If $af\ne2bc$, then $|x-y|\ge1/(\sqrt2 Q)>\delta$. Thus $af=2bc$, and

$$
(a^2-2b^2)(2c^2-f^2)=2(ac-bf)^2-(af-2bc)^2=2.
$$

Both factors are positive integers. If the first is one, $\gcd(a,2b)=1$ forces $a\mid c$, and $ac-bf=1$ gives $c=a,f=2b$. If the second is one, $\gcd(f,2c)=1$ gives $f\mid b$, hence $b=f,a=2c$. Thus $\{P,Q\}$ consists of a square and twice a square and the larger formal lengths of the two groups are $\sqrt P,\sqrt{2P}$.

Set $k=p-P$. Since $k/(Qq)=P/Q-p/q\le\delta$ we have $0\le k<\sqrt N/400$. In particular $P>N/4$ and $4P>2N+2-\sqrt N/100>S$. Hence the formal length $\sqrt{2P}$ exceeds $W$ and belongs to the diagonal group. Also

$$
W^2\le P+k+\tfrac12+(N-1)\delta/2
<\left(\sqrt P+1/\sqrt2\right)^2 .
$$

Thus its length is at least $\sqrt{2P}>\sqrt2W-1$, forcing a complete diagonal. The smaller formal length of this group is $\sqrt{2Q}$, whence

$$
p-\tfrac12=N/2\le W^2\le QR .
$$

If $k\ge1$, the right side is at most $(q-1)(p/q+\delta)<p-1/2$. Thus $k=0$ and $N=P+Q\in\mathcal P$. This excludes the closed interval up to $R_0(N)+\delta$ for every non-Pell count. Attainment of the minimum proves Theorem A.

## 3. What a bounded scaled excess forces

For the lower bound in Theorem B suppose there is a sequence of tilings with odd $N\notin\mathcal P$, $N\to\infty$, and

$$
N^{3/2}(R-R_0(N))\longrightarrow C<4\sqrt2 . \tag{6}
$$

Theorem A ensures $C\ge0$. In this section we need only finiteness of $C$. From (1) and (6),

$$
S=N+O(1),\qquad R=1+\frac2{N-1}+\frac{C+o(1)}{N^{3/2}},
\qquad E=\frac{C+o(1)}{2\sqrt N}. \tag{7}
$$

Take the pair in (4) for each tiling. Eventually $D=1$ and

$$
\frac{\sqrt2}{1-1/R}\le U_1U_2\le\frac S{\sqrt2}.
$$

Dividing by $N$, both extremes tend to $1/\sqrt2$. Since each factor has its own geometric upper bound,

$$
U_{\rm axis}\sim\sqrt{N/2},\qquad U_{\rm diag}\sim\sqrt N . \tag{8}
$$

By (2) and (4), $c_i=O(1)$, while $g_i\le U_i(1-1/\rho)=O(N^{-1/2})$. Thus $m_1=U_1-O(1)$, $m_2=-V_2+O(1)$ and $|m_i-\sqrt2 n_i|\sim2U_i$.

### The two exact integer vectors

Set $Q_i=m_i^2-2n_i^2$. These integers have opposite signs for large $N$, with $Q_1>0$. Since

$$
1\le |Q_i|\le U_i^2(1-1/R),
$$

(7) and (8) force absolute norm one on the axial group and one or two on the diagonal group. If both were one along a subsequence, we would have $g_i\sim1/(2U_i)$ and

$$
D=\frac{m_1g_2-m_2g_1}{\sqrt2}\longrightarrow
\frac{\sqrt2+1/\sqrt2}{2\sqrt2}=\frac34,
$$

which is impossible. Thus $Q_1Q_2=-2$, and the identity

$$
(m_1m_2-2n_1n_2)^2=Q_1Q_2+2D^2=0
$$

determines the second vector from the first. Write $a,b$ for the absolute components of the axial vector. Then $\varepsilon=a^2-2b^2=\pm1$. Since formal differences are positive, the axial and diagonal vectors respectively are

$$
z_1=\varepsilon(a,-b),\qquad z_2=\varepsilon(-2b,a). \tag{9}
$$

They form an integral basis, of determinant $\varepsilon$. Put

$$
P=\max(a^2,2b^2),\quad Q=P-1,\quad X=\sqrt P,\quad Y=\sqrt Q,
\qquad \eta=X-Y=\frac1{X+Y}.
$$

The formal differences in (9) are $\eta,\sqrt2\eta$, and their conjugates under $\sqrt2\mapsto-\sqrt2$ are $\varepsilon(X+Y),-\varepsilon\sqrt2(X+Y)$.

After canceling matching edge counts from the two lists, each remaining list contains just one edge type. Restoring the common counts gives

$$
\begin{aligned}
(U_{\rm axis},V_{\rm axis})&=(X+t,Y+t),\\
(U_{\rm diag},V_{\rm diag})&=(\sqrt2X+u,\sqrt2Y+u),
\end{aligned}\qquad
t,u\in\mathbb Z_{\ge0}+\sqrt2\,\mathbb Z_{\ge0}. \tag{10}
$$

The restored weights are bounded, since for the first group in determinant order their sum on either list is at most $c_1$ and for the second at most $c_2$. Pass to a subsequence where $t,u$ and the sign $\varepsilon$ are fixed. Write $v=u/\sqrt2$, $e=\min(t,v)$. The length and ratio bounds give

$$
W\ge X+\max(t,v),\qquad
R\ge\left(\frac{X+e}{Y+e}\right)^2 . \tag{11}
$$

### The order of the width error

By (8), $P\sim N/2$. As $P\le W^2\le p+1/2+o(1)$, eventually $P\le p$ by integrality. The squared ratio in (11) equals $P/Q+O(P^{-3/2})$, so

$$
0\le\frac{p-P}{Qq}=\frac PQ-\frac pq=O(N^{-3/2}).
$$

Consequently $p-P=O(\sqrt N)$ and $W^2-P=p-P+O(1)$. Thus $r_N=W-X$ is bounded. Pass to a further subsequence with $r_N\to r$. Expanding $Y=\sqrt{X^2-1}$ and using $q=W^2+O(1)$ gives

$$
\begin{aligned}
\left(\frac{X+e}{Y+e}\right)^2
&=1+\frac1{X^2}-\frac e{X^3}+O(X^{-4}),\\
R_0(N)&=1+\frac1{W^2}+O(X^{-4})
=1+\frac1{X^2}-\frac{2r_N}{X^3}+O(X^{-4}).
\end{aligned}
$$

Since $N^{3/2}/X^3\to2\sqrt2$,

$$
\boxed{r\ge\max(t,v),\qquad C\ge2\sqrt2(2r-e).} \tag{12}
$$

### Every other mismatch

Write the difference vector of any mismatch as $\alpha z_1+\beta z_2$, with integers $\alpha,\beta$. We have $U\le\sqrt2W$ and $\rho=1+1/(2X^2)+O(X^{-3})$. The difference and its conjugate satisfy, uniformly in the group,

$$
0<\alpha+\sqrt2\beta=\frac{U-V}{\eta}\le\sqrt2+o(1),\qquad
|\alpha-\sqrt2\beta|\le\frac{U+V}{X+Y}\le\sqrt2+o(1).
$$

Adding and subtracting shows $|\alpha|,|\beta|\le1$ eventually. The displayed inequalities leave only $(1,0)$ and $(0,1)$. Thus **every mismatch has vector $z_1$ or $z_2$**, including opposite-wall comparisons. The same calculation with upper bounds $1+o(1)$ in both places leaves only $(1,0)$.

## 4. Why both selected groups must span

We first prove $r\ge1$. If $r=0$, (11) gives $t=u=0$. As in §2 the selected diagonal has length at least $\sqrt2X>\sqrt2W-1$, so spans. Its smaller formal length gives $W^2\le QR$. If $P\le p-1$, the right side is at most

$$
(q-1)\left(p/q+O(N^{-3/2})\right)=p-1+o(1)<N/2,
$$

impossible. Thus $P=p$, contradicting the non-Pell assumption.

Now let $0<r<1$. All axial mismatches have vector $z_1$, since $z_2$ requires length at least $\sqrt2 X$. None can have a positive common weight, since the smallest positive weight is one and $W<X+1$. Thus each has length

$$
X\le L\le\rho Y=X+O(X^{-2}).
$$

In particular the wall pairs are balanced. If $k_h,k_v$ count horizontal and vertical mismatches then (3) gives

$$
(n_{\rm A},n_{{\rm B},h})\equiv k_h(a,b),\qquad
(n_{\rm A},n_{{\rm B},v})\equiv k_v(a,b)\pmod2 .
$$

Since $a$ is odd, $k_h,k_v$ have the same parity, making $n_{\rm B}$ even. Hence $n_{\rm A}$ is odd and both directions have an internal mismatch.

Choose one in each direction. Neither spans, and neither can have both ends interior since $W-\sqrt2<X$. Each therefore has a wall endpoint at least one from the adjacent corners. Its transverse coordinate belongs to $[1,W-1]$. Since $W-L\to r<1$, each segment contains the entire central interval $[1,W-1]$ in its relative interior in the longitudinal coordinate. These two groups cross in both relative interiors, which the splitting convention in §1 forbids.

We have proved $r\ge1$. By (6) and (12), $2r-e<2$, so $t,v>0$ and $r<2$. If the chosen diagonal did not span infinitely often, then along those indices the distance estimate would give $r\ge v+1/\sqrt2$. This would imply $2r-e\ge v+\sqrt2\ge3/\sqrt2>2$. Likewise a nonspanning axial group would imply $2r-e\ge t+\sqrt2\ge1+\sqrt2$. Hence both selected groups eventually span, counting a wall pair as spanning. Their lengths give

$$
X+t\le W\le\rho(Y+t),\qquad X+v\le W\le\rho(Y+v).
$$

Both intervals have width $O(X^{-2})$, so $r=t=v$. The positive weights $t<2$ are only $1,\sqrt2$. We are left with

$$
(t,u)=(1,\sqrt2)\quad\text{or}\quad(\sqrt2,2),\qquad
W=X+t+O(X^{-2}). \tag{13}
$$

No mismatch anywhere can now be pure. A pure mismatch of either vector gives $R\ge P/Q$, and the expansion leading to (12) with common weight zero would give $C\ge4\sqrt2\,r\ge4\sqrt2$. Thus mismatches of the two vectors need lengths at least $X+1$ and $\sqrt2 X+1$, respectively.

## 5. The two triangular halves

The selected diagonal separates the square into two tiled triangles. We treat the two rows of (13) together. The letter $d$ records which class supplies the common edges in the selected comparisons. In each row call that class the *common class*. Let $j$ count the corresponding Pell parameter as indicated, and define $\sigma$ by the table.

| $d=t^2$ | Common class | $j$ | $\sigma$ | Other parameter $j'$ |
| --- | --- | --- | --- | --- |
| $1$ | $\mathrm A$ | $a$ | $\varepsilon$ | $b$ |
| $2$ | $\mathrm B$ | $b$ | $-\varepsilon$ | $a$ |

Put

$$
z=\sqrt d\,j,\qquad K=j+1,\qquad H=\sqrt d\,K=z+\sqrt d.
$$

The two numbers $a,\sqrt2 b$ are $z,\sqrt{z^2-\sigma}$ in some order. Thus (13) gives

$$
W=H+\frac{1-\sigma}{4z}+O(z^{-2}),\qquad
W^2=H^2+\frac{1-\sigma}{2}+o(1).
$$

Since $N\le2W^2\le N+2+o(1)$, $N$ is odd and $H^2$ is integral, the only possibility for large $N$ is

$$
N=2H^2-\sigma . \tag{14}
$$

The two sides of the main diagonal have the following counts, by (9) and (10). We name the halves by these boundary lists only.

| $d$ | Pure side of the diagonal | Mixed side of the diagonal |
| --- | --- | --- |
| $1$ | $K$ hypotenuses of $\mathrm A$ | One hypotenuse of $\mathrm A$ and $2b$ legs of $\mathrm B$ |
| $2$ | $2K$ legs of $\mathrm B$ | Two legs of $\mathrm B$ and $a$ hypotenuses of $\mathrm A$ |

### Which internal groups survive?

In each half use coordinates $(0,0),(W,0),(0,W)$, keeping the classes unchanged. An internal axial group has length at most $W-1/\sqrt2$. With an interior endpoint this follows from the distance bound of §1, and a complete internal axial chord starts at a division point at least one from the adjacent corner of a leg. A group of positive slope has length at most $W/\sqrt2$. An internal group of negative slope lies on $x+y=c<W$ with $c\le W-1$. Indeed an interior endpoint has distance at least $1/\sqrt2$ from the main diagonal. If both endpoints lie on the legs, use their distances from the acute corners. Its length is therefore at most $\sqrt2(W-1)$.

In both rows of (13),

$$
W-1/\sqrt2<X+1,\qquad W/\sqrt2<X,\qquad
\sqrt2(W-1)<\sqrt2 X+1
$$

for large $N$. By the final observation of §4 the only possible internal mismatches are parallel to the main diagonal and have vector $z_1$. The cut along that diagonal leaves every other group intact on its own side, since a transverse intersection of two seams was already a splitting point.

### Recovering the boundary edge counts

The formal length $T$ of either leg of the triangular half satisfies $W/\rho\le T\le W$. As $W=X+\sqrt d+O(X^{-2})$ and $W/\rho=Y+\sqrt d+O(X^{-2})$, we have

$$
T-H\in
\begin{cases}
[-\eta,0]+O(X^{-2})&(\sigma=1),\\
[0,\eta]+O(X^{-2})&(\sigma=-1).
\end{cases}
$$

Here the interval notation allows an error of the indicated size at each endpoint. The conjugate of $T-H$ has absolute value at most $T+H$, as both formal lengths have nonnegative coefficients of $1,\sqrt2$. A nonzero difference of order $O(X^{-2})$ is impossible since its integral norm would tend to zero. Thus if nonzero its sign is $-\sigma$. The absolute difference divided by $\eta$ and the absolute conjugate divided by $X+Y$ are at most $1+o(1)$. By the integral basis test at the end of §3 its absolute value must be $\eta$. Hence

$$
T=H\quad\text{or}\quad H-\sigma\eta .
$$

In row one these options are $K$ and $1+\sqrt2 b$, and in row two they are $\sqrt2 K$ and $a+\sqrt2$. Thus each leg has either $K$ or one edge of the common class.

In a given half let $L_x,L_y$ count such edges on its two legs, and $J$ on its hypotenuse. Sum the counterclockwise edge vectors of just the common-class tiles after dividing each tile's vectors by its own leg length. Each tile contributes zero. Internal balanced groups cancel separately by class. On an internal mismatch of negative slope the common-class count difference is $\pm j'$ by (9). On a leg each common-class edge contributes length $\sqrt d$, while on the hypotenuse each contributes coordinate magnitudes $1/\sqrt d$. Multiplying by $\sqrt d$ and comparing the two coordinates gives

$$
L_x=L_y,\qquad dL_x-J\equiv0\pmod{j'}.
$$

Here $L_x,L_y\in\{1,K\}$ and $J\in\{d,dK\}$. Since $j'>1$ eventually and $\gcd(dj,j')=1$ by the Pell equation, $j'$ cannot divide $d(K-1)$. Thus $dL_x=dL_y=J$. In particular the mixed half has **one common-class edge on each leg**.

## 6. A weighted area identity

Give class $\mathrm A$ weight $\lambda_{\rm A}=a$ and class $\mathrm B$ weight $\lambda_{\rm B}=\sqrt2 b$. Thus the common class has weight $z$ and the other has weight $\sqrt{z^2-\sigma}$. On each triangular half,

$$
\sum_i s_i^2=W^2,\qquad
\sum_i\lambda_i s_i=
\begin{cases}
WzH&\text{in the pure half},\\
W(zH-\sigma)&\text{in the mixed half}.
\end{cases} \tag{15}
$$

For the second identity, multiply the signed double area of each tile by $\lambda_i/s_i$. On a fixed line the determinant of two endpoints is a constant times their signed distance along the line. Thus after division by $s_i$ the edge weights on that line are just $1,\sqrt2$ times the class weights. Balanced internal groups cancel. Every other internal group has differences of $b$ hypotenuses of $\mathrm A$ against $a$ legs of $\mathrm B$, up to reversal. Their weights cancel since $a\sqrt2 b=(\sqrt2 b)a$.

The two boundary legs lie on the axes and contribute zero. On the hypotenuse a class $\mathrm A$ hypotenuse contributes $Wa$ and a class $\mathrm B$ leg contributes $Wb$. The table in §5 gives, after division by $W$, the pure and mixed totals $aK,a+2b^2$ in row one and $2bK,2b+a^2$ in row two. These are exactly (15).

### Counts in the two halves

The number of tiles in either half is at least

$$
W^2/R=H^2-\frac{1+\sigma}{2}+o(1),
$$

by (7) and (13). The right side without the error is integral, so the same lower bound without the error holds eventually.

If $\sigma=1$, every weight is at most $z$. By Cauchy–Schwarz in the pure half, $(zH)^2\le\sum\lambda_i^2$, forcing at least $H^2$ tiles. If $\sigma=-1$, every weight is at least $z$, and $s_i\ge1$. Thus the pure half has at most $WH=H^2+1/2+o(1)$ tiles. In either case (14) and the lower bound on both halves force exactly $H^2$ tiles in the pure half and $H^2-\sigma$ in the mixed half.

Let $n$ count the common-class tiles in the mixed half. Set $D_*=zH-\sigma$. Since $(H-z)^2=d$, its squared weights sum to

$$
\sum_i\lambda_i^2=(z^2-\sigma)(H^2-\sigma)+\sigma n
=D_*^2+\sigma(n-d). \tag{16}
$$

For $\sigma=-1$, Cauchy–Schwarz in (15) gives $D_*^2\le\sum\lambda_i^2$, hence $n\le d$.

For $\sigma=1$, rescale the mixed half to leg $H$, writing $x_i=Hs_i/W$. The factor is $1+O(z^{-3})$. Thus

$$
1-O(z^{-3})\le x_i\le1+\frac1{2z^2}+O(z^{-3}).
$$

Using $\sum x_i^2=H^2$, $\sum\lambda_i x_i=HD_*$ and (16) yields the exact identity

$$
\sum_i\left(x_i-\frac{\lambda_i}{z}\right)^2
=H^2-\frac{2HD_*}{z}+\frac{D_*^2+n-d}{z^2}
=\frac{n+1-d}{z^2}.
$$

Each $\lambda_i/z$ is either one or $\sqrt{1-z^{-2}}=1-1/(2z^2)+O(z^{-4})$. Thus each absolute difference is at most $z^{-2}+O(z^{-3})$, uniformly. There are $H^2-1\sim z^2$ summands. Consequently $n+1-d\le1+o(1)$, so $n\le d$ eventually for this sign too.

### The last geometric contradictions

In row one the mixed half has just one $\mathrm A$ edge on each of its three sides. A single $\mathrm A$ tile providing all three edges would lie on the three supporting lines of the half and would be the entire half. There are also $\mathrm B$ tiles. Hence $n\ge2$, contradicting $n\le1$.

In row two the two $\mathrm B$ legs on the hypotenuse must come from distinct tiles, as a tile's legs are perpendicular. Thus $n=2$. Each of these tiles also provides one of the two $\mathrm B$ hypotenuses on the boundary legs of the half. It therefore occupies an acute corner, the intersection of the two relevant supporting lines. Each tile has a remaining leg on an internal line of positive slope. Those lines are distinct for large $W$, since the tiles have bounded diameters and lie at opposite acute corners. Neither remaining leg can be balanced by a $\mathrm B$ edge on the other side of its line. This contradicts balance of all positive-slope groups in §5.

Both alternatives in (13) are impossible. This proves the lower bound $4\sqrt2$ for the liminf.

## 7. A sequence attaining the lower limit

Take $a+b\sqrt2=(3+2\sqrt2)^j$ for $j\ge1$, so $a^2-2b^2=1$. Put $k=a+1$. Tile a square of side $k$ by a unit square grid split along ascending diagonals. In the lower left $a$ by $a$ square keep the $a^2$ triangles below its main diagonal. Replace the other half by a triangular grid of order $b$ and bisect every small triangle by its altitude to the hypotenuse. This gives $2b^2=a^2-1$ triangles of leg $a/(\sqrt2 b)$. The construction is the [two halves of a Pell square](pell.md#93-direct-constructions-and-the-first-counts) with one additional row and column. It uses just two areas. Now

$$
N=2k^2-1,\qquad
R=\frac{a^2}{a^2-1},\qquad
R-R_0(N)=\frac{2a+1}{(a^2-1)(a^2+2a)} .
$$

Here $a$ is odd, hence $N\equiv7\pmod8$. Every Pell count is $1$ or $3$ modulo eight since its square term is odd. As $N/a^2\to2$, the scaled excess tends to $4\sqrt2$. Together with §6 this proves Theorem B. In fact both $F(N)$ and $F_2(N)$ have scaled excess tending to this value on this sequence, since $F(N)\le F_2(N)\le R$ there. This does not require finite-count optimality of the construction.

## 8. Records with at most two areas

Put

$$
P_j=\max(a_j^2,2b_j^2),\qquad Q_j=P_j-1,\qquad
M_j=2P_j-1,\qquad r_j=P_j/Q_j.
$$

The [Pell construction](pell.md#93-direct-constructions-and-the-first-counts) gives $F_2(M_j)=r_j$. It remains to show that no odd count below $M_{j+1}$ gives a ratio smaller than $r_j$.

### Lengths required by the two classes

For odd $N$ there is an axial mismatch by (3). Suppose first that both classes occur. Apply the argument of the [rational coordinate lemma](08-diameter.md#a-rational-coordinate-lemma) to $[0,W]^2$. Take any rational-linear map from the rational span of all vertex coordinates to $\mathbb R$ that sends $W$ to zero. Apply it to both coordinates. The four allowed slopes are preserved on all noncollapsed segments. Closure on the three axes of each triangle makes its three vector multipliers equal, so its signed area stays nonnegative. These areas add to zero by cancellation along subdivided edges, since each wall maps into a coordinate axis. Thus all tile edges collapse. As this holds for every such map, all original edge coordinates are rational multiples of $W$.

Consequently a leg of class $\mathrm A$ divided by a leg of class $\mathrm B$ is $\sqrt2$ times a rational number. The classes cannot share a size. With at most two sizes each class therefore has one.

By rescaling we may take the $\mathrm A$ leg length to be $b$ and the $\mathrm B$ hypotenuse length to be $a$ with coprime positive integers $a,b$. In an axial mismatch the signed counts satisfy $bm+an=0$, so the difference is a nonzero multiple of $(a,-b)$. One side has at least $a$ legs of length $b$, giving $W\ge ab$. The two tile areas are $b^2/2,a^2/4$. Both occur, hence $W^2<N\max(2b^2,a^2)/4$. With $D=a^2-2b^2$ this gives

$$
N>2\min(a^2,2b^2),\qquad N(R-1)>2|D|. \tag{17}
$$

If only one class occurs, an axial mismatch compares edges of a single kind. Equal actual lengths with unequal counts force the two sizes of this edge to have rational ratio. Write the lengths as coprime integers $p>q$ after rescaling. Their signed counts are a nonzero multiple of $(q,-p)$, so $W\ge pq$. Both sizes occur. The larger area is $p^2/2$ for class $\mathrm A$ and $p^2/4$ for class $\mathrm B$. Thus $N>2q^2$ or $N>4q^2$, respectively. Since $R-1=(p^2-q^2)/q^2>2/q$, we obtain

$$
R-1>2\sqrt{2/N}\quad(\mathrm A),\qquad R-1>4/\sqrt N\quad(\mathrm B). \tag{18}
$$

### Small norms

For coprime $a,b$, $0<|a^2-2b^2|<7$ implies $|a^2-2b^2|\in\{1,2\}$. Squares modulo eight exclude $\pm3,\pm5$. Divisibility by four would force both integers even, while divisibility by three forces both divisible by three.

For absolute norm one, $(a,b)$ is a Pell pair of index $k$, hence $R=r_k$ and $N>2Q_k$ by (17). For absolute norm two, $a=2u$ is even and $b$ is odd. Then $|b^2-2u^2|=1$, giving a Pell pair $(b,u)$ of some index $k$. The two squared quantities $a^2,2b^2$ are now twice the Pell quantities in reverse order. Again $R=r_k$, and $N>4Q_k$. In both cases $N\ge M_k$.

### The record cannot improve between successive Pell counts

For $j\ge2$ the recurrence $M_{j+1}=6M_j-M_{j-1}$ follows by writing $M_j$ as the rational part of $(3+2\sqrt2)^j$. Consequently

$$
P_{j+1}=6P_j-P_{j-1}-2,\qquad
\frac{P_{j+1}}{P_j-1}<6+\frac4{P_j-1}<7
$$

since $P_j\ge9$. Suppose an odd $N<M_{j+1}$ gives $R<r_j$. In the single-class case (18) gives

$$
R-1>\frac{2}{\sqrt{P_{j+1}}}>\frac1{P_j-1}
$$

because $P_{j+1}<6P_j<4(P_j-1)^2$. In the mixed case (17) gives $|D|<N(R-1)/2<P_{j+1}/(P_j-1)<7$. The small-norm argument then gives $R=r_k$ for some $M_k\le N<M_{j+1}$. This means $k\le j$, hence $r_k\ge r_j$, again impossible.

For $3\le N<17$ the target is $R\ge2$. In the single-class case $N>2q^2$ forces $q\le2$, so $p/q\ge3/2$. In the mixed case $R<2$ requires $b<a<2b$. For $b=1$ there is no such integer. For $b=2$ only $a=3$ works, giving $N>16$ by (17). For $b\ge3$ we have $a\ge4$ and $N>32$. This proves Theorem C, including its first interval.

In particular the construction of §7 is optimal at its exact count **among tilings with at most two areas**. Indeed, for its Pell pair $(a,b)=(a_{2j},b_{2j})$,

$$
M_{2j}=2a^2-1<2(a+1)^2-1<2(a+2b)^2+1=M_{2j+1}.
$$

The record gives the lower bound $r_{2j}$, which that construction attains. We make no claim of finite-count optimality with an unrestricted number of areas.

Another consequence, taking $N=M_{j+1}-2$ and using $P_{j+1}/P_j\to3+2\sqrt2$, is

$$
\limsup_{\substack{N\to\infty\\ N\ \mathrm{odd}}}N(F_2(N)-1)
\ge \lim_{j\to\infty}\frac{M_{j+1}-2}{P_j-1}=6+4\sqrt2 .
$$

This is a necessary lower bound on the constant in an all-count inverse-linear upper estimate with only two areas. The existence of such an upper estimate remains open here.

## 9. What happens at every odd count?

The lower limit in Theorem B is only one side of the picture. With no restriction on the sizes,

$$
\limsup_{\substack{N\to\infty\\ N\ \mathrm{odd}}} N(F(N)-1)\ge3+2\sqrt2,\qquad
\limsup_{\substack{N\to\infty\\ N\ \mathrm{odd}}} \sqrt N(F(N)-1)\le4\sqrt2 . \tag{19}
$$

In particular the quantity in Theorem B is unbounded along other non-Pell counts. We do not know whether $F(N)-1=O(1/N)$ for all odd counts.

### A gap in the lengths of one wall

Write $\mathcal S=\mathbb Z_{\ge0}+\sqrt2\,\mathbb Z_{\ge0}$. The formal length $U$ of any one wall belongs to $\mathcal S$. By $U\le W\le\rho U$ and $N\le2W^2\le NR$,

$$
R\ge\max\left\{\frac{2U^2}{N},\frac{N}{2U^2}\right\}. \tag{20}
$$

Take $a^2-2b^2=1$ with $a,b$ positive integers and set $c=a+2b$, $d=a+b$. For integers $0\le r<c$ and $b\le s<c$, two consecutive elements of $\mathcal S$ are

$$
L=r+\sqrt2s,\qquad H=r+a+\sqrt2(s-b).
$$

Indeed if $L+m+\sqrt2 n\in\mathcal S$ with $m,n$ integral were strictly between them, we would have $m,n>-c$. Since $ad-bc=1$, write $(m,n)=k(a,-b)+l(-c,d)$ with $k,l$ integral. The corresponding increments $a-\sqrt2b$ and $\sqrt2d-c$ are both positive. For $k\ge1,l\ge0$ the increment is at least $H-L$, and for $k,l\le0$ it is nonpositive. The other two cases give $m\le-c$ or $n\le-b-d=-c$.

### Putting an odd count near the midpoint

To preserve the constant in (19) we need an error tending to zero after squaring the midpoint. Let

$$
u+v\sqrt2=(3+2\sqrt2)^j,\qquad
A+B\sqrt2=(u+v\sqrt2)^2,\qquad
a+b\sqrt2=(3-2\sqrt2)(A+B\sqrt2)
$$

for $j\ge1$. Then $c=2B-A$. Choose $r=c-v$ and $s=c-1$. These are in range since $c-v=4v(u-v)-1-v>0$ and $c-b=d$. Put $e=u-\sqrt2v$ and $h=A-\sqrt2 B=e^2$. The gap and midpoint are

$$
g=H-L=(3+2\sqrt2)h,\qquad z=\frac{L+H}{2}=A-v-\sqrt2-\frac h2.
$$

The choice of a square above gives explicit odd counts

$$
N_j=2(A-v)^2-8B+4u+3\sim 2A^2.
$$

Expanding and using $Ah=(1+h^2)/2$ gives

$$
z^2-\frac{N_j}{2}=-2e+(v-\sqrt2)h-\frac{h^2}{4}=o(1),
$$

since $ve$ stays bounded. Hence $N_j-2L^2$ and $2H^2-N_j$ both tend to $3+2\sqrt2$, as $2zg\to3+2\sqrt2$. For large $j$ we have $L<\sqrt{N_j/2}<H$. Every formal wall length is at most $L$ or at least $H$. Thus (20) gives

$$
F(N_j)\ge\min\left\{\frac{N_j}{2L^2},\frac{2H^2}{N_j}\right\},\qquad
\liminf_j N_j(F(N_j)-1)\ge3+2\sqrt2 .
$$

This proves the first inequality of (19). Since $N(R_0(N)-1)\to2$, the $N_j$ eventually lie outside $\mathcal P$ and $N_j^{3/2}(F(N_j)-R_0(N_j))\to\infty$.

### An upper bound for each count

Apply [Part 12, §12.7, the construction for (21)](refinements.md#127-prescribing-one-rectangle) with equal legs and a single cell. For $k=\lfloor\sqrt{N/2}\rfloor\ge3$ it gives

$$
F(N)\le\left(1+\frac1{\lfloor(k-1)/2\rfloor}\right)^2
\le \left(\frac{k}{k-2}\right)^2.
$$

This proves the second inequality of (19). It also yields $F(N)-1<10/\sqrt N$ for every odd $N\ge3$. For $N<100$ use $F(N)\le2$ by bisection. For $k=7$ use the first estimate and $N<128$. For $k\ge8$ the second estimate gives

$$
\sqrt N(F(N)-1)<4\sqrt2\,\frac{k^2-1}{(k-2)^2}\le 7\sqrt2<10 .
$$

The construction can use more than two areas. Neither this argument nor the records of §8 give an inverse-linear upper bound for each individual count.
