# What the areas determine in a rectangular frame

A finite tiling consists of closed, nondegenerate, mutually similar rectangles with disjoint interiors. Rotations, reflections, partial contacts and T-junctions are allowed. There are no fillers. Write $R$ for the width divided by the height of the frame and $r\ge 1$ for the long side divided by the short side of a tile.

Translate the lower left corner to the origin and divide each coordinate by the corresponding frame dimension. In the resulting unit square let $w_i,h_i$ be the widths and heights, and set $a_i=w_ih_i$. These are the **area shares** in the original frame. Define

$$
K=\mathbb Q(a_1,\ldots,a_N),\qquad
F=\mathbb Q(\text{all normalized vertex coordinates}),\qquad
E=K(\sqrt{a_i/a_j}:1\le i,j\le N).
$$

All square classes below are in $K^\times/K^{\times 2}$. We distinguish the two orientations by the position of the physical long side. Squares count as one orientation.

## Theorem 1. Recovery from the shares

With one orientation, $F=E=K$ and the shares occupy one square class. If both orientations occur, then for **every** tile $i$,

$$
\begin{aligned}
F&=K(\sqrt{a_j/a_k}:j,k\text{ in the same orientation})\\
 &=K(w_i)=K(h_i)=K(w_i/h_i)=K(r^2),\\
K(R^2)&\subseteq F,\qquad [F:K]\le 2,\\
E&=F(R)=K(r),\qquad [E:K]\le 4.
\end{aligned}
$$

There are at most two square classes in each orientation and at most four altogether. In the mixed case, if no subcollection of shares sums to $1/2$, then

$$
F=K(R^2),\qquad E=K(R).
$$

For instance, an odd common denominator of rational shares rules out such a half-sum. The theorem allows arbitrary real input. No algebraicity over $\mathbb Q$ is needed.

### Proof. Slices recover a multiquadratic extension

A tile sharing a positive-length segment with the frame has its axes parallel to those of the frame. This propagates across all positive-length contacts. The contact graph is connected since a polygonal path in the frame can join interior points while avoiding vertices and crossing sides transversely.

Every vertical edge coordinate is a sum of tile widths along a horizontal line missing the vertices. The analogous statement holds for heights. Hence $F=K(w_i:i)=K(h_i:i)$, using $w_ih_i=a_i$.

Let $L$ be the field generated over $K$ by the same-orientation square roots in the theorem. They are actual width ratios, so $L\subseteq F$. Choose one reference width $b_j$ in each orientation. A generic horizontal line gives

$$
c_1 b_1+c_2 b_2=1,\qquad c_1,c_2\in L.
$$

One orientation needs just one equation. With two, independent rows immediately give $b_1,b_2\in L$. Otherwise every row is identical, since the right side is always one. Integrating the width contribution $c_jb_j$ over the height gives the positive total share in orientation $j$, an element of $K$. Again $b_j\in L$. Thus $F=L$, a real multiquadratic extension of $K$.

### Proof. Two grid identities bound the degree

Draw the complete grid through all vertices. For any additive functions $\phi,\psi$ on the coordinate field, summing over the cells first by tiles and then by the frame gives

$$
\sum_i \phi(w_i)\psi(h_i)=\phi(1)\psi(1). \tag{1}
$$

Take $\sigma\in\operatorname{Gal}(F/K)$ and use $\sigma$ on one axis and the identity on the other, in both orders. The signs of $\sigma(w_i)$ and $\sigma(h_i)$ agree since their product is $a_i>0$. Write this sign as $d_i$. Within each orientation the absolute width multiplier is constant, since width ratios are square roots of elements of $K$. Denote the two positive multipliers by $x,y$, and put $A=\sum_{i\in 1}d_i a_i$, $B=\sum_{i\in 2}d_i a_i$. Equation (1) gives

$$
Ax+By=1,\qquad A/x+B/y=1. \tag{2}
$$

With one orientation, $Ax=A/x=1$ forces $x=A=1$ and all signs positive. Every width is fixed. This proves the one-orientation assertion.

In the mixed case $|A|,|B|<1$. Multiplying $1-Ax$ by $1-A/x$ and interchanging the roles yields

$$
A(x+x^{-1})=1+A^2-B^2>0,\qquad
B(y+y^{-1})=1+B^2-A^2>0. \tag{3}
$$

Both $A,B$ are positive. If $x=1$ or $y=1$, both equal one, every sign is positive, and $\sigma$ is the identity. Otherwise subtracting (2) shows that $x,y$ lie on opposite sides of one.

Fix a tile and consider the finite set

$$
S=\{\log|\sigma(w_i)|:\sigma\in\operatorname{Gal}(F/K)\}.
$$

Its points are distinct for distinct automorphisms. Equality of two absolute values would make their quotient automorphism fix $w_i$ up to sign. The group acts transitively by isometries on $S$. Indeed $u=|\gamma(w_i)/w_i|$ satisfies $u+1/u\in K$ by (3), so its images are $u$ or $1/u$. Taking $\gamma=\tau^{-1}\sigma$ shows that the distance between the points for $\sigma,\tau$ is unchanged by simultaneous left multiplication. In a finite subset of the line with at least two points the two extreme points form an invariant pair. Transitivity gives $|S|\le 2$.

A nontrivial automorphism changes the absolute width and height of every tile, hence also its aspect ratio. Each of these quantities therefore generates $F$ over $K$.

### Proof. Restoring physical dimensions

The two normalized width-to-height ratios are

$$
P=r/R,\qquad Q=1/(rR),\qquad PQ=R^{-2},\qquad P/Q=r^2.
$$

They lie in $F$. A nontrivial automorphism sends $P,Q$ to $x^2P,y^2Q$, respectively. Thus it changes $r^2$, giving $F=K(r^2)$. Across orientations we have $Rw_iw_j=\sqrt{a_i a_j}$, whence $E=F(R)=F(r)=K(r)$. If $F=K(\sqrt D)$ has degree two, any element of $F$ whose square lies in $K$ is in $K$ or $\sqrt D K$, by applying the involution. This gives the asserted class bounds.

Suppose $F\ne K$. Equations (2) give the precise exceptional case

$$
\begin{aligned}
R^2\in K
&\iff xy=1\iff A=B\\
&\iff
\sum_{\substack{i\in 1\\d_i=1}}a_i+
\sum_{\substack{i\in 2\\d_i=-1}}a_i=\tfrac12 .
\end{aligned}
$$

For the middle equivalence, subtract (2) when $xy=1$, or use $x+y=1/x+1/y$ when $A=B$. The last equivalence follows by adding the two unsigned orientation totals. In the absence of a half-sum this forces $K(R^2)=F$, proving the last assertion. An arbitrary half-sum alone does not force an extension. $\square$

## Two further tests for a proposed layout

In a genuine quadratic extension, the two signed sums recover the field directly. Expansion of (3) gives

$$
D=(1-(A+B)^2)(1-(A-B)^2)
=A^2(x-x^{-1})^2=B^2(y-y^{-1})^2.
$$

Here $D>0$ and $F=K(\sqrt D)$, because the involution sends $x$ to $1/x$ and negates the nonzero element $A(x-1/x)$.

Moreover, **every negative-sign tile is strictly interior**. Make a graph whose vertices are the distinct heights of horizontal sides and whose edges join the bottom and top levels of each tile. Give edge $i$ weight $w_i/h_i$. At each interior level, the total width ending there equals the total width beginning there, by comparing two nearby generic slices. Thus the height is the weighted average of its neighbors. Under the involution the weights remain positive and the boundary values remain zero and one. Every interior level has a path ascending to one and another descending to zero in the original graph. The maximum principle therefore places each conjugate interior height strictly between zero and one. A tile on the top or bottom has positive conjugate height. The same argument with the axes interchanged treats both other sides.

At least one negative sign occurs, since otherwise $A+B=1$ would give $D=0$. Its four sides need four distinct neighbors. In particular a quadratic coordinate extension requires at least five tiles.

[Area fields in the square](Square-Fields.md) · [Rational shares and exact denominators](Rational-Shares.md) · [Index](README.md)
