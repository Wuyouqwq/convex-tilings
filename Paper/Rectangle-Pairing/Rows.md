# A positive fraction for every ratio other than two

[Main results](README.md) · [Local patterns](Patterns.md) · [Next · The domino lower bound](Domino-Lower.md)

We finish the proof of Theorem 1. The remaining tile has relatively prime integer sides $a>b\ge1$ with $a\ne2b$. The frame has integer dimensions $W\ge H$ and $N=WH/(ab)$. Write $r=a/b$. Recall that $U$ consists of the tiles having at least one convex partner.

The difficulty with the two patterns in the [window lemma](Patterns.md) is that one is the reflection of the other. A signed count that detects the two patterns with opposite signs could vanish on a row made of long stretches of each. We will read a word along the row for which both patterns give positive growth.

## 1. A bounded value on every complete row

Choose a modulus $m$ and the other side $t$ as follows.

$$
(m,t)=
\begin{cases}
(a,b),& a/b\ge3/2,\\
(b,a),& 1<a/b<3/2 .
\end{cases}
$$

Let $c$ be the least nonnegative residue of $t$ modulo $m$ and let $d=m-c$. We have

$$
0<c,d<m,\qquad c\ne d,\qquad d\ge a/3 .
\tag{3}
$$

Indeed the first case gives $c=b,d=a-b$ and the only equality $c=d$ would be $a=2b$. The second case gives $c=a-b<b/2$ and $d=2b-a>a/3$. This choice of modulus will make the final estimate independent of the denominators in the original aspect ratio.

Use the group

$$
\langle A,B\mid A^m=B^m=1\rangle=C_m*C_m .
$$

A unit step to the right on a tile boundary is labelled $A$ and an upward step $B$. A reversed step has the inverse label. Around a tile the product is the identity, since its width or height is $m$. It follows that the product on a boundary path from the origin to a lattice point of the tile boundaries depends only on the endpoint. Indeed, the subdivided boundary graph with the tiles attached along their circuits fills a disk. A closed edge walk can be reduced by insertions and deletions of face boundaries and immediate reversals. In a group this uses conjugates of the face products, each of which is the identity.

Extend the resulting value to every integer point. If a tile has group value $h$ at its lower left corner, assign to local coordinates $(i,j)$ the value

$$
\begin{cases}
hB^j A^i,&\text{tile of width }m,\\
hA^i B^j,&\text{tile of height }m.
\end{cases}
$$

These expressions agree with the prescribed values on all four edges, by $A^m=B^m=1$. For any horizontal step from a point with value $g$ to one with value $g'$ use the label $g^{-1}g'$. It is $A$ in a tile of width $m$ and $B^{-j}AB^j$ in a tile of height $m$. A product of consecutive labels telescopes. At height $y$ the values at the left and right walls are $B^y$ and $A^WB^y$, so the whole horizontal row has word

$$
B^{-y}A^WB^y .
$$

Write any word in reduced form, an alternating sequence of nonidentity powers of $A$ and $B$ with exponents between $1$ and $m-1$. To see why this form is unique, let a generator act on the left of such sequences by prepending it and combining equal leading letters modulo $m$, dropping a zero power. The two actions each have $m$th power the identity. A reduced word acting on the empty sequence produces exactly the sequence of its syllables. Thus distinct reduced words cannot represent the same group element.

Give each syllable $A^c$ weight $1$, each $A^d$ weight $-1$ and all other syllables weight zero. Write $F(g)$ for the sum on the reduced word of $g$. In reducing a concatenation of two reduced words, each pair of syllables that cancels completely has weights summing to zero. At most one further pair combines to a nonzero power. Hence

$$
|F(gh)-F(g)-F(h)|\le3 .
\tag{4}
$$

We also use $F$ for the value on a horizontal segment oriented from left to right. A complete row has absolute value at most one, since its word has at most one nontrivial $A$ syllable.

## 2. Two estimates on segments

All segments in this section have lattice endpoints. Where the segment follows a tile edge we read the tile immediately above, equivalently using half-open vertical intervals.

**An arbitrary segment of length $\ell$ satisfies**

$$
F\ge-3\ell/a .
\tag{5}
$$

The unreduced word on its steps contains exactly $\ell$ positive occurrences of $A$ and no negative occurrences of $A$. Each negative-weight syllable in the reduced word uses at least $d$ of those occurrences, with no occurrence used twice. Apply (3).

**A segment of length $\ell$ in a single pattern of the window lemma satisfies**

$$
F\ge\frac{\ell}{2t}-C_0,\qquad C_0=\frac{4a}{t}+20 .
\tag{6}
$$

Here is a direct count valid for either handedness. Focus on the tiles of width $t$ and height $m$. By (2) their starts have the form

$$
(X,Y)+i(m,\epsilon m)+h(t,-\epsilon t),\qquad
i,h\in\mathbb Z,\quad \epsilon\in\{1,-1\}.
$$

Indeed, interchanging $m$ and $t$ just interchanges the two generators and the sign convention. For each $h$ exactly one $i$ puts the chosen row at offset $j_h$ in the half-open interval $0\le j_h<m$ above the tile bottom. At fixed height $y$ we obtain

$$
j_h=y-Y-\epsilon(mi-th),\qquad
x_h=X+\epsilon(y-Y)+2th-\epsilon j_h
$$

for the lower ordinate offset and left abscissa of this tile. In particular $j_{h+1}-j_h\equiv\epsilon t\pmod m$. The starts are in increasing order. In fact $x_{h+1}-x_h$ equals $t$ plus a nonnegative multiple of $m$, as is seen by reducing $j_h+\epsilon t$ to $[0,m)$.

Each complete passage through such a tile has word $B^{-j_h}A^tB^{j_h}$. The intervening complete tiles have word $A^m=1$. Between consecutive $A^t$ syllables there is therefore a nontrivial $B$ power, since $t$ is nonzero modulo $m$. The reduced word of $M$ consecutive complete passages, including the intervening gaps, has value exactly $M$. The sign of $\epsilon$ makes no difference.

For a segment $[u,u+\ell]$ every $h$ satisfying

$$
u+m\le X+\epsilon(y-Y)+2th\le u+\ell-t-m
$$

gives a complete width-$t$ passage. Counting in an arithmetic progression gives

$$
M\ge\frac{\ell-t-2m}{2t}-1 ,
$$

also valid when the right side is negative. On either end, what remains outside these $M$ passages and their intervening gaps has absolute value at most two. Indeed it contains at most one partial width-$t$ passage and a string of width-$m$ steps, each contributing at most one $A$ syllable after the powers have been combined. A partial width-$t$ passage is conjugate by a power of $B$ to a power of $A$. Applying (4) at most twice gives $F\ge M-10$. If there is no complete passage, the whole segment consists at most of two partial passages and a string of width-$m$ steps in between, or just a subsegment of a gap. The same lower bound holds. Since $m\le a$ and $t\le a$, this proves (6).

For $a=2b$ the first choice of modulus would give $c=d$. A weight antisymmetric under inversion must vanish on that syllable. The construction in [the last chapter](Domino-Upper.md) will show that the failure of positive density at this ratio is genuine.

## 3. Charging a row to tiles that have partners

Suppose first that $W\ge4096a$ and $H\ge256a$. Put $R=64a$ and consider the unit steps on an integer row $R\le y\le H-R$. Mark the first and last $R$ steps. Also mark any step whose starting point is within maximum distance $R$ of a tile of $U$.

Let $\beta$ be the number of marked steps, in $s$ maximal runs. Then $s\le\beta/R$. The two end runs each have length at least $R$ if distinct. An interior run contains an entire interval of steps marked by a single tile, which has length at least $R$ as well. If all steps are marked, the same inequality holds.

On each unmarked run the [window lemma](Patterns.md) applies at every starting point. Neighboring windows give the same pattern, so (6) applies to the entire run. There are at most $s+1$ such runs. Use (5) for the marked runs and (4) for at most $2s$ joins. The upper bound of one for the whole row gives

$$
1\ge\frac{W-\beta}{2t}-\frac{3\beta}{a}-C_0(s+1)-6s .
$$

Now $C_0+6\le30a/t$. Consequently

$$
\begin{aligned}
\frac{W}{4t}
&\le\frac{W}{2t}-C_0-1\\
&\le\beta\left(\frac1{2t}+\frac3a+\frac{C_0+6}{R}\right)
\le\frac{4\beta}{t}.
\end{aligned}
$$

Thus $\beta\ge W/16$. Discarding the $128a$ steps marked automatically at the ends leaves at least $W/32$ steps marked on account of $U$. At least $H/2$ rows qualify. A single tile of $U$ can be responsible for at most $(2R+a+1)^2\le(130a)^2$ lattice starting points. By the matching estimate (1) we conclude

$$
\nu(T)\ge\frac{|U|}{16}
\ge\frac{WH}{64\cdot130^2\cdot16a^2}
=\frac{N}{17\,305\,600\,r}.
\tag{7}
$$

## 4. Short or narrow frames

Here is a boundary argument that also applies to dominoes. Read the bottom row of tiles as a word in $H,V$, meaning long side horizontal or vertical. Consecutive equal letters give a pair. So does $VHV$. In that case the two vertical tiles stand higher than the intervening horizontal tile. They bound a slot of width $a$ just above it. A horizontal tile on the bottom of the slot fills the width and matches the tile below. Otherwise two or more vertical tiles stand side by side from the same level and give a pair. In either case the chosen pair lies entirely above the horizontal projection of the three letters.

A word avoiding $HH,VV,VHV$ has length at most three, with $HVH$ the only possibility of length three. Its width is at most $2a+b$. Set $K=4a+2b$. In any bottom interval of width $K$, discard the tiles cut at its ends. The complete tiles left have total width greater than $K-2a=2a+2b$, so they give a pair inside the vertical strip over the interval. When $W\ge2K$ we can take disjoint intervals and retain at least half of their pairs with the same union shape. Thus

$$
\nu(T)\ge \tfrac12\lfloor W/K\rfloor\ge W/(4K)\ge W/(24a).
$$

If the large-frame argument was unavailable, $H<4096a$, since $W\ge H$. Now $\nu(T)/N\ge b/(24H)>1/(98304r)$.

For $W<2K$ we have $N\le W^2/(ab)<144r$, so a single pair suffices. Read the entire bottom word. If none of the three patterns occurs, either the word is just $V$ or one end is $H$. A single $V$ means the whole frame is one tile wide, forcing a stack of vertical tiles. In the second case a wall and the adjacent vertical tile, or two walls if the word is just $H$, enclose the same slot above this end tile. If there is no room above the tile then the frame is one horizontal row and $N\ge2$ gives a pair directly. This proves the assertion in every case.

Combining these bounds with (7) and the grid cases proves Theorem 1.

The group-valued height used here is related to the method of C. Kenyon and R. Kenyon in *Tiling a Polygon with Rectangles*. The sum of antisymmetric weights on a reduced word is a special case of the construction of split quasimorphisms studied by Pascal Rolli. All the estimates needed here were proved in Sections 1 and 2.

[Next · The domino lower bound](Domino-Lower.md)
