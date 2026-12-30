# Two linear scales in an oblique parallelogram

[Contents](README.md) · [Area fractions](00-theorem.md) · [Signed lengths and similar tiles](../Odd-Congruent-Tilings/parallelograms.md)

Suppose that a nonrectangular parallelogram is tiled by finitely many similar copies of a compact convex set with interior, other than a parallelogram. Allow reflection, partial side contacts, T-junctions and several tiles at a frame corner. There are exactly two **linear** scales. Normalize them to $1,t$ with multiplicities $a,b>0$, where $t>0$ and $t\ne1$. The two area fractions are

$$
\frac{1}{a+bt^2},\qquad \frac{t^2}{a+bt^2}.
$$

Interchanging the scales replaces $(a,b,t)$ by $(b,a,1/t)$.

**Theorem.** If at least one of $a,b$ is odd, then

$$
[\mathbb Q(\sqrt2,t):\mathbb Q(\sqrt2)]\le2,\qquad
[\mathbb Q(t):\mathbb Q]\in\{1,2,4\}.
$$

In degree four the field $\mathbb Q(t)$ contains $\sqrt2$. For a triangle the absolute degree is at most two. The same quadratic bound holds for proper trapezoids and for pentagons in this setting.

The hypothesis includes the case of two odd multiplicities. If both are even there is no general algebraic bound. For every real $t>1$, including transcendental values, there are [four-tile examples](#7-two-copies-at-each-scale) with $a=b=2$. In those examples the shape is allowed to depend on $t$. Whether degree four actually occurs with **odd total tile count** remains open.

The proof uses the coefficients of a single signed autocorrelation of the placements. The coefficient at the identity detects the parity of each multiplicity. If that coefficient is nonzero at the actual scales, the adjacent coefficient determines the quadratic field.

## 1. A finite set of signed directions

Every tile is a polygon. A separating line contains any contact with a second tile, and every boundary point in the interior of the frame belongs to a second tile. Finitely many such lines together with the four frame lines cover the boundary. Merge collinear sides. Pair adjacent frame angles, count genuine tile angles at each remaining vertex and omit straight passages. A group of $k$ angles summing to $m\pi$ has $m=1$ or $2$ and $2k\ge3m$, strictly at a paired frame group. If there are $N$ tiles of $n$ sides this gives $2nN>3(n-2)N$, so $n\le5$.

Read each tile counterclockwise. Put its side length at the corresponding unit complex direction, imposing the convention that the opposite direction represents the negative. On an unoriented axis the two oppositely directed lengths therefore subtract. Discard zero differences. We shall use two geometric facts about this list.

### At most four axes

Only pentagons need an argument. We use the [angle reduction for an oblique frame](../Odd-Congruent-Tilings/oblique-pentagons.md#2-the-angle-reduction) and the [endpoint cancellation for the twelfths](../Odd-Congruent-Tilings/oblique-pentagons.md#7-case-12-by-cancellation-at-the-ends-of-each-segment). Those parts of the pentagon proof use a common cyclic angle order up to reversal. Their angle counts and their weights on subdivided segments permit different lengths on different tiles. In particular, the cancellation in the twelfths case assigns opposite weights to the two ends of *each actual segment*. It requires no equality between whole sides of different tiles.

For another derivation one may start with [the real-angle classification for general quadrilaterals](../../Proofs/Polygon-Constraints/All-Quadrilaterals.md#4-classifying-the-remaining-real-angles) and use [its frame-angle table](../../Proofs/Polygon-Constraints/All-Quadrilaterals.md#5-the-frame-angles). An oblique parallelogram has just two distinct supplementary angles, each repeated twice. In particular only family B and the sixths and eighths in family C remain. In degrees the lists are

| Angles | Acute frame angle |
| --- | ---: |
| $60,60,120,u,300-u$ with $120<u<180$ | $60$ |
| $60,90,120,120,150$ | $60$ |
| $45,90,112.5,135,157.5$ | $45$ |

For the middle row a straight group can only be $60+120$, $90+90$ or $60+60+60$. For the last row it can only be $45+135$, $90+90$, $45+45+90$ or four copies of $45$. Splitting these groups between the supplementary frame corners and requiring a nonright acute corner gives the indicated values. In the first row the two angles greater than $120$ cannot enter a straight group.

Each acute frame angle equals the smallest tile angle, so it is singly occupied. Both neighboring labels of this tile angle must be possible on the boundary. In the first two rows a neighbor larger than $120$ is impossible, so one neighbor must be $120$. In the last row neither $112.5$ nor $157.5$ fits a straight group, so the neighbors are $90,135$. In each row the tile has adjacent supplementary angles. The sides immediately before and after their common side are parallel. Subtraction leaves at most four axes.

### The signed list remains nonzero after odd-order rotations are identified

Form the finitely generated group of unit complex numbers generated by the tile directions, the prototile directions, all placement phases and $-1$. Factor out its subgroup of odd-order roots of unity, still interpreting $-1$ as reversal. Vanishing of the resulting signed length list says exactly that the prototile is [balanced](../Odd-Congruent-Tilings/parallelograms.md#1-signed-lengths). The geometric exclusion of balanced prototiles in a similar tiling gives a nonzero list here.

We specify the dependence because no arithmetic assumption on the area fractions is available in this step. A triangle cannot balance by the strict triangle inequalities. For quadrilaterals the [two-class argument](../Odd-Congruent-Tilings/parallelograms.md#3-quadrilaterals-and-a-shortest-side) uses only vector closure. In the single-class case choose odd-order representatives $u_j$ with signed lengths $\lambda_j$. Balance and closure give $\sum\lambda_j=\sum\lambda_j u_j=0$. Up to three distinct points of a circle are affinely independent, so a repeated representative forces cancellation separately in each direction and hence a parallelogram. For four distinct representatives the [two closing equations, flattening and iteration](../Odd-Congruent-Tilings/parallelograms.md#72-the-two-closing-equations) exclude balance at arbitrary scales. The [two-class](../Odd-Congruent-Tilings/parallelograms.md#4-pentagons-with-two-direction-classes) and [one-class](../Odd-Congruent-Tilings/parallelograms.md#5-pentagons-with-one-direction-class) pentagon arguments likewise use only balance and the angle order. The passage to similar tiles is explained [there](../Odd-Congruent-Tilings/parallelograms.md#71-balance-at-different-scales). We use the implication from balance to the geometric contradiction. The argument in that paper deriving balance from a hypothesis on the area ring is unnecessary here.

### Passing to roots of two-power order

After the odd torsion is removed the group is $\mu_{2^h}\times\mathbb Z^e$ for some $h\ge1$. Choose a homomorphism to a sufficiently large cyclic group of two-power order, injective on the finite set of prototile directions and their reversals in this quotient and preserving $-1$. For example take an integer linear form on $\mathbb Z^e$ separating the finitely many distinct free parts. Send it to exponents of a primitive $2^k$-th root and send the torsion generator to the $2^{k-h}$-th power of that root. For large $k$ the nonzero differences of the chosen integer values are strictly smaller in absolute value than $2^{k-h}$. Thus no two different free parts can be identified even by a torsion shift.

The labels preserve products, inverses and reversal. They need not preserve the cyclic order or vector closure of the directions. Actual side lengths are unchanged. Write $[z]$ for the formal symbol at a label $z$, with

$$
[z][w]=[zw],\qquad [-z]=-[z],\qquad [z]^*=[z^{-1}].
$$

Work over the reals. The prototile has a nonzero element $f=\sum_j\ell_j[z_j]$ in this algebra, supported on at most four axes after cancellation.

## 2. The coefficient recording both multiplicities

For a direct copy the directed side labels are $\alpha_i z_j$. For a reflected copy they are $\alpha_i z_j^{-1}$, absorbing the sign from reversed boundary traversal in $\alpha_i$. Let $\sigma_i(X)$ be $1$ or $X$ according to scale, and set

$$
A(X)=\sum_{\text{direct }i}\sigma_i(X)[\alpha_i],
\qquad
B(X)=\sum_{\text{reflected }i}\sigma_i(X)[\alpha_i].
$$

Interior subsegments cancel in pairs, and the two pairs of opposite frame sides cancel in total length. At $X=t$ this gives

$$
Af+Bf^*=0,\qquad Hf=0,\qquad H=AA^*-BB^* .
\tag{1}
$$

The second equation follows by multiplying the first by $A^*$ and subtracting $B$ times its involute. The involution fixes the scale variable.

Multiply $f$ by a monomial so that its support contains $1$. This preserves $Hf=0$. Let $U$ be the subgroup generated by its support and $-1$, of order $2M$, with $M$ a power of two. Keep only the terms of $H$ with labels in $U$, giving $H_U$. All other cosets remain outside $U$ after multiplication by $f$. Therefore $H_U(t)f=0$. With $Z$ a generator of $U$ write

$$
H_U(X,Z)=\sum_{j=0}^{M-1}H_j(X) Z^j\pmod{Z^M+1},
\qquad H_j\in\mathbb Z[X],\quad \deg H_j\le2 .
$$

The coefficient $H_0$ survives the restriction to $U$. Group the copies by direct or reflected placement and by phase modulo reversal. In each group $C$ choose one phase as positive, write $\delta_i=\pm1$ for the corresponding signs and put $\epsilon_C=1$ for direct and $-1$ for reflected copies. Then

$$
H_0(X)=\sum_C\epsilon_C
\left(\sum_{i\in C}\delta_i\sigma_i(X)\right)^2
\equiv a+bX^2\pmod 2 . \tag{2}
$$

This polynomial is nonzero whenever one multiplicity is odd. If $H_0(t)=0$, we already have the absolute quadratic bound. We next handle $H_0(t)\ne0$.

## 3. Why at most one conjugate pair can vanish

**Four-axis lemma.** Write $f=\sum_{j=1}^k c_j[z_j]$ with $1\le k\le4$, with $c_j$ nonzero real numbers and the $z_j$ distinct up to sign. Assume $z_1=1$ and that the $z_j$ and $-1$ generate $\mu_{2M}$, with $M$ a power of two. Among odd residues $r$ modulo $2M$ the sums

$$
F_r=\sum_j c_j z_j^r
$$

can vanish only in a single pair $r,-r$. For at most two axes they never vanish.

**Proof.** An odd power preserves distinctness up to sign. This proves the last assertion. Suppose $F_r=F_s=0$. We may replace $s$ by $-s$ to arrange $r\equiv s\pmod4$. Put $v_j=z_j^{r+s}$ and $w_j=z_j^{r-s}$. The four zero equations at $-r,s,-s,r$ give a dependence with every coefficient nonzero among the columns

$$
(1,v_j,w_j,v_jw_j)^{\mathsf T}.
$$

Indeed the coefficients are $c_j z_j^{-r}$. The $v_j$ are distinct since $r+s$ is twice an odd integer. If two $w_j$ coincide, subtract that common value times the first two rows from the last two. At most two columns remain there, independent by distinctness of $v_j$, so all the $w_j$ coincide. Then they are one, and $r\equiv s\pmod{2M}$ by generation.

Suppose instead all $w_j$ are distinct. Three columns are independent. Otherwise the third row is an affine function of the second with nonzero slope, and the fourth supplies the quadratic term of a nonsingular Vandermonde matrix. For four columns determinant expansion gives

$$
C(v)=C(w),\qquad
C(x)=\frac{(x_1-x_3)(x_2-x_4)}{(x_1-x_2)(x_3-x_4)}.
$$

Use the valuation $\nu$ above two in the two-power cyclotomic field, normalized by $\nu(2)=1$. Its residue field is $\mathbb F_2$, and a primitive $2^j$-th root $\xi$ satisfies $\nu(1-\xi)=2^{1-j}$. Both facts follow from the Eisenstein polynomial $(1+T)^{2^{j-1}}+1$ for $\xi-1$. For each pair of indices the ratio $z_i/z_j$ is a root of two-power order. Passing to the exponents $r+s$ and $r-s$ gives

$$
\nu(w_i-w_j)=2^{\nu_2(r-s)-1}\nu(v_i-v_j).
$$

The factor is at least two, and all differences are nonzero. Both $C$ and $1-C$ are quotients of products of two differences by two differences. Equality of the two cross ratios would thus force $\nu(C)=\nu(1-C)=0$. Two units in this residue field cannot add to one. This contradiction proves the lemma. $\square$

## 4. Two coefficients determine the field

Take $H_0(t)\ne0$. Evaluation at the $M$ roots of $Z^M=-1$ identifies the complexified algebra with a product of fields. By (1) the only possible nonzero values of $H_U(t,Z)$ lie at zeros of $f$. At least one such value occurs since the constant coefficient is nonzero. Thus there are at least three axes, $M\ge4$, and by the lemma just two nonzero values, at $\exp(\pm i\theta)$ with $\theta=j_0\pi/M$ and $j_0$ odd. They are equal because $H_U^*=H_U$.

Inverting the finite Fourier transform on these roots, if their common value is $h$, gives

$$
H_j(t)=\frac{h}{M}\left(e^{ij\theta}+e^{-ij\theta}\right)
      =H_0(t)\cos(j\theta),\qquad 0\le j<M. \tag{3}
$$

This formula also explains the significance of retaining the entire coefficient list. The real subfield $\mathbb Q(\cos\theta)$ has degree $M/2$, since $\exp(i\theta)$ is primitive of order $2M$. The cosine recurrence shows that the first $M/2$ values $\cos(j\theta)$ form a rational basis. They are polynomials in $\cos\theta$ of successive degrees with nonzero leading coefficients. All the $H_j(t)$ are rational linear combinations of $1,t,t^2$. Consequently

$$
M/2\le\dim_{\mathbb Q}\operatorname{span}\{1,t,t^2\}\le3.
$$

Since $M$ is a power of two and $M\ge4$, we have **$M=4$**. The two coefficients with $j=0,1$ in (3) now give

$$
H_0(t)=\pm\sqrt2\,H_1(t).
$$

The corresponding polynomial over $\mathbb Q(\sqrt2)$ cannot vanish identically. Its two coefficient polynomials are rational and (2) makes $H_0$ nonzero. This proves the relative quadratic bound. The degree of $\mathbb Q(\sqrt2,t)$ over $\mathbb Q$ is two or four. The absolute degree of $t$ divides it, so it is one, two or four. In the last case $\mathbb Q(t)=\mathbb Q(\sqrt2,t)$.

### A parity check for the minimal polynomial

In the first branch set $E=H_0^2$ and in the second set $E=H_0^2-2H_1^2$. In both cases

$$
0\ne E\in\mathbb Z[X],\qquad \deg E\le4,\qquad E(t)=0,\qquad
E(X)\equiv a+bX^4\pmod2.
$$

For odd $a+b$ this last polynomial is $1$ or $X^4$. If $t$ has primitive quadratic minimal polynomial $AX^2+BX+C$, Gauss's lemma factors $E$ into that polynomial and an integral polynomial of degree at most two. Modulo two both factors are one or both are $X^2$. Thus $B$ is even, $A\equiv b$ and $C\equiv a\pmod2$. In degree four the primitive minimal polynomial itself reduces to $a+bX^4$ since the quotient is an odd integer. For $t=r/s$ in lowest terms, clearing $s^4$ and reducing modulo two gives $as+br\equiv0\pmod2$. In particular numerator and denominator have opposite parities when the total count is odd.

## 5. Three directions give an absolute quadratic bound

Suppose the actual signed list after subtracting opposite lengths is nonzero and has at most three axes. Choose the positive direction on each. These positive vectors still sum to zero by ordinary Euclidean closure. There must be exactly three, since the list is nonzero and two different axes are linearly independent. They form a nondegenerate triangle and their lengths satisfy the strict triangle inequalities. A proper trapezoid, for example, gives this triangle by replacing the two bases by their length difference along the longer base. The two remaining vectors are its legs.

If $H_0(t)=0$ the assertion is proved. Otherwise the preceding proof gives $M=4$. All three axes must survive the labeling, since two axes allow no zero frequency. At a zero frequency the three positive lengths close in three directions which, after a common rotation, are eighth roots of unity. They are distinct up to sign. Positive closure forces each cyclic gap to be strictly below $\pi$. The gaps in units of $\pi/4$ are therefore three positive integers at most three summing to eight, necessarily $2,3,3$. The side lengths have ratio $1:1:\sqrt2$ in some order.

These lengths belong to the genuine closed triangle formed from the original vectors. Thus that triangle is isosceles right, and has a reflection symmetry. Subtracting opposite lengths commutes with all the placements. In the identity on the **signed edge lists** we can consequently replace each reflected placement by a direct one, composing its action on the triangle with the triangle's reflection symmetry. There is no claim that copies of this auxiliary triangle tile the frame.

Rebuild the labels for these direct placements. The triangle directions have ratios generating the eighth roots and these are preserved by the construction in Section 1. Write the new identity as $Af=0$. Normalize the triangle directions to lie in $\mu_8$. In each phase coset of $\mu_8$, remove a common phase and reduce the rest to

$$
P(X,Z)=C_0(X)+C_1(X)Z+C_2(X)Z^2+C_3(X)Z^3,\qquad Z^4=-1,
$$

with signed integral linear polynomials $C_j$. The product with $f$ vanishes separately in each coset. Choose a root $\zeta$ of $Z^4=-1$ with $f(\zeta)\ne0$, possible since $f$ has degree below four and is nonzero. Then $P(t,\zeta)=0$. Since $\zeta^2=\pm i$,

$$
C_0(t)^2+C_2(t)^2=C_1(t)^2+C_3(t)^2 .
$$

If this coset contains $a'$ tiles at scale one and $b'$ at scale $t$, the difference of the two sides as a polynomial in $X$ reduces to $a'+b'X^2$ modulo two. Some coset has at least one odd multiplicity because the cosets partition each scale class. That coset gives the required nonzero rational quadratic relation.

This proves the triangle assertion and its extension to three net directions. The entire three-direction argument also applies in a **rectangular** frame. The strict triangle inequalities on the three actual lengths already preclude complete cancellation under the labels. In fact cancellation in every class would require at least two members per nonempty class, hence a single class and one length equal to the sum of the other two. Thus no restriction on the frame angles is needed in this argument.

### Direct placements of triangles

If all triangle placements can be chosen orientation-preserving, then $t\in\mathbb Q(\sqrt2)$. This includes all isosceles triangles, by composition with a reflection symmetry of the prototype.

Indeed, in the full label group of order $2^k$ choose an odd character at which $f$ is nonzero. Such a character exists by evaluation at the roots of $Z^{2^{k-1}}=-1$. Since $B=0$, the corresponding value of $A(X)$ vanishes at $t$. It is a polynomial of degree at most one with coefficients in $\mathbb Z[\zeta_{2^k}]$ and reduces to $a+bX$ under $\zeta_{2^k}\mapsto1$ modulo two. At least one odd multiplicity makes it nonzero, so it gives $t$ in the real subfield of this cyclotomic field. Enlarge $k$ to at least three if needed. The real subfield has cyclic Galois group $(\mathbb Z/2^k\mathbb Z)^\times/\{\pm1\}$ generated by $5$. To see this, successive squaring gives $\nu_2(5^{2^j}-1)=j+2$, and all powers of $5$ are one modulo four. Its unique quadratic subfield is therefore $\mathbb Q(\sqrt2)$, present since $\zeta_8+\zeta_8^{-1}=\sqrt2$. The absolute degree bound of two proves the claim.

### Why a pentagon cannot give degree four

Use the three rows in Section 1. In the first row the two angles greater than $120^\circ$ are consecutive because the three other positions occur consecutively around the singly occupied $60^\circ$ corner. Four of the five directed sides differ by multiples of $60^\circ$. On killing odd torsion all four therefore use one axis. At most two axes remain, so $H_0(t)=0$.

In the second row all directions belong, up to rotation, to the twelfth roots. After killing odd torsion they lie in the fourth roots, again giving at most two axes.

In the last row the acute corner has neighbors $90^\circ,135^\circ$. Read toward $90^\circ$, setting the initial side direction to zero. The exponents of the five side directions in units of $\pi/8$ are precisely

$$
(0,4,7,8,10)\quad\text{or}\quad (0,4,5,8,10).
$$

The only parallel pair uses exponents $0,8$. In either order the isolated odd exponent and exponent $4$ survive all cancellations. Their ratio has order sixteen, which the labeling preserves. Thus $2M\ge16$, impossible in the branch $H_0(t)\ne0$. All pentagon cases give the quadratic bound. This also shows that degree four could only arise for a quadrilateral without parallel sides. $\square$

## 6. Orders three and five

Degrees one and two both occur for odd counts. Take the isosceles right triangle with vertices $A=(0,0)$, $B=(1,0)$ and $C=(0,1)$. Adjoin its half-turn about the midpoint of $AB$, with third vertex $D=(1,-1)$. The boundary $A,D,B,C$ is a nonrectangular parallelogram.

* Split $ABC$ by the altitude to its hypotenuse. The two pieces have scale $1/\sqrt2$ relative to the untouched half. This gives $a=2,b=1,t=\sqrt2$.
* Instead join the three side midpoints of $ABC$. Its four pieces have half the linear scale of the untouched half, giving $a=4,b=1,t=2$.

These examples also illustrate the parity test above. The quadratic example has minimal polynomial $X^2-2$, and the rational example has even numerator and odd denominator.

## 7. Two copies at each scale

The parity condition cannot be omitted, even when every placement is direct. Here are two constructions, each valid for every real $t>1$.

Four is the smallest even number of pieces for two distinct scales under our hypotheses. Indeed two convex pieces would be separated by a single cut. Equal side counts leave only a diagonal or a cut joining the interiors of opposite sides. A diagonal produces congruent triangles. In the second case a cut parallel to the other sides produces parallelograms, excluded here. Otherwise the two pieces are proper trapezoids whose unique pairs of parallel sides have the same perpendicular separation. Similarity therefore forces equal scales.

### Triangles by an altitude

Put $A=(0,0)$, $B=(1,0)$, $C=(0,t)$ and $D=(1,-t)$. In $ABC$ the foot of the altitude from $A$ is

$$
H=\left(\frac{t^2}{1+t^2},\frac{t}{1+t^2}\right)
  =B+\frac{C-B}{1+t^2}.
$$

It lies strictly inside $BC$, and

$$
BH:AH:HC=1:t:t^2 .
$$

Thus $ABH$ and $AHC$ are similar with linear ratio $t$. Explicitly, with $R(x,y)=(y,-x)$, the map $X\mapsto H+tR(X-H)$ sends $A,B,H$ to $C,A,H$. The half-turn $X\mapsto B-X$ supplies the other two triangles. They fill $A,D,B,C$, whose adjacent vectors $(1,-t)$ and $(0,t)$ have nonzero scalar product $-t^2$. There are two copies of each size, and the two at each scale cancel one another in every odd direction moment.

### Quadrilaterals with no parallel sides

Set $h=t$, $c=(h+1)/2$ and

$$
P_h=[(0,0),(c,c),(1,h),(0,h)].
$$

Its angles are $45^\circ,90^\circ,135^\circ,90^\circ$ in order, its side lengths $(h+1)/\sqrt2,(h-1)/\sqrt2,1,h$ and its area $(h^2+2h-1)/4$. In particular it is a true convex quadrilateral without parallel sides. Define

$$
W=\frac{h^2+2h-1}{2h},\qquad L=h+\frac1h,\qquad O=(W,W+L).
$$

Use the frame $0\le x\le W$, $0\le y-x\le L$, with acute angle $45^\circ$. Take the four tiles

$$
P=P_h,\qquad S=(1,h)+h^{-1}\operatorname{Rot}_{90^\circ}P,\qquad
O-P,\qquad O-S .
$$

Here the rotation is counterclockwise. The vertices of $S$ are

$$
(1,h),\quad (1-c/h,h+c/h),\quad (0,L),\quad(0,h).
$$

Since $W>c>1$ and $1-c/h>0$, substitution in the two frame inequalities puts every displayed vertex of $P,S$ inside or on the frame. The other copies follow by central symmetry. The line $y=h$ separates the interiors of $P,S$, both of which lie in $x+y\le h+1$. As $2W+L=2(h+1)$, their half-turns lie in the other closed half-plane. Finally

$$
WL=2(1+h^{-2})\frac{h^2+2h-1}{4}.
$$

The areas add to the frame area, so the four closed tiles fill it. Dilation of the drawing by $h$ gives scales $1,t$ with multiplicities $2,2$. This family retains the same four angles while the side ratios vary. It places no restriction on the arithmetic of $t$.
