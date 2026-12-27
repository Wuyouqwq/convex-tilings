# From General Convex Tiles to Three Cyclic Angle Sequences

[Main theorem](00-theorem.md) · [Pentagons](02-pentagons.md) · [Quadrilaterals](03-quadrilaterals.md) · [Integer verification](../../Code/Dyadic-Areas/angles.py)

**Reduction theorem.** Suppose a nonrectangular parallelogram with nonempty interior is tiled by finitely many similar convex $n$-gons, $3\le n\le5$, with pairwise disjoint interiors. The prototile is not a parallelogram. Reflections, partial edge contacts, and meetings of several tiles at a point are allowed. Let $\nu$ be an additive valuation above $2$ normalized by $\nu(2)=1$, and let $p_i$ be the area fractions of the tiles. If $\Delta=-\min_i\nu(p_i)<1$, then, in units of $\pi/8$, the cyclic angle sequence of the prototile is one of $1465,2374,24756$, up to reversal.

**Reduction from general convex partitions.** The outer parallelogram, henceforth the frame, has nonempty interior. Finiteness and similarity imply that every tile has nonempty interior. If the intersection of two tiles contained three noncollinear points, it would contain the interior of a triangle, a contradiction. Every tile boundary point in the interior of the frame belongs to another tile as well. Otherwise the finiteness of the closed cover would give the point a neighborhood covered exclusively by the first tile. Thus the boundary of each tile lies on finitely many lines, so the tiles are polygons. Merging collinear sides gives a common number $n$ of sides. If a convex partition leaves the assignment of boundary points unspecified, taking closures preserves interiors and areas. Whether the prototile is a parallelogram is likewise determined by its closure.

Partition the four frame corners into two pairs of adjacent corners. Treat each remaining junction separately, removing straight angles contributed by sides passing through it and omitting empty groups. For a group of $b$ genuine tile angles with sum $m\pi$, we have $m=1,2$ and $2b\ge3m$, with strict inequality for a pair of frame corners. Summing over the groups for $N$ tiles gives $2nN>3(n-2)N$, whence $3\le n\le5$.

We assign two labels to each edge. A lemma on projections onto at most three positions then excludes triangles, trapezoids, and several angle sequences. The rationality of the actual angles will also follow from the argument.

## 1. Two labels determined by the angle relations at junctions

After merging adjacent collinear sides, let $\theta$ be the column of interior angles of the prototile divided by $\pi$. Label the angle positions separately even when their values agree.

At each junction other than a frame corner, remove any straight angles contributed by sides passing through the junction. The genuine angles sum to $m$ straight angles. Omit empty groups. For the frame corners, now form a group from **each** pair of adjacent corners, giving each of the four groups weight $1/2$ and every other group weight $1$. If $v$ is the row of multiplicities of the angle positions in a group and $c$ its weight, then $v\theta=m\in\{1,2\}$. Write $|v|=\sum v_i$. We have $2|v|\ge3m$. Put

$$

r=2v/m,\qquad P_*=\{z\in[0,1]^n:\textstyle\sum z_i=n-2,\ rz=2\ \text{for every actual group}\}.
$$

Then $r$ is a nonnegative integer row with $|r|\ge3$, and

$$
 \sum cm=(n-2)N,\qquad
 \sum\frac{cm}{(n-2)N}\,r=\frac{2}{n-2}\mathbf1 .                 \tag{1}
$$

Here $\mathbf1$ is the all-ones row. Since $P_*$ contains the actual angle vector $\theta$ in the open cube, its affine hull is precisely the solution space of the displayed equalities.

### 1.1. Rational test angles and integer increments

Take any rational $y\in P_*$. Let $D$ be its least common denominator and $M$ the largest power of two dividing $D$. Choose an integer column $d$ satisfying $rd=0$ for all actual groups. The zero column is allowed. By (1), $\sum d_j=0$. Subdivide the edges at the junctions. At each end of each segment, assign the ray pointing toward the other end a pair of labels

$$
             (a,b)\in(\mathbb Z/2M\mathbb Z)\times\mathbb Z .
$$

* Passing from one end of the segment to the other adds $(D,0)$.
* Sweeping counterclockwise across angle position $j$ at a junction adds $(Dy_j,d_j)$. A straight angle contributes $(D,0)$. For the sector outside the frame, use the negative of the total increment inside the frame.

The labels are consistent. Expand each vertex of the subdivision graph into a small circle and accumulate the increments along the original segments and the circular arcs. The sum around each circle is zero. The same holds for each tile face. In a counterclockwise traversal each genuine angle contributes $(D(1-y_j),-d_j)$ and each straight angle contributes zero, for a total of $(2D,0)$. Thus the sum around every bounded face vanishes, which gives path independence. Along a whole tile side the straight angle at a subdivision point preserves the label in the direction of travel. Along a frame side the straight-angle group inside the frame does the same at each intermediate junction. Since adjacent frame corners form a group, the labels on opposite frame sides, read along the perimeter, differ by $(D,0)$.

**Key point.** Only $y,d$ enter the calculation of the labels. All edge lengths retain their actual positive values. The affine hull is defined by rational equations and meets the open cube, so such a $y$ exists. The actual angles need not be rational, and the test angles need not realize a new tiling.

### 1.2. Balance of the labels

Impose $Z^M=-1$ and represent a label by $Z^aY^b$. Let $*$ invert both variables. Since $D/M$ is odd, reversing direction changes the sign. Give the first side of the prototile label zero and use the increments of Section 1.1 to label the whole circuit. Let $f$ be the sum of the label monomials multiplied by the corresponding positive side lengths. The labels of each tile are obtained from those of the prototile by a common translation, preceded by negation for a reflected tile. Sum the scale factors multiplied by the corresponding translation monomials, separately for orientation-preserving and reflected copies, to obtain $P,Q$, respectively. Reading each tile counterclockwise reverses the order for reflected copies. Interior seams cancel segment by segment, and opposite sides of the frame cancel. Hence

$$
       Pf=Qf^*,\qquad (PP^*-QQ^*)f=0 .                           \tag{2}
$$

Extend the valuation to the numbers needed below. Normalize the scale factors $u_i$ so that $\min_i\nu(u_i)=0$ and put $S=\sum u_i$. From $p_i=u_i^2/\sum u_j^2$ and $S^2\equiv\sum u_i^2\pmod2$ we get $\nu(\sum u_i^2)=\Delta$ and $\nu(S)=\Delta/2<1/2$. It follows that

$$
 \boxed{\text{For some primitive }2M\text{th root of unity }\zeta,\quad
 f(\zeta,Y)=0\ \text{as a Laurent polynomial in }Y.}             \tag{3}
$$

Otherwise $PP^*-QQ^*$ would vanish at every root of $Z^M=-1$, so its standard remainder in $Z$ would be zero. Reducing modulo $2$ and setting both variables equal to one would give $S^2\equiv0$, a contradiction. Here and below, all reductions take place in the valuation ring.

## 2. At most three projection positions

In this section take $d=0$. Reduce $f$ to its standard remainder modulo $Z^M+1$. Call the exponents with nonzero coefficients the *projection positions*.

**Lemma.** Under $\Delta<1$, the standard remainder is either zero or has at least four projection positions.

**Proof.** Equation (3) rules out one or two terms, since the ratio of distinct powers at two different positions is nonreal at a primitive root. Suppose there are exactly three positions. Factor out a monomial and write the remaining polynomial as $g(Z^h)$, where $h$ is the greatest common divisor of $M$ and the pairwise differences of the three positions. Put $m=M/h\ge4$. Two exponents of $g$ differ by an odd integer.

By (3), $g(\eta)=0$, where $\eta=\zeta^h$ is a primitive $2m$th root of unity. The three terms with their fixed signed coefficients form a nondegenerate triangle. If $g(\eta^a)=0$ for odd $a$, the side lengths determine the angles, so the two triples of vectors differ only by a common rotation or reflection. Comparing the pair whose exponents differ by an odd integer gives $a\equiv\pm1\pmod{2m}$. Hence $f$ vanishes at exactly $2h$ of the $M$ roots. By the sine rule, after division by a common nonzero real number, the three coefficients belong to

$$
          K=\mathbb Q(\eta+\eta^{-1}).
$$

Indeed, $i\in\mathbb Q(\eta)$, and the sines of the angles of the triangle can all be expressed using differences of powers of the primitive root. Put $e=m/2$. Then $\nu(K^\times)=e^{-1}\mathbb Z$. To see this, all primitive $2m$th roots reduce to one in the residue field, and the geometric sums for odd powers are units. Thus the factors $1-\eta^a$ for odd $a$ modulo $2m$ all have the same valuation. Their product is two, so $\nu(1-\eta)=1/m$. The first $e$ powers of $2-\eta-\eta^{-1}$, starting with the zeroth power, therefore have distinct valuations modulo one. They already form a basis of $K$ over $\mathbb Q$, since $[K:\mathbb Q]=e$.

Fix the orientation and translation label of every tile. The first equation in (2) is now a linear system over $K$ in the scale factors. For any $K$-valued solution with nonnegative valuations, the second equation in (2) shows that the standard remainder of $PP^*-QQ^*$ has at least $M-2h$ roots. Successively dividing out the corresponding monic linear factors leaves integral coefficients. Each root $\omega$ satisfies $\nu(1-\omega)=1/M$. Evaluating at one and using the congruence with $S^2$ modulo $2$ gives

$$
                   \nu(S^2)\ge1-2h/M=1-1/e .
$$

Consequently $\nu(S)\ge1/2$. Otherwise the even integer $2e\nu(S)$ would lie in $[e-1,e)$, whereas $e$ is even.

This bound extends to every integral solution over an extension field. Take a row basis of the solution space over $K$. Among the nonsingular maximal square submatrices of the basis matrix choose one whose determinant has minimal valuation, and multiply on the left by its inverse to turn it into the identity. Cramer's rule shows that all other entries are integral as well. For any integral solution over an extension field, its coefficients in the new basis are precisely its coordinates in the identity columns and hence are integral. Thus the sum of its scale factors satisfies the same lower bound, contradicting the actual scale factors. This proves the lemma.

**Triangles and trapezoids.** If a quadrilateral has exactly one pair of parallel sides, impose the additional condition that the two adjacent angles along a transversal side sum to one when choosing rational $y$. The actual vector $\theta$ is a real solution, so a rational solution exists. The two parallel sides then have opposite labels and combine into a signed difference of lengths. The difference is nonzero, since otherwise the prototile would be a parallelogram. The actual resultant vector and the other two sides form a nondegenerate triangle. Both for a triangular prototile and for this resultant triangle the three lengths satisfy the strict triangle inequalities, so the projection remainder cannot vanish identically. The lemma excludes both types of prototile.

## 3. Positive-dimensional quadrilateral cases and small powers of two in the denominator

Suppose the quadrilateral has no parallel sides. If $P_*$ is not a singleton, choose an integer solution $d$ of the homogeneous equations with $d_j\ne0$ for every coordinate that is nonconstant on $P_*$. This is possible because the homogeneous solution space has a rational basis. It suffices to avoid finitely many proper hyperplanes and clear denominators. The four sides then do not all have the same $Y$-exponent. By (3) each exponent must occur at least twice, so the sides split into two pairs. The sides in each pair have equal lengths and opposite projected directions.

If both pairs consist of opposite sides, the prototile is a parallelogram. Thus we have two pairs of adjacent sides. The intervening angle position $j$ of each pair satisfies $d_j=0$, so $\theta_j=y_j$ is constant. Opposite projected directions also give $Dy_j\equiv0\pmod{2M}$. Both actual angles therefore have even numerators and odd denominators in lowest terms. The other two angles are equal by the symmetry of the kite and hence also have odd denominators. If $P_*$ is a singleton, $\theta$ is already rational.

Thus all four angles are rational in every case. If their least common denominator is odd, take $y=\theta,\ d=0$. Equation (3) then reads $f(-1)=0$. Section 3.1 excludes this case.

In the remaining cases $P_*$ must be a singleton. Take $y=\theta,\ d=0$, with $M\ge2$. The four projected sides occupy at least two unoriented positions, since otherwise $M$ would divide every $D\theta_i$. If the standard remainder were zero, the sides would again have to pair off with equal lengths and opposite projected directions. The kite argument at the beginning of this section would give an odd denominator, a contradiction. Thus the lemma of Section 2 forces

$$
 P_*=\{\theta\},\qquad M\ge4,\qquad M\nmid D\theta_i\quad(1\le i\le4). \tag{4}
$$

The last condition follows because the four sides occupy four distinct positions. In the verification, even this last condition can be omitted for rows with $M>4$.

### 3.1. Area vectors in space for odd denominators

Take one frame side to be horizontal. Propagating directions across contacts of positive length shows that each directed segment can be written uniquely as $\lambda x$, where $\lambda$ is a signed real length and $x$ is a $q$th root of unity for a fixed odd $q=D$. The contact graph is connected, since one can join interior points of any two tiles by a transverse polygonal path avoiding the finitely many vertices. Reversing a segment changes only the sign of $\lambda$. The identity $f(-1)=0$ also gives $\sum\lambda=0$ on each tile. Indeed, after rotating its first side to the horizontal, the signs of the directions are precisely the corresponding powers of $-1$. Thus lifting each segment to the three-dimensional vector $\lambda(x,1)$ preserves closure of every tile face.

Let $K=\mathbb R\cap\mathbb Q(i,e^{2\pi i/q})$, which contains the real and imaginary parts of all directions. Map the finite-dimensional $K$-span of the signed segment lengths to $K$ by a $K$-linear functional, avoiding the finitely many proper hyperplanes on which a whole side would vanish. Any three of the four distinct direction points are noncollinear, so the linear relation among the four three-dimensional direction vectors is unique up to a scalar. Each tile remains closed, and its horizontal projection is a nonzero real multiple of the original tile. The ratio of the resulting signed lengths of corresponding whole sides of any two tiles lies in $K$. Hence their signed planar areas have the same sign and their ratio is a square in $K$. There is no need to preserve the valuations of the lengths here. At each subsequent step apply the cyclotomic automorphism fixing $i$ and squaring the $q$th roots of unity, with exponent congruent to one modulo four and to two modulo $q$. Closure and the common nonzero sign of the areas within each step are preserved.

At every step one can recover the spatial vertices by summing edge vectors, since every face closes. In the sum of the boundary area vectors $\tfrac12\sum P_j\times P_{j+1}$ the interior seams cancel. The area vector of a quadrilateral is also half the cross product of its diagonals. Write the area vector of a tile as $A(-G,1)$, where $A$ is its signed planar area. The frame remains a parallelogram because the direction point is constant along each frame side and opposite sides have opposite total vectors. If the direction points $U,V$ of adjacent frame sides make an angle $2\pi r$, the corresponding $G_0$ of the frame satisfies $G_0\cdot U=G_0\cdot V=1$. It is a positively weighted average of the tile vectors $G$. Hence some tile satisfies $|G|\ge |G_0|=1/\cos(\pi r)$.

Write the four sides of this tile as $a(x,1),b(y,1),c(z,1),d(w,1)$. Its area vector is perpendicular to both diagonals, so

$$
           (a+c)G=ax+cz=-by-dw .
$$

Indeed, the sum and difference of the two diagonals are $b(y,1)-d(w,1)$ and $a(x,1)-c(z,1)$. Taking the dot product of $ax+cz$ with their horizontal projections gives $d^2-b^2,a^2-c^2$, respectively, in each case the corresponding height times $a+c$. The two projections are linearly independent, and $a+c=0$ would imply $x=z$.

Thus $G$ is the intersection of the lines $xz,yw$. The acute angle $\pi t$ between them is the same for all tiles at a given step, since their sets of directions differ only by rotations or reflections. Each line is at distance less than one from the center $O$ of the circle, and at least one makes an angle of at least $\pi t/2$ with $OG$. Therefore

$$
      \sin(\pi t/2)<1/|G|\le\cos(\pi r),\qquad 2r+t<1 .
$$

Both angle parameters evolve under $F(s)=\min(2s,1-2s)$, since the direction angle of a chord is the mean of the direction angles of its endpoints plus a right angle, modulo a straight angle. Both parameters remain positive, so each reaches or exceeds $1/4$ infinitely often. From the first step with $r\ge1/4$ onward we always have $t<F(r)$. When $r\ge1/4$ this follows directly from the displayed inequality. If the next value $F(r)$ is less than $1/4$, the inequality propagates by $F(t)\le2t<2F(r)=F(F(r))$. But whenever $t\ge1/4$, both $t$ and $F(r)$ lie on the strictly decreasing branch of $F$, so the inequality reverses at the next step. This is a contradiction.

## 4. A common table of slices for quadrilaterals and pentagons

### 4.1. Generation and filtering rules

For $n=4,5$, start with $P_0=\{z\in[0,1]^n:\sum z_i=n-2\}$. For each slice $P$ obtained so far, let $y$ be the arithmetic mean of its vertices. Enumerate all nonnegative integer rows $r$ with $|r|\ge3,\ ry\le2$. If $rz-2$ takes both positive and negative values at the vertices, record $P\cap\{rz=2\}$. Identify slices up to coordinate permutation. Each cut lowers the dimension by one, and the new slice still meets the open cube. Thus every $y_i>0$ and the enumeration is finite.

Suppose that after cutting along actual rows we have $P\supsetneq P_*$. Some actual row does not take the constant value two on $P$. By (1), the weighted average of the values of all actual rows at $y$ is two. If an actual row takes a value less than two, choose it. Otherwise all actual rows attain equality, and we may choose any nonconstant one. Since $\theta$ lies in the open cube, the corresponding hyperplane cuts through $P$ at $\theta$. Thus some sequence of cuts reaches $P_*$. Even if a slice fails a test, we must continue cutting it.

Let $R$ be the set of all nonnegative integer rows taking the constant value two on $P$, put $W=\{w\in\mathbb Z_{\ge0}^n:2w\in R\}$, and let $A$ be the set of angle positions occurring in $W$. If $P=P_*$, every straight-angle group on the frame belongs to $W$. The two endpoint angle positions of a whole tile side on the frame are distinct and both belong to $A$. Moreover,

$$
 W\ne\varnothing,\qquad
 |A|\ge2,\quad |A|+\max_{w\in W}|w|\ge6,\qquad
 \max_{w\in W}(|w|-w_i)\ge2\quad(i\in A).                         \tag{5}
$$

Indeed, if two adjacent frame corners contain three genuine angles in total, one corner is occupied by a single angle. Its position and both neighboring positions belong to $A$. If the total is only two, the two corners are occupied by single angles of different values. Among any three positions on a four- or five-cycle, at most one has both neighbors among the three. Thus in this case $|A|\ge4$. For a total of four or more angles, the middle bound is automatic.

Now let $L$ be the number of whole tile sides on the frame. Using just one pairing of the corners together with the $L-4$ intermediate frame junctions gives $L-2$ straight-angle groups. If the last bound failed for $i$, each group would contain at most one angle other than $i$. Counting endpoints of tile sides on the frame, angles other than $i$ occur at least $L$ times and at most $(L-2)+2$ times, since an angle can count twice only when it occupies a frame corner alone. Equality requires some angle other than $i$ to occupy a corner alone, and every tile side on the frame to have an $i$-angle at one end. Both neighbors of that single corner angle on the same tile would then have to be $i$, which is impossible.

For quadrilaterals use (4) as the last filter. For a singleton pentagon slice, first sort the coordinates in nondecreasing order. For every column $h$ not parallel to $\theta$ we must have

$$
                 \min_{r\in R}(3r-2\mathbf1)h<0 .                 \tag{6}
$$

Otherwise (1) would force equality to zero for all actual rows. Then $h-(\sum h_i)\theta/3$ would be a nonzero homogeneous solution, contradicting the singleton condition. It suffices to test the three columns

$$
          (0,0,-1,-1,-1),\qquad(2,0,1,0,0),\qquad(0,2,0,-1,-1).
$$

### 4.2. Complete table

Apply the filters from left to right. Positive-dimensional pentagon slices skip (6).

| Sides | Cuts | Total | Straight-angle group exists | Both bounds on the number of positions | All of (5) | Final filter |
|---:|---:|---:|---:|---:|---:|---:|
|4|0|1|0|0|0|0|
|4|1|6|2|1|1|0|
|4|2|26|10|6|6|0|
|4|3|55|30|24|24|3|
|5|0|1|0|0|0|0|
|5|1|3|1|0|0|0|
|5|2|12|7|0|0|0|
|5|3|41|30|3|1|1|
|5|4|70|53|15|9|4|

The [verification script](../../Code/Dyadic-Areas/angles.py) uses only integers. The initial vertices are all permutations of $n-2$ ones and two zeros. At each cut, retain the old vertices on the cutting hyperplane and the intersections with edges cut by it. All inequalities of the old slice come from the cube. Thus the smallest face containing two vertices is obtained by fixing the coordinates in which both are zero or both are one. This face is an edge exactly when it has two vertices. If the endpoints in homogeneous coordinates $p,q$ have integer heights $r p_{1:n}-2p_{n+1}$ and $r q_{1:n}-2q_{n+1}$ equal to $a<0<b$, respectively, the intersection is $bp-aq$ after dividing out the common factor. For each vertex list take the lexicographically least list among all $n!$ coordinate relabelings. These rules give a direct computation requiring no external data.

The final column yields precisely the following entries.

$$
\begin{array}{c|l}
4 & (1,2,2,3)/4,\ (1,4,5,6)/8,\ (2,3,4,7)/8\\
5 & \text{open segment from }(1,1,2,2,3)/3\ \text{to }(1,1,2,3,2)/3\\
5 & (2,2,4,5,5)/6,\ (2,3,4,4,5)/6,\ (2,4,5,6,7)/8,\ (2,6,8,9,11)/12 .
\end{array}
$$

## 5. From the table to three cyclic angle sequences

### 5.1. A vertex potential for denominator four

The absence of parallel sides forces the cyclic angle sequence $1,2,3,2$ in units of $\pi/4$. The only directions are horizontal, vertical, and the two diagonals, and the acute frame angle is $\pi/4$. Write $r=\sqrt2$. Take Cartesian coordinates $X,Y$ and put $Z=(X+Y)/r,\ T=(Y-X)/r$. The frame has vertices $O,B,B+E,E$, where $O$ is the origin and $B=(W,0),\ E=(H/r,H/r)$.

Each tile is bounded by two right-angled paths, one along the coordinate axes and the other along the diagonals. We may write the prototile as

$$
      (0,0),\quad(l,0),\quad((l-b)/2,(l+b)/2),\quad(0,b),
      \qquad l>b>0 .
$$

Put $x=l,\ y=(l-b)/r$. At the two common endpoints of the paths, the lengths of the incident sides are the absolute values of the entries of $(x,y-rx)$ and $(x-ry,y)$, respectively. The area is $|x^2-y^2|/2$. Interchanging the axial and diagonal directions interchanges $x,y$. Divide all lengths of the prototile and of the tiling by whichever of the two parameters has smaller valuation. The corresponding parameters and areas of the tiles then satisfy

$$
 (x_i,y_i)=(u_i,\alpha u_i)\ \text{or}\ (\alpha u_i,u_i),
 \quad \alpha\in\mathcal O,\quad C=\alpha^2-1\ne0,\qquad
       WH/r=\pm(C/2)\sum u_i^2,                                    \tag{7}
$$

where $\mathcal O$ is the valuation ring. Each frame side is a sum of whole tile sides on the frame, so $W,H$ are integral as well.

Orient the chord of the axial path of each tile according to the counterclockwise traversal of the tile. After cancellation of the axial segments only $OB,(B+E)E$ remain, so the chord graph contains a path from $O$ to $B$ or $E$. Reflection in the acute angle bisector interchanges the axial and diagonal paths and reverses orientation, so the chord arrows are reflected as well. We may therefore assume that there is a path $O\to B$. The $(X,Z)$ increments of each chord are

$$
             p=\pm(x_i-m r y_i),\qquad q=\pm(y_i-n r x_i),
             \qquad m,n\in\{0,1\}.
$$

The path shows that $w=W/r$ is integral. Also $\sum p=0$ gives $\sum x_i\equiv0\pmod r$. If $\nu(C)\ge1$, then $\sum u_i^2\equiv(\sum x_i)^2\equiv0\pmod2$, a contradiction. If $\nu(C)=0$, the integrality of $Hw$ and (7) give the same contradiction.

Suppose $0<\nu(C)<1$. Work in $\mathcal R=\mathcal O/C\mathcal O$ for the rest of this subsection. Put $\beta=\alpha r$, so that $2=\beta^2=0,\ \alpha^2=1$. Take an $\mathbb F_2$-linear projection $\pi:\mathcal R\to\beta\mathcal R$ and set

$$
 Q(s)=s\pi(s),\qquad G(s,t)=Q(s+t)+Q(s)+Q(t).
$$

Then $G(s,t)=s\pi(t)+t\pi(s)$ is an alternating bilinear form. Since $\pi(\beta t)=\beta t$ and $(\beta\mathcal R)^2=0$, we have $G(s,\beta t)=s\beta t$ and $Q(\beta t)=0$. To handle nonintegral coordinates, fix a representative of each coset modulo $\mathcal O$, taking zero for the zero coset. Subtract the representative before reducing, and denote this operation by a hat. It preserves integral differences under reduction. Give each vertex the label and potential

$$
     (s,t)=(\alpha\widehat X,\widehat Z),\qquad
     \Phi(s,t)=Q(s)+Q(t)+\beta st .
$$

Assign weights $G(s,\alpha\,\delta Y)$ and $G(t,\delta T)$ to whole sides parallel to the $Y$- and $T$-axes, respectively. On each supporting line the signed increments along the whole sides sum to zero, so the total weight is zero. Only whole sides are used, and reversal does not affect the weight.

Since $y_i=\alpha x_i$ in the quotient ring and $\delta Y=-p+r q,\ \delta T=q-rp$, the label increment $(a,b)=(\alpha p,q)$ along a chord satisfies

$$
 b=a+(m+n)\beta a,\qquad \alpha\,\delta Y=(1+\beta)a,\quad
                 \delta T=(1+\beta)b .
$$

Using $G(s,\beta t)=s\beta t$ and $Q(a)+Q(b)=(m+n)\beta a^2$, we obtain the potential difference

$$
   G(s,(1+\beta)a)+G(t,(1+\beta)b)+(1+m+n)\beta a^2 .
$$

This is precisely the total weight of the tile. The first two terms use the starting point of the chord. If the axial path first runs along $X$, we must add $G(a,(1+\beta)a)=\beta a^2$. If the diagonal path first runs along $Z$, we must likewise add $\beta b^2=\beta a^2$. Starting at the endpoint with incident lengths $(x_i-ry_i,y_i)$, the two indicators are $m,1-n$. Reversal flips both indicators.

Thus the total weight is the sum of the potentials at the four frame vertices. Along $O\to B$ we have $w-\alpha W=(1-\beta)w\in\beta\mathcal R$, so $w=(w-\alpha W)+\beta w\in\beta\mathcal R$ and $W=rw=0$. These identities include the case $\beta=0$. The four vertex labels in order are $(0,0),(0,w),(s_0,H+w),(s_0,H)$. The sum of their potentials is $G(H,w)=Hw$. Hence $\nu(WH/r)\ge\nu(C)$, contradicting (7).

### 5.2. The six cyclic orders for denominator eight

Return to the notation of (2), taking $y=\theta$ and all integer increments zero. Use units of $\pi/8$. The acute frame angle is one, two, or three. The first family consists of $1456,1465,1546$. In $1546$ only angles of size one can occur at an acute frame corner. Following the frame from such a corner, each segment starts at angle one and ends at angle five or six, since only angles of size one can fill the remaining angle at an intermediate frame junction. Thus both approaches to each obtuse frame corner end at angles of size five or six. They must be the same angle, yet one of its incident sides leads to angle four, a contradiction. The second family consists of $2347,2374,2437$. Angle seven cannot occur on the frame. Each acute frame corner must be occupied by a single two or three, with both neighboring positions admissible on the frame. This excludes $2437$ and forces the acute frame angle in $2374$ to be two.

For $1456,2347$, accumulating the increments angle by angle gives the same unoriented positions $\{-1,0,1,4\}$ modulo eight, up to translation or reversal. Let $\xi=e^{\pi i/8},\ \tau=\xi+\xi^{-1},\ q=\tau^3-2\tau$. Then $\nu(\tau)=1/4,\ \nu(q)=3/4$. Normalize the signed length at position four to one. From $\xi^4=1-\tau^2+q\xi$ and actual closure we get

$$
   f(Z)=\tau^2-1-\tau \lambda+Z^4+\lambda Z^{-1}+(\lambda-q)Z .
$$

In (2), first divide both sides by a coefficient of $f$ of minimal valuation, then reduce modulo two and set $Z=1$. This gives

$$
   \nu(\tau^2-q+(2-\tau)\lambda)\ge1-\nu(S)+\min(0,\nu(\lambda)),
$$

so $\nu(\lambda)=1/4$. Modulo $\tau^2$ we have $2=0$ and $f=f^*=1+Z^4+\lambda(Z+Z^{-1})$. Put $J=Z+1$. Then $J^8=0$, and (2) gives

$$
              (P+Q)(J^4+\lambda J^2/Z)=0 .
$$

Reducing first modulo $\tau$ shows that the first four coefficients of $P+Q$ in $J$ are divisible by $\tau$. Thus modulo $\tau^2$ the coefficient of $J^4$ on the left is exactly $(P+Q)(1)\equiv S$, contradicting $\nu(S)<1/2$. Only $1465,2374$ remain.

### 5.3. Pentagons

**The open segment and its midpoint.** The actual angles are $1/3,1/3,2/3,u,v$ with $u,v>2/3$. Neither of the last two angles can occur on the frame. An acute frame corner must be occupied by a single $1/3$, whose neighbors can only be the other $1/3$ and the $2/3$. Thus $u,v$ are adjacent. In the segment case take $d=(0,0,0,1,-1)$. Only the side joining $u,v$ has a $Y$-exponent different from that of the other four sides, contradicting (3). If $P_*$ consists of the midpoint alone, then $D=6,\ M=2$, and the unoriented position switches only at these two angles. Thus one position contains a single side and the remainder is nonzero, contradicting the lemma of Section 2.

**The other pentagon row with denominator six.** Label the angles $2,3,4,4,5$ by $A,B,C,D,E$, respectively, without yet specifying the cyclic order. Angle $E$ cannot occur on the frame, and each acute frame corner must be occupied by a single $A$. The unoriented position switches only at $B,E$. If they are adjacent, one position again contains a single side. Otherwise, since $A$ is not adjacent to $E$, only $A,B,C,E,D$ remains, up to interchanging the labels of the equal angles. Take $AB$ horizontally to the right and traverse the tile counterclockwise. The actual side directions in degrees are $0,90,150,180,240$. Hence $AB=ED+(\sqrt3/2)CE+DA/2$. At $Z=i$ the terms for $BC,CE$ are purely imaginary, while the real part is $AB-ED+DA>0$. Thus the remainder is again nonzero, contradicting the lemma of Section 2.

**The pentagon row with denominator twelve.** Label the angles $2,6,8,9,11$ by $A,B,C,D,E$. The only possible straight-angle groups are $BB,AAC,AAAB,A^6$. If $A,B$ are not adjacent, every tile side on the frame has a $C$-endpoint. Each of the $L-2$ straight-angle groups on the frame contains at most one $C$, so some $C$ must occupy a frame corner alone, with neighbors $A,B$. Thus $A,B$ are adjacent or separated only by $C$. Here $M=4$. Reading the increments of the unoriented positions from $D(1-y_j)$ gives $2,2,0,3,1$ modulo four for $A,B,C,D,E$, respectively. We can pass from one increment of two to the other without encountering any nonzero increment, and the other two nonzero increments also sum to four. Thus exactly three positions are occupied, at least one by a single side, again contradicting the lemma of Section 2. Here the denominator $D=12$ is distinct from the angle label $D$.

**The pentagon row with denominator eight.** Label the angles $2,4,5,6,7$ by $A,B,C,D,E$. Neither $C$ nor $E$ can lie on the frame or in the relative interior of another tile side. An acute frame corner can only be occupied by a single $A$, whose neighbors must be $B,D$. The only remaining cyclic orders are $A,B,C,E,D$ and $A,B,E,C,D$.

In the first order, $AB$ and $DE$ point in the same direction. Follow the side $AD$ on the frame from an acute frame corner. Its terminal angle $D$ cannot occupy an obtuse frame corner alone, since then $DE$ would lie on the frame. Thus a single $A$ completes the straight angle. If the new tile again has $AD$ on the frame, continue. Finiteness forces a step at which $AB$ lies on the frame. The new tile's $AD$ then runs from the preceding tile's $D$ along $DE$ toward $E$. Since $E$ cannot lie in the interior of another tile side and the sum thirteen of angles $D,E$ cannot be completed to sixteen, the new $D$ lies strictly inside $DE$.

At every such point both arms of the complementary angle $A$ point toward an $E$. One runs along the original $DE$, the other along the side $DE$ of the tile whose $D$ lies in the interior of the original side. Write $u,v$ for the two unit directions. The arm $AD$ must again stop short of its destination. At the new point the two directions are still $u,v$, since $DE$ and $AB$ of the same tile point in the same direction. Thus the projection onto $u+v$ increases strictly at every step, contradicting the finiteness of the tile vertices.

Only $A,B,E,C,D$, that is, $24756$, remains. This proves the reduction theorem.

In what follows, the two quadrilateral cases are read as $ABED=(6,4,1,5)$ and $ABED=(2,4,7,3)$, respectively, and the pentagon case as $ABECD=(2,4,7,5,6)$.
