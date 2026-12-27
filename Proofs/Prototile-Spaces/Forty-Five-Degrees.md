# Arithmetic of a right trapezoid with acute angle 45 degrees

We prove the geometric bounds used in [Isolated shapes](Isolated-Shapes.md). The tiling is finite, by congruent copies in a square, with arbitrary reflections and partial contacts allowed.

## Rational base sum and complete pairing

Set the height to one and write the bases as $a,a+1$. The sloping side has length $\sqrt2$ and the square side satisfies $2S^2=N(1+2a)$. Suppose $a$ irrational, so $S$ is neither an integer nor an integer multiple of $\sqrt2$.

Use three edge types, bases, perpendicular legs, and slopes. Cut each straight internal seam wherever whole edges end on both sides, giving two strings of whole edges per segment. A mismatch is an end with outgoing edges of distinct types. At a vertex let $M$ count incident mismatches and $A,B$ count acute and obtuse angles. Set $H=M+(A-B)/2$. The total of $H$ equals the total number of mismatches.

* Always $H\ge0$. The only excess-obtuse case is two obtuse angles and one right angle in a full turn. Its perpendicular leg must mismatch.
* At an internal T-junction or wall subdivision a change of type on the changing string gives $H\ge1$. The half-turn is two right angles, an acute-obtuse pair, two acute angles and one right angle, or four acute angles. In the last two cases the angle score suffices. In the first two cases matching the inward edges forces the outer edges to have the same type.
* A change between a perpendicular leg and a slope gives $H\ge2$. The right angle and acute angle at the ends of the fan enclose a further acute angle. The outer tiles present bases inward and the middle angle has one slope. This supplies a mismatch in addition to the angle score.

The sum away from internal T-junctions is positive. Otherwise each wall would use only one type, necessarily bases by the restriction on $S$. A single right angle at the corner would expose a perpendicular leg and two acute angles give positive score. Therefore some segment has interior $H$ sum strictly smaller than its number of mismatched ends. Its strings change type at most once altogether. With zero changes the strings are pure and unlike. With one change both ends mismatch, so one string is pure and the other uses the remaining two types, with no perpendicular-to-slope change.

A pure leg string facing the other kind of leg is impossible by irrationality of $\sqrt2$, and bases against perpendicular legs alone make $a$ rational. There are two remaining cases.

**Pure slope string.** If its length is $k\sqrt2=ca+\ell+m$, the opposite string contains $c\ge1$ bases, $\ell$ of them long, and $m$ perpendicular legs. Every short base's obtuse end except possibly the two ends of the string requires a long base's acute end. Hence $c-2\ell\le2$. Both $a,S$ belong to $\mathbb Q(\sqrt2)$. Conjugation gives

$$
0<2(S')^2/N=1+2a'=(c-2\ell-2m-2k\sqrt2)/c<0.
$$

**Pure perpendicular string.** Now $ca+\ell+k\sqrt2=m$ with $c,k\ge1$. Write $a=u+v\sqrt2$, so $v<0$ and $u>0$. Also $S\in\mathbb Q(\sqrt2)$ has nonzero irrational coefficient. Every edge is axial or diagonal by propagation across contacts. Apply the rational-linear map $P(z+w\sqrt2)=w\sqrt2$ to both coordinates, extending it to the rational span of all coordinates. Collinear subdivisions still telescope for slopes $0,\infty,\pm1$. Orient all faces positively and sum their image boundaries. The interior segments cancel even if some point orders reverse.

Tiles with axial bases have zero image boundary, since the perpendicular leg collapses and the two projected bases cancel. Tiles with diagonal bases keep their height and slope, with base lengths now $u,u+1$, hence remain positively oriented convex tiles. The image square has positive side $|P(S)|$. Winding number away from the edges gives a genuine tiling of that square by the latter tiles. But only slopes can lie on its walls. A wall of $j$ slopes has $j$ obtuse endpoints and only $j-1$ interior junctions to receive them, at most one each. This contradiction proves rationality.

Now $S=x+y\sqrt2$ on any wall with nonnegative rational coefficients. The same endpoint count gives $x>0$ and rationality of $S^2$ forces $y=0$. Applying $P$ again collapses the frame, while every tile with diagonal bases would retain positive area. Thus all bases are axial. Each diagonal seam has equal-length slopes on both sides, so they pair from the same end. Opposite end angles give a rectangle and equal ones give an L.

## Minimum square count

Write the reduced base sum in height units as $p/q>1$. Let $g=1$ if both are odd and $g=2$ otherwise. Scale to

$$
P=gp,\qquad Q=gq,\qquad a=(P-Q)/2,\qquad b=(P+Q)/2 .
$$

Now $a,b,Q$ are integer lengths, $\gcd(a,Q)=1$, and a pair is either a $P\times Q$ bar or an L formed from an outer $b$-square by removing an $a$-square at a corner. Integrate $\exp(2\pi i(x+y)/Q)$ over each pair. The bar integral is zero. The L is two arms of width $Q$ minus the elbow square of side $Q$, also giving zero. Thus the square side is $Qr$ with $r$ a positive integer. The number of pairs is $M=Qr^2/P=qr^2/p$.

**Claim.** $r\ge p$, so the minimum count is $2pq$, attained by a grid.

Assume $r<p$. Assign weight two to a bar in its long direction, and one to each of the two arms of an L. A generic horizontal line meets $n$ pieces in lengths $Q,b,P$. If $w$ is the weight of its horizontal arms then $Qr=Qn+aw$, $Q\mid w$, $w\le2n$. Hence $w/Q\le2r/P$. The vertical statement is identical. For $g=2$ both weights must vanish, impossible. For $g=1$ they are either zero or $Q$.

The projections of the horizontal arms on the vertical axis are intervals of length $Q$ with constant positive multiplicity $Q$ wherever present, counting weights. At the lowest starting point the starting intervals already have total weight $Q$, so no new one can start inside. Repeat to obtain disjoint bands. Likewise for vertical arms. At least one direction fills the projection, or two gaps would have an uncovered product. Assume the horizontal bands fill, so there are $r$ of them, aligned at multiples of $Q$.

In any vertical band form maximal end-to-end strings of vertical arms. Each end must have height a multiple of $Q$. Otherwise a generic vertical line just beyond the end but still in the same horizontal band must be covered by a horizontal arm. This arm extends through the band, overlapping the end arm. Only the same L could overlap, and its horizontal arm cannot extend beyond its vertical arm. A string with weight $w'$ and $n'$ arms has length $Qn'+aw'$, forcing $Q\mid w'$. The entire band has weight $Q$, so there is one string and no proper internal join at a multiple of $Q$. Each L must therefore stand at one of the two ends. Since $Q=q$ is odd, each vertical band has exactly one L. Every horizontal band has at least one. Counting the L pieces in both directions forces $r$ bands each way with one L each. Then $M=r+2r(Q-1)/2=rQ$, yielding $r=P=p$, a contradiction.

## A bound on the number of L pieces

Let $h=p$ for odd $p$ and $h=2p$ otherwise, $e=\operatorname{dist}(2r,h\mathbb Z)$ and $\mu=\lfloor h^2/4\rfloor/h$. If there are $L_*$ L pieces then

$$
M\ge L_*\ge e^2\mu-(e^3-e)/3\ge pe^2/12 .
$$

The pieces have integer vertices. A generic horizontal line through a vertical edge reads integer lengths $P,Q,b$ from the wall, fixing its abscissa. Use vertical lines for ordinates. Write $U_n(T)=1+T+\cdots+T^{n-1}$. Work over $\mathbb Q$ modulo $U_p(T)$ when $p$ is odd, and modulo $1+T^p$ when $p$ is even. In either ring $T^h=1$ and $1-T$ is invertible. Since $\gcd(b,P)=1$, choose $bc\equiv1\pmod P$ and set $X=T^c$. Then $X^P=1,\ X^b=T,\ X^a=T^{-1},\ X^Q=T^2$.

Give unit cell $(i,j)$ weight $X^{i+j}$ using its lower left coordinates. Multiply the sum by $(1-X)^2$. The frame gives $(1-T^{2r})^2$ and the bars give zero. For an L with elbow lower left $(x,y)$ let $\epsilon,\eta$ indicate whether the horizontal and vertical arms extend in the negative directions. Adding the arms and subtracting the elbow gives

$$
X^{x+y}(1-T)(1-T^2)(T^\epsilon+T^\eta-1-T).
$$

Opposite signs contribute zero. For equal signs divide by $(1-T)^2$ to obtain

$$
(1-T^2)F=U_{2r}(T)^2,\qquad
F=\sum_{++}X^{x+y}-\sum_{--}X^{x+y}.
$$

If $e=0$ the bound is immediate. Otherwise $2r\equiv\pm e\pmod h$. Shifting by a monomial gives

$$
(1-T^2)F_0=\sum_{0\le i,j<e}T^{i+j-(e-1)}.
$$

Write $D(k)=\operatorname{dist}(k,h\mathbb Z)$ and define $\psi(T^k)=(\mu-D(k))/2$ linearly. For odd $p$ each full period sums to zero. For even $p$, $D(k+p)=p-D(k)$, so terms separated by $p$ cancel. These identities annihilate every multiple of the defining polynomial.

Since $|D(k+2)-D(k)|\le2$, each equal-sign L contributes at most one in absolute value on the left. The right has reading $e^2\mu/2-(e^3-e)/6$, using $\sum_{i,j<e}|i-j|=(e^3-e)/3$ with nonnegative indices. Reflection exchanges equal and opposite signs, yielding the same bound for the other L pieces. Adding gives the first inequality. Finally $\mu\ge h/4-1/(4h)$ and $e\le h/2$ give the claimed $he^2/12\ge pe^2/12$.
