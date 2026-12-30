# One projection can recover an entire tiling

[Contents](README.md) · [Centers in the plane](Centers.md) · [Recovery after erasures](Recovery.md) · [Pairwise distances](Distances.md)

For a known odd number $N>1$, divide a square into congruent compact convex tiles with nonempty, disjoint interiors, excluding parallel strips spanning the square. As in [the recovery theorem](Recovery.md#what-the-data-determine), the tiles have sides $a\le b$, parallel to the frame. Write $S$ for the frame side and

$$
m=S/a=kq,\qquad n=S/b=kp,\qquad
m\ge n\ge3,\qquad N=mn,\qquad \gcd(p,q)=1 .
$$

We use an orthogonal projection onto a line with a length scale. Only the multiset of readings is given. If several lines are used there is no information about which readings belong together.

**Theorem.** For the complete set of centers, or after erasing any one center, one projection whose direction has irrational slope relative to the frame recovers the entire tiling up to congruence. The angle of the frame to the line need not be given. For known frame directions the only freedom is a common translation along the kernel of the projection.

Here and below the readings are exact real numbers. There is no claim about stability under rounding. We first look at what can be done with a specified direction. Then we prove the affine rigidity which allows the direction to be unknown.

## A direction chosen in advance

Suppose an arbitrary noncollinear subset of the centers survives, and the frame directions are known. The multiset of $x+ty$ for either of the choices

$$
t=\sqrt[3]2\qquad\text{or}\qquad t=4N^2+1
$$

determines this planar subset up to a common translation in the kernel. For an orthogonal projection divide all readings by $\sqrt{1+t^2}$. This result concerns the surviving set itself. Any ambiguity in filling in further missing centers can still remain.

To prove it, compare two explanations paired by equal readings. Subtract the coordinates of the first matched point from each list. In the respective units $S/N$ all differences have integral components of absolute value less than $N$. Write the two pairs of coordinate columns as $X,Y$ and $X',Y'$. The columns $X+tY$ and $X'+tY'$ are proportional. All their two-row determinants vanish. Each determinant is an integer polynomial of degree at most two in $t$, with coefficients of absolute value less than $4N^2$.

For the cubic irrational each polynomial vanishes identically. For the specified integer $t$, divide by the lowest power with nonzero coefficient and reduce modulo $t$ to reach the same conclusion. The constant and quadratic coefficients give $X'=\lambda X$, $Y'=\mu Y$ since $X,Y$ are independent. The linear coefficient gives $\lambda=\mu$. Restoring the two actual length scales makes the coordinate differences identical, proving the assertion.

**No fixed finite set of rational directions suffices for every $N$.** Take any finite nonempty family of rational linear forms $f_j$ on the plane, including a vertical reading if desired. For each take a nonzero integral vector $v_j$ in its kernel. Multiply these successively by large enough integers that each length exceeds the sum of all previous lengths. The subset sums are then distinct. Separate them by parity of subset size into two sets $E,F$. Toggling membership of $v_j$ pairs $E$ with $F$ with equal $f_j$ readings.

Use a sufficiently large odd square array of $3\times3$ blocks, each tiled by three bars. Translate all subset sums into the interior as block indices. In the first picture use horizontal bars on $E$, in the second on $F$. Use vertical bars elsewhere, with one exception common to both pictures, the upper left block is horizontal. For each $j$ the paired blocks have identical projected block centers, so exchanging their orientations preserves the combined projection multiset. This works even if we remove the frame center from both data sets, since every block center is a tile center.

Horizontal bars are a strict minority for a large array. A congruence of the pictures would have to preserve the two axes separately, and the only horizontal boundary block forces it to fix the upper left corner. This leaves the identity, whereas $E\ne F$. The dependence on $N$ in our rational choice above is essential.

## Affine rigidity with one possible erasure

**Lemma.** Take two nonstrip tilings at the same odd $N$, with both center sets complete or each missing one point. Any affine bijection of the two surviving sets is a similarity carrying one whole tiling to the other.

Scale each square to side one with its own center at zero and axes along the frame. We shall show that the normalized map $P\mapsto MP+b_0$ is a square symmetry. The two sets span the plane, as will also follow from the positive covariance bound below.

**Second moments.** Put

$$
C=\frac{12}{N}\sum_{\text{survivors}}(P-\bar P)(P-\bar P)^{\mathsf T}
$$

using the surviving mean $\bar P$. Denote the matrix of the complete picture by $C_0$. The covariance of a uniformly distributed point in a rectangle of width $w$ and height $h$ is $\operatorname{diag}(w^2,h^2)/12$ about its center. Decomposing the second moment of the unit square over its equal-area tiles gives

$$
C_0=I-\operatorname{diag}(\overline{w^2},\overline{h^2}),
\qquad
\operatorname{tr}C_0=2-m^{-2}-n^{-2},
$$

where the bars denote averages over all tiles. If $z$ is erased then $\bar P=-z/(N-1)$ and

$$
C=C_0-\frac{12}{N-1}zz^{\mathsf T}.
$$

Every coordinate of $z$ has absolute value at most $(1-1/m)/2$. Since $(1-1/m)^2<1-1/N$, each entry of the correction has absolute value below $3/N$ and its operator norm is below $6/N$. For complete data the correction is zero. Hence

$$
(1-1/n^2-6/N)I<C\le I,\qquad
|C_{12}|<3/N,\qquad C_{ii}>1-1/n^2-3/N .
\tag{1}
$$

**The tile dimensions agree.** Write primes for the second picture. Then $C'=MCM^{\mathsf T}$. Suppose $n'\ge n+2$, so $N\ge(n+2)^2$. Since $n\ge3$, (1) gives

$$
C>\left(1-\frac9{(n+2)^2}\right)I>
\left(\frac{n}{n+2}\right)^2 I .
$$

It follows from $C'\le I$ that $\|M\|<(n+2)/n$. A surviving nearest pair exists by [the disjoint-pairs lemma](Errors.md#enough-closest-pairs-survive). Its separation $1/m=n/N$ maps to a distance strictly below $(n+2)/N$, impossible since the second minimum is $n'/N$. Interchanging the two pictures and using oddness proves $n=n'$. The parameters $m,k,p,q$ agree as well.

For $k=1$ both pictures are grids. Take rows with $m$ places in both pictures. We have $m\ge n+2$. Every row retains at least $m-1>n$ points and every nonrow line contains at most $n$. Thus rows map to rows. All row levels survive, so the vertical coordinate changes only by a sign. At least two complete rows map to complete rows. The line of their midpoints fixes the vertical axis, and their equal spans fix the horizontal scale. This gives a square symmetry.

**A shortest vector is still shortest.** For $k\ge3$ and $p<q$,

$$
\frac1{n^2}+\frac6N\le
\frac1{9p^2}+\frac2{3p(p+2)}<\frac1{p^2+1}.
$$

The last inequality follows on clearing denominators, or by checking $p=1$ and using $7/(9p^2)<1/(p^2+1)$ for $p\ge3$. It follows that $\|M\|^2<1+1/p^2$. In common mesh units the image of a closest pair has integer squared distance in $[p^2,p^2+1)$. Hence it too is a closest pair, parallel to an axis.

For square tiles use $p=1$ and $7/n^2<1/2$ when $n\ge5$. For $n=3$ the bound $|z_i|\le1/3$ gives $C\ge(5/9)I$, still enough for $\|M\|^2<2$. Both axes retain closest pairs in a grid of squares, so the linear map is a signed permutation matrix. Translation vanishes since all extreme rows and columns retain points.

**Eliminating shear.** In the remaining case $k\ge3$, $p<q$, compose with square symmetries to make a closest vector and its image horizontal with the same sign. We may write

$$
M=\begin{pmatrix}1&g\\0&d\end{pmatrix},\qquad d>0 .
$$

Here $N\ge27$, hence $C_{22},C'_{22}>7/9$. Since $C'_{22}=d^2C_{22}$ and $C'_{12}=d(C_{12}+gC_{22})$, we get

$$
|g|\le\frac{|C_{12}|}{C_{22}}+
\frac{|C'_{12}|}{\sqrt{C_{22}C'_{22}}}<\frac8N<\frac1q .
$$

At least one vertical wall retains all centers of the tiles against it, since no tile can touch both opposite walls. Take two consecutive tiles there. Their center heights differ in mesh units by an integer $t$ with $1\le t\le q$. The horizontal difference and its image are integral, so $gt$ is an integer. This forces $g=0$.

In mesh units all centers relative to the frame center are integral. The surviving mean in either coordinate is within

$$
\frac{kpq-p}{2(N-1)}<\frac12
$$

of the frame center. The horizontal translation, now integral, is therefore zero. If a center was erased its horizontal coordinate is the same in the two pictures by the complete mean. Thus the complete second moments in the horizontal direction agree, and so do the vertical moments since the complete traces agree. The two vertical corrections are each in $[0,3/N)$, so $|C'_{22}-C_{22}|<3/N$. Therefore

$$
|d-1|\le|d^2-1|<4/N<1/q .
$$

The same pair of tiles on the wall gives $(d-1)t\in\mathbb Z$, hence $d=1$. The mean argument removes the vertical translation too.

After alignment, an erased center is determined by the complete mean zero. The [leftmost-center rule](Centers.md#drawing-one-tile-at-a-time) gives all tile orientations. This proves the lemma. $\square$

## The projection angle need not be supplied

Subtract one reading from all the others. In each normalized frame the planar differences have rational components. An irrational slope makes the projection injective on rational vectors, and the points span the plane. Hence the differences of readings span a two-dimensional space over $\mathbb Q$, even with the unknown common length scale.

Choose two independent reading differences over $\mathbb Q$. Express every other difference as a rational linear combination of these two. The coefficients are exactly the affine coordinates of the corresponding center in the basis of the two corresponding planar differences. Any other explanation has the same rank two, hence also irrational slope and the very same affine coordinates. It gives an affine bijection of the surviving centers.

By the lemma that map is a similarity of the whole tilings. The two actual linear projection forms agree under its linear part, since they agree on a spanning pair. Both have unit norm. The similarity ratio must therefore be one. In the plane with the projection line fixed, the remaining possibilities are a translation perpendicular to that line and possibly a reflection in it. When the frame axes are known, no nonidentity square symmetry fixes an oriented projection direction of irrational slope. This proves the theorem. $\square$

One need not implement an oracle for rational independence to reconstruct a picture in an exact comparison model. Enumerate the finitely many factorizations in (1) of [the recovery chapter](Recovery.md#what-the-data-determine) and their integer-grid tilings, including each possible erasure. For two independent planar differences try assignments of the corresponding readings. Solve the two linear equations for the projection covector including scale, and check the whole multiset. Its norm gives the side of the square.

## Distances with one missing center

The [two examples with 27 tiles](Distances.md) show how even a complete multiset of pairwise distances can fail. Both remain counterexamples when the common frame center is deleted. Among nonstrip tilings, 27 is still the first odd count at which failure is possible after **one** erasure.

Indeed, below 27 the only possible nonstrip grids have dimensions $(m,n)=(3,3),(5,3),(7,3),(5,5)$. Each count specifies the grid and the least remaining distance gives the scale. It remains to find the erased point $z$ up to grid symmetry. Place the frame center at zero. Subtracting the surviving pairwise squared-distance sum from the full one gives

$$
\sum_{P\ \mathrm{in\ the\ full\ grid}}\|P-z\|^2
=\sum_P\|P\|^2+N\|z\|^2 .
$$

This determines the radius of $z$. For coprime $m,n$ write $z=S(i/m,j/n)$ with $|i|<m/2$, $|j|<n/2$. Reducing the known integer $n^2i^2+m^2j^2$ modulo $m^2$ and $n^2$ gives the two squares $i^2,j^2$ separately. For the two square grids the six unordered sums of two members of $\{0,1,4\}$, repetitions allowed, are distinct. This proves uniqueness up to the frame symmetries. The exclusion of strips matters. For three strips, deleting the middle or an end can give the same distance after a change of scale.

The situation changes if the distances come from a common reference point. We give three versions, with a different amount of information about the reference in each.

**Two marked centers.** Choose the endpoints $U,V$ of an edge of the convex hull of the surviving points. Supply $UV$ and the unordered list of ordered pairs $(UP,VP)$ for all other survivors. All points are on the same side of the line $UV$, including possibly the line itself. Intersecting the two circles for each pair recovers the planar data up to reflection, hence the tiling by [the one-erasure theorem](Errors.md#minimum-distance-and-reconstruction).

**A specified external point.** In the unit frame with center zero, put the reference at $(t,t^2)$ where $t=\sqrt[7]2$. Only the unlabelled actual lengths to the survivors are given. The square side $S$ is unknown. For normalized rational coordinates $P_i=(x_i,y_i)$ the actual squared distance is $S^2 K_i(t)$ where

$$
K_i(T)=T^4+(1-2y_i)T^2-2x_iT+x_i^2+y_i^2.
$$

Pair two explanations by the given readings. All polynomials $K_i'K_j-K_iK_j'$ vanish at $t$, where primes denote the second explanation. Their degree is at most six, so each is identically zero by the degree of $t$. Comparing coefficients of degrees six and five gives $x_i'=x_i+u$, $y_i'=y_i+v$ for constants $u,v$. Degree four gives

$$
u(x_i-x_j)-v(y_i-y_j)=0 .
$$

The survivors span the plane, so $u=v=0$. Any distance then gives $S$ and the whole tiling is recovered in frame coordinates.

## An unknown reference point

**Theorem.** Suppose the normalized reference coordinates $(u,v)$ satisfy that $1,u,v$ are linearly independent over $\mathbb Q$. Given only the multiset of distances to that point, one recovers both the reference and the whole tiling up to congruence, for complete data or one erasure. The proof below uses a finite check at 27 tiles.

Lift the normalized centers by

$$
L(P)=(x,y,x^2+y^2).
$$

The difference between two actual squared distances is the scalar product of the corresponding lifted difference and $S^2(-2u,-2v,1)$. This linear functional is injective on rational vectors. The lifted points span affine three-space. Indeed three collinear centers lift to three noncollinear points of a vertical plane and an off-line center lifts outside it. We verify the needed lines below.

The squared-distance differences therefore have rational rank three. In any other explanation the rank must again be three. Choosing three independent differences and expressing the others in that basis gives identical rational affine coordinates in both lifts, as in the projection proof. Thus an invertible affine map of three-space carries one lifted picture to the other.

Write its first two coordinates as

$$
P'=AP+w\|P\|^2+b ,
$$

where $w,b$ are two-component columns. Its third coordinate is an affine function of $x,y,x^2+y^2$ equal to $\|P'\|^2$ on the survivors. Subtract it from the squared norm of the displayed expression. The resulting polynomial vanishes at every survivor. On a line parametrized by distance its quartic coefficient is $\|w\|^2$. Five collinear points therefore force $w=0$. Two horizontal lines with four points each and different sums of abscissas also suffice. Otherwise the two quartics would have identical nonzero leading coefficients and identical cubic coefficients, so their four roots would have equal sums. The same works with vertical lines.

When $w=0$ the planar map is an affine bijection, since the full three-dimensional linear part is invertible and preserves the vertical direction. By the lemma the normalized pictures agree up to a square symmetry. The three independent lifted differences now determine $S^2(-2u,-2v,1)$ uniquely by a linear system, giving the scale and the reference.

### Finding the required lines

If $q\ge5$, consider a wall containing a short tile edge. The number of short edges there is a positive multiple of $q$, by reducing the wall length modulo $q$ in mesh units. Their centers are collinear. Corner tiles supply such short edges on at least two distinct walls. A tile has only two short edges, opposite one another, and spans neither frame dimension. Thus one erased center can spoil at most one of these sets. A grid of squares of order at least five also retains a complete line. For $q=3$ we have $p=1$. If $k\ge5$, there are at least $3k^2-1$ centers on at most $3k$ horizontal lines, so one contains at least five.

**Twenty-seven tiles.** Here the square has side nine and the bars have length three. Starting with the first empty unit cell in bottom-to-top row order, try a bar to its right or above it, including that cell. Reject an overlap or an exit from the square. No other bar can contain this first cell, so the recursion lists every tiling exactly once. In each full drawing and after each possible single erasure, group the centers by row and by column. First test for at least five on a line. Otherwise collect the sums of the other coordinate in all four-point lines, separately in each direction. Two distinct sums in either direction suffice.

| Data | Five on a line | Two different four-point sums needed | Neither |
| --- | ---: | ---: | ---: |
| Complete | 37,160 | 0 | 0 |
| One erasure | 999,404 | 3,916 | 0 |

These counts are reproduced by [the integer enumeration](../../Code/Square-Tilings/recovery.py), functions `all_centers` and `line_tests`. The count of erasures is $27\cdot37160$. This is the only enumeration of tilings needed here.

**Nine tiles.** In grid units the points are $\{-1,0,1\}^2$. With all nine points, apply second central differences in both coordinates to the polynomial above at the origin. The only surviving term is $2\|w\|^2x^2y^2$, so $w=0$.

With one erasure, at least one full row and a point outside it remain. Use the following affine invariants of the eight lifted points. For each four-point subset take the absolute determinant of the rows $(1,x,y,x^2+y^2)$. This is six times tetrahedron volume. All determinants scale by the same positive factor under an invertible affine map. Count the zero determinants, and let $h(P)$ count the tetrahedra of **smallest positive** volume incident with $L(P)$. The following table uses two classes specified by their values of $h$.

| Missing point | Coplanar quadruples | First class $h$ | Second class $h$ | Mean heights of the classes |
| --- | ---: | --- | --- | --- |
| Center | 10 | 12 | 20 | $2,1$ |
| Side midpoint | 7 | 11 or 12 | 18 | $2,2/3$ |
| Corner | 8 | 15 | 23 or 24 | $2,1$ |

For a direct check use $(0,0),(0,1),(1,1)$ as deleted representatives and take the $\binom84=70$ quadruples in each case. The last column of the determinant is the sum of the two middle columns modulo two, so all values are even. Count a zero toward coplanarity and an absolute value two once at each of its four vertices. These give the table, also checked by `tetrahedron_data` in [the same program](../../Code/Square-Tilings/recovery.py).

In the first row the classes are the four corners and the four side midpoints. In the second they are the four corners and the set consisting of the center and the two side midpoints neighboring the missing midpoint around the boundary. In the last row they are the remaining opposite pair of corners and the four side midpoints. The two classes in each row have identical planar means and distinct lifted mean heights. The coplanarity count identifies the row, and the affine map must carry the two class means to the corresponding two means. Their joining line is vertical, proving $w=0$ also here. $\square$

To repeat the two finite checks, run `python -B recovery.py` with Python 3.10 or later and assertions enabled in [the square code directory](../../Code/Square-Tilings/). The program uses only the standard library.
