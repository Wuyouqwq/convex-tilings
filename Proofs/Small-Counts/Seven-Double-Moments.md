# Seven tiles and two convex junctions · Midpoint tests

**You Wu**

[The four length equations](Seven-Double.md) · [Four T-junctions](Seven-Double-Walls.md) · [Small counts](README.md)

We continue the proof for two convex full turns. The square has side seven. Each of the triples

$$
115,\quad124,\quad133,\quad223
\tag{4}
$$

is a wall or a T-junction. In a T-junction a chosen digit $v$ stands for the complement of the carrier length $L=7-v$. The other digits $p,q$ are the two edges across it. We use the signs $+,-,-,+$ from the [four-row relation](Seven-Double.md). A complete match means an interior seam between two entire genuine edges. After removing complete matches the only genuine edges left are frame edges and terms of the carrier equations.

## 6. Two T-junctions

The two three-piece walls are opposite, hence their weights are opposite. Let $d_i$ be one for a wall and zero for a T-junction, in the order (4). Thus $d_1+d_4=d_2+d_3=1$. Put

$$
H=2d_1+2d_2+d_3,\quad
F(1)=0,\quad F(2)=d_1,\quad F(3)=d_1+d_2,\quad
F(7-s)=H-F(s).
$$

The four triple sums with lengths $F$ are respectively $H-d_i$. For example the first is $H-F(2)$ and the second is $F(2)+H-F(3)$. The two remaining sums are $2F(3)$ and $2F(2)+F(3)$. Thus every carrier remains the sum of its short sides, while the formal wall lengths are $H$ on one pair and $H-1$ on the other. The [integer rectangle test](Seven-Double.md) requires $7\mid H(H-1)$. Since $1\le H\le4$, this gives $H=1$. The carrier rows are $115,124$.

In $124$ the digit chosen for the carrier must be $4$. Otherwise the actual length four occurs once among the two carrier equations and never on either three-piece wall. If it also occurs on the two-piece walls, it occurs once on one or once on each. Their contributions either have the other projected axis or cancel. Neither can balance its carrier-row weight modulo seven. Thus $3=1+2$. Likewise, choosing the digit $1$ in $115$ would give a single occurrence of length six, with the same obstruction. Hence $2=1+1$.

Label the lengths $1,2,3$ alike, and give every other length a second label. Full matches and partial matches respect the labels. Each two-piece wall contains a segment longer than three. The three-piece walls $133,223$ have no label change, leaving at most two changes on the frame. By the [label and angle counts](Seven-Double.md), there must be at least four. This excludes $t=2$.

## 7. Actual and projected midpoints

Traverse each tile counterclockwise. For a genuine edge let $v$ be its actual unit tangent, $s$ its length, $m$ its actual complex midpoint and $z$ its midpoint in the integral drawing obtained by taking the same length along $v^3$. Choose the projected lower left corner as the origin. The projected bottom points right and the projected left wall points down from that corner. A projected vertex is a Gaussian integer even if the walk crosses itself.

For $U_j,V_j,\Delta_j$ as in [Section 5](Seven-Double.md), write

$$
\mathcal L_j(Z)=U_j Z-V_j\bar Z.
$$

Its real determinant is $\Delta_j$. Let $w_s$ be arbitrary real weights on actual lengths. Suppose that $j$ is odd, $\Delta_j\ne0$, and the sum over all seven tiles satisfies $\sum w_s v^j=0$. The model sum is killed by $\mathcal L_j$, because a reflected copy must be traversed in reverse. It therefore vanishes too. This removes the translation terms on each copy when we multiply the summands by a midpoint. We obtain

$$
\begin{array}{ll}
\displaystyle\sum w_s v^j m\in\operatorname{im}\mathcal L_{j+1},
&
\displaystyle\sum w_s v^j\bar m\in\operatorname{im}\mathcal L_{j-1},
\\[4pt]
\displaystyle\sum w_s v^j z\in\operatorname{im}\mathcal L_{j+3},
&
\displaystyle\sum w_s v^j\bar z\in\operatorname{im}\mathcal L_{j-3}.
\end{array}
\tag{5}
$$

Indeed the rotation factor on an actual midpoint is $\xi^{l_i}$, and on a projected midpoint it is $\xi^{3l_i}$. Conjugation reverses these exponents. Complete matches cancel in all four sums.

We use the following dichotomy.

* When $\Delta_2=0$, the image of $\mathcal L_2$ has real dimension at most one.
* When $\Delta_2\ne0$, we have $U_4=\bar V_4$, so the image of $\mathcal L_4$ lies on the imaginary axis.

To prove the second assertion, [equation (3)](Seven-Double.md) gives $\Delta_4=0$ and $\Delta_5\Delta_3\ne0$. For directed model edges $x\to y$ the two sums

$$
\sum v^4(y-x),\qquad \sum v^4(\bar y-\bar x)
$$

vanish. Indeed the sums over the seven copies telescope on the boundary and cancel on internal seams, giving the images of these model sums under $\mathcal L_5,\mathcal L_3$. It follows that

$$
A_*=\sum v^4\det(x,y)
$$

is invariant under translation, with $\det$ the real two-dimensional determinant. Subdivision is additive. Reflection and reversal change the determinant sign twice, giving

$$
98=U_4 A_*+V_4\overline{A_*},
\qquad
98(\bar U_4-V_4)=\Delta_4 A_*=0.
$$

This proves the dichotomy.

### A parity test for the projected midpoints

Suppose all edges left after complete matches are axial. Suppose two complementary lengths $s,t=7-s$ each occur three times on these edges. Give them weights $1,-1$, respectively, all others zero. Assume $\sum w_s v^j=0$ for every odd $j$. Then **the image of $\mathcal L_2$ is the real axis**.

In fact the following sums belong, respectively, to the images of $\mathcal L_4,\mathcal L_2,\mathcal L_2$, by (5) and $\Delta_1\Delta_5\ne0$.

$$
\sum w_s vz,\qquad \sum w_s v^{-1}z,\qquad \sum w_s v^5\bar z.
\tag{6}
$$

Every one has nonzero real part. For an axial edge of length $s$ its projected midpoint satisfies $2z=2z_0+s v^3$ with $z_0$ a Gaussian integer. In each of the three products twice the real part before weighting is congruent to $s$ modulo two, since $v^4=1$ and $v^2=\pm1$. Thus twice the total real part is congruent to $3s-3t\equiv1\pmod2$. The first sum forces $\Delta_2=0$ by the dichotomy. The last two are conjugate on the remaining axial edges. Their sum is nonzero and real, proving the claim.

### A length occurring on just one interior edge after cancellation

Suppose that at some fixed length $s$ the edges left after complete matches are as follows.

* One horizontal interior edge points right.
* One top edge points left.
* There may also be one edge on each of the two vertical walls.
* All the exterior edges in this list touch square corners.

This configuration is impossible. To see it, restrict the sums to this length. We have $\sum v=\sum v^3=0$. Hence

$$
\sum v^3m\in\operatorname{im}\mathcal L_4,
\qquad
\sum vm,\quad\sum v^3\bar m\in\operatorname{im}\mathcal L_2 .
$$

The last two sums are conjugate since $v^3=\bar v$ on these edges. With the actual lower left corner as origin, let $0<h<7$ be the interior edge height. The imaginary part of $\sum vm$ is $h-7$ without vertical edges, or $h$ with them. If $\Delta_2=0$, the difference of these conjugates shows that the image of $\mathcal L_2$ is the imaginary axis. Otherwise the image of $\mathcal L_4$ lies on that axis.

Consequently one of $\sum vm,\sum v^3m$ has zero real part. Move the actual origin to the square center. Each exterior term has real part $\pm(7-s)/2$, with an odd number of terms. The interior term has absolute real part at most $(7-s)/2$. Equality is necessary, so the interior edge reaches a vertical wall.

Now use the lower left origin in both drawings. On the model, $\sum v^3=0$ at this length by invertibility of $\mathcal L_3$. Thus

$$
J=\operatorname{Im}\sum v^3\bar z
$$

is independent of the projected translation. It is integral since $v^3\bar z=v^3\bar z_0+s/2$ with $z_0$ a lattice vertex. A direct copy preserves the sum and a reflected copy takes its negative conjugate. Each has the same imaginary part $J$, so the seven-copy total is $7J$. Complete matches cancel. Each remaining midpoint is accessible from the lower left corner along axial steps, including the interior midpoint because of the wall contact just proved. Hence $z=\bar m$ there. The exterior contributions to the imaginary part are multiples of seven, whereas the interior contribution is $h$. This is impossible for $0<h<7$.

## 8. Three T-junctions

Put the three-piece wall at the bottom. All carriers are horizontal by [Section 5](Seven-Double.md). Let $U,V,B$ denote the pairs of lengths on the left, right and top walls. Write $e_s$ for the unit row in the column of actual length $s$, and set

$$
E_X=\sum_{s\in X}e_s,\quad D=E_U-E_V,\quad
P=\sum_{\text{bottom edges}}e_s.
$$

For a carrier $L_i=p_i+q_i$ put

$$
T_i=\sigma_i(e_{p_i}+e_{q_i}-e_{L_i}),
$$

with $\sigma_i=1$ when the two short edges point right, $-1$ when they point left. Then

$$
P+\sum_{i=1}^3T_i=E_B+\eta D,
\qquad
\eta=0\text{ if }D=0,\quad \eta=\pm2\text{ otherwise}.
\tag{7}
$$

Indeed the signs on the left agree up to an overall sign with the four-row relation. Before restoring carrier lengths, adding (4) with signs $+,-,-,+$ gives equal net counts for the two digits of each complementary pair. Restoring a carrier subtracts the row sign from both net counts of its pair. There are only four slots per pair. Thus each net count has magnitude at most two. The modulo-seven weights of the four directions give (7) modulo seven, with $\eta$ the upward weight divided by the rightward weight. That ratio is neither zero nor $\pm1$. If $U\ne V$, at least one of these two pairs differs from $B$, so its net count forces $\eta=\pm2$ modulo seven. With these representatives the two sides of each coordinate differ by less than seven, which proves (7) over the integers.

### Distinct vertical pairs

Suppose $D\ne0$. For every real column of weights $w$ with $Dw=0$, (7) balances the horizontal sums separately from the vertical sums. Thus $\sum w_s v^j=0$ for every odd $j$. Choose a pair among $U,V$ different from $B$ and give its two lengths opposite unit weights, all other weights zero. This satisfies $Dw=0$. Both lengths have net counts of magnitude two among the four rows on the left in (7). Each therefore occupies exactly two of that pair's four slots, plus one edge on a vertical wall. The parity test of Section 7 applies. The image of $\mathcal L_2$ is the real axis.

For every $w$ with $Dw=0$ we now have $\operatorname{Im}\sum w_s vm=0$. Use the lower left origin. The bottom and left edges contribute zero, the right and top give $7(E_V-E_B)w$, and the carrier rows at heights $0<y_i<7$ give $\sum y_iT_iw$. Equivalently,

$$
7(E_V-E_B)+\sum_i y_iT_i\in\mathbb R D.
$$

Restrict this row identity to homogeneous length variations $w_{7-s}=-w_s$. Every $E_X$ disappears, while the three $T_i$ remain independent, since on these three coordinates their determinant has magnitude seven. This contradicts $y_i>0$.

### Equal vertical pairs different from the top pair

Suppose $U=V\ne B$. Exactly five actual lengths occur on the frame and carriers. Both digits of $U,B$ occur, and the remaining pair supplies one digit, since both digits in the triples would force a two-piece wall of that pair by [Section 2](Seven-Double.md).

The three rows $T_i$ are independent. By (7), any integer column $w$ annihilated by these rows gives a formal rectangle of width $E_Bw$ and height $E_Uw$. Hence $7\mid(E_Bw)(E_Uw)$. One fixed wall pair must give a multiple of seven for every such $w$. Otherwise two solutions, one with width and the other with height nonzero modulo seven, would have sum violating the product condition.

Set the sum of that fixed pair to one and eliminate one variable. This leaves three equations in four variables, of rank three since the chosen sum is nonzero on the original length solution. There is no solution over $R_7$, since clearing denominators would violate the fixed divisibility. Each nonzero three-row minor is thus divisible by seven. By the [small determinant bound](Seven-Double.md), all three slots of each row occur in the chosen three columns. The omitted fourth column, whether a single length or the merged pair, shows that at least one length never occurs on a carrier or its opposite edges.

Equation (7) now places that length either once on each vertical wall or once each on the top and bottom. Give this length a separate label and all others a common label. This respects seam contacts, but allows at most three changes of label on the frame. Four are required.

### All three two-piece walls have one pair

Finally let $U=V=B=\{x,y\}$. Both lengths have net count one among the twelve terms of $P,T_1,T_2,T_3$, by (7). Together they occupy four slots. Each count of occurrences is odd, so one length, say $y$, occurs just once. It cannot be on the bottom. Indeed only four distinct lengths occur in all, by the same complementary-pair rule. Omitting $y$ from the three carrier equations would leave three independent homogeneous equations on three lengths with a nonzero solution.

The single occurrence of $y$ is therefore on a horizontal interior edge, directed right by its net count. There is also one top edge of this length and one on each vertical wall, each meeting a corner. The single-interior-edge test of Section 7 excludes this final case.

[Continue to the case of four T-junctions](Seven-Double-Walls.md)
