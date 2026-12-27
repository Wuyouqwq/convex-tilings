# A common proof for the two quadrilateral cases

[Main theorem](00-theorem.md) · [Angle reduction](01-angle-reduction.md) · [Acute case](04-acute.md) · [Seven case](05-seven.md)

## 1. A common signed parameter

Suppose a nonrectangular parallelogram is tiled by finitely many similar convex polygons. Reflections and partial edge contacts are allowed. Take any additive valuation $\nu$ above $2$, normalized by $\nu(2)=1$, and extend it if necessary to a field containing all the lengths. Let $p_i$ be the area fractions of the tiles. Assume that $\Delta=-\min_i\nu(p_i)<1$, and write $V=4\nu$ and $\mathcal O=\{y:V(y)\ge 0\}$. Suppose the cyclic angle sequence is $1465$ or $2374$, with angles measured in units of $\pi/8$. Normalize the prototile by $BE=1$ and put $c=\sqrt 2$ and $t=\sqrt{2-c}$. The positive side lengths are as follows.

| Angle sequence | Angles at $A,B,E,D$ | Parameter $x$ | $AB=w$ | $AD=\ell$ | $ED=m$ | Signed parameter $h$ |
|---|---|---|---|---|---|---|
| $1465$ | $6,4,1,5$ | $1<x<c$ | $x-1$ | $c-x$ | $tx$ | $x$ |
| $2374$ | $2,4,7,3$ | $x>0$ | $1+x$ | $c+x$ | $tx$ | $-x$ |

**Claim.** Write $a=2\Delta$. Then

$$
\begin{aligned}
V(x)&=1,\qquad 3-a\le k:=V(t+h)=V(t-h)\le a<2,\\
2&<V(x^2-(2-c))=2k<4.
\end{aligned}
\tag{1}
$$

In particular, $\Delta\ge 3/4$, and $V(w),V(\ell),V(m),V(1+w^2)$ are respectively $0,1,2,2$. In the second row we also write $z$ for $x$. No assumption on the aspect ratio of the frame, the algebraic degree, the number of tiles or the matching of whole edges is needed.

**Proof.** Put $\xi=e^{3\pi i/8}$. Then $t=\xi+\xi^{-1}$ and $1+\xi^4+c\xi^2=0$. Traversing the vertices in the order $A,B,E,D$ and orienting the edges according to the exterior turns gives the four signed edge vectors

$$
1-h,\quad \xi^4,\quad th\xi,\quad -(h-c)\xi^2.
\tag{2}
$$

Indeed, starting with $BE$, the next three edges have unoriented axes given respectively by $\xi,\xi^2,1$. Write the coefficient of $\xi$ as $th$. The closure condition and $t\xi=1+\xi^2$ then determine the two remaining terms uniquely. Taking positive lengths according to the turns in the two cases gives the table.

Rescale the similarity factors $u_i$ by a common factor so that $\min_i V(u_i)=0$. From $p_i=u_i^2/\sum_j u_j^2$ and $V(2)=4$ we obtain

$$
V\Big(\sum_i u_i^2\Big)=4\Delta<4,\qquad
V(S)=a<2,\qquad S=\sum_i u_i,
$$

since $S^2-\sum_i u_i^2\in 2\mathcal O$.

Take one side of the frame as direction zero and index the unoriented axes $\xi^j$ modulo eight. Propagating directions across contacts of positive length shows that on tile $i$ the direction indices are obtained by a map $r\mapsto j_i\pm r$. The plus sign corresponds to an orientation-preserving similarity and the minus sign to a reflection. The indices of $AB,AD,BE$ have the same parity, and that of $DE$ has the opposite parity. The contact graph is connected, since interior points of any two tiles can be joined by a polygonal path crossing edges transversely and avoiding all vertices. Traverse each tile boundary counterclockwise. **In each direction the signed edge lengths sum to zero.** Interior seams cancel after subdivision, and opposite sides of the frame cancel as well. Modulo $2$ we may drop all signs. Even before the coefficients are known to be integral, the resulting error has valuation at least $4+\min(0,V(h))$.

First sum over all eight directions to obtain

$$
V\big((c+th)S\big)\ge 4+\min(0,V(h)).
$$

Since $V(c)=2$ and $V(t)=1$, if $V(h)\ne 1$ the left side is $a+\min(2,1+V(h))$, strictly less than the right side. Thus $V(h)=1$. The identity $c+th=2-t(t-h)$ and the equality $V(2t)=5$ now give $V(t\pm h)\ge 3-a$.

Next put $S_j=\sum_{j_i=j}u_i$ and $M=\sum_{j\ \mathrm{odd}}S_j$. Reducing separately in each direction modulo $t$, only the first two terms of (2) remain. Hence $S_j+S_{j+4}\equiv 0\pmod t$, so $V(M)\ge 1$. Summing over the odd directions alone and reducing modulo $2$ gives

$$
thS+(c-th)M\equiv 0\pmod{2\mathcal O}.
$$

The first term has valuation $2+a<4$, so $V(c-th)+V(M)=2+a$. Thus $V(c-th)\le 1+a<3$. Substituting $c-th=2-t(t+h)$ gives $k=V(t+h)\le a$. Since $V(2t)=5$, we also have $V(t-h)=k$. This proves the claim.

Sections 2–4 use only the existence of a genuine tiling and the angle sequence. We temporarily drop the hypothesis $\Delta<1$. In these sections $k$ denotes the measure of the acute angle of the frame in units of $\pi/8$, distinct from the valuation in (1). It is $1,2$ or $3$ in the acute case ($1465$) and $2$ in the seven case ($2374$). Put $K=\mathbb Q(c)$, $\mathcal F=K(h)$ and $\mathcal E=\mathcal F(t)$. In the later part of the [seven case](05-seven.md), the letter $h$ denotes the side ratio $\ell/w$. Here the signed parameter in that case is always $h=-z$.

## 2. Vertex weights

Cut each straight interior seam wherever a whole edge ends on each side simultaneously. In each resulting **comparison group**, the two chains of whole edges have the same total length. Traverse one chain forward and the other backward to form a cycle, and compare consecutive whole edges. At either end of the group we compare two arms on the same ray. At an interior subdivision point, a single edge passes straight through on one side, while genuine tile angles on the other side form a straight angle. This is an **interior T-junction**, where we compare the two arms meeting along the axis. In this way we count exactly once every shared ray at an interior full vertex, and at each interior T-junction we count every shared ray inside the fan and one axial comparison. We retain the comparisons at group ends on the frame.

Each row of the table designates a set of edges. Call a genuine tile angle a *switching angle* if exactly one of its two arms is designated. Call a vertex *odd* if it contains an odd number of switching angles. In the weight formulas each letter denotes the number of genuine tile angles of that type at the vertex.

| Case | Designated edges | Switching angles | Vertex weight | Full vertices of negative weight | Odd interior T-junctions |
|---|---|---|---|---|---|
| Acute | $AB$ | $A,B$ | $(3E-2A-D)/4$ | $AAB,ADD$ | $AEE,BE^4$ |
| Acute | $AD$ | $A,D$ | $(E-D)/2$ | $ADD,DDDE$ | $AEE,DE^3$ |
| Acute | $AB,AD$ | $B,D$ | $(E-2A+D)/4$ | $AAB$ | $DE^3,BE^4$ |
| Seven | $AD$ | $A,D$ | $A-E$ | $AEE,DDDE$ | $ADD$ |
| Seven | $AB$ | $A,B$ | $(2A+D-3E)/4$ | $AEE$ | $AAB,ADD$ |
| Seven | $AB,AD$ | $B,D$ | $(2A-D-E)/4$ | $DDDE,BD^4$ | $AAB$ |

Let $P$ count the full vertices of negative weight, $Q$ the odd interior T-junctions, and $R$ the interior T-junctions other than $BB$. The angle weights on each tile sum to zero. Every full vertex of negative weight is odd and has weight $-1$. Every straight fan has nonnegative weight, and every odd interior T-junction has weight at least one. In a row with one designated edge, the weight of each interior T-junction other than $BB$, plus the indicator that it is odd, is at least two. These assertions can be checked in each row by taking the angle sum to be $16,8,k,8-k$ for a full vertex, a straight fan and the two kinds of frame corner, respectively. The straight fans in the acute case are $BB,AEE,DE^3,BE^4,E^8$. In the seven case they are $BB,AAB,ADD,A^4$.

Pair the four frame corners into two pairs of adjacent corners. The combined weight of each pair is strictly positive in a row with one designated edge and nonnegative in a row with two designated edges. Suppose that in a row with two designated edges the total weight of all vertices on the frame is zero. In the acute case there can be no $D$ on the frame. The only possibilities are $k=1$ with $AE$ at each obtuse corner, or $k=2$ with $A$ at each obtuse corner. In the first case follow $ED$ from the single $E$ occupying an acute corner. In the second follow $AD$ from the single $A$ occupying an obtuse corner. Either way we encounter a $D$ on the frame.

In the seven case both obtuse corners must be $DD$, and the only straight fans on the frame are $BB$ and $ADD$. Start from an acute corner along $AB$. At $BB$ we must continue along $BA$, since $E$ cannot lie on the frame. At each subsequent $ADD$ we can only continue along $DA$, so we can never reach the $D$ at the obtuse corner. Consequently

$$
\boxed{P>Q\quad\text{in every row},\qquad P+Q>2R\quad\text{in every row with one designated edge}.}
\tag{3}
$$

## 3. A color-change inequality for all real embeddings

**Descent to the field of definition.** From now on take one side of the frame as the horizontal unit segment, and again denote the actual scale factors by $u_i$. Let $\epsilon(j)\in\{0,1\}$ be the parity of the axis index $j$ and put $\epsilon_i=\epsilon(j_i)$. Use $1,\xi^2$ as a basis of the plane over $\mathbb R$. The coordinates of $t^{\epsilon(j)}\xi^j$ belong to $K$, since $t\xi^j=\xi^{j-1}+\xi^{j+1}$ and $\xi^4=-1-c\xi^2$. For a length $L$ along axis $j$, put

$$
z_i=u_i/t^{\epsilon_i},\qquad L^\circ=L/t^{\epsilon(j)}.
$$

For the edges $AB,BE,AD,DE$ of tile $i$, the respective values of $L^\circ$ are

$$
z_i\big(w,1,\ell,(2-c)^{\epsilon_i}\lvert h\rvert\big).
$$

All the $z_i$ and $L^\circ$ belong to $\mathcal F$. Indeed, on the $\mathcal F$-linear span of all vertex coordinates, the numbers just defined and $1$, take any $\mathcal F$-linear functional $\phi$ with values in $\mathcal F$ such that $\phi(1)=0$. Apply $\phi$ to both coordinates. The points on each straight seam remain collinear, and each tile retains its shape and orientation up to replacement of its scale by $t^{\epsilon_i}\phi(z_i)$, possibly zero. Compute signed areas by determinants, following the counterclockwise traversals of the original diagram. Inserting arbitrary subdivision points along a line leaves the result unchanged, and the interior subsegments cancel. One side of the frame collapses to zero, so

$$
0=\operatorname{area}(\text{prototile})\sum_i(2-c)^{\epsilon_i}\phi(z_i)^2.
$$

Even a negative scale contributes a positive square. Thus $\phi(z_i)=0$ for every such $\phi$, which gives $z_i\in\mathcal F$. Summing along each side of the frame proves the same field assertion for its normalized length.

**Counting color changes.** Take any embedding $\sigma:\mathcal F\to\mathbb R$ and put $\eta=\operatorname{sgn}\sigma(\lvert h\rvert)$. Give an original edge along axis $j$ the color $\eta^{\epsilon(j)}\operatorname{sgn}\sigma(L^\circ)$. The two chains in each comparison group still have the same nonzero signed total length. Since the parity of the axis of $DE$ is opposite to that of the other three edges, $DE$ has the same color as $BE$ on each tile. Relative to the color of $BE$, the colors of $AB$ and $AD$ are given by the signs of $\sigma(w)$ and $\sigma(\ell)$, respectively.

If at least one of these two images is negative, choose the row of the table designating precisely the edges with negative images. A switching angle is then an angle whose arms have different colors. When passing through a genuine tile angle, count one change if its arms differ in color. When crossing a shared ray, count one change if the arms on its two sides differ in color. The number of changes in a circuit around a full vertex is even. The same holds for a traversal of the fan of genuine tile angles at an interior T-junction followed by the axial comparison. In each comparison group let $e$ be the number of comparisons of unlike colors at the two ends and $a$ the number of axial comparisons of unlike colors at interior subdivision points. Then

$$
e\le a.
\tag{4}
$$

Indeed, $e+a$ is even and $e\le 2$. If $a=0$, each chain is monochromatic and their common nonzero signed total forces the two chains to have the same color. Let $Q_0$ and $Q_1$ count the odd interior T-junctions whose axial arms have the same color and different colors, respectively. Let $b$ count the even interior T-junctions whose axial arms have different colors. Each full vertex of negative weight, each odd interior T-junction with like-colored axial arms, and each even interior T-junction with differently colored axial arms requires at least one shared ray with arms of different colors. Thus

$$
P+Q_0+b\le\sum e\le\sum a=Q_1+b,
$$

contradicting (3). Hence $\sigma(w),\sigma(\ell)>0$. **In both cases $h$ is algebraic.** Otherwise we could fix $c$ and send $h$ to any real transcendental number greater than $c$, contradicting positivity. This argument requires no prior list of polynomials arising from coincidences of lengths.

In the acute case we obtain immediately $\sigma(c)=c$ and $1<\sigma(h)<c$. Under the base-field embedding sending $c$ to $-c$, the minimal polynomial of $h$ has no real roots, so $d=[\mathcal F:K]$ is even. Under the embedding fixing $c$, it has at least two distinct admissible real roots, since there is at least one, the nonreal roots occur in pairs and the minimal polynomial has no repeated roots.

In the seven case we obtain in addition $\sigma(\ell)>\sqrt{2-\sigma(c)}$. Indeed, all four edges of each tile now have the same color. Each axial comparison of unlike colors requires a shared ray with unlike colors inside the fan, exhausting the upper bound in (4) after summation. No shared ray at a full vertex or on the frame can therefore have unlike colors, and all edges along the frame have the same color. Both frame directions have even indices, so the images of the frame lengths $W=1$ and $H$ have the same sign. Split the prototile into two triangles along $AE$. Using $\sin(\pi/4)=1/c$ and $t\sin(3\pi/8)=1/c$, we find that $2c$ times its area is

$$
cw+\ell z=\ell^2-(2-c).
$$

Summing over the tiles gives

$$
2WH=(\ell^2-(2-c))\sum_i(2-c)^{\epsilon_i}z_i^2.
$$

Applying the real embedding gives the desired inequality.

**Choosing one root for the entire tiling in the acute case.** Choose the embedding sending $h$ to the smallest real root of its minimal polynomial. It fixes $c$. In every direction multiply $\sigma(L^\circ)$ by the positive factor $t^{\epsilon(j)}$ to restore the scale. Use this convention even if $t\in\mathcal F$ and $\sigma(t)<0$. The tile scales are $t^{\epsilon_i}\sigma(z_i)$, and a negative sign merely rotates the entire tile through a half-turn. Compute the subdivision points on straight seams according to the original diagram. On the side where a whole edge ends at the point in question, use successive partial sums, and subdivide the edge passing straight through on the other side at the same position. Backtracking and excursions beyond the original interval are allowed. Every face boundary closes, so the edge vectors can be integrated consistently to give vertex positions throughout the diagram. Equivalently, apply the embedding pointwise to the coordinates in the field of definition above.

Subdivide each supporting line at all the new endpoints. The signed sum of consecutive segments along the line equals the directed segment from the initial point to the final point. The sum of the oriented tile boundaries is therefore still the oriented boundary of the frame. Compute winding numbers at points off all edge lines. Each tile contributes one at every such point in its interior. Hence the frame must be positively oriented, with covering multiplicity one inside and zero outside. An overlap, a tile extending beyond the frame or a gap inside the frame would give an open set containing a point off all the edge lines. Finally, the finite union of closed tiles contains the boundary of the frame as well. We have obtained a genuine tiling. Its area fractions are the images under $\sigma$ of

$$
\frac{(2-c)^{\epsilon_i}z_i^2}{\sum_j(2-c)^{\epsilon_j}z_j^2}.
$$

Taking $\nu\circ\sigma^{-1}$ on the new field of area fractions preserves $\Delta$. Thus we may first choose the smallest real root and then determine the order of the subdivision points and all length comparisons in the new diagram. When subsequently applying other real embeddings to the same algebraic identity, we make no assumption that the order of the subdivision points is preserved.

## 4. Compression by sums and differences at all odd prime places

At every place above an odd prime we have

$$
\boxed{v(w)=v(\ell)\le 0.}
\tag{5}
$$

Indeed, $\ell-(1-h)=c-1$ is a unit. If (5) fails, exactly one of $w,\ell$ has positive valuation, which we normalize to one, and the other has valuation zero. Choose the corresponding row with one designated edge in the table. Then $h$ reduces to $1$ or $c$, so $v(m)=0$, and $1+w^2$ reduces to $1$ or $2(2-c)$, both units.

Work at a place of $\mathcal F(t)$ above the given place. Assign a comparison cost of zero if the difference of the two valuations lies in $2\mathbb Z$, one if it is an odd integer, and one half otherwise. This defines a metric on the classes modulo $2\mathbb Z$. Any two nonzero costs sum to at least one. In a circuit around an angle fan, the signed sum of the valuation differences across comparisons and the differences between the two arms within each genuine tile angle is zero. Modulo two, the latter differences count precisely the switching angles. Thus every odd interior vertex incurs cost at least one. Let $C$ be the total cost of the comparisons around all group cycles. At each interior $BB$ junction $X$, the two axial arms $a,b$ have corresponding perpendicular arms $a',b'$, each obtained from its axial arm by a factor $w^{\pm 1}$. The two comparisons have the same cost $\delta_X$. Hence

$$
C\ge P+Q+2\sum_X\delta_X.
$$

Merge the two axial arms at each such junction into $a+b$. When their valuations differ, deleting the comparison between them and changing the two outer comparisons alters the total cost by at most $2\delta_X$. When their valuations agree, a loss is possible only if $v(a+b)-v(a)\notin 2\mathbb Z$, and it is at most two. Call a junction satisfying this last condition with equal valuations *bad*. At a bad junction $v(a+b)>v(a)=v(b)$. The two perpendicular arms and their difference are all nonzero, and their valuations lie in the same class modulo $2\mathbb Z$. To see this when the factors are equal, use $a-b=(a+b)-2b$. When the factors differ and $v(w)=1$, the valuations of the perpendicular arms differ by two. When the factors differ and $v(w)=0$, interchange the labels if necessary and use

$$
w(a'-b')=(1+w^2)a-(a+b).
$$

Thus at every bad junction we may also merge the adjacent, oppositely signed perpendicular arms in the perpendicular group into their signed difference without changing the cost. No original edge participates in two mergers, since it has at most one endpoint of type $B$. When both entries of a comparison change, apply the triangle inequality.

Let $J$ be the number of bad junctions. In group $G$ let $r_G$ count the original subdivision points other than $BB$, and let $j_G$ count the mergers by differences. After compression there are $q_G+2=r_G-j_G+2$ nonzero terms with signed sum zero, so $q_G\ge 0$. In a cycle of two terms the valuations lie in the same class. A cycle of three terms costs at most two, since among three distinct classes at most one pair differs by an odd integer. For four or more terms each comparison costs at most one. Thus every group costs at most $2q_G$. It follows that

$$
P+Q\le C-2\sum_X\delta_X\le 2J+2\sum_G q_G=2R,
$$

contradicting (3). This proves (5).

## 5. Algebraic tests common to both cases

Let $f$ be the monic minimal polynomial of $h$ over $K$, and put $Y=(c-h)/(1-h)$. By (5), at every place above an odd prime and for every conjugate $h_i$ over $K$, we have $v(x-h_i)=\min(0,v(h_i))$ for $x=1,c$. Taking the product of $(H-h_i)/(x-h_i)$ over $i$ gives

$$
\frac{f(H)}{f(1)},\ \frac{f(H)}{f(c)}\in\mathbb Z[c,1/2][H],
\qquad
N_{K/\mathbb Q}\Big(\frac{f(c)}{f(1)}\Big)=2^j,\quad j\in\mathbb Z.
\tag{6}
$$

The sign in the last equality is determined as well. The ratio $f(c)/f(1)$ is $N_{\mathcal F/K}Y$, and the nonreal embeddings occur in conjugate pairs. The real images of $Y$ are all positive in the seven case. In the acute case they are all negative, but their number is even. Here $\mathbb Z[c]$ is the ring of integers of $K$. If we use the variable $z=-h$ in the seven case, the two evaluation points become $-1,-c$.

Let $q=h$ or $-h$. Every nonzero polynomial obtained by cross multiplication has a unique expansion

$$
\sum_i(a_i+b_iq)(q^2-t^2)^i,\qquad a_i,b_i\in K.
$$

By (1), $v_i=\min(V(a_i),1+V(b_i))$ is the actual valuation of the coefficient $a_i+b_iq$, since the two finite valuations have opposite parities. For the polynomial to vanish, the lower envelope of the lines $v_i+i\alpha$ must change slope somewhere in $2<\alpha<4$. It suffices to check whether the smallest index attaining the minimum at the left endpoint differs from the largest index attaining the minimum at the right endpoint. Moreover, the real embeddings show that in the acute case any such nonzero polynomial vanishing at $h$ must have at least two distinct roots in $(1,c)$. One can substitute $h=(1+cX)/(1+X)$ and use the number of sign changes as a test.

The exclusions on real roots, the absence of repeated roots and (6) all constrain the **minimal polynomial**. The polynomial obtained by cross multiplication may have additional factors. When comparing two conditions modulo a prime after clearing denominators, first ensure that the degrees are preserved under reduction, or work with homogeneous factors. Candidate minimal polynomials can also be paired by means of (6) under the two embeddings of the base field modulo the same split prime. Every row that these arguments fail to exclude must be retained.
