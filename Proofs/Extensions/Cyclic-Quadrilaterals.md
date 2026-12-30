# Repetition and vertex density in tilings by cyclic quadrilaterals

[Contents](README.md) · [Fair quadrilaterals](Fair-quadrilaterals.md)

All tiles in this note are simple cyclic quadrilaterals of positive common area $K$ and common perimeter $P=2s$. Each has its own circumcircle. Two tiles count as congruent even if a reflection is needed. An edge-to-edge tiling permits intersections only in a common whole edge, a common vertex or the empty set. A fair tiling also requires the tiles to be pairwise noncongruent.

**Local obstruction.** Take a $5\times5$ square grid of cells and remove its four corner cells. In any edge-to-edge patch of cyclic quadrilaterals with these incidences and a full turn at every interior vertex, two of the 21 tiles must be congruent. The physical edges can have arbitrary directions. No boundary length, angle or parallelism is prescribed.

**Consequences for the plane.** If a fair edge-to-edge tiling of the plane by cyclic quadrilaterals exists, then

$$
\boxed{\frac{P^2}{K}>8+\frac{16}{\sqrt3}.}
$$

Moreover, in a disk of radius $R$, the number of vertices of degree three and the number of vertices of degree at least five are **each** $\Theta(R^2)$ as $R\to\infty$. The implicit constants may depend on $K,P$ and are uniform in the center of the disk.

We first prove the local obstruction and the plane bounds. Two further applications treat grid strips and radial subdivisions of triangles and quadrilaterals. These are necessary conditions. Existence of a fair tiling by cyclic quadrilaterals with unrestricted incidence remains open here.

## 1. Two products, one on a face and one at a vertex

Assign to each entire tile edge of length $e$ the positive variable

$$
x_e=\frac{s-e}{\sqrt K},\qquad C=\frac{2s}{\sqrt K}.
$$

Positivity follows from the strict polygon inequality. Brahmagupta's formula and the perimeter identity give, on every tile,

$$
\prod_e x_e=1,\qquad \sum_e x_e=C .
\tag{1}
$$

For consecutive side lengths $a,b,c,d$, let $\theta$ be the angle between $a$ and $d$. The opposite angle is $\pi-\theta$. Applying the cosine rule twice to the same diagonal gives

$$
\cos\theta=\frac{a^2+d^2-b^2-c^2}{2(ad+bc)},\qquad
\tan^2(\theta/2)=\frac{(s-a)(s-d)}{(s-b)(s-c)}.
$$

Taking the positive square root and using (1) yields

$$
\tan(\theta/2)=x_a x_d .
\tag{2}
$$

In particular the cyclic order of the four edge variables, up to cyclic shift and reversal, determines the tile up to congruence. The lengths are recovered from $s,K$, and (2) determines all included angles.

Now take an interior vertex where four genuine corners meet and every issuing edge is common to its two tiles in full. Call their variables $x_1,\ldots,x_4$ in circular order. The half-angle tangents are $t_i=x_i x_{i+1}$, using indices modulo four. The half-angles sum to $\pi$. Expanding the sine of this sum and dividing by the positive product of the four half-angle cosines gives

$$
\sum_i t_i=\sum_{i<j<k}t_it_jt_k .
$$

The left side is $(x_1+x_3)(x_2+x_4)$. The right side is this same positive factor times $x_1x_2x_3x_4$. Thus at each such vertex,

$$
x_1x_2x_3x_4=1 .
\tag{3}
$$

The use of whole edges matters. At a T-junction one side of a tile may have several neighbors, and a subsegment does not inherit its full side's variable in the formulas for the adjacent tiles.

## 2. Why 21 cells force a repeat

Use integer grid coordinates $(i,j)$ for the lower-left corners of the combinatorial cells, with $-2\le i,j\le2$ and the four extreme corners omitted. The symbols indicate three parts of the argument.

```text
  + * +
+ * o * +
* o * o *
+ * o * +
  + * +
```

The stars and circles form the 13-cell diamond $|i|+|j|\le2$. The eight plus signs supply the extra cells needed to apply (3) all the way along its diagonals. The nine starred cells will suffice for the final linear algebra.

### 2.1. Separating the two diagonals

On each cell write $h,r,q,l$ for the natural logarithms of its bottom, right, top and left edge variables respectively. These labels refer to the combinatorial grid. Put

$$
a=i+j,\qquad b=i-j,\qquad k=h+l,\qquad m=h+r.
$$

By (1), $h+r+q+l=0$. At the upper-right vertex the two variables of the current cell have logarithms summing to $q+r=-k$. The diagonally opposite cell contributes its own $k$. By (3) their sum vanishes. Hence $k$ agrees across the diagonal step $(i,j)\mapsto(i+1,j+1)$. At the lower-right vertex the same argument gives equality of $m$ across the other diagonal step $(i,j)\mapsto(i+1,j-1)$.

In the diamond, $\max(|a|,|b|)\le2$. For a step from $(a,b)$ to $(a+2,b)$ the two other cells incident to the intervening vertex have coordinates $(a+1,b\pm1)$. The analogous statement holds with $a,b$ exchanged. The only extra coordinates needed are $(\pm1,\pm3)$ and $(\pm3,\pm1)$ with independent signs. These are exactly the eight cells marked with a plus sign. Therefore throughout the diamond we can write $k=k_b$ and $m=m_a$.

Choose sequences $u,w$ satisfying

$$
u_{a+1}-u_a=-m_a,\qquad w_b-w_{b-1}=k_b,\qquad -2\le a,b\le2 .
$$

Across a rightward step the next cell has left logarithm $r$, so its bottom logarithm is $k_{b+1}-r=h-m_a+k_{b+1}$. Across an upward step the next bottom logarithm is $q=h-m_a-k_b$. These increments are precisely the increments of $u_a+w_b$. Since the diamond is edge-connected, a single additive adjustment gives $h=u_a+w_b$ everywhere. Recovering the other entries gives

$$
(h,r,q,l)=(u_a+w_b,\ -u_{a+1}-w_b,\ u_{a+1}+w_{b-1},\ -u_a-w_{b-1}).
\tag{4}
$$

### 2.2. Nine inner products in dimension four

Let $A_a=\exp(u_a)$ and $B_b=\exp(w_b)$. On the nine starred cells the indices $a,b$ independently take the three values $-2,0,2$. Define

$$
F_a=(A_a,A_{a+1},A_a^{-1},A_{a+1}^{-1}),\qquad
G_b=(B_b,B_{b-1},B_{b-1}^{-1},B_b^{-1}).
$$

Exponentiating (4) and summing the four variables as in (1) gives

$$
F_a\cdot G_b=C>0,\qquad a,b\in\{-2,0,2\}.
\tag{5}
$$

If two $F$ vectors agree, fix any $b$. Equation (4) gives the same ordered edge variables for two different cells, hence a congruent pair. The same holds if two $G$ vectors agree.

Suppose both triples consist of distinct vectors. No three distinct points of

$$
\{(p,q,1/p,1/q):p,q>0\}
$$

are collinear. Indeed if $p$ varies on a proposed line, projecting onto $(p,1/p)$ would give three distinct collinear points on a hyperbola. If $p$ is constant use $q$ instead. Permuting the last two coordinates leaves this conclusion valid for the $G$ vectors as well.

In particular $F_0-F_{-2}$ and $F_2-F_{-2}$ are linearly independent. By (5) all three $G$ vectors lie in their common orthogonal complement, of dimension two. The additional condition $F_{-2}\cdot G=C>0$ cuts this space in an affine line, since the functional cannot vanish on the whole space. This contradicts noncollinearity of the three $G$ vectors. The local obstruction follows. $\square$

## 3. Passing from a finite patch to the plane

Assume a fair edge-to-edge tiling of the plane by the stated cyclic quadrilaterals. Each tile has diameter at most $s$, since the shorter boundary path between any two boundary points has length at most $s$. All tiles meeting a disk of radius $R$ lie in the concentric disk of radius $R+s$. As they have area $K$ and disjoint interiors, there are only finitely many. In particular the valence of any vertex is at most $\pi s^2/K$, by applying the same observation to a single point. Valence is at least three, since all corners are strictly less than $\pi$.

### 3.1. A disk of four-valent vertices would contain the forbidden patch

We claim that every open disk of radius $10s$ contains a vertex of degree different from four. Suppose there were such a disk in which all vertices were four-valent. Begin with a tile containing its center. All tiles reached by crossing at most six successive common edges lie strictly inside the disk, by the diameter bound.

We justify the use of a square grid even though a priori a combinatorial walk might return to an earlier tile. Map each tile to a unit square, choosing a diagonal in both and using an affine map on each of the two triangles. The boundary edges are mapped linearly. Once one tile is placed, a neighboring tile can be developed across its common edge into the square on the other side, with the same map on that edge. Around a four-valent vertex four squares fit exactly, and carrying the placement around this vertex returns it unchanged.

The resulting placements are independent of paths taken inside the disk. To see this, contract a closed path there. Only finitely many cells are encountered on the compact image of the contraction. After a small perturbation the changes in its sequence of crossed edges are insertions or removals of immediate reversals, and detours past a vertex, whose difference is a walk around that vertex. Both preserve the placement. This gives consistent local square coordinates in the disk. In particular a complete tile there cannot acquire two different square positions. We have not assumed that unrelated tiles develop to different positions.

Give the initial square position $(0,0)$. To reach any position $(i,j)$ with $|i|,|j|\le2$, follow a shortest horizontal and vertical grid path. At most four steps are needed. Any two shortest paths to the same position differ by exchanges of consecutive horizontal and vertical steps. Each exchange leads to the same physical tile, because the two routes pass on opposite sides of one four-valent vertex. Thus each target determines one physical tile. Distinct targets determine distinct tiles, since a single tile cannot have two developed positions. For two adjacent targets choose a shortest path to the nearer one followed by the step joining them. It is a shortest path to the farther one, so the two physical tiles share the prescribed edge. The corner identifications agree around each four-valent vertex by the same argument.

We have obtained the $5\times5$ grid and hence the 21-cell patch of Section 2, contradicting fairness. This proves the claim. The argument uses both local commutation of grid steps and path independence on the disk. The first alone would not exclude an identification after a longer walk.

### 3.2. Both types of exceptional vertices have quadratic growth

Write $n_j(R)$ for the number of vertices of valence $j$ in a closed disk $D_R$. Packing disjoint open disks of radius $10s$ inside $D_R$ gives

$$
n_3(R)+\sum_{j\ge5}n_j(R)\ \ge\ c_0 R^2
$$

for all sufficiently large $R$, with $c_0>0$ depending only on $s$. For example a square lattice of spacing $21s$ gives such a packing. The area bound on tiles gives the matching upper bound for the total number of vertices.

To distinguish the two contributions, take the finite complex formed by all tiles meeting $D_R$. It is connected, since it contains the disk and every selected tile meets the disk. Write $F,E,V$ for the numbers of tiles, edges and vertices. Let $B$ be the number of edges belonging to just one selected tile and $H$ the number of bounded complementary components. A tile containing a boundary edge meets the disk and reaches outside it. Its entire area lies between radii $R-s$ and $R+s$ for $R>s$. The area of this annulus is $O(R)$, so $B=O(R)$. Each bounded complementary component has a boundary edge, giving $H\le B$.

Counting edges twice and using Euler's formula gives

$$
2E=4F+B,\qquad V-E+F=1-H,\qquad
V=F+B/2+1-H .
$$

Thus the sum of the degrees in the complex minus four per vertex is $2E-4V=O(R)$. At every vertex in $D_R$ all incident tiles were selected. The selected vertices outside the disk are in the same fixed-width boundary annulus, and their number is $O(R)$, by counting selected tiles that reach outside. Each degree is uniformly bounded. Restricting the sum to vertices of $D_R$ therefore gives

$$
n_3(R)=\sum_{j\ge5}(j-4)n_j(R)+O(R).
\tag{6}
$$

The sum on the right, before the error term, lies between $\sum_{j\ge5}n_j(R)$ and a fixed multiple of it. Together with the quadratic lower bound on the combined count this forces

$$
n_3(R)=\Theta(R^2),\qquad
\sum_{j\ge5}n_j(R)=\Theta(R^2).
$$

In particular the grid obstruction cannot be avoided by placing just a sparse sequence of exceptional vertices.

### 3.3. Strictness of the perimeter bound

At a trivalent vertex one of the three angles $\theta$ is at least $2\pi/3$. Write $z=\tan(\theta/2)\ge\sqrt3$. In the corresponding tile the product of the two incident edge variables is $z$ and the product of the remaining pair is $1/z$. The arithmetic-geometric mean inequality on each pair gives

$$
\frac P{\sqrt K}
\ge 2(\sqrt z+1/\sqrt z)
\ge 2(3^{1/4}+3^{-1/4}).
$$

The last function of $z$ increases strictly for $z>1$. If equality held, no angle at the vertex could exceed $2\pi/3$. All three would therefore be exactly $2\pi/3$. In each tile the two incident variables would both equal $3^{1/4}$ and the other two would both equal $3^{-1/4}$. The three ordered lists agree up to cyclic shift and reflection, so all three tiles would be congruent. This proves strictness and, on squaring, the stated bound. $\square$


## 4. Straight grid strips and half-planes

Suppose the edge-to-edge grid occupies an infinite straight strip of finitely many complete rows, or a half-plane of rows, with every straight boundary composed of whole tile sides. There must be a congruent pair in the original region. This applies separately to a strip even if other strips meet it with offsets along its boundary.

Reflect the strip successively across its two boundary lines, or the half-plane once across its boundary. We obtain a complete grid. Direct use of the 21-cell result might merely find two reflected copies of the same original tile. We instead show that the extended grid has only finitely many ordered edge records.

Equation (4) now holds with sequences defined on all of $\mathbb Z$, by exactly the same diagonal propagation. Taking a mirror line at row height zero gives $h_{i,1}=h_{i,-1}$ and thus

$$
u_{i+1}-w_{i+1}=u_{i-1}-w_{i-1}.
$$

The difference $u_i-w_i$ takes at most two values, one for each parity. All even indices $a,b$ occur independently in (5). If the $F_a$ for even $a$ and the $G_b$ for even $b$ each took at least three distinct values, the noncollinearity argument in Section 2.2 would again be impossible. Hence one family takes at most two values. The consecutive subscripts in the definitions of $F_a,G_b$ imply that either all $u_i$ or all $w_i$ take finitely many values. By reflection both sequences do. Now (4) gives only finitely many possibilities on an entire infinite row of the original region, forcing a congruent pair there.

## 5. Subdivisions from an interior point

Take a convex triangle or quadrilateral. Choose a point $R_i$ in the relative interior of each successive side and an interior point $O$. Join $O$ to all the $R_i$. Suppose the resulting quadrilaterals are cyclic and have common area and common perimeter.

* For a triangle the parent must be equilateral and the three pieces are congruent.
* For a quadrilateral at least two pieces are congruent.

To prove these claims write

$$
x_i=x_{|OR_i|},\qquad y_i=1/x_i .
$$

Piece $i$ has vertices $O,R_i$, the original vertex between the chosen sides, and $R_{i+1}$ in this order. Its angles at $R_i,R_{i+1}$ are supplementary by cyclicity. The latter angle is also supplementary to the next piece's angle at $R_{i+1}$ by straightness of the parent side. Thus the angle of piece $i$ at $R_i$ is independent of $i$. Let $t>0$ be its half-angle tangent. By (2) the edge record of piece $i$ is

$$
(x_i,\ t y_i,\ t^{-1}y_{i+1},\ x_{i+1}).
$$

For each cyclic index we have

$$
C=x_i+x_{i+1}+t y_i+t^{-1}y_{i+1}.
\tag{7}
$$

### 5.1. Three pieces

The three central half-angle tangents $x_i x_{i+1}$ have sum equal to their product, since the half-angles sum to $\pi$. In terms of $y_i$ this becomes

$$
Y=y_1+y_2+y_3=\frac1{y_1y_2y_3}.
\tag{8}
$$

With $D=\sum x_i-C$, equation (7) gives $x_i=D+t y_{i+1}+t^{-1}y_{i+2}$. By cyclic shift and reversal we may take $a=y_1\le b=y_2\le c=y_3$. Reversal interchanges $t$ and $t^{-1}$. Write $A=b-a$, $B=c-b$, $H=A^2+AB+B^2$.

If the $y_i$ are not all equal, $H>0$. Subtraction of consecutive equations and use of (8) give

$$
\begin{pmatrix}
-B&A+B\\ A+B&-A
\end{pmatrix}
\binom{t}{t^{-1}}=Y\binom{cA}{aB}.
$$

Solving this system of determinant $-H$ yields

$$
t=Y\left(a+\frac{A^2(A+B)}H\right)\ge Ya,\qquad
t^{-1}=Y\left(a+\frac{A(A+B)^2}H\right)\ge Yb .
$$

The last inequality uses $(A+B)^2\ge H$. Multiplying gives $1\ge Y^2ab=Y/c>1$, impossible. Hence all $x_i$ coincide. The edge records give three congruent pieces, with equal angles at the original triangle vertices, so the triangle is equilateral.

### 5.2. Four pieces

By (3) let $p=x_1x_3=1/(x_2x_4)$. Put $d=x_1-x_3$, $e=x_2-x_4$. Subtracting the opposite pairs of equations (7) gives

$$
(p-t)(d/p-e/t)=0,\qquad
(1-tp)(e+d/(tp))=0.
$$

If $p\ne t$ and $tp\ne1$, we get $e=td/p=-d/(tp)$. Positivity forces $d=e=0$, so pieces one and three are congruent.

In the remaining cases a cyclic shift by one replaces $p$ by its reciprocal, so we can take $p=t$. The first equation (7) gives $C=\sum x_i$. The second and fourth give

$$
(t^2-1)(x_4-x_1/t^2)=0,\qquad
(t^2-1)(x_2-x_3/t^2)=0.
$$

If $t\ne1$, multiplication implies $x_1x_3=t^4x_2x_4$, or $t=t^3$, impossible for positive $t\ne1$. Thus $t=p=1$. The first and third edge records are now

$$
(x_1,x_3,x_4,x_2),\qquad(x_3,x_1,x_2,x_4).
$$

Reversal followed by a cyclic shift identifies these two records. The corresponding pieces are congruent. $\square$

The [triangle construction for fair quadrilaterals](Fair-quadrilaterals.md) has the same lower endpoint $8+16/\sqrt3$ for its perimeter ratio, from a different constraint. Section 5 shows why cyclicity cannot simply be imposed on the children of that construction. A general trivalent or four-valent vertex in the plane need not be the center of such a subdivision, since its surrounding outer edges need not line up into the sides of a parent polygon.

[Contents](README.md) · [Fair quadrilaterals](Fair-quadrilaterals.md)
