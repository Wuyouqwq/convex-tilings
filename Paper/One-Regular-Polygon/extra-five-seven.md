# Five around five and seven around seven

[Extra rectangles](extra-rectangles.md) · [Signed direction tables](extra-directions.md) · [Larger orders](extra-equal-counts.md)

We prove two exclusions without a finite angle enumeration.

* Five similar convex targets of odd integral scale sum cannot complete a rectangle around a regular pentagon.
* Seven congruent convex targets cannot complete a rectangle around a regular heptagon.

Both statements allow any number of additional rectangles of arbitrary orientations. In the second statement the [receiver bound](extra-rectangles.md) then forces at least nine targets whenever their number is odd. The proof for five uses only the fifth-power torsion component of the placements. The proof for seven needs the actual directions.

## 1. Five placements

Suppose there is a counterexample with $N=p=5$. Minimize the genuine side count $n$ of the common prototile. By [the geometric reductions](extra-rectangles.md) and [the triangle theorem](extra-triangles.md) we may assume

$$
 4\le n\le6,\qquad 2\le a\le3,\qquad
 \text{no adjacent right angles},
$$

where $a$ is the number of nonobtuse angles. Fix any similarity correspondence for each tile. Use the signed tables of [the direction lemmas](extra-directions.md),

$$
 F=\sum\ell_j[q_j],\quad
 A=\sum_+s_\nu[u_\nu],\quad B=\sum_-s_\nu[u_\nu],
 \quad D=AA^*-BB^*,\quad H=\sum_{j=0}^4[\zeta^j],
$$

with $\zeta=e^{2\pi i/5}$. Here $q_j$ are true outward normals and $+$ and $-$ refer to direct and reflected placements. For one hole normal $v$,

$$
 AF+BF^*=-[v]H,\qquad
 DF=-H\bigl(A^*[v]-B[v^{-1}]\bigr). \tag{1}
$$

### Each handedness must separate its placements

Decompose the finitely generated direction group into a free part and finite cyclic parts of orders $2^b,5^c,m$, with $\gcd(m,10)=1$. Let $\pi_5$ denote the projection to the factor of order $5^c$. We claim that all five scales are odd and no two factors in the same handedness class have the same $\pi_5$ value.

Discard the factor of order $m$. This operation keeps the signed relation $[-u]=-[u]$ and the five distinct positions of $H$. Use independent Laurent variables for the free generators and substitute primitive roots for the $2^b$ and $5^c$ generators. On rational-coefficient tables after the discard, the kernel consists of tables constant in each five-position row. Indeed the first $2^{b-1}$ powers of the primitive $2^b$th root form a basis. For the other generator the only required reduction is by

$$
 \Phi_{5^c}(X)=\sum_{j=0}^4X^{j5^{c-1}}.
$$

The two power bases combine to a basis because the orders are coprime.

As in the prime row lemma, first separate the real lengths into rational coordinates in a basis containing one. After substitution $H=0$. If the image of $D$ were nonzero, each component of $F$ would vanish by the second equation of (1) in an integral domain. Before root substitution the table $F$ after the discard is nonzero, since the right side of the first equation still has five distinct positions. A nonzero constant row uses at least five prototile sides. At most one further side is available and a single positive-length term outside the row cannot cancel. Thus all the sides are in this row after the discard. Their original direction ratios belong to $\{\pm1\}\Omega$, with $\Omega$ the odd-order roots of unity. This violates the [first direction restriction](extra-directions.md).

Hence $D$ vanishes after the primitive substitutions, so before those substitutions it is constant on each five-position row. Now reduce its **integer placement coefficients** modulo two and project onto the factor of order $5^c$. The rows are still constant. Even scales disappear. In each handedness class cancel equal $\pi_5$ values in pairs and call the resulting two sets $C,E$. The table

$$
 CC^*+EE^*
$$

over $\mathbb F_2$ is constant on each five-position row and its coefficient at the identity is one, since the sum of the original scales was odd.

If a term has been lost, the two sets together have one or three elements. One element, or three split between the two sets, give at most three positions in the table. Three elements all in one set give the identity and three reciprocal pairs of quotients before cancellation. The cyclic group has odd order and the elements are distinct. Pairs cancel in twos, leaving an odd number of reciprocal pairs. The support has at most seven positions, so a union of full rows containing the identity could only have five positions, requiring exactly two reciprocal pairs. This is impossible. The claim follows.

In particular the ratio of two placement factors of the same handedness cannot be a root of unity of order prime to five.

### The four normals and the four corners disagree

Each prototile base can be frame-parallel at most once in each handedness class. Otherwise the ratio of two factors is a fourth root. The four scanning directions require at least two prototile bases. With $n\ge4$ and $a\le3$ this requires exactly three consecutive nonobtuse corners $\alpha,\beta,\gamma$ in counterclockwise order. Put $L=\alpha\beta$ and $M=\beta\gamma$. Each of

$$
 L_+,\quad M_+,\quad L_-,\quad M_-
$$

has precisely one frame-parallel occurrence and their outward normals are the four different frame normals.

The three nonobtuse angles sum to more than two right angles, since all remaining angles are strictly below two. Any two different labels among them therefore sum to more than one. An exposed corner split among several targets must use repeated occurrences of a single angle $1/r$ with $2\le r\le5$. There is at most one such label.

If there is at most one right angle, it can align with the frame only once in each handedness class. At least two exposed corners must then split. There are just five copies of the angle used in splits, so $r=2$. Among the resulting four half-right angles two have the same handedness. Each borders a frame-parallel ray in its split corner. The ratio of these two placement factors must be an eighth root of unity, contradicting separation.

Thus $\alpha=\gamma=1$ and $\beta$ is acute. In any split we would have $\beta=1/r$. Comparing the two same-handed placements taking $L$ and $M$ to frame directions gives a factor ratio of order dividing $4r$. The base directions themselves are distinct modulo a right angle, so the two placements are different. This excludes $r=2,3,4$. If $r=5$, all five $\beta$ corners meet at that exposed corner. All ten base edges then emanate from it, of which only the two extreme rays are frame-parallel. Four are required.

Every exposed corner must therefore be supplied by a single right angle. Index the east, north, west and south outward normals by $0,1,2,3$. Index a right angle by the first of its two successive outward normals in counterclockwise boundary order. If the normals of the four displayed base occurrences have indices $l,m,l',m'$, the right angles they can supply have indices

$$
 l-1,\qquad m,\qquad l',\qquad m'-1 \pmod4 .
$$

Indeed in a direct copy the edge preceding $L$ meets it at $\alpha$, whereas $M$ precedes the next edge at $\gamma$. Reflection reverses the order. Each right angle has just one incident base, so there are no further possibilities. Both lists must permute $0,1,2,3$, but their sums differ by two modulo four. This proves the first exclusion.

## 2. Seven placements. Finding four prescribed factors

Now $N=p=7$ and all scales are one. Again minimize $n$ and cut off rectangles between adjacent right angles if necessary. The [angle budget](extra-rectangles.md) gives $n+a\le7$, so $n\le5$. Triangles are already excluded by the triangle theorem. The two-marked-angle lemma excludes quadrilaterals with two right angles.

A unique base, when present, can be assigned prototile normal one. The four scanning directions then give four distinct placements with factors

$$
 1,\quad i,\quad -1,\quad -i. \tag{2}
$$

We also need (2) when there are two bases, which can occur only on a quadrilateral with three nonobtuse corners. The case of three acute angles was excluded in the geometric chapter. With one right angle write the acute angles as $x\le y$ and the obtuse angle as $z=3-x-y$. We have $x+y>1$. If an exposed corner splits it must use $x=1/r$ with $2\le r\le5$ by the point bound (1) in that chapter. Thus $y>1/2$ and $z>3/2$.

At a junction put $d=\#y-\#z$ and let $e$ be the hole-vertex indicator. The angle equation gives

$$
 r y d\equiv 4re/7\pmod1 .
$$

Fix the value $d_0$ at one hole vertex. It is nonzero, and elimination of $ry$ gives $d\equiv ed_0\bmod7$. At ordinary points $|d|\le5$ by the point bound, hence $d=0$. At a hole vertex the remaining angle is $18/7$, which admits at most one $z$. Thus $-1\le d\le5$ and all seven values equal the same nonzero $d_0$, contradicting their zero total.

No exposed corner splits. Take the bisector of the unique right angle as the reference ray of the prototile and the four exposed angle bisectors as the coordinate directions of the drawing. This gives (2) once more. The right angle is incident with a base. Accordingly in either normalization there is a base with normal $h$ satisfying $h^2\in\mu_4$. This base contributes a nonzero entry to $F$. The whole tile lies in the strip between the perpendiculars at its endpoints. An equal opposite side in that strip would force the whole tile to be a rectangle.

Finally, the prototile has at most four directions **modulo a right angle**. This needs proof only for a pentagon. It has two adjacent nonobtuse angles and its total slack over the tiling is four. If neither is right, each exposed corner must use exactly two acute angles, consuming all four units. Seven copies do not suffice to repeat the same label at all four corners. Thus either one split uses both labels or both labels are half-right angles. The two acute angles sum to one, so the two sides neighboring the base are perpendicular. A right angle would directly give perpendicular sides.

## 3. The forced three-element difference set

In (1) now take $\zeta=e^{2\pi i/7}$ and $H=\sum_{j=0}^6[\zeta^j]$. Write $I=[i]$, so $I^2=-1$. A row is the set of seven signed positions in $\pm w\mu_7$. The [prime row lemma](extra-directions.md) applies because $n<7$. It gives constancy of $D$ on every row of actual directions.

Cancel as many opposite factors as possible within each handedness class separately. Let $\lambda$ be the identity coefficient of $D$. It is the difference of the sums of squared net counts in the two classes. It is odd since $k^2\equiv k\bmod2$ and the original total was seven. Each of the six other positions in the identity row also needs coefficient $\lambda$. They form three reciprocal pairs. Each unordered pair of placements of the same handedness in the same row at different positions contributes one signed unit to one reciprocal pair. Thus at least $3|\lambda|$ such unordered pairs are needed.

**Some cancellation must occur.** Otherwise the four prescribed factors (2) must split into adjacent pairs, one pair in each class, since no class contains opposite factors. For this step reduce modulo two and project the directions modulo $\mu_4$. Each prescribed pair disappears. Rows remain constant because $\mu_7$ maps injectively, and the identity coefficient is still one by parity. The remaining three terms must be in one class, since a split supplies at most two nonidentity quotients.

Back in the true table the counts would be five and two, with $|\lambda|\ge5-2=3$. The two prescribed factors in the larger class are in different rows, so at most $\binom42=6$ pairs in that class can lie in a common row. There are none in the smaller class. Nine would be required.

**Exactly five terms remain.** One or three terms cannot supply three reciprocal pairs, except potentially three in the same class, which would already require at least nine pairs. With five terms the splits $5+0$ or $4+1$ require at least fifteen or nine pairs, respectively, more than are available. Thus the split is $3+2$. Call the larger class $A$, reflecting the prototile if necessary.

The three terms of $A$ occupy distinct positions in one row. Otherwise they supply at most one kind of reciprocal pair and the other class supplies at most one more. The two terms of $B$ cannot supply one additional pair on the identity row, since four signed units cannot sum to the odd number $3\lambda$. Each of the three pairs of $A$ therefore supplies one different reciprocal pair. Their sign products all agree and their product is positive, so the three terms have one sign and $\lambda=1$. The sum of squares for $B$ is then two. Its two terms lie in different rows. Away from the identity row their quotient and its inverse must cancel, since two positions cannot cover another full row. Their quotient thus has square $-1$.

Exactly one opposite pair was cancelled. Among the four designated factors an opposite pair therefore remains split across the two classes, choosing which identical occurrence to retain if necessary. Rotate the drawing by a multiple of a right angle to put the member in $A$ at one. We obtain

$$
 A=S=\sum_{j\in J}[\zeta^j],\quad |J|=3,\qquad
 B=-1\pm I,\qquad SS^*=2+H,\qquad D=H . \tag{3}
$$

In particular the six ordered nonzero differences of $J$ occur once each modulo seven.

## 4. Two binary vectors require five directions

Let $\mathcal C=h\mu_{28}$. It consists of the two rows of $h,ih$ and is closed under inversion since $h^2\in\mu_4$. The part $F_0$ of $F$ in $\mathcal C$ is nonzero by the base observation. Equations (1) and (3) yield

$$
 SF+BF^*=-[v]H,\qquad
 HF=-H\bigl(3[v]-B[v^{-1}]\bigr). \tag{4}
$$

If $v\notin\mathcal C$, both row sums of $F_0$ vanish and $SF_0=-BF_0^*$. A single nonzero row is impossible. Multiplication by $S$ stays in one row, whereas $B=-1\pm I$ sends a single row to two different rows. Hence both rows are nonzero and each has at least two entries. This uses at least four of the at most five sides. Outside $\mathcal C$ just one side could remain, supplying at most five directions through the five surviving factors, too few for the seven hole directions.

Thus $v\in\mathcal C$. The second equation of (4) now makes both internal row sums nonzero. The term $B[v^{-1}]$ contributes one signed unit to each, and adding three units to one cannot cancel it. All external rows have zero sum. If the external part were nonzero, its homogeneous equation from (4) would again require at least two nonzero rows with at least two entries each. Together with the two internal rows this would need six sides. We have proved

$$
 F=[h]\sum_{j=0}^6(f_j+Ig_j)[\zeta^j].
$$

The actual outward normals with their lengths sum to zero, by rotation of the ordinary boundary closure. Hence $\sum(f_j+ig_j)\zeta^j=0$. If all $f_j,g_j$ were rational, irreducibility of $\Phi_7$ over $\mathbb Q(i)$ would make the seven complex coefficients equal. At most five signed positions of $F$ are nonzero and $F\ne0$, so some coefficient must be irrational.

Use just the actual nonzero positions of $F$ as unknowns and introduce one extra unknown $t$. Consider the integer homogeneous system

$$
 SF+BF^*+t[v]H=0 . \tag{5}
$$

It has a real solution at $t=1$ with an irrational coordinate. Its rational nullity is at least two, since a one-dimensional rational nullspace would give a rational solution after normalization. Reducing an integer matrix modulo two cannot increase rank. The binary nullspace also has dimension at least two.

Map a binary solution to the seven-bit vector $w=f+g$. Identifying multiplication with cyclic convolution modulo seven, the two perpendicular terms of $B$ disappear on adding the two rows. Equation (5) gives $Sw=tH$. The map is injective. Indeed $w=0$ gives $t=0$ and $f=g$. Inversion negates indices and at most exchanges the two rows, so $BF^*=0$ in characteristic two. Hence $Sf=0$. At most two indices have unknowns in both rows, since there are at most five unknown positions. A single translate of $S$ is nonzero, and two different translates are distinct by (3). Thus $f=g=0$.

Every nonzero $w$ has at least three ones. A single one gives a translate of $S$ of weight three. Two give a nonzero vector of even weight. Neither can equal zero or $H$. Choose independent images $w_1,w_2$. The three vectors

$$
 w_1,\qquad w_2,\qquad w_1+w_2
$$

contain at least nine ones altogether, and each column contributes at most two. At least five columns must be used. Different powers of $\zeta$ cannot differ by a fourth root, so this requires five different prototile directions modulo a right angle. Section 2 gave at most four. This contradiction completes the seven-tile exclusion.

[Extra rectangles](extra-rectangles.md) · [Four-axis quadrilaterals](extra-quadrilaterals.md)
