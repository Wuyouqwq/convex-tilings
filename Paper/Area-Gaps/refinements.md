# 12. Fixed right triangles and the role of the frame

[Contents](README.md) · [Previous — Choosing the integers](10-parameters.md)

The half-area argument in [Part 1](00-theorem.md) gives $R-1\ge 1/m$ when some whole tiles cover half the area. Can a single right triangle in a single rectangle beat this bound infinitely often? Yes. The example below keeps even the regions occupied by each of the two sizes fixed.

There is a second question. With the triangle fixed and the frame free to vary, how small can $N(R-1)$ become? For rational leg ratios we give an elementary lower bound of order $1/\log N$ with no restriction on the scales. We also prove a diameter bound that retains information about the scales, and give constructions for every sufficiently large odd count in bounded families of frames.

Throughout, $N=2m+1\ge3$, $t=\sqrt R$, and the frame is a parallelogram of area $F$ and diameter $L$. Write

$$
D=a^2+b^2,\qquad c=\sqrt D,\qquad K=L^2/F,
$$

where $a,b$ are the coprime positive integer legs of the prototile unless otherwise stated. The larger diagonal has squared length at least the sum of the squared sides, so $K\ge2$. In a rectangle of aspect ratio $\tau$ we have $K=\tau+\tau^{-1}$. A triangular grid of order $k$ divides a triangle into $k^2$ copies of relative scale $1/k$.

## 12.1. Two sizes in one fixed rectangle

**Theorem 5.** For legs $476,197$ and a fixed rectangle of aspect ratio $398189/54963$, infinitely many odd counts admit two sizes with

$$
m(R-1)<1,\qquad m(R-1)\longrightarrow\frac{111094731}{126323260}.
$$

In particular no collection of whole tiles in any of these tilings has half the area.

**The first tiling.** Take

$$
\begin{gathered}
a=476,\quad b=197,\quad D=265385,\quad
h=197,\quad j=85,\quad w=a-h=279,\\
p=2776172,\qquad q=5389,\qquad
p^2=7707130973584,\qquad Dq^2=p^2+1.
\end{gathered}
$$

Cut $[0,a]\times[0,b]$ along $x=ay/b$. Use local coordinates $(\xi,\upsilon)=(a-x,y)$ in the lower right half and $(x,b-y)$ in the upper left. Each half is given by $\xi,\upsilon\ge0$ and $\xi/a+\upsilon/b\le1$. At the local origins remove rectangles of width $h$ and respective heights $j$ and $b-j$. We describe the tilings of the two remainders separately.

**Lower right.** Magnify the local coordinates by $p$. Start with a triangular grid of order $p$, using $a$ by $b$ cells split parallel to the large hypotenuse, with half-cells along it. The rectangle based at the origin of width $5833ab$ and height $2517ab$ lies inside the triangle since

$$
5833b+2517a=2347193<p.
$$

Both dimensions are multiples of $ab$. Retile this rectangle with $b$ by $a$ cells, splitting each perpendicular to the large hypotenuse. The rectangle to remove fits inside it and has dimensions

$$
hp=2776172b,\qquad jp=495745a.
$$

Thus we remove whole cells. Restoring the scale leaves

$$
n_p=p^2-2\cdot2776172\cdot495745=4954584197304
$$

triangles of scale $1/p$.

**Upper left.** Put $X=q\xi$, $Y=q\upsilon$, and apply the similarity

$$
(u,v)=(aX-bY,bX+aY).
$$

The removed rectangle in $(X,Y)$ has width $H=qh=1061633$ and height $T=q(b-j)=603568$. In the new coordinates the top edge is at $v=abq$ and the lower boundary runs through

$$
(-b^2q,abq),\quad(-bT,aT),\quad(aH-bT,bH+aT),\quad
(aH,bH),\quad(a^2q,abq).
$$

Over each of the four consecutive horizontal intervals fill up to the higher endpoint of the sloping edge. The legs of these four triangles are $a,b$ times the respective integers

$$
bq-T=458065,\quad H=1061633,\quad T=603568,\quad aq-H=1503531.
$$

Grid each to the corresponding order. The space left above the middle two triangles is a rectangle of width and height

$$
aH+bT=624240204=6657ab,\qquad
abq-bH-aT=8897239=40a+45067b.
$$

Use $40$ strips of height $a$ with cells of width $b$ and $45067$ strips of height $b$ with cells of width $a$. Splitting the cells gives $2\cdot6657(40a+45067b)=118457840046$ triangles. The total at scale $1/(qc)$ after undoing the similarity and magnification is

$$
n_q=458065^2+1061633^2+603568^2+1503531^2+118457840046
=4080245809545.
$$

**Joining the pieces.** Translate the upper left remainder by $(w,0)$. Since $h<aj/b<w$, below $y=j$ the two horizontal sections meet at $x=w$ and above it they meet at $x=a$. Their union is $[ay/b,ay/b+w]$. Taking closures gives a parallelogram.

As in [Part 10](09-staircases.md), the orthogonal map $(x,y)\mapsto(ax+by,bx-ay)/c$ puts its vertices at

$$
(0,0),\quad(aw,bw)/c,\quad(D+aw,bw)/c,\quad(D,0)/c.
$$

The two missing corners of the bounding rectangle are triangles of scale $w/c$. A grid of order $qw$ in each gives the second scale. The rectangle has sides $(D+aw)/c=398189/c$ and $bw/c=54963/c$. We obtain

$$
\begin{aligned}
N&=n_p+n_q+2(qw)^2=13556040942771,\qquad m=6778020471385,\\
R-1&=1/p^2,\qquad m(R-1)<0.880 .
\end{aligned}
$$

As a check, the two uncapped areas are $n_p ab/(2p^2)=ab/2-hj$ and $n_q ab/(2Dq^2)=ab/2-h(b-j)$. Each cap adds $abw^2/(2D)$.

**Keeping the rectangle fixed.** For $r\ge0$ put

$$
p_r+q_r c=(p+qc)^{2r+1}.
$$

The norm stays $-1$. Both $p_r/p$ and $q_r/q$ are odd integers. In the binomial expansions after division, $p^2$ is even and $Dq^2$ odd, leaving just one term modulo two with coefficient $1$ or $2r+1$. Grid each tile to the order given by its own quotient. The count $N_r=2m_r+1$ stays odd and the two scales become $1/p_r$ and $1/(cq_r)$.

Both squared denominators increase by $p_r^2-p^2$. Consequently

$$
C=\frac{n_p}{p^2}+\frac{n_q+2(qw)^2}{Dq^2}=\frac{2F}{ab}
\le\frac N{p^2}<2,\qquad
N_r=N+C(p_r^2-p^2).
$$

It follows that $N_r-2p_r^2\le N-2p^2<0$, and

$$
m_r(R_r-1)=\frac{m_r}{p_r^2}<1,\qquad
\lim_{r\to\infty}\frac{m_r}{p_r^2}
=\frac{F}{ab}=\frac{w(D+aw)}{aD}=\frac{111094731}{126323260}.
$$

This proves Theorem 5.

## 12.2. A diameter estimate with several scales

Assume $c$ irrational. Rotate one leg to the horizontal. Call an axis H if its unit vectors have rational coordinates, and U if their coordinates are in $c\mathbb Q$. Passing from a leg to the hypotenuse switches the class, since the turn is given up to a quarter-turn by $(a\pm ib)/c$. The contact argument in [Part 9](08-diameter.md) therefore gives just these two classes. Name a tile by the class of its legs. A class may contain many different pairs of perpendicular axes.

Normalize the **largest** scale to one, so $1/t\le s_i\le1$. By the rational coordinate lemma in Part 9, all nonzero edge coordinates span one rational line. Comparing a leg in each class shows that a U scale divided by an H scale is $c$ times a rational number.

**Theorem 6.** Suppose the H tiles have one common scale $s$. Write the U scales as $s_i=scq_i/p_i$ in lowest terms and put

$$
p=\operatorname{lcm}_i p_i,\qquad g=\gcd(p,D),\qquad
B=\frac{g^2}{\gcd(g^2,D)} .
$$

Take the empty least common multiple to be one. Then

$$
\boxed{\displaystyle
N(R-1)\ge\min\left\{\frac{4N^2}{(N-1)^2},\frac{2D}{abBK}\right\}
\ge\frac4{BK}.} \tag{1}
$$

For a square with $B=1$ one has $R-1\ge1/m$. If also $g=1$, equality is possible precisely for $a=b=1$ and counts satisfying $\{m,m+1\}=\{n^2,2z^2\}$ for positive integers $n,z$.

**A comparison with nonzero net length.** Use the comparisons of [Part 2](01-boundary.md). Compare the chains of whole edges along an interior segment, cutting at a common endpoint of both chains and continuing through a one-sided T-junction. Also compare each pair of opposite frame sides. Each comparison has two chains of the same length $X\le L$. Signs are the directions of the counterclockwise tile boundaries along the chosen axis.

In an H comparison only H legs and U hypotenuses occur. Write $\ell$ for the signed sum of the unscaled leg lengths and $Y$ for the signed sum of the scales of the hypotenuses. Thus

$$
s\ell+cY=0,\qquad Y/s=cM/p,\qquad M\in\mathbb Z.
$$

Since $\ell$ is integral, $p\mid DM$. Hence

$$
Y/s=cz/g,\qquad (Y/s)^2=Dz^2/g^2\in B^{-1}\mathbb Z\qquad(z\in\mathbb Z). \tag{2}
$$

Suppose first that every such $Y$ vanishes. The H legs then balance along each axis. Group H tiles by their pairs of leg axes. In coordinates along a pair the two directed legs of each tile, divided by $s$, sum to a Gaussian unit times $a+ib$ or $a-ib$. If both legs are odd, divide all these numbers by $1+i$. Each summand now has odd norm and thus reduces to $1$ modulo $1+i$. Their sum vanishes, so the number of H tiles is even. The odd number of U tiles splits into two groups with equal scale sums, since every U hypotenuse occurs once in the comparisons. If the smaller group has $r\le m$ members, then $r\ge(r+1)/t$. Thus $t\ge(m+1)/m$, giving the first bound inside the minimum in (1).

**Controlling cancellation.** Otherwise choose a comparison with $Y\ne0$. Let $A,C$ be the sums of the U scales in its two directions, oriented so $Y=A-C>0$. Both are at most $X/c$. Write $n$ for the signed count of these hypotenuses and $y=Y/s$. Each unsigned count is between its scale sum and $t$ times that sum. It follows that

$$
n,y\in[A-tC,tA-C].
$$

If the left endpoint is nonnegative, the range of the square function on this interval has length $(R-1)(A^2-C^2)$. Otherwise its length is $(tA-C)^2\le(t-1/t)^2A^2$. Both are at most $(R-1)A^2$. Since $y$ is irrational, (2) gives

$$
\frac1B\le |n^2-y^2|\le(R-1)A^2
\le\frac{R-1}{D}X^2
\le\frac{R-1}{D}KF
\le\frac{R-1}{D}\frac{KNab}{2}. \tag{3}
$$

This proves (1) since $D\ge2ab$ and $K\ge2$.

The calculation is local. Even with several scales in both classes it suffices to find one comparison with $Y\ne0$ and a number $\sigma\in[1/t,1]$ for which $(Y/\sigma)^2$ is rational and is not a rational square. Then (3) holds with $y=Y/\sigma$ and $B$ the reduced denominator of $y^2$. In particular, if all H legs in this comparison point the same way, take $\sigma$ to be the average of their scales weighted by their unscaled lengths. Then $y^2=\ell^2/D$.

**The integer step for a square.** Assume $B=1$ and $R-1\le1/m$. The balanced case above is already excluded. We have $R>1$ by (3), so $F<Nab/2$ and

$$
A^2\le X^2/D\le 2F/D<m+\tfrac12.
$$

If $C>0$ then $C\ge1/t$. In the two interval cases above, the ranges of the square function have lengths strictly less than, respectively,

$$
(R-1)(m+\tfrac12-1/R)\le1,\qquad
\frac{(R-1)^2}{R}(m+\tfrac12)\le\frac{m+1/2}{m(m+1)}<1.
$$

Both contradict (3). Thus $C=0$, and $[A^2,RA^2]$ contains the two distinct positive integers $n^2,y^2$. In particular $A^2\ge1/(R-1)\ge m$, while $RA^2<(1+1/m)(m+1/2)\le m+2$. The two integers must be $m,m+1$. Hence $A^2=m$ and $R-1=1/m$.

When $g=1$, (2) gives $m\ge D-1$. But $m=A^2<Nab/D$ gives $m(a-b)^2<ab$. For unequal legs this contradicts $D-1\ge2ab$. Thus $a=b=1$ and the counts have the stated form. Conversely, grid one half of a unit square to order $n$ and the other to order $z$, then bisect every triangle of the second half by its altitude to the hypotenuse. The counts are $n^2,2z^2$ and the gap is $1/m$. Taking the second leg pair as H gives $g=1$ since $n$ is odd. This finishes the proof.

**One scale in each class.** Suppose both classes occur and $s_{\rm U}/s_{\rm H}=cq/p$ with $\gcd(p,q)=1$. Set

$$
g=\gcd(p,D),\quad h=D/g,\quad P=p/g,\quad
e_0=|gP^2-hq^2|.
$$

In either choice of horizontal class some comparison has $Y\ne0$, since an odd number of equal scales cannot split into equal sums. Now $\ell+(hq/P)n=0$ and $\gcd(P,hq)=1$, so $P\mid n$. Consequently

$$
|n^2-y^2|=n^2\left|1-\frac{hq^2}{gP^2}\right|\ge e_0/g.
$$

Exchanging classes gives the reciprocal ratio $cP/(hq)$ in reduced form and interchanges $g,h$ since $\gcd(g,q)=1$. Taking the stronger estimate in (3) and using $F<Nab/2$ gives

$$
\boxed{\displaystyle KN(R-1)>\frac{2D}{ab}\frac{e_0}{\min(g,h)}.} \tag{4}
$$

This recovers the area estimate in Theorem 4 when $g=e_0=1$. If there are exactly two scales and both classes occur, irrationality of the ratio across classes forces one scale per class.

**Two sizes in the $a$ by $b$ rectangle.** Suppose $D$ is a nonsquare prime power. In this rectangle, every odd tiling using two sizes satisfies $R-1\ge1/m$. If $D$ is prime, equality occurs for precisely the counts

$$
N=p^2+Dq^2,\qquad |p^2-Dq^2|=1,\qquad p,q\in\mathbb Z_{>0}.
$$

Indeed, if all tiles belong to one class, every comparison containing hypotenuses consists entirely of hypotenuses. Summing the two sides splits the odd number of scales into groups with equal sums, giving $t\ge(m+1)/m$ as before. Otherwise apply (4) with $K=D/(ab)$. The smaller $d$ of the two prime powers $g,h$ divides the larger, where one of them may equal one. Put $u=(g/d)P^2$ and $v=(h/d)q^2$. Then

$$
N(R-1)>2|u-v|,\qquad R-1=\frac{|u-v|}{\min(u,v)} .
$$

For $|u-v|\ge2$ this gives $R-1>1/m$. For $|u-v|=1$ it gives $2\min(u,v)<N$, so $\min(u,v)\le m$. Equality in the area bound requires $\{u,v\}=\{m,m+1\}$. When $D$ is prime, exchanging classes if necessary gives $g=1$, so $u=p^2$, $v=Dq^2$. Conversely the two half-rectangle grids of [Part 1](00-theorem.md) realize every stated count. For legs $2,1$ this gives in particular $9,161,2889,\ldots$ as equality counts. This argument concerns the possible counts and makes no classification of the layouts.

## 12.3. Arbitrary scales and a fixed leg ratio

Let $W$ be the longer side of the frame and $H$ the corresponding altitude. Write $\beta=W/H$, so $\beta\le K\le4\beta$. In the rest of the lower-bound argument normalize the **smallest** scale to one.

**Theorem 7.** For each fixed coprime pair $a,b$ and every odd tiling, with arbitrary scales and any parallelogram as frame,

$$
\boxed{\displaystyle
N(R-1)\gg_{a,b}\max\left\{\frac1\beta,\frac{\beta}{\log^2(2N)}\right\}
\gg_{a,b}\frac1{\log(2N)}.} \tag{5}
$$

Here and below an unmarked logarithm is natural. There are three further estimates.

* If both legs are odd, $R-1>2/(abN)$.
* If $c$ is an integer, $R-1\gg_{a,b}1/\sqrt{N\log(2N)}$.
* If the legs are $2,1$, then

$$
N(R-1)\ge\sin\!\left(\frac{\pi}{6\log_5(5N/4)}\right),\qquad
\liminf_{N\to\infty}N\log N\,(R-1)\ge\frac{\pi\log5}{6}. \tag{6}
$$

We first measure how close the directions of long comparisons must be. We then show that a small gap forces a configuration of at least three directions whose angular spread admits an elementary estimate.

### The geometry of unequal sums

For each comparison of length $X$, replace every scale by one in its two edge chains. The resulting sums satisfy

$$
x,y\in\mathbb Z_{\ge0}+c\mathbb Z_{\ge0},\qquad X/t\le x,y\le X.
$$

Call the comparison mismatched if $x\ne y$. Put

$$
\kappa=1-1/R,\quad S=\frac{ab}{2}N(R-1),\quad
T=H\sqrt\kappa,\quad e=\frac{t-1}{t+1}.
$$

For irrational $c$ a prime denotes conjugation $c\mapsto-c$ with $i$ fixed. A mismatch satisfies

$$
1\le |x-y|\,|x'-y'|\le|x^2-y^2|\le\kappa X^2, \tag{7}
$$

since the norm is a nonzero integer and $|x'|\le x$, $|y'|\le y$. At least one mismatch occurs, as equality throughout the comparisons would pair all hypotenuses by irrationality. For integral $c$ a mismatch gives $1\le|x-y|\le(1-1/t)X$. In that case we use the stronger choices $\kappa=(1-1/t)^2$ and $S=abN(t-1)^2/2$. We will prove existence of a mismatch for this case below.

In either convention $\kappa F\le S$ since $F\le abNR/2$, with strict inequality when $R>1$. Let $\phi$ be the angle of a mismatched segment to the longer side and $\psi$ the angle between any two mismatched segments. Their lengths satisfy $X|\sin\phi|\le H$ and $X_1X_2|\sin\psi|\le F$ by [Part 2, §2.5](01-boundary.md). Thus, whenever there is a mismatch,

$$
|\sin\phi|\le T,\qquad |\sin\psi|\le\kappa F\le S,\qquad
T^2\le S/\beta,\qquad S\ge1/K\ge1/(4\beta). \tag{8}
$$

The last estimate uses $1\le\kappa X^2\le\kappa L^2$. If $T<1$, the mismatched axes have representatives in an interval of width $2\arcsin T$ centered on the longer side. If $S<\sqrt3/2$, we may instead use an interval of width $\alpha=\arcsin S$. Indeed take one axis as origin and lift all the others to $[-\alpha,\alpha]$. The extreme difference is at most $2\alpha<\pi-\alpha$, so the pairwise sine bound forces it to be at most $\alpha$.

When $a=b=1$, the axes are spaced by $\pi/4$ and indexed modulo four. If $n_j$ counts hypotenuses along axis $j$, there are $n_{j-1}+n_{j+1}$ legs along that axis. One or three of the $n_j$ are odd. On at least three axes either the leg count or the hypotenuse count is odd, hence there is a mismatch. A perpendicular pair gives $S\ge\kappa F\ge1$ and $T^2\ge1/2$. The first inequality is strict since a mismatch forces $R>1$. This proves both (5) and the odd-leg estimate in this case.

### The orientation equations

For unequal legs take $a>b$, put $q=a+ib$, $\eta=q/c$ and $\theta=\arg\eta$. Coprimality of $a,b$ shows that $q,\bar q$ have no common Gaussian prime except possibly $1+i$. Indeed a common prime divides both $2a$ and $2b$, hence $2$. When both legs are odd, $1+i$ occurs just once in each. After cancellation $q/\bar q$ has a nonunit denominator. Thus $\eta^2=q/\bar q$ is not a root of unity.

Rotate the drawing so that one tile is in the reference position. By propagation across positive-length contacts every tile is a translate of a direct or reflected copy with multiplier $s_i i^r\eta^k$, where $k$ is unique and $r$ is taken modulo four. The two leg axes at index $k$ are $\eta^k,i\eta^k$. Let $A_k,B_k$ be the sums of $i^r$ for direct and reflected copies at this index, respectively. The reference counterclockwise boundary has edges $a,ib,-q$. Reflection requires reversing the reading order. In coordinates along these two axes the unscaled signed differences therefore have real and imaginary parts given by

$$
\begin{aligned}
E_k&=U_k-cV_k,\quad U_k=qA_k-\bar q B_k,\quad V_k=A_{k-1}-B_{k+1},\\
Z_j&=qA_j+cB_{j+1},\qquad E_k=Z_k-\eta^{-1}Z_{k-1}.
\end{aligned} \tag{9}
$$

Each nonzero coordinate of $E_k$ implies a mismatch on the corresponding axis. Use hats to indicate sums with the true scales restored. Then $\widehat E_k=0$ by cancellation, hence $\widehat Z_j=0$ by finite support. If $n_j$ counts the tiles contributing to $A_j$ and $B_{j+1}$ together, subtracting $2\widehat Z_j/(1+t)$ gives

$$
|Z_j|\le ce n_j,\qquad |Z'_j|\le c n_j,\qquad \sum_j n_j=N. \tag{10}
$$

The conjugate estimate is used only for irrational $c$.

Suppose both legs are odd. Then $D\equiv2\pmod4$, so $c$ is irrational. If $E_k$ has at most one nonzero coordinate, so does $U_k$ by irrationality. Since $1+i$ divides $U_k$, this forces $2\mid U_k$. Dividing by $1+i$ and reducing modulo $1+i$ gives $A_k+B_k\equiv0$, since $q/(1+i)$ and $\bar q/(1+i)$ have odd norm. This cannot hold at every index by oddness of $N$. Again there is a perpendicular pair of mismatches, giving $S>1$ and $T^2\ge1/2$. This proves (5) and the claimed strict bound for both legs odd.

### A separate diameter estimate for opposite parities

Before proving the logarithmic bound, we record a consequence of the orientation indexing. For $a,b$ of opposite parity, arbitrary scales satisfy

$$
\boxed{\displaystyle KN(R-1)\ge\frac{2c}{ab}.} \tag{11}
$$

In particular, for legs $2,1$ and rectangle aspect ratio $\tau$ we have $N(R-1)\ge\sqrt5/(\tau+\tau^{-1})$.

Orient every comparison so $x\ge y$ and write $\delta=x-y=l+cn$, where $l$ is the signed sum of the unscaled leg lengths and $n$ the signed count of hypotenuses. The sum of all rows $(l,n)$ modulo two is $(1,1)$. If no two rows have odd determinant, every row reduces to $(0,0)$ or $(1,1)$. Thus on each axis the counts of odd-length legs and hypotenuses have the same parity. Form a graph with the axes as vertices, one edge per tile joining its odd leg axis to its hypotenuse axis. Every degree is even. The two indices on each edge differ by one, so the graph is bipartite by parity of the index. Summing the degrees on one side gives even $N$, a contradiction.

Take rows with positive odd determinant after ordering. Since $l_1\le x_1$ and $-l_2\le y_2$,

$$
\begin{aligned}
c&\le c(l_1n_2-l_2n_1)=l_1\delta_2-l_2\delta_1\\
&\le x_1\delta_2+y_2\delta_1=x_1x_2-y_1y_2\\
&\le (1-1/R)X_1X_2\le (1-1/R)KF\le KabN(R-1)/2 .
\end{aligned}
$$

This proves (11), including the case of integral $c$.

## 12.4. An elementary angular bound

We continue the proof of Theorem 7 with $D$ odd. If $Z_j=0$ then $n_j$ is even. For irrational $c$ this follows from $A_j=B_{j+1}=0$, and for integral $c$ from $Z_j\equiv n_j\pmod{1+i}$. Since $N$ is odd, there is a maximal consecutive interval $[u,v-1]$ of nonzero $Z_j$ with $\sum_{j=u}^{v-1}n_j$ odd.

Keep only the terms contributing to these $Z_j$. By (9) the new $E_k$ agree with the originals on $[u,v]$ and vanish elsewhere, since $Z_{u-1}=Z_v=0$ before the restriction. We use this restriction only in the sums. It makes no assertion about the region occupied by the selected tiles. In particular,

$$
E_u E_v\ne0,\qquad \sum_{k=u}^v\eta^k E_k=0. \tag{12}
$$

This also proves the existence of a mismatch for integral $c$.

### Three indices that cannot lie on one line

Suppose the mismatched axes have representatives in an angular interval of width $\omega<\pi/2$. At every nonzero $E_k$ only one coordinate is nonzero. Choose the unique integer $r_k$ for which the corresponding axis has angle $k\theta+r_k\pi/2$ in the interval.

**Claim.** The integer points $(k,r_k)$ are not collinear.

For irrational $c$ we have $E_k=i^{r_k}(u_k-cv_k)$ with $u_k,v_k$ integral, since a vanishing coordinate forces both coefficients to vanish there. Moreover $\sum v_k$ is odd. Indeed $V_k=i^{r_k}v_k$ and each selected tile contributes a Gaussian unit with a sign to exactly one $V_k$. The terms with $E_k=0$ also have $V_k=0$. Reduction modulo $1+i$ proves the assertion.

For integral $c$ write $E_k=i^{r_k}d_k$ with $d_k$ integral. In $\mathbb Z[i,1/c]$ we have $\eta\equiv1\pmod{1+i}$, so (9) gives

$$
\sum_{k=u}^v k d_k\equiv\sum_{k=u}^v k E_k
\equiv\sum_{j=u}^{v-1} Z_j\equiv1\pmod{1+i}. \tag{13}
$$

In both cases take the scalar coefficients at missing indices to be zero.

Suppose the points were collinear. Enumerate the lattice positions along their line from the first point with primitive step $(d,r)$, $d>0$. Set $w=i^r\eta^d$ and form the polynomial with coefficient of $X^j$ equal to $u_{u+jd}-cv_{u+jd}$ or $d_{u+jd}$, respectively, up to the last point. By (12) this polynomial $P$ vanishes at $w$. Since $w$ is nonreal and the coefficients are real, it also vanishes at $w^{-1}$. In the ring $\mathcal E=\mathbb Z[1/D,c]$,

$$
w+w^{-1}=\frac{2\operatorname{Re}(i^r q^d)}{c^d}\in2\mathcal E.
$$

The monic polynomial $X^2-(w+w^{-1})X+1$ divides $P$ in $\mathcal E[X]$, since the remainder vanishes at the two distinct roots. In particular $P(1)\in2\mathcal E$. When $c$ is irrational, independence of $1,c$ and oddness of $D$ force $\sum v_k$ even. When $c$ is integral, reduction modulo two shows that $(X+1)^2$ divides $P$ over $\mathbb F_2$. Both $P(1)$ and $P'(1)$ are even, contradicting (13) since $\sum k d_k=uP(1)+dP'(1)$. This proves the claim.

### Bounding consecutive differences

Take consecutive nonzero terms $E_k,E_l$ with $k<l$ and write $h=l-k$. Throughout the gap,

$$
Z_{k+j}=\eta^{-j}Z_k\ne0,\qquad 0\le j<h. \tag{14}
$$

First let $c$ be irrational. Write $Z_k=X+cY$ with $X=qA_k$, $Y=B_{k+1}$, and put $d=\lfloor h/2\rfloor$. We show that $q^d$ divides both Gaussian integers $X,Y$. If $h=2d+1$, compare the coefficients of $1,c$ in $Z_{k+2d}=(\bar q/q)^d Z_k$ and use coprimality of $q,\bar q$. If $h=2d$, then

$$
Z_{l-1}=\left(\frac{\bar q}{q}\right)^{d-1}\frac{cX+DY}{q}.
$$

The coefficient of $c$ is a Gaussian integer, giving $q^d\mid X$. The constant coefficient $\bar q^d Y/q^{d-1}$ must be a multiple of $q$, giving $q^d\mid Y$.

Thus $Z_k Z'_k=X^2-DY^2$ is a nonzero multiple of $q^{2d}$ and has modulus at least $D^d$. The two conjugate moduli are each constant in (14), since conjugation takes $\eta$ to $-\eta$. Taking geometric means in (10) and summing gives

$$
hD^{d/2}\le c\sqrt e\sum_{j=k}^{l-1}n_j. \tag{15}
$$

For the first gap, $k=u$ and $Z_u=E_u$ lies on a coordinate axis. Each of $X,Y$ is then a Gaussian unit times a rational integer. Divisibility by $q^d$ implies divisibility by $\bar q^d$ as well, so the left side of (15) can be increased to $hD^d$.

Put $E_*=DN^2e$. It follows that $E_*\ge1$ and the first gap $h_0$ and every gap $h$ satisfy

$$
h_0\le1+\log_D E_*,\qquad h\le1+2\log_D E_* . \tag{16}
$$

For integral $c$, put $d'=\lfloor(h-1)/2\rfloor$. Now $Z_{k+2d'}=(\bar q/q)^{d'}Z_k$ is a Gaussian integer, so $q^{d'}\mid Z_k$. Thus $c^{d'}\le|Z_k|\le ceN$ and $h\ll_{a,b}\log(2N)$. The same logarithmic estimate follows from (16) in the irrational case since $E_*\le DN^2$.

### Taking a determinant

The first difference $(h_0,\Delta r_0)$ of consecutive lattice points and some later difference $(h,\Delta r)$ have nonzero integral determinant by the claim. Each satisfies $|h\theta+\Delta r\,\pi/2|\le\omega$. Eliminating $\theta$ gives

$$
\frac{\pi}{2}\le(h_0+h)\omega . \tag{17}
$$

Only these two gaps enter the estimate. When $T<1/\sqrt2$ take $\omega=2\arcsin T$. We obtain $T\gg_{a,b}1/\log(2N)$, which also holds for larger $T$. Now (8) gives

$$
S\gg_{a,b}\max\{\beta^{-1},\beta/\log^2(2N)\}.
$$

The maximum is at least $1/\log(2N)$. For irrational $c$ this is (5). For integral $c$ we have proved it with $N(t-1)^2$ on the left up to a constant. Since $R-1\ge(t-1)^2$ and $R-1\ge2(t-1)$, we obtain (5) and the stronger bound stated for this case.

For $a=2,b=1$, suppose $S=N(R-1)<\sqrt3/2$. We may take $\omega=\arcsin S$. The two gaps in (17) use disjoint sets of indices in (15). Setting $x=5^{\lfloor h_0/2\rfloor}$ and $y=5^{\lfloor h/2\rfloor/2}$ gives $x+y\le\sqrt{E_*}$, whence $xy^2\le4E_*^{3/2}/27$. Consequently

$$
h_0+h\le2+2\log_5(xy^2)
\le2+2\log_5(4/27)+3\log_5 E_*<3\log_5 E_* .
$$

As $e=(R-1)/(t+1)^2$, we have $E_*\le5N/4$. Substituting in (17) proves (6). For $S\ge\sqrt3/2$ the finite bound follows directly from $N\ge3$, and the limit follows from $\sin x\sim x$ at zero. This completes the proof of Theorem 7.

## 12.5. A further construction for every odd count in a bounded family

The next result extends the fixed-triangle construction of [Part 1](00-theorem.md) by adding rows of two different kinds. The shape of the frame can change with $m$. Its angle is fixed and its side ratio stays in a bounded interval.

**Theorem 8.** Let $D=a^2+b^2$ be nonsquare. Choose a fixed pair of vectors from

$$
X=(a,0),\qquad Y=(0,b)\quad\text{or}\quad Y=(-a,b).
$$

Let $P_\lambda$ be the parallelogram generated by $X,\lambda Y$. There exists a constant $C=C(a,b)$ such that for every $N=2m+1\ge3$ some $P_\lambda$ with $1\le\lambda\le C$ has a tiling by these right triangles with $R-1\le C/m$. The tiles can be partitioned into two groups of equal total area. For all sufficiently large $m$ exactly two scales suffice. Over each of these families the infimum of $R-1$ has order $1/N$, even when arbitrarily many scales are allowed.

**The base and the rows.** Take positive integers $p,q$ satisfying $|p^2-Dq^2|=1$ and put $m_0=\min(p^2,Dq^2)$. Cut $P_1$ into two congruent copies of the prototile. In the rectangle use the diagonal from $X$ to $Y$. In the oblique case use the diagonal from $0$ to $X+Y=(0,b)$, so the triangle with vertices $0,X,X+Y$ has perpendicular legs of lengths $a,b$ at $0$.

Grid one triangle to order $p$. In the other drop the altitude to the hypotenuse. Its two children have relative scales $a/c,b/c$. Gridding them to orders $aq,bq$ gives $Dq^2$ copies of scale $1/(cq)$. Thus the count is $2m_0+1$ and $R-1=1/m_0$.

For a positive integer $d$, a row starting at $vY$ consists of the $d$ cells based at $vY+iX/d$ for $0\le i<d$, generated by $X/d,Y/d$. They fill the strip from $vY+[0,1]X$ to $(v+1/d)Y+[0,1]X$. Start at $v=1$ and use the end of each row as the start of the next. Apply the same diagonal cut in every cell.

* In each of $r$ rows take $d=p$, leaving the two triangles of each cell intact. Each row adds $2p$ tiles of scale $1/p$.
* In each of $s$ rows take $d=q$. In each of the two triangles of every cell drop the altitude and grid its children to orders $a,b$. This gives $D$ tiles per triangle of scale $1/(cq)$, adding $2Dq$ tiles per row.

Row boundaries coincide as segments, and their division points may differ. Assign the two halves of each cell, with all their subdivisions, to opposite area groups. We have obtained

$$
m=m_0+rp+sDq,\qquad
\lambda=1+\frac rp+\frac sq\le\frac m{m_0},\qquad
R-1=\frac1{m_0}. \tag{18}
$$

The inequality follows separately from $m_0\le p^2$ and $m_0\le Dq^2$.

**Covering the integers.** Since $\gcd(p,Dq)=1$, every

$$
m\ge m_0+(p-1)(Dq-1) \tag{19}
$$

occurs in (18). Choose $0\le s<p$ such that $sDq\equiv m-m_0\pmod p$. Then $m-m_0-sDq$ is a multiple of $p$ at least $1-p$, hence nonnegative.

For completeness, a positive integral solution of $p^2-Dq^2=1$ exists by a short approximation argument. For arbitrarily large integers $M$, two of $0,c,\ldots,Mc$ have fractional parts in one of $M$ equal subintervals. This gives $1\le y\le M$ and an integer $x$ with $|x-cy|<1/M\le1/y$. Irrationality gives infinitely many distinct positive pairs. Their nonzero integral norms $x^2-Dy^2$ are bounded in absolute value by $2c+1$. Choose two with the same norm $h$ and the same two residues modulo $|h|$. Divide the larger $x+cy$ by the smaller. Multiplication by the conjugate of the denominator shows that both coefficients of the quotient are integers, since their numerators reduce to $h$ and $0$ modulo $|h|$. The quotient exceeds one and its conjugate is its reciprocal, so both coefficients are positive.

Take successive positive powers $p_j+cq_j$ of one such unit. Write $m_j=\min(p_j^2,Dq_j^2)$ and $B_j=m_j+(p_j-1)(Dq_j-1)$. The $B_j$ increase to infinity, and $B_{j+1}/m_j$ is bounded. Indeed $p_j/q_j$ is bounded above and below by positive constants, and multiplication by the fixed unit gives a fixed linear recurrence for $(p_j,q_j)$. For $m\ge B_1$ take the largest $j$ with $B_j\le m$. Then $m/m_j<B_{j+1}/m_j$ bounds both $\lambda$ and $m(R-1)$.

For the finitely many smaller $m$, leave one half of $P_1$ intact, divide the other by its altitude, and add $m-1$ rows with $d=1$ split only by the diagonal. This gives $\lambda=m$, $N=2m+1$ and at most three scales with $R=D/\min(a^2,b^2)$. The equal-area partition persists. Enlarging $C$ covers all these cases. Finally $K$ is bounded on $1\le\lambda\le C$, so (8) gives a lower bound of order $1/N$ for any tiling in this family. This proves Theorem 8.

## 12.6. Explicit ranges for legs 1 and 2

Here $X=(1,0)$, and we may use both norm signs by taking

$$
p_j+q_j\sqrt5=(2+\sqrt5)^j,\qquad j\ge1,\qquad
m_j=\min(p_j^2,5q_j^2).
$$

The first pairs are $(2,1),(9,4),(38,17)$, with $m_j=4,80,1444$. Write $p,q$ for one pair, $p'=2p+5q$, $q'=p+2q$ for the next.

**Rectangles.** Take $Y=(0,2)$. For every $m\ge8$ two sizes suffice with

$$
2\le\tau=2\lambda<118,\qquad R-1<59/m .
$$

In (19) the thresholds are $B_j=m_j+(p-1)(5q-1)$, with $B_1=8$ and $B_2=232=58m_1$. For $j\ge2$,

$$
\begin{aligned}
B_{j+1}&\le p'^2+5p'q'=14p^2+65pq+75q^2\\
&\le(29+13\sqrt5)(m_j+1)<59m_j.
\end{aligned}
$$

Indeed both $p^2,5q^2$ are at most $m_j+1$ and $m_j\ge80$. The largest eligible index in (18) gives the two stated inequalities. For $1\le m<8$ the small construction in §12.5 has $\lambda=m$ and $R-1=4<59/m$.

**Oblique frames.** Take $Y=(-1,2)$. For every $m\ge4$ two sizes suffice with

$$
1\le\lambda<26,\qquad R-1<26/m .
$$

Keep the first kind of row and change the second. At $vY+iX/q$, $0\le i<q$, use cells generated by $X/q,Y/(5q)$. The diagonal given by their sum is $(4,2)/(5q)$. It is perpendicular to $Y$, and the three side lengths of a half-cell are $1/q,1/(q\sqrt5),2/(q\sqrt5)$. Thus a row spans $X$, advances by $Y/(5q)$, and gives $2q$ triangles of the second scale. The two halves again go to opposite area groups. Now

$$
m=m_j+rp+sq,\qquad
\lambda=1+\frac rp+\frac{s}{5q}\le\frac m{m_j},\qquad
B_j=m_j+(p-1)(q-1).
$$

The same residue argument applies because $\gcd(p,q)=1$. Here $B_1=4$ and $B_2=104=26m_1$. The inequality $58pq\le13(p^2+5q^2)$ follows by completing the square. Hence for $j\ge2$,

$$
\begin{aligned}
B_{j+1}&\le p'^2+p'q'-p'-q'+1\\
&=6p^2+29pq+35q^2-3p-7q+1\\
&\le\frac{25p^2+27\cdot5q^2}{2}-3p-7q+1\\
&\le26m_j+\frac{27}{2}-3p-7q+1<26m_j,
\end{aligned}
$$

using $p\ge9$, $q\ge4$ and the difference of one between $p^2$ and $5q^2$. The largest eligible index gives the assertion. For $m=1,2,3$ we again have $\lambda=m$, $R-1=4<26/m$.

For comparison, write $\Delta_N$ for the infimum of $R-1$ over the indicated family with no scale restriction. Inequality (11) and the constructions give, for every odd $N\ge3$,

$$
\begin{aligned}
\frac{\sqrt5}{118+1/118}&\le N\Delta_N<126
&&\text{for rectangles with }2\le\tau\le118,\\
\frac{\sqrt5}{66+1/52}&\le N\Delta_N<59
&&\text{for the oblique frames with }1\le\lambda\le26.
\end{aligned}
$$

Indeed $K=(1+2\lambda+5\lambda^2)/(2\lambda)$ in the oblique family, increasing on this interval. For the upper bounds use $N/m=2+1/m$ starting at $m=8$ and $m=4$, respectively, and $R-1=4$ for the smaller counts.

## 12.7. Prescribing one rectangle

**An inverse-linear bound on specified sequences.** For the triangle with legs $2,1$, fix a positive rational side ratio $2P/Q$ with $P,Q$ positive integers. For any fixed odd integer $h$, every sufficiently large integer $k$ admits a two-size tiling of this shape with

$$
N=2PQk^2+h,\qquad R-1=O_{P,Q,h}(1/N). \tag{20}
$$

Start with $Pk$ columns and $Qk$ rows of $2$ by $1$ cells, each divided diagonally. Choose the largest $j$ with $p_j^2-5q_j^2=-\operatorname{sgn}(h)$ and

$$
p_j\le\min\{\lfloor Pk/|h|\rfloor,Qk\}.
$$

Along the bottom place $|h|$ disjoint arrays, each $p_j$ cells wide and $p_j$ cells high. Replace the tiling of each array by the base construction of §12.5 enlarged by $p_j$ and oriented to fit. The count changes from $2p_j^2$ to $p_j^2+5q_j^2$, a change of $\operatorname{sgn}(h)$. The only scales are $1$ and $p_j/(\sqrt5 q_j)$. Consecutive powers with the required norm sign have bounded ratio since their exponents differ by two. Thus $p_j\asymp_{P,Q,h} k$ and $R-1=1/m_j=O_{P,Q,h}(k^{-2})$. A final common rescaling puts all these tilings in the very same rectangle.

For an explicit limiting constant take $k=p_j$ and use just one array of order $p_j$. Then $N=2PQp_j^2-(-1)^j$ and $N(R-1)=N/m_j\to2PQ$. The constant depends on the construction.

**A square-root bound at every large odd count.** For this last construction the legs $a,b$ can be arbitrary positive real numbers. Keep the rectangle $aP$ by $bQ$ fixed, with $P,Q$ positive integers. For every odd $N\ge18PQ+1$ put $S=PQ$ and $k=\lfloor\sqrt{N/(2S)}\rfloor$. We claim that a tiling exists with

$$
R\le\left(\frac{k}{k-2}\right)^2,\qquad
\limsup_{\substack{N\to\infty\\ N\ \mathrm{odd}}}\sqrt N\,(R-1)=4\sqrt{2PQ}
\quad\text{for the construction below}. \tag{21}
$$

Split the rectangle into $P$ columns and $Q$ rows of $a$ by $b$ cells. Write

$$
N-2Sk^2=j(4k+2)+r,\qquad 0\le j<S,\qquad r\in\{1,3,\ldots,4k+1\}.
$$

Grid both diagonal halves of each of $j$ cells to order $k+1$. In all remaining cells except one, use order $k$. This leaves exactly $2k^2+r$ triangles to be placed in the exceptional cell.

In that cell use a grid of $M$ columns and $M$ rows split along descending diagonals. Here $M=k$ or $k+1$. In grid coordinates the cell is $[0,M]^2$, with physical lengths per step $a/M,b/M$. A triangular region of order $q$ made of $q^2$ small triangles may be regridded to order $q+e$, $e=\pm1$. This changes the count by $2eq+1$ and replaces the reciprocal scale $M$ by $M(1+e/q)$.

Use the following four cases. A single region is the lower left triangle $x+y\le q$. For three regions use the lower left triangle $x+y\le b_0$ and the two halves of the upper right grid square $[M-q,M]^2$. In the three-region cases put $q=\lfloor A/3\rfloor$ and $b_0=A-2q$.

| Residue | $M$ | $e$ | Regions and parameters |
| --- | --- | --- | --- |
| $1\le r<k$ | $k+1$ | $-1$ | Three, $A=(4k+5-r)/2$ |
| $k\le r\le2k-1$ | $k$ | $1$ | One, $q=(r-1)/2$ |
| $2k+1\le r\le3k+1$ | $k+1$ | $-1$ | One, $q=(4k+3-r)/2$ |
| $3k+1<r\le4k+1$ | $k$ | $1$ | Three, $A=(r-3)/2$ |

In the first and last rows $A\le2M$ and $q\le b_0\le q+2$. For $M\ge4$ we have $q+2\le\lfloor2M/3\rfloor+2\le M$. For $M=3$ the last row has $A\le5$, giving $q+2\le3$. Also $2q+b_0=A\le2M$, so the interiors are disjoint. All region boundaries follow the original grid. The count change is $2eA+3$ for three regions and $2eq+1$ for one. In each row this gives exactly $2k^2+r$ triangles.

For $e=1$ the displayed ranges give $q\ge\lfloor(k-1)/2\rfloor$ and for $e=-1$ they give $q\ge\lfloor k/2\rfloor+1$. In particular every new grid has positive order. All reciprocal scales lie between $M$ and $M(1+e/q)$, including those in the other cells since $q\le M$. Their maximum divided by their minimum is at most

$$
1+\frac{1}{\lfloor(k-1)/2\rfloor}\le\frac{k}{k-2}.
$$

Squaring proves the first assertion of (21). As $k\sim\sqrt{N/(2S)}$, this gives the claimed upper limit. For even $k$ take $N=2Sk^2+k+1$. A single region of order $k/2$ is regridded with $e=1$, giving $R=(1+2/k)^2$ and attaining the stated limit along this subsequence. The constant concerns this construction alone.

## What remains open

Theorem 5 beats the half-area bound in a fixed rectangle but still has $R-1$ of order $1/N$. Theorem 8 covers every odd count by allowing the frame to vary within a bounded family. For legs $2,1$ and a prescribed rational rectangle, (20) gives the inverse-linear order on particular sequences and (21) gives a square-root upper bound for all sufficiently large odd counts. Can one attain the inverse-linear order for every sufficiently large odd count in that same rectangle?

Even for the $2:1$ triangle, the estimates here leave a logarithm between (5) and a uniform inverse-linear lower bound over all frames. By (5), any sequence for a fixed rational leg ratio with $N(R-1)\to0$ would have to satisfy both $\beta\to\infty$ and $\beta=o(\log^2 N)$. The changing triangles of Theorem 3 do not decide this fixed-triangle question.
