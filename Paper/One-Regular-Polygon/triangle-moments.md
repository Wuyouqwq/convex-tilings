# Forty-two orders from a cubic direction sum

[Finite angle enumeration](triangle-angles.md) · [Individual orders](triangle-small.md)

The [enumeration](triangle-angles.md#3-the-fixed-systems) left 42 orders with $d>12$ and $d=4m$, $m$ odd, apart from eight orders considered separately. We show that the 42 can be rejected by tests on integer indices alone once two geometric criteria have been proved. There is no numerical trigonometric sign test.

## 1. A one-dimensional space of moments

Let $\ell_j,u_j$ be the lengths and directed unit vectors of the counterclockwise prototile. For any rational-linear real-valued function $f$ on the span of all elementary lengths and one, put

$$
 Z_f=\sum_j f(\ell_j)u_j^3 .
$$

**Cubic direction lemma.** For a tiling by one unit equilateral triangle and congruent tiles, all $Z_f$ with $f(1)=0$ lie on a common real line through zero. The lemma holds for any number of tiles, and also with additional rectangular pieces.

Indeed each direct copy contributes $Z_f$ multiplied by the cube of a unit complex number. A mirror copy also conjugates $Z_f$ and negates it from reversal of traversal. Thus the sum over the tiles is $T Z_f$ for a fixed real-linear operator $T$ on the plane. Additivity permits subdivision, and reversal negates the contribution. Inner seams and the opposite sides of rectangles cancel, while the three directions of the triangle have the same cube. If $v$ is one of them,

$$
 T Z_f=-3 f(1)v^3.
$$

The identity function gives a nonzero right side, so $\ker T$ has dimension at most one. This proves the lemma. The same argument works for several equilateral triangles of side lengths $h_s$ if $\sum_s h_s v_s^3\ne0$ and the test functions vanish on all $h_s$.

## 2. A rational wall

Return to one filler of side one and an odd number of congruent quadrilaterals. For $d=4m$ the two classes are $A=\pm\mu_m$ and $B=\pm i\mu_m$. Give $\mu_m,i\mu_m$ positive signs. The two signed sums $p,q$ are rational by the [signed length lemma](triangle-case.md#2-signed-lengths-on-direction-classes), and cannot both vanish. A congruence may exchange the classes and change signs, but it acts uniformly on a whole class.

Suppose the sides in each class are consecutive in the cyclic order. Then **one frame dimension is rational**. For arbitrary rational-linear $f,g$ vanishing at one, send a segment of length $\ell$ in class $A$ to $(\pm f(\ell),0)$ and one in $B$ to $(0,\pm g(\ell))$ according to its sign. Every tile closes separately in each coordinate, and the steps of each class run consecutively, so each tile has zero new area. The filler has zero increments along its whole sides. The subdivisions on any side remain collinear. By [area additivity](triangle-case.md#3-subdivisions-in-area-arguments) we get $f(W)g(H)=0$ for the frame dimensions $W,H$. If both were irrational the two functions could be chosen independently with $f(W)=g(H)=1$.

Let $\rho$ be the dimension over $\mathbb Q$ spanned by the four lengths in $\mathbb R/\mathbb Q$. We have $\rho\le2$ by the two signed equations. If $\rho=2$, the vectors $(f(\ell_j))_{j=0}^3$ for $f(1)=0$ exhaust the real kernel of the two rows of signs. Indeed they are in this kernel, and arbitrary values can be assigned independently on two basis elements modulo $\mathbb Q$.

Choose a wall of rational length without any positive-length filler side, possible since the triangle cannot contain two parallel sides. The four counts of whole tile side types there annihilate all these vectors. They therefore belong to the span of the two rows of signs. Within a class the counts must be proportional to the signs. A class with both signs is absent, and a class with one sign has equal counts for all its sides.

This gives the **rational wall test** used by the checker. Some class must provide a side with two nonobtuse ends, by the wall count in [Section 1](triangle-case.md#1-the-number-of-sides). This class has only one sign, and every one of its sides is used. For each obtuse end $x$ of those sides the deficit $180^\circ-x$ must be a sum of tile angles and possibly a triangle angle. Allowing arbitrary repetitions even of $60^\circ$ only weakens the necessary test. With indices $r_j$ from the enumeration, the class is $r_j\bmod 2$ and within it equality of signs is equality modulo four.

## 3. Two facts about roots of odd order

For roots of odd order the following facts hold.

1. Three distinct real parts are affinely independent over $\mathbb Q$. Thus $\sum n_j r_j=\sum n_j=0$ for three distinct real parts $r_j$ and integers $n_j$ implies all $n_j=0$.
2. A rational ratio of two nonzero imaginary parts is $1$ or $-1$. Two distinct real parts with rational ratio must be $1$ and $-1/2$ in some order.

To see this, put the roots in $\mu_m$ with $m$ odd and reduce the cyclotomic integers modulo a maximal ideal over two. The reduction is injective on $\mu_m$ because the factorization of $X^m-1$ into its linear factors remains separable in characteristic two. In the first relation divide out the common factor of the $n_j$. Exactly two coefficients are odd because the sum is zero. Multiply the real-part relation by two and reduce. For the two corresponding roots we get

$$
 z+z^{-1}=w+w^{-1}
$$

in the residue field. The two possible roots of the quadratic are $w,w^{-1}$, implying coincidence of the original real parts.

For a ratio clear denominators with relatively prime integer coefficients, multiplying the relation by two for real parts and by $2i$ for imaginary parts. If both coefficients are odd, the same argument shows that the two roots agree or are inverse. If just one coefficient is odd, the corresponding root reduces to a solution of $z^2=1$ and must itself be one. Its imaginary part is zero. In the real-part case the other real part must also be rational. Twice a rational real part is an algebraic integer in $[-2,2]$, hence integral. Odd order leaves only $1,-1/2$ as real parts. This proves both facts.

## 4. Three sides in one class

Suppose the three sides are pairwise nonparallel. Rotate the singleton to direction $i$, writing its length as $q>0$. Write the other three vectors as $x_j z_j$, where $z_j\in\mu_m$ and $x_j$ are signed lengths. We have

$$
 \sum x_j=p,\qquad \sum x_j z_j=-iq .
$$

Here $p,q$ are rational. The three distinct points $z_j$ on the circle are noncollinear, so the equations and their conjugates determine the $x_j$ in $K=\mathbb Q(i,\mu_m)$. Let $\sigma$ fix $\mu_m$ and send $i$ to $-i$, a cyclotomic automorphism by the Chinese remainder theorem. It commutes with conjugation. Put $x_j^-=(x_j-\sigma x_j)/2$. These are real and satisfy

$$
 \sum x_j^-=0,\qquad
 \sum x_j^-\operatorname{Re} z_j=0,\qquad
 \sum x_j^-z_j=-iq .
 \tag{1}
$$

If $\rho\le1$, this nonzero triple is proportional to a rational triple. Indeed the $x_j$ are rational-affine expressions in one real generator, and taking minus components annihilates the constants. By Section 3 two real parts must agree, say at $r$, and the third is $s\ne r$. Equation (1) gives $x_3^-=0$, so $x_3$ is rational because the common generator has nonzero minus part. The original real equation gives $pr+(s-r)x_3=0$. Since $x_3\ne0$ and an odd-order root has nonzero real part, $s/r$ is rational. Thus $r,s$ are $1,-1/2$ in some order. The three roots must be the three cube roots of unity.

If $\rho=2$, the signed values $f(x_j)$ can be arbitrary with sum zero, the singleton having rational length. Since negating a direction negates its cube, the cubic direction lemma puts all differences of $z_j^3$ on one real line. Three points of a circle lying on a line cannot all be distinct, so two cubes coincide. The corresponding actual sides form an unoriented angle of $60^\circ$.

Thus **some pair makes $60^\circ$ as unoriented lines**, and unless all three lines lie on a common $60^\circ$ grid we have $\rho=2$ and can apply the rational wall test.

## 5. Two consecutive pairs

Write the angles in cyclic order as $a,c,b,d'$ where $a,b$ are between sides of the same class and $c,d'$ change class. Assume

$$
 a\ne b,\qquad a+b\ne180^\circ,\qquad c\ne d'.
 \tag{2}
$$

Taking square roots within $\mu_m$, rotate the signed directions of the two pairs to

$$
 e^{iA},\ e^{-iA},\quad i e^{iC} e^{iB},\ i e^{iC}e^{-iB},
 \qquad e^{iA},e^{iB},e^{iC}\in\mu_m .
$$

Thus each actual vector is its signed length times the listed direction. Denote the signed length sums of the pairs by $p,q$ and their respective differences by $x,y$. Closure reads

$$
 p\cos A+i x\sin A+i e^{iC}(q\cos B+i y\sin B)=0.
$$

Equating the two real coordinates gives

$$
 x=\frac{p\cos A\sin C-q\cos B}{\sin A\cos C},\qquad
 y=\frac{p\cos A-q\cos B\sin C}{\sin B\cos C}.
 \tag{3}
$$

The denominators are nonzero by nonparallelism of adjacent sides and odd order of $e^{iC}$. All lengths belong to $K$ as above. The involution fixes the cosines and negates the sines of $A,B,C$.

If $pq\ne0$, their minus components satisfy

$$
 \frac{x^-}{y^-}=-\frac qp\frac{\sin(2B)}{\sin(2A)} .
$$

A rational ratio would force $|\sin a|=|\sin b|$ by Section 3, contrary to (2). Hence $\rho=2$.

If $p=0$, then $q\ne0$, $x=x^-\ne0$ and $y=-q\tan C/\tan B$ is fixed by $\sigma$. If $\rho<2$, the latter must be rational. Then $\sin(C+B)$ and $\sin(C-B)$ have rational ratio or one vanishes, by writing them as $\sin C\cos B\pm\cos C\sin B$. A vanishing sine gives $y=\pm q$, and one side is zero. Otherwise the two sines are equal up to sign by Section 3. Equality is impossible since $\cos C\sin B\ne0$. Opposite values give $\sin C=0$, so $e^{iC}=1$. Now $y=0$. The first pair has opposite signs, the second equal signs. In the displayed direction list the two turns between pairs then agree modulo a full turn. Indeed the difference of the two unsigned steps is $\pi$, canceled modulo $2\pi$ by the one sign change between the ends of the first pair. As both turns lie in $(0,\pi)$ this gives $c=d'$. The contradiction proves $\rho=2$. The case $q=0$ exchanges the pairs.

In rank two the two chord vectors between the cubes in each pair can be obtained separately as $Z_f$, by assigning opposite signed values to that pair and zero to the other. If nonzero these chords are parallel to the imaginary axis and to $e^{3iC}$ respectively. They cannot be parallel to each other since the latter has nonzero real part. The cubic direction lemma forces a coincident pair of cubes. Hence **one of $a,b$ is $60^\circ$ or $120^\circ$**.

## 6. The integer tests

The [checker](../../Code/Triangle-Filler/check.py) performs the following comparisons on the surviving orders with $d=4m>12$, $m$ odd. It verifies the hypotheses of each criterion before applying it. In particular any alternating order or unmet hypothesis would be reported separately.

* In the three-side case let $a,b$ be the angles between the three consecutive sides. Parallelism of the first and third would require $a+b=180^\circ$. A $60^\circ$ pair of lines requires one of $a,b,a+b$ to be a multiple of $60^\circ$, and two such multiples place all three on that grid. The 23 cases are pairwise nonparallel. Thirteen fail the first test. In each of the ten others exactly one multiple occurs, and the rational wall test fails.
* For the two pairs all 19 orders satisfy (2). Eleven have neither required angle, and eight fail the rational wall test.

For an angle index $k$ divisibility here is just $d\mid6k$. The wall deficit test uses the semigroup generated by the four angle indices and $d/6$. This accounts for all 42 orders without a sign decision on any approximate length or area.

[The eight individual orders](triangle-small.md)
