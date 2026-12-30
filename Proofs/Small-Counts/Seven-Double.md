# Seven nonorthogonal tiles with two convex interior junctions

**You Wu**

[Seven-piece reduction](Seven-Frontier.md) · [Midpoint tests](Seven-Double-Moments.md) · [Four T-junctions](Seven-Double-Walls.md) · [Small counts](README.md)

**Theorem.** In the nonorthogonal seven-piece problem, the case of two interior meetings of three or more exclusively convex corners is impossible. Here the pieces are congruent polygonal disks in a square, with the [usual conventions](README.md). A meeting that includes a straight sector is counted separately as a T-junction.

We first determine the four equations left by subdivision. This will force every genuine edge length and direction onto a grid, including edges that end only at ordinary bends. The [second part](Seven-Double-Moments.md) excludes two and three T-junctions. The [last part](Seven-Double-Walls.md) excludes four.

## 1. Starting conditions

Use the [common reduction](Seven-Frontier.md), the [entire-wall exclusion](Seven-Frontier-Walls.md) and the [edge-label lemma](Seven-Frontier-Labels.md). For precision we list the inputs needed from them.

* Each square corner belongs to just one tile. No wall is entire. Write $k$ for the number of open-wall divisions and $t$ for the interior T-junctions. Then $k+t=8$. Each such point gives one straight group, the genuine angles filling a half-turn.
* Write $A,R,C,D$ for $60^\circ,90^\circ,120^\circ,150^\circ$. A minus sign denotes the reflex angle with the indicated gap. The straight groups are $RR,AC,AAA$ up to order. Interior meetings of at least three genuine corners consist of a $CCC$, a second convex full turn $M$, and possibly meetings $-C,A,A$ or $-D,A,R$. Square corners are $R$. All these points and the straight groups are marked. At an ordinary bend the two angles are complementary to a full turn.
* There are seven marked $A$'s, fourteen marked $R$'s, seven more marked $C$'s than $-C$'s and as many marked $D$'s as $-D$'s. In particular every $D$ occurs in $M$. If $f$ counts $RR$ groups and $b,e$ count $R,D$ in $M$, then $2f+b+e=10$. Since $R,D$ are the odd multiples of $30^\circ$ among these angles, $b+e$ is even and at most four. Thus $3\le f\le5$.
* A label on a genuine edge is constant on the seven corresponding edges and on edges sharing an interior segment of positive length. We may further identify labels. At most two labels occur on rays at marked points. If two occur, $A$ has unlike labels on its two arms and every $C$ has like labels, including exceptional copies paired with $-C$. Hence every $AC$ or $AAA$ group changes label along its straight line. Such a group cannot be at a T-junction, since the two outer arms there both meet the carrier, the edge passing straight through. With two labels at least $8-f$ changes must occur at open-wall divisions. These restrictions are initially only on marked rays.

For the arithmetic take the [nonzero projection and weights](Seven-Frontier.md). The projected directions are four signed coordinate directions. There is an axis interchange. Let $B_i$ be the seven projected placement matrices on these directions. The absolute determinant of $\sum_i B_i$ is seven. A left null vector modulo seven, applied to the projected normals of counterclockwise edges, gives four distinct nonzero weights, opposite on opposite directions. Up to normalization and a choice of cyclic reading they are $1,2,-1,-2$. Contributions of a matched pair cancel. Each complete family of seven corresponding genuine edges has total weight zero modulo seven. At a T-junction the two arms have the same weight and the carrier has its negative.

We also use the [length obstruction](Foundations.md) and its rectangular version. With unit square walls the formal length equations have no solution in

$$
R_7=\{a/b:a,b\in\mathbb Z,\ 7\nmid b\}.
$$

For any integral assignment preserving corresponding lengths, straight subdivisions and equal sums on opposite walls, the two new wall sums $W,H$ satisfy $7\mid WH$. Indeed, if the model walk has displacement $d$, summing the tile displacements gives $(\sum_i\det(B_i)B_i)d=0$, since the frame closes and internal seams cancel. Modulo two, each summand is either the identity or the axis interchange matrix. With seven terms their sum reduces to one of these two invertible matrices. Thus $d=0$. The closed walks integrate to integer vertex coordinates since the face boundaries generate all cycles of the disk. In a counterclockwise reading the signed doubled areas of all copies are equal, since reflection and reversal both change the sign. Cancellation leaves $\pm2WH$. Zero and negative lengths are permitted.

## 2. Why there are exactly four triples

Give genuine edges of equal actual length a common variable. A complete match between two edges gives a tautology. In a subdivision equation use the genuine length of an elementary piece if it is a whole opposite edge. If the edges on both sides of this piece have been subdivided, use a separate variable for the piece, private to these two occurrences. It is essential to retain that variable even if its value happens to equal some genuine length.

A carrier cut at $s$ interior vertices gives $s$ equations of the form $x+y=L$ by successive addition. Give each intermediate partial sum its own name. On a wall consisting of $u\ge3$ edges, sum successively until just three terms remain, with sum one. This gives $u-2$ triples. Retain the two-piece wall equations $x+y=1$ separately. Since the total number of wall edges is $4+k$, the number of triples is

$$
t+\sum_{\text{walls}}(u-2)=t+k-4=4.
$$

All these equations have the actual length solution. A solution in $R_7$ would give one for the original subdivision equations, which is impossible. They also have a row relation modulo seven **including the right-hand column**, with every row weight nonzero. Indeed weight a wall row by its direction and write the carrier rows as the sum on the short side minus the carrier, with the weight of the short side. Every genuine length accumulates the weights of all its edges after full matches cancel. Each private piece occurs in opposite senses and a partial sum occurs once with each sign. The wall constants cancel in opposite pairs.

Eliminate the two-piece wall equations component by component. Variables reduce to $x,1-x$ or, for an odd cycle of complements, the fixed value $1/2$. The four remaining row weights still annihilate the augmented system, since the eliminated equations became identities. Replace $x+y=L$ by $x+y+(1-L)=1$, and center each variable by $z=2x-1$, so complementation changes sign. We obtain

$$
Az=-\mathbf1,\qquad q[A\mid\mathbf1]=0\pmod7,\qquad q_i\ne0\pmod7.
\tag{1}
$$

Each row has three signed slots, with fixed halves giving zero. Its coefficient norm in $\ell^1$ is at most three. The system is consistent over the reals and insoluble over $R_7$.

### A small determinant bound

For an integer matrix with row norms at most three in $\ell^1$, no nonzero minor of order at most two is divisible by seven. At order two a zero entry gives a product of nonzero integers of magnitude at most three. Otherwise each row has Euclidean norm at most $\sqrt5$.

At order at most four no nonzero minor is divisible by $49$. A row with only one entry allows expansion, removing a factor prime to seven. Otherwise the row norms are at most $\sqrt5$ and the determinant has magnitude at most $25$ by Hadamard's inequality. At order three a nonzero determinant divisible by seven must have magnitude seven since $(\sqrt5)^3<14$. Each of its rows uses all three slots without cancellation. Indeed a row of norm at most two in $\ell^1$ would either permit expansion at a single entry, or have just two unit entries. In the latter case adding or subtracting their columns makes the row a singleton. Expansion then leaves the other rows with $\ell^1$ norm still at most three, impossible at order two.

### Rank and all four row types

Let $r$ be the real rank. Every nonzero minor of order $r$ is divisible by seven. Otherwise set the other variables to zero and solve on those rows and columns. Consistency and full rank there would give a solution in $R_7$. Thus $r\ge3$ and each such minor has exactly one factor of seven. Modulo seven the rank of $A$ is $r-1$, since rank loss by two would make the determinant divisible by $49$ by integer row elimination. The augmented rank is $r$. Otherwise Cramer's rule on the chosen minor would cancel its single factor of seven in every numerator, again giving an $R_7$ solution.

By (1) the augmented rank is at most three, so $r=3$. The augmented matrix has rank three also over the reals. Its unique relation modulo seven has full support. In particular any three augmented rows are independent modulo seven, hence over the reals. Real consistency makes any three coefficient rows independent over the reals as well.

Fix three independent columns. On them any three rows give a nonzero determinant of magnitude seven. Hence **all twelve slots** belong to those columns, with neither a fixed half nor cancellation. The solution on these columns is unique. Write $p=7z\bmod7$ for its integral numerators reduced modulo seven. This is a nonzero vector with $Ap=0$ modulo seven.

After column sign changes represent each nonzero entry of $p$ by one of $1,2,4$. Delete columns of zero residue and add columns of equal residue together. The resulting nonempty columns are independent over the reals since they sum disjoint subsets of the column basis. They still have a nonzero right kernel modulo seven. If there were just one or two columns, the small determinant bound would be violated. So all three residues occur, once each.

The signed residues in a row sum to zero modulo seven. Enumerating the triples up to order and overall sign gives

| Residues | Coefficient row |
|---|---|
| $1,1,-2$ | $(2,-1,0)$ |
| $2,2,-4$ | $(0,2,-1)$ |
| $4,4,-1$ | $(-1,0,2)$ |
| $-1,-2,-4$ | $(-1,-1,-1)$ |

The repeated-residue case follows by doubling, and for three different residues only equal signs give zero. Every type occurs because any three rows are independent. With the displayed signs the rows add to zero, so there are two right sides $+1$ and two $-1$. Cyclically permuting the first three rows and the coordinates, and if necessary changing all row and column signs simultaneously, puts the right sides in the order $1,1,-1,-1$. The solution is $(5,3,-1)/7$.

### The length list at side seven

From now on scale the original square to side seven. Returning from the centered variables to triples with sum seven gives the following list, where digits stand for individual lengths.

| Triple | $115$ | $124$ | $133$ | $223$ |
|---|---|---|---|---|
| Relation sign | $+$ | $-$ | $-$ | $+$ |

For a carrier, one of the three digits $v$ means that the actual carrier length is $7-v$. Each of the complementary pairs

$$
\{1,6\},\qquad\{2,5\},\qquad\{3,4\}
\tag{2}
$$

occupies exactly four slots, both before and after restoring the carriers. The row weights are proportional modulo seven to the indicated signs by the uniqueness of the augmented relation. Hence all four triples use the same projected axis.

A private variable occurs exactly twice and is unaffected by the two-piece wall eliminations, whereas every one of the three columns occupies four slots. Thus no private variables occur. No edge is cut more than once, no elementary piece has two subdivided parents, and every wall consists of two or three genuine edges. Each T-junction is one carrier against two complete edges. At most two walls have three edges, and if two, they are opposite, by the common projected axis. Consequently

$$
2\le t\le4 .
$$

Call the unordered pair of lengths on a two-piece wall its **pair**. It must be one of (2). To see this, label genuine edges by actual length and identify the three lengths of each carrier equation, taking the transitive closure. This respects positive-length seam contacts. If a two-piece wall uses an outside length, both lengths lie outside the list. Neither occurs in a carrier equation. If different, they give two labels in addition to a carrier label, which is impossible. If equal, this wall uses the single extra length $7/2$. All other marked lengths must share the other label. There is then no change of label at an open-wall division, again impossible by Section 1.

We will also need a converse restriction. Whenever a length and its complement **both** occur among the twelve actual terms, their pair must occur on a two-piece wall. The two terms occupy the same centered column up to sign, since the three centered magnitudes are distinct. Two different genuine lengths could only have been joined in that column by a two-piece wall equation.

## 3. Exactly four double right angles

Suppose $f=3$ or $5$. At $f=3$ the other full turn $M$ must be $RRRR$ since it has four angles from $R,D$. At $f=5$ it has neither $R$ nor $D$. In both cases there is no $-D,A,R$ meeting. Color right angles and their reflex complements red, all other genuine angles blue. At each point the genuine angles have a common color, including at an ordinary bend. At a T-junction use the color of the genuine angles facing the straight sector.

Repeat Section 2, this time identifying a genuine length only when its unordered pair of endpoint colors also agrees. Corresponding copies and whole matches still have identical records. The length obstruction and weight relation still hold, so the three-column conclusion holds again. The two terms at a two-piece wall have the same color record since the corners are red. Thus a column has a well-defined record after complementation.

Give a column bit one for different endpoint colors and zero otherwise. Along a three-piece wall the endpoint bits sum to zero modulo two, since both outer corners are red. In a carrier row the three endpoint positions are each counted twice. Hence the bits are in the right kernel modulo two. A three-row determinant is odd, so all three bits vanish.

Nor can there be a blue-blue edge in a triple. Such a row would have to be a carrier equation entirely of that color. No blue-blue edge occurs on a two-piece wall. Setting every blue-blue variable to zero and keeping all other lengths unchanged would therefore give another solution on the three columns, contrary to uniqueness.

Every blue straight group is now the division on a two-piece wall. For $f=3$ this requires five walls. For $f=5$ it requires three. In the latter case sum the modulo-seven weights of all edges with unlike endpoints. Whole matches cancel and no triple has such an edge, leaving two copies of each of three wall weights. These cannot sum to zero, since the four wall weights sum to zero and none vanishes. We conclude that $f=4$.

## 4. Recovering ordinary bends

Now right angles may share a marked point with other angles, so the preceding coloring is no longer available. Use the finest labels generated by corresponding genuine edges and positive seam contacts. Every label on a marked ray occurs on the frame. With one label this is immediate. With two, an $AC$ group has unlike outer labels and must lie on a wall. Such a group exists since there are four groups other than $RR$ and at most two $AAA$ groups among seven marked $A$'s.

Independently identify corresponding genuine angles and complementary angles at ordinary bends. These identifications preserve the unordered pair of incident edge labels. Assign a number $\theta$ to an angle class, zero if it contains a marked angle and one otherwise. Refine the length variables of Section 2 by the sum of the two endpoint numbers. This sum agrees on corresponding edges and whole matches. At each end of a whole match either both angles are marked or the bend identifies them. The row weight relation and length obstruction therefore still apply.

The endpoint sums give a homogeneous length variation. They vanish on the frame. Across a carrier equation the outer ends have matching numbers and the T-junction has number zero on the short side. As the two-piece wall variations are zero, this variation descends to the three-column homogeneous system. Full column rank forces zero on all terms in the triples.

Take an edge whose label occurs at a marked ray. Follow an identifying chain to a wall edge. Correspondence and complete matches preserve length and the endpoint sum. If a partial match occurs, stop at its first occurrence, which already gives a term of a carrier equation. Thus the starting edge has integral length from one to six, and both endpoint numbers are zero. Each of its adjacent edges also has a label occurring at a marked ray, because the angle class at the common end contains a marked angle and preserves the incident label pair. Iteration around the prototile reaches every edge.

In particular every genuine angle is on the $30^\circ$ grid, since the angle identifications use equality and complementation. Starting on the frame and crossing the connected tiling gives the same grid for every edge direction. This step includes the bends invisible in the initial angle count.

## 5. Three integral walks

Write $\xi=\exp(i\pi/6)$. Each placement acts on directions by $j\mapsto l_i+\epsilon_i j$ modulo twelve, with $\epsilon_i=1$ for a direct placement and $-1$ for a reflection. Put

$$
U_j=\sum_{\epsilon_i=1}\xi^{jl_i},\qquad
V_j=\sum_{\epsilon_i=-1}\xi^{jl_i},\qquad
\Delta_j=|U_j|^2-|V_j|^2 .
$$

Here the $l_i$ are the actual placement indices. We henceforth use the projection taking each unit tangent $v$ to $v^3$. Section 4 makes this a compatible projection with no collapsed directions, so the determinant and row-weight conclusions of Sections 1 and 2 apply to this choice. We record the needed consequences of the direction argument.

$$
|\Delta_3|=7,\qquad \Delta_1\Delta_3\Delta_5\ne0,\qquad
\Delta_2\Delta_4=0,\qquad 2\mid\Delta_4 .
\tag{3}
$$

Indeed the projected matrix sum has determinant $\Delta_3$. Cubing in $\mathbb Z[\sqrt3]$ modulo three gives $\Delta_{3j}\equiv\Delta_j^3\pmod3$ by the triple-angle identity, on expanding the squared norms in cosines. Thus $\Delta_1,\Delta_5$ are nonzero. For the even indices consider on the model

$$
M(g)=\sum_{x\to y}v^4(g(y)-g(x)),
$$

where $x,y$ are complex endpoints and $v$ is the oriented unit tangent. By interpolation at a nonorthogonal vertex this functional is nonzero on some polynomial. Choose the least $a$ with $M(z^a)\ne0$. In the total over the seven copies, subdivision telescopes and internal edges cancel. On the frame $v^4=1$, so its contribution vanishes too. Translation terms vanish by minimality, and reflection reverses traversal. Thus $U_{4+a}M(z^a)=V_{4+a}\overline{M(z^a)}$ and $\Delta_{4+a}=0$. Multiples of three have odd norm difference, since the phases are Gaussian units and the number of terms is odd. Negating indices leaves the norms unchanged. Only $\Delta_2$ or $\Delta_4$ can vanish. In their expansions the terms $2\cos(j\pi/3)$ and $2\cos(2j\pi/3)$ have the same parity, proving (3).

For each direction $\xi^j$ replace a step of length $s$ by $s e_j$, using six coordinate vectors with $e_{j+6}=-e_j$. If the sum around the model is $v_*$, evaluate it by $e_j\mapsto\xi^{kj}$ for $k=1,3,5$, obtaining $v_k$. Boundary cancellation and reflection give $U_kv_k-V_k\overline{v_k}=0$. By (3) each $v_k$ vanishes. The polynomial of degree at most five with the six entries of $v_*$ as coefficients has all six odd powers of $\xi$ as roots, by conjugation. Hence it vanishes identically. The six coordinates integrate on the tiling graph. Each elementary length is integral, since a divided carrier is opposite two whole edges.

For $a=0,1,2$ keep only directions $j\equiv a\bmod3$ and send $e_j$ to $i^j$. Each resulting model walk is a closed lattice walk. Write $P_a=-\oint x\,dy$ for its signed integer area with sign chosen to count the projected frame positively. Reflection and reversal preserve this signed quantity together. Adding along seams gives

$$
BP=(49,0,0)^{\mathsf T},\qquad
B_{ba}=\#\{i:l_i+\epsilon_i a\equiv b\pmod3\}.
$$

The matrix has row and column sums seven. In the other two real dimensions the coordinate $Z=\sum_a z_a\xi^{4a}$ transforms by $Z\mapsto U_4 Z+V_4\bar Z$. Thus $\det B=7\Delta_4$ is even. Modulo two the image contains $(1,1,1)$ and $(1,0,0)$ and has dimension at most two. The last two rows are therefore equal modulo two. Each model edge has an even number of oblique copies.

Count oblique copies at each actual length modulo two. Whole matches cancel and the frame has none. A carrier and its two opposite edges are all oblique or all axial. Thus putting one on every oblique carrier row and zero on the other triples gives a left relation modulo two, still valid after merging complementary columns. Any three rows have odd determinant, so this relation is zero or has all four entries one.

We have proved the geometric restriction needed below. If $t=2,3$, every carrier is parallel to a three-piece wall. If $t=4$, all carriers are parallel to one frame axis or all are oblique. In both statements we used the common projected axis from Section 2. The oblique case can retain two distinct actual slopes.

[Continue to the midpoint tests and the cases of two and three T-junctions](Seven-Double-Moments.md)
