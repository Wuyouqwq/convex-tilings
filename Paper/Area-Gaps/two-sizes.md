# Supplement. Which multiplicities are possible at area ratios $1:2$, $1:3$ and $1:5$?

[Contents](README.md) · [Area gaps](00-theorem.md)

A rectangle is tiled by finitely many mutually similar compact convex sets of positive area with disjoint interiors. The common prototile is not a rectangle. Reflections, T-junctions, contacts along partial edges and several tiles at a frame corner are allowed. Every piece belongs to the same similarity class. The rectangle and the prototile may both be chosen.

Suppose the smaller area occurs $m$ times and the larger area occurs $n$ times, where $m,n$ are **positive** integers. Write the area ratio as $1:q$. The linear scales are $1,\sqrt q$ relative to a small tile. The order of the multiplicities matters.

**Classification.** The following are necessary and sufficient conditions. The last column gives one right triangle that realizes the whole row, with no change of shape as $m,n$ vary.

| Area ratio | Admissible multiplicities | Leg ratio |
|---|---|---|
| $1:2$ | $m$ even, with arbitrary $n$ | $1:1$ |
| $1:3$ | $m,n$ both even, or both odd with $m\ge3$ | $1:\sqrt3$ |
| $1:5$ | $m,n$ both even, or both odd with $m\ge5$ | $1:2$ |

In particular the first admissible odd pair in the last row is $(5,1)$. The need for five small tiles applies to **every** allowed convex prototile. A short proof for the particular triangle with legs $1,2$ is given separately at the end.

The proof is by hand. A single identity for projected directions gives both the parity condition and the exclusion of $m=1$. For $q=5$ and $m=3$ that identity by itself allows the equality $|2+\mathrm i|=\sqrt5$. We recover the actual orientations of the three small tiles, then compare the lengths on each supporting line separately. This excludes the whole column $m=3$ independently of $n$. No enumeration of small contact graphs is needed.

## 1. A nonzero record of directions

Use right angles as units in this section. A real direction angle $\theta$ represents the unit complex number $\exp(\pi\mathrm i\theta/2)$. Fix one similarity correspondence from the prototile to each tile. In particular the distinction between direct and reversing copies is fixed even for a prototile with symmetries.

### 1.1. Genuine corners and the angle equations

Separate a given tile from each other tile by a line. Its chosen closed half-planes, intersected with the frame, recover the tile, since the interior of this intersection cannot belong to any other piece. Thus the tiles are polygons. Merge consecutive collinear sides, and call the resulting sides and corners genuine. Subdivide the drawing at all vertices, keeping track of points where a tile side passes straight through.

At a vertex let $b$ be the number of genuine corners and let $S$ be the sum of their interior angles after all straight angles have been discarded. At vertices with genuine corners the possibilities for $(S,b)$ are

$$
(1,b\ge1),\qquad (2,b\ge2),\qquad (4,b\ge3).
$$

The total exterior turn there is $R=2b-S\ge2b/3$, strictly at frame corners. If the prototile has $d$ sides and $N=m+n$, summing gives

$$
4N=\sum R>\tfrac23 dN,\qquad d\le5 .
$$

Give the $d$ exterior turns of the prototile separate variables $x_j$. At each vertex require the sum of its genuine exterior turns to equal the known integer $R$. The true turns solve these equations. Every position of the prototile occurs $N$ times, so summation gives $\sum_j x_j=4$ for every solution. By elimination all the variables are rational affine functions of free parameters.

### 1.2. Transporting angles across seams

For any solution of these equations assign directions to the subdivided sides, traversing each tile counterclockwise. At a genuine corner add its $x_j$, at a straight point add zero, and in passing across a seam to the other tile subtract two. These operations define directions consistently modulo four.

Here is a direct way to check consistency. Put a point just inside each tile at the midpoint of each of its subdivided sides. Join consecutive points near the boundary inside the tile. Across every interior subsegment join its two points by a short transverse link. The bounded faces of this auxiliary plane graph surround either a tile or an interior vertex of the original drawing. Around a tile the increment is four. At an interior vertex incident to $k$ tiles counting those that pass straight through, the sum of the turns is $2k-4$ and the $k$ crossings contribute $-2k$, giving $-4$. Thus every cycle has increment zero modulo four. The graph is connected since one can cross the tiling along paths avoiding all original vertices. On tracing the frame, a boundary vertex has $k-1$ crossings. The net increment is zero on a straight side and one at a corner.

Start with direction zero along the bottom side of the frame. Fixed paths in this graph express every direction as a rational affine function of the free parameters, modulo four. Take the first edge of the reference prototile as its direction zero. The directions on a direct copy are those of the prototile plus a common phase. On a reversing copy they are a common phase minus those of the prototile, since the reflected boundary is traversed in reverse. The extra half-turn from reversing a directed edge is included in that phase. In particular, for copies of the same handedness their phase difference at the true solution is the angle of the actual rotation from one copy to the other.

### 1.3. Specialization with control of relative rotations

Include in a finite list all $x_j$ and all phase differences between copies of the same handedness. Choose a rational solution for which every **nonconstant** affine function in this list has even denominator in lowest terms. To do this, assign the free parameters the successive values

$$
2^{-L},\quad 2^{-2L},\quad 2^{-3L},\ldots
$$

with $L$ sufficiently large. In each nonconstant expression the last nonzero coefficient gives the unique term of smallest $2$-adic valuation, which is negative. We use the equations for angle sums only, so positivity of the specialized turns is unnecessary.

Choose an odd common multiple $Q$ of the odd parts of all direction and phase denominators, including the turn denominators, with $Q\equiv1\pmod4$. Multiply the specialized angles by $Q$ and turn them into unit complex numbers. They lie in $\mu_M$ for some power of two $M$, which we take divisible by eight. The four frame directions are unchanged.

We shall also raise these projected directions to an odd power $k$. Suppose a projected ratio of phases of the same handedness becomes a fourth root of unity after this step. The specialized difference $\theta$ then satisfies $kQ\theta\in\mathbb Z$. As $kQ$ is odd, $\theta$ has odd denominator and must have been constant on the entire affine solution space. Thus if $\rho$ is the **true** relative rotation factor of the two copies, its $(kQ)$-th power is exactly that fourth root. In particular an image of $1$ implies that $\rho$ has odd order. An image of $\pm\mathrm i$ implies that $\rho$ is $\pm\mathrm i$ times an odd-order root. These conclusions do not require the true angles to be rational in advance.

### 1.4. Why some length difference survives

Put $\zeta=\exp(2\pi\mathrm i/M)$. At position $j$ record the total length of the prototile edges whose projected direction is $\zeta^j$, minus the total in direction $-\zeta^j$. This gives a real vector $v$ with $v_{j+M/2}=-v_j$. For tile $i$ of linear scale $s_i$ its record is $s_i T_i v$, where $T_i$ shifts the indices or reverses and shifts them. The shifts are the phases just constructed. Interior subsegments cancel in pairs and opposite frame sides cancel. Hence

$$
\sum_i s_i T_i v=0.
\tag{1}
$$

We claim $v\ne0$. Otherwise every tile would balance in every projected direction. Give segments projected to the positive or negative horizontal direction increments equal to their signed lengths, and give all others increment zero. Every face closes for this one coordinate. Integrating on the original subdivided graph gives a single-valued function $X$ on the vertices, and on the frame it equals the actual horizontal coordinate, measured from the left side.

On the segments projected vertically and lying at $X=0$, sum signed vertical lengths. After interior cancellation only the left frame side remains. Some tile therefore has nonzero vertical balance at this level. Its total vertical balance is zero by assumption. It has vertical edges at two distinct $X$ levels, and each of the two connecting boundary paths must contain a horizontal edge. Any third unoriented direction would require at least two further edges to balance. There are at most five edges. Thus the tile uses only the two coordinate axes, and the number of switches between them is even and at least four, hence exactly four.

For this tile the projected turns are integral in right-angle units. Thus all $Qx_j$ are integers. By the choice of the specialization every $x_j$ must be constant on the solution space, so the solution is unique. Let $e_j$ be the representative in $\{0,1\}$ of $Qx_j$ modulo two. Exactly four of the $e_j$ are one, at the switches between axes.

At any vertex we have $b\le R$ except when $S=4,b=3$. At that exception $R=2$ and the sum of the three $e_j$ is even, hence at most two. Therefore the sum of these binary turns is at most $R$ at every vertex. Both global sums equal $4N$, so equality holds everywhere. The $e_j$ give another solution of the original equations. By uniqueness they are the true turns. All genuine exterior turns are positive, so they all equal one and the prototile is a rectangle. This contradiction proves the claim.

## 2. Three restrictions from one identity

The Fourier transform of $v$ vanishes at the even frequencies by $v_{j+M/2}=-v_j$. Since $v\ne0$, there is an odd frequency $k$ with

$$
w=\sum_{j=0}^{M-1}v_j\zeta^{kj}\ne0.
$$

A shift acts at this frequency by multiplication by a root of unity. A reversal and shift also conjugates $w$. Split each handedness according to size and write the Fourier transform of (1) as

$$
(U_0+\sqrt q\,U_1)w+(V_0+\sqrt q\,V_1)\bar w=0.
$$

Here $U_0,V_0$ are sums of the phase roots of the small copies, raised to the power $k$, and $U_1,V_1$ are the corresponding sums for the large copies. There are $m$ terms in the first pair of sums and $n$ in the second pair. Since $w\ne0$, the two coefficients have equal absolute value. Set

$$
D_j=U_j\overline{U_j}-V_j\overline{V_j},\qquad
E=U_0\overline{U_1}+U_1\overline{U_0}
 -V_0\overline{V_1}-V_1\overline{V_0}.
$$

Expanding and squaring gives the useful identity

$$
D_0+\sqrt q\,E+q D_1=0,\qquad
\boxed{(D_0+qD_1)^2=qE^2}.
\tag{2}
$$

The boxed equality lies in $\mathbb Z[\zeta]$. It does not require any independence between $\sqrt q$ and the cyclotomic field.

**Parity.** The ring $\mathbb Z[\zeta]$ has defining relation $Z^{M/2}+1=0$, irreducible by Eisenstein at two after translating by one. Thus reduction modulo two followed by $\zeta\mapsto1$ is a ring homomorphism to $\mathbb F_2$. It sends $D_0,D_1$ to $m,n$ modulo two, and $E$ to zero because its terms occur in conjugate pairs. Equation (2) therefore gives

$$
m+nq\equiv0\pmod2.
\tag{3}
$$

**A single small copy.** If $m=1$ then $D_0=\pm1$. For any integer $q>1$, reducing (2) modulo a prime divisor of $q$ would give $1=0$ in the nonzero quotient of $\mathbb Z[\zeta]$. Thus $m=1$ is impossible. This and (3) finish necessity for $q=2,3$.

**Three small copies at $q=5$.** It remains to exclude $m=3$ for $q=5$. Now (2) gives $D_0^2=0$ modulo five. The polynomial $Z^{M/2}+1$ is squarefree in characteristic five since $M$ is a power of two. The quotient has no nonzero nilpotents, so $D_0\in5\mathbb Z[\zeta]$.

Let $\tau$ extract the constant coefficient in the power basis $1,\zeta,\ldots,\zeta^{M/2-1}$. In a sum of roots $U$, combine each opposite pair of positions and let $a_j$ count occurrences at $j$ minus those at $j+M/2$. Then

$$
\tau(U\bar U)=\sum_j a_j^2,
$$

since distinct positions in the half-circle have differences neither zero nor a half-turn. If the three terms are in one handedness, the possible absolute counts after cancellations are $(3),(2,1),(1,1,1)$ or $(1)$. If the terms split two and one, the two-term squared count is $0,2$ or $4$ and the singleton contributes one on the other side. Hence

$$
|\tau(D_0)|\in\{1,3,5,9\}.
$$

Divisibility by five forces the value five. The three small copies have the same handedness. Two of their roots coincide and the third lies on another axis. Divide by the common phase so the sum is $2+\omega$. Modulo five,

$$
5+2(\omega+\omega^{-1})\equiv0.
$$

Each coefficient of $\omega+\omega^{-1}$ in the power basis has absolute value at most two. Hence $\omega+\omega^{-1}=0$, giving $\omega=\pm\mathrm i$.

By Section 1.3, taking the first small tile as reference and reflecting the entire drawing if necessary, the three genuine rotation factors are

$$
1,\qquad x,\qquad \mathrm i y
\tag{4}
$$

where $x,y$ have odd order. At this point their odd-order parts still need to be determined.

## 3. Recovering the exact orientations of the three small tiles

We work in the hypothetical case $m=3$, $q=5$. The next reduction is applied twice, with different input lengths.

**Length weights modulo five.** Given a finite list of real numbers $U$ with at least one nonzero entry, put

$$
L=\sum_{\ell\in U}\mathbb Z[\sqrt5]\,\ell.
$$

The additive group $L$ is nonzero, finitely generated and torsion-free. The quotient $L/\sqrt5L$ is a vector space over $\mathbb F_5$ because $5L\subseteq\sqrt5L$. It is nonzero, since $L=\sqrt5L$ would imply $L=5L$, impossible for a free abelian group of positive finite rank. Choose any nonzero linear functional on this quotient. Its pullback gives an additive map

$$
\lambda:L\longrightarrow\mathbb F_5,\qquad \lambda(\sqrt5 L)=0.
$$

It is nonzero on at least one original entry, since those entries span the quotient. This construction works even with arbitrary real lengths and rational dependencies among them.

### 3.1. First use of the weights

Use the actual directions of the first small tile. For each unoriented direction take the signed difference between the total edge lengths in the two opposite directions. Use these differences as $U$.

They cannot all vanish. Otherwise every edge would have a parallel opposite edge of the same length, giving a parallelogram since there are at most five genuine edges. A parallelogram prototile in a rectangular frame must be a rectangle. Indeed, for either of its side directions choose an outermost parallel tile edge in that direction, maximizing the transverse coordinate among all such edges in the tiling. Unless it lies on the frame, an adjacent tile on the outer side shares a positive segment of it and has a still farther parallel edge. This contradiction places both directions on the frame.

Apply the weights to obtain a nonzero table $f$ on actual directed positions, with $f(-v)=-f(v)$ and support on at most five unoriented axes. For a rotation factor $g$ write $gf$ for the shifted table $(gf)(v)=f(g^{-1}v)$. The large tiles contribute zero to the weighted differences, including those with reversed orientation. All interior contributions cancel before taking weights and the opposite frame sides cancel as well. From (4) we get

$$
(1+x+\mathrm i y)f=0 .
\tag{5}
$$

Here $\mathrm i$ denotes a quarter-turn operator. Its square acts by negation on the table.

### 3.2. The odd-order factors disappear

Let $H=\langle x,y\rangle$, a cyclic group of odd order. Restrict (5) to a nonzero orbit under $H$ and the quarter-turn. Modulo reversal this orbit consists of two copies of $H$, since $H$ has odd order. Write its coefficients as $A+\mathrm i B$, where $A,B$ are elements of the group algebra $\mathbb F_5[H]$. Thus $\mathrm i$ interchanges the two copies with one sign change. Equation (5) gives

$$
(1+x)A=yB,\qquad (1+x)B=-yA,\qquad
(1+x)^2A=-y^2A .
\tag{6}
$$

Both tables are nonzero. By changing the starting position by a quarter-turn we may suppose $A$ has smaller or equal support, hence at most two terms.

Suppose $x\ne1$. If $A$ has one term, the two sides of the last equation have three terms and one term, respectively, because $x$ has odd order at least three. If $A$ has two terms, $B$ has at most three. By the first equation the supports of $A$ and $xA$ must overlap. After a group shift and multiplication by a nonzero scalar we have $A=1+cx$ with $c\ne0$.

When the order of $x$ is at least five,

$$
(1+x)^2A=1+(2+c)x+(1+2c)x^2+cx^3 .
$$

The two middle coefficients cannot vanish simultaneously in $\mathbb F_5$. Thus at least three terms remain, while $-y^2A$ has only two.

When $x$ has order three, the support of the last equality in (6) implies $y^2\in\langle x\rangle$. Odd order gives $y=x^j$ for some $j$. Evaluate that equality at each of the two primitive cube roots $\omega$ in an algebraic closure of $\mathbb F_5$. We obtain

$$
\bigl((1+\omega)^2+\omega^{2j}\bigr)(1+c\omega)=0.
$$

The first factor is $\omega+\omega^{2j}\ne0$, since opposite numbers cannot both be cube roots of unity in characteristic five. A linear polynomial cannot vanish at both roots. This eliminates the last possibility for $x\ne1$.

Now $x=1$, so (6) gives $y^2A=A$ in characteristic five. Translation by a nonidentity element of odd order would require at least three points in every orbit of the support. Thus $y=1$.

We have proved that the three small tiles consist of two genuine translates, now called $A,B$, and a third tile $C$ obtained from $A$ by a counterclockwise quarter-turn and translation.

## 4. Balancing each supporting line

Apply the length-weight construction afresh, this time to **all genuine side lengths** of the small prototile. At least one such length has nonzero weight, and every large-tile edge has weight zero. On a supporting line in the interior of the frame the total lengths of the whole edges on its two sides agree. To see this, subdivide at every endpoint and match the elementary open subsegments. Add their lengths before applying the weights. No weight on a partial subsegment is needed.

Choose the normal to an edge of nonzero weight and the perpendicular normal as two coordinate axes. For edges perpendicular to a given axis attach a plus sign to the weight at a high endpoint of the tile's projection on that axis, and a minus sign at a low endpoint. These are exactly the signs of the outward normals. At every interior supporting line the signed sum is zero. The sum over the whole axis, including the frame, is also zero because opposite frame sides have equal length. If the chosen axes are oblique to the frame, no edge in these directions can be on the frame, so every endpoint must balance on its own line.

Convexity permits at most one genuine edge for each oriented normal. Counting just the nonzero weights on the two normal axes of $A$, and naming the axes so the larger count comes first, gives exactly five cases,

$$
(1,0),\quad(1,1),\quad(2,0),\quad(2,1),\quad(2,2).
$$

The two translates contribute identical signed weights at corresponding endpoints. The quarter-turned copy interchanges the axes. Other directions contribute to neither axis. All weight equations below are in $\mathbb F_5$.

### 4.1. One edge on the first axis

For $(1,0)$ one axis receives only two identical nonzero signed weights, contrary to total balance.

For $(1,1)$ the three signed weights on each axis have the form $w,w,-2w$ with $w\ne0$. No nonempty proper subcollection sums to zero. If one contribution is interior, all three must be on that line. If all are on the frame, the corresponding edges of $A,B$ have the same outward normal, so they must be on the same side. In either case the corresponding support lines of $A,B$ agree on each of two independent axes. The two translates coincide, which is impossible.

### 4.2. Two edges on one axis, none on the other

For $(2,0)$ take the first axis horizontal. Total balance forces the two opposite edges of $A$ to have equal nonzero weights before signs. Let their distance be $L$. On the vertical axis only $C$ contributes the two opposite edges. They lie at different levels and therefore must both be frame edges. The frame is aligned with our axes and has height $L$.

On the horizontal axis the sum of the indicator functions of the projection intervals of $A,B$ has zero jump at each interior endpoint, by line balance and equality of the weights. Its possible values $0,1,2$ are distinct modulo five. It is therefore constant apart from endpoints, and integrating over the frame gives width $L$ or $2L$. Since both supporting edges have positive length, the diameter of $A$ is strictly greater than $L$. A large tile then has diameter greater than $\sqrt5 L$, exceeding even the larger possible frame diagonal. At least one large tile is present.

### 4.3. Two edges on one axis, one on the other

For $(2,1)$ choose axes so the two opposite edges of $A$ are vertical and its only horizontal edge of nonzero weight is at the bottom. Let the left and right weights before signs be $s,t$, and normalize the bottom weight to one. The quarter-turn gives $C$ only a right endpoint of weight $+1$ on the horizontal axis. Thus

$$
2(t-s)+1=0,\qquad t-s=2\quad\text{in }\mathbb F_5 .
$$

The horizontal projection intervals of $A,B$ have the same length $L$. Every isolated endpoint has nonzero signed weight. Coincident endpoints of $A,B$ give $-2s,2t$ or $t-s$, all nonzero. Any interior endpoint must therefore be the right endpoint of $C$.

If the two intervals differ, there are at least three distinct endpoints, with only one allowed interior level. They must be end to end between the two frame sides. The common interior endpoint would have weight $t-s+1=3$, impossible. If the intervals agree but have a low or high endpoint in the interior, we obtain $-2s+1=0$ or $2t+1=0$, respectively. Combined with $t-s=2$ these force $t=0$ or $s=0$. Consequently both intervals span the frame width $L$.

The bottom edges of $A,B$ are at different heights since the two translates cannot coincide. The lower endpoint of the vertical projection of $C$ must be at one of these heights. Indeed, if interior it needs a partner there. If it lies on the frame bottom and neither of the other two bottoms does, their two distinct interior heights would both have to match the upper endpoint of $C$.

Let the height of $A$ be $h$. This is the width of $C$, so $h\le L$. In the translate sharing its bottom height with $C$, join relative interior points of the left and right supporting edges. This segment crosses the full width, strictly between the shared bottom height and that height plus $h$. In $C$ join relative interior points of its lower and upper supporting edges. Its endpoints have horizontal coordinates strictly inside the frame. Their heights differ by $L$, starting at the shared bottom height, so they lie on opposite sides of the first segment's line. The two segments intersect in their relative interiors. Each open segment lies inside its own convex tile, contradicting disjoint interiors.

### 4.4. Two edges on each axis

For $(2,2)$ the four axis-parallel sides cannot constitute the whole tile, since that would be a rectangle. There is exactly one more side. Thus $A$ is a rectangle of width $X$ and height $Y$ with one corner cut off. Orient the axes so the cut is at the upper right. Write $s,t,u,v$ for the weights of the left, right, bottom and top edges, respectively. All are nonzero. The corresponding weights of $C$ are $v,u,s,t$. Total balance gives

$$
t-s=d,\qquad v-u=2d.
$$

A shortened edge cannot lie on the frame. It has an obtuse endpoint, and at that endpoint the remaining angle on a straight frame side would be less than a right angle. The prototile has no acute angle to fill it. The endpoint cannot itself be a frame corner either.

**Unequal opposite weights.** Suppose $d\ne0$. On either axis let the signed low and high weights of $A,B$ be $-a,b$ with $e=b-a\ne0$, and those of $C$ be $-c,f$. As in Section 4.3, any interior endpoint of $A,B$ must match an endpoint of $C$, since even a coincidence of two endpoints of $A,B$ has nonzero signed weight. Their high endpoints are shortened sides and cannot touch the frame.

If the equal-length intervals of $A,B$ differ, their four endpoints occupy at least three positions. There is room for at most three, the low frame side and the two endpoints of $C$. Thus the intervals meet end to end at positions $0,L,2L$ with $0$ on the frame. The endpoints of $C$ must be $L,2L$. The two interior balances and the total balance give

$$
e-c=0,\qquad b+f=0,\qquad 2e+f-c=0.
$$

These imply $b=e$ and $a=0$, a contradiction. Therefore the two translates have identical projections on both axes, forcing coincidence.

**Equal opposite weights.** Suppose $d=0$. Along each axis the weighted sum of the three projection indicators is constant away from endpoints, since all interior jumps vanish. For axes oblique to the frame such a constant is zero, since all endpoints are interior and the indicators vanish off the intervals. For axes parallel to the frame take the constant on the open span between the corresponding frame sides.

Write $\mathbf1_A,\mathbf1_B,\mathbf1_C$ for the projection indicators on the axis currently under discussion. On the vertical axis all three high endpoints correspond to shortened sides. The constant is therefore zero at the upper end, giving

$$
\mathbf1_A+\mathbf1_B+(s/u)\mathbf1_C=0 .
$$

Outside the projection of $C$ there is no coverage by $A,B$. Inside it the coverage is constant, either one or two, since $s/u\ne0$.

* With coverage one we have $s/u=-1$ and $X=2Y$ by lengths. On the horizontal axis $\mathbf1_A+\mathbf1_B-\mathbf1_C$ is constant. At the low end only $A,B$ can touch the frame and at the high end only $C$ can do so. The possible values at these two ends have only zero in common modulo five. All values are between $-1$ and $2$, so the sum is zero as an integer. Comparing lengths gives $Y=2X$, impossible.
* With coverage two we have $s/u=-2$, all vertical projections agree and $X=Y$. On the horizontal axis $\mathbf1_A+\mathbf1_B+2\mathbf1_C$ is constant, since $u/s=2$ in $\mathbb F_5$. Its values lie between zero and four, hence it is constant as an integer. At the low end it is at most two and inside the projection of $C$ it is at least two. Therefore it is two throughout. The indicators of $A$ and $B$ coincide, so their horizontal projections also agree. The translates again coincide.

All five cases are impossible. This rules out three small tiles at area ratio $1:5$ for arbitrary $n$ and arbitrary allowed convex shape. Together with Section 2 this proves every necessary condition in the table.

## 5. Constructions for every admissible pair

Only relative areas matter. We choose convenient leg lengths in each construction. A final common scaling can make the small area one if desired.

### 5.1. Ratio $1:2$ with an arbitrary number of large tiles

Use an isosceles right triangle with legs one. Begin with two small triangles and $n$ large ones in $[0,1]\times[0,n+1]$. The lower small triangle has vertices

$$
(0,0),\quad (1,0),\quad (1,1).
$$

For $0\le j<n$ use the large triangles

$$
T_j=
\begin{cases}
((0,j),(1,j+1),(0,j+2)),&j\text{ even},\\
((1,j),(1,j+2),(0,j+1)),&j\text{ odd}.
\end{cases}
$$

Finish with the upper small triangle

$$
U_n=
\begin{cases}
((1,n),(1,n+1),(0,n+1)),&n\text{ odd},\\
((0,n),(1,n+1),(0,n+1)),&n\text{ even}.
\end{cases}
$$

Both legs of $T_j$ have squared length two. For $n=1$ these pieces divide a $1$ by $2$ rectangle. To pass from $n$ to $n+1$ add a unit square on top. The old $U_n$ and this square form a trapezoid. For odd $n$ cut the trapezoid from $(0,n+1)$ to $(1,n+2)$, and for even $n$ reflect this cut across the vertical centerline. The new pieces are exactly $T_n$ and $U_{n+1}$, proving coverage by induction.

Finally add $(m-2)/2$ unit squares above the strip, each cut along a diagonal. This realizes every positive even $m$ and every $n\ge1$ in a frame of width one and height $n+m/2$.

### 5.2. Ratio $1:3$ with legs $1,\sqrt3$

Put $l=\sqrt3$. A rectangle of width $l$ and height one splits along a diagonal into two small triangles. One of width $l$ and height three splits into two large ones. Stacking these layers realizes the even-even case.

For odd multiplicities start in $[0,l]\times[0,3]$ with $M=(l/2,3/2)$ and use the following four triangles.

$$
\begin{array}{c|lll}
\text{relative area}&\text{first vertex}&\text{second vertex}&\text{third vertex}\\ \hline
1&(0,0)&(l,0)&(0,1)\\
1&(0,1)&M&(0,3)\\
1&(0,1)&(l,0)&M\\
3&(0,3)&(l,0)&(l,3)
\end{array}
$$

The last triangle occupies half the frame, and $M$ is the midpoint of its hypotenuse. In the other half, joining $(0,1)$ to $(l,0)$ and $M$ gives the three smaller triangles. Their squared side lengths are $1,3,4$, while those of the last triangle are $3,9,12$. Add $(m-3)/2$ small-pair layers and $(n-1)/2$ large-pair layers. In both parity cases the final height is $(m+3n)/2$.

### 5.3. Ratio $1:5$ with legs $1,2$

Take a small right triangle with legs one and two, already of area one. In a horizontal strip of height two use large triangles with vertex sets

$$
\begin{aligned}
B_j&=\{(5j,0),(5j+5,0),(5j+1,2)\},\\
T_j&=\{(5j+1,2),(5j+6,2),(5j+5,0)\}.
\end{aligned}
$$

Their squared side lengths are $5,20,25$. At any height $0<y<2$, the horizontal sections of $B_j,T_j$ are the consecutive intervals

$$
[5j+y/2,\,5j+5-2y],\qquad
[5j+5-2y,\,5j+5+y/2].
$$

The second ends precisely where the next $B_{j+1}$ starts. Thus every strip below is covered without overlapping interiors.

**Odd $n=2h+1$.** Take $B_0,\ldots,B_h$ and $T_0,\ldots,T_{h-1}$, omitting the latter list for $h=0$. Put $W=5(h+1)$. The covered section is $[y/2,W-2y]$. The left gap is one small tile. The right gap has vertices $(W,0),(W,2),(W-4,2)$ and is a copy at linear scale two of the small tile. Join its three side midpoints to divide it into four small tiles. This gives exactly five small tiles.

**Even $n=2h$.** Take $B_j,T_j$ for $0\le j<h$ and $W=5h+1$. The covered section is $[y/2,5h+y/2]$. Each end gap is one small tile, giving two in all.

In either case append $1$ by $2$ rectangles to the right, each cut along a diagonal into two small tiles, until their number is $m$. The final frame has width $(m+5n)/2$ and height two. This proves sufficiency and completes the classification. $\square$

### 5.4. Coordinate fields

Allowing a common rescaling, the constructions for ratios $1:2$ and $1:5$ have integer vertices. Those for $1:3$ have all vertices in $\mathbb Q(\sqrt3)$, and no prototile can give all rational vertices for that ratio.

Indeed, take one small and one large tile with rational vertices. A similarity between them has the complex form $z\mapsto az+b$ or $z\mapsto a\bar z+b$. Two distinct corresponding vertices determine $a$ as a quotient of differences, so its real and imaginary parts are rational. Thus $3=|a|^2$ is a sum of two rational squares. Clearing denominators in lowest terms gives $A^2+B^2=3C^2$. Reduction modulo three forces $3\mid A,B$, and substitution forces $3\mid C$ as well, a contradiction. The minimum field degrees of vertex coordinates for the three rows are consequently $1,2,1$.

## 6. A short independent proof for the triangle with legs $1,2$

For this fixed triangle and area ratio $1:5$, the strip construction in Section 5.3 can be paired with a direct necessity argument. This proof covers only that shape and ratio.

The small side lengths are $1,2,\sqrt5$, the large ones $\sqrt5,2\sqrt5,5$. Each frame side is a concatenation of whole tile edges, so the width and height are

$$
W=A+B\sqrt5,\qquad H=C+D\sqrt5,\qquad A,B,C,D\in\mathbb Z_{\ge0}.
$$

The area $WH=m+5n$ is rational, so $AD+BC=0$. Thus the two sides are both integers or both integer multiples of $\sqrt5$.

On each interior supporting line the total lengths on the two sides agree, hence so do their $\sqrt5$ coefficients. The frame contributes equal coefficients on opposite sides. Summing over all tile edges shows that the total coefficient $m+3n$ is even. The multiplicities therefore have the same parity.

If $m=1$ or $3$, the total area is not divisible by five. Both frame dimensions must then be integers. Only large hypotenuses of length five and small legs of length one or two can lie on the frame. Neither dimension is divisible by five, so every frame side needs a small leg. A single small triangle cannot supply all four sides.

For $m=3$ we have $WH\equiv3\pmod5$. Up to interchanging the dimensions their nonzero residues are $(1,3)$ or $(2,4)$. The pair of opposite sides with residue three or four must each receive small legs of total length at least that residue. The three small triangles supply at most six units in this direction, since no triangle has two parallel sides. Residue four requires at least eight. Residue three requires exactly six, forcing all three contributions to have length two. They cannot be divided into two sums of three. Thus three small triangles are also impossible, completing the fixed-shape argument.

[Contents](README.md) · [Area gaps](00-theorem.md)
