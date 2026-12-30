# Pairing the quadrilaterals along a wall

[The eight orders](triangle-small.md) · [The equilateral triangle case](triangle-case.md)

**Theorem.** A rectangle cannot be tiled by a single equilateral triangle and a positive number of congruent quadrilaterals whose interior angles in cyclic order are $90^\circ,120^\circ,120^\circ,30^\circ$. There is no parity assumption.

We first give a short proof sufficient for an odd number of tiles. The final two sections remove the parity assumption. Call the triangle a hole, whether or not it meets the frame.

## 1. Geometry and notation

Denote the four positions by $R,A,B,C$ in the order of the statement. Place $C,R$ on a horizontal line, $R$ to the right, with the quadrilateral above the line. The directions of $CB,AB$ are $30^\circ,150^\circ$ measured from the positive horizontal axis. Coordinate comparison gives

$$
 RA=s,\quad AB=d=t-s,\quad BC=e=t+s,\quad CR=q=\sqrt3t,\qquad 0<s<t .
$$

In fact, with $c=\sqrt3/2$, we have

$$
 C=(0,0),\quad R=(q,0),\quad A=(q,s),\quad B=(ce,e/2).
 \tag{1}
$$

We name a side by its length symbol even if lengths coincide. All directions are on the $30^\circ$ grid relative to the frame, by propagation along positive contacts. A triangle on this grid has a horizontal side or a vertical side, and we call it horizontal or vertical accordingly.

A wall is *free* if it contains no positive-length interval of the hole. A hole vertex is still allowed there. Every free wall includes a whole side $q$. Indeed every other side has at least one obtuse end, and $k$ sides have only $k-1$ open-wall divisions to accommodate obtuse ends. A free wall thus has length at least $q$. It either has length $q$ or is longer than $\max(q,e)$. Adding any of $s,q,e$ to $q$ suffices since $q+s>e$ and $2q>e$. If there is a $d$, its two obtuse ends force at least two $q$'s by the same count.

## 2. A pairing lemma for a wall using only two side types

**Lemma.** Suppose $d\ne s,2s$. Use a free wall as the bottom of the frame. If it consists of sides $s,q$ alone, the closed strip at height at most $e/2$ above it contains two vertices of a vertical hole.

The proof of this lemma also works with several equilateral holes, possibly of different sizes, if none has a side on the chosen wall.

Call the tiles with a $q$ on the bottom *base tiles*. Mark a base tile if a whole side of a different piece passes through its vertex $B$ on the line $AB$, with $B$ in the relative interior of that side. Two sides cannot both pass through a point in different directions, since their open half-plane sectors would overlap. If a gap at a junction is smaller than a straight angle, a side filling the gap along either limiting ray must start at the junction.

Assume that no vertical hole has two vertices in the required strip.

### Pairing at the right ends

Group two base tiles together if their $R$'s coincide. Each remaining base tile is a group of one. For a single tile, suppose $RA$ is not on a wall. The sector adjacent to it at $R$ is only $90^\circ$ wide. The other arm starting along $RA$ must be longer than $s$. Another $s$ starting at a right angle would pair the two base tiles. A $d$ starts at an obtuse angle and cannot fit. The other tile arms are longer, and a hole side of length at most $s$ on this ray would be vertical with both ends below $e/2$ since $s<e/2$.

Thus in a group of one, $A$ is on a wall or a vertical side goes straight through it. There remains only $60^\circ$ at $A$. For a pair the common $A$ has a remaining gap of $120^\circ$. Neither permits a side continuing straight through $A$ on the line $AB$.

If a tile is unmarked, the other side of its $AB$ therefore consists of whole sides. Any hole side there has both ends at heights between $s$ and $e/2$ and lies at $30^\circ$ to the horizontal. It would belong to a vertical hole. Since $q,e>d$, the only possibilities are a whole $d$ or a chain of $s$ sides. Two successive $s$ sides have to meet at their right ends, so a chain contains at most two. This is excluded by $d\ne s,2s$. A matching $d$ requires $120^\circ$ at $A$, impossible for a group of one. In a pair the available $120^\circ$ cannot accommodate two such matches, and a single matching tile has only one $d$. Thus **every group contains a marked base tile**.

### Pairing at the acute ends

Use (1) for a marked tile, reflecting the picture if necessary. The straight sector at $B$ leaves only the directions from $150^\circ$ to $210^\circ$ to fill. If the gap holds a hole, its edge down along $BC$ ends at or before $C$ and gives the required vertical hole. Otherwise two angles of type $C$ fill it. Let $Y$ be the tile starting down along $BC$. Its arm there has length $e$ or $q$ and cannot extend past $C$ through the frame.

If it stops at an intermediate point $D$, then $q<e$ and it ends with a right angle. The remaining $90^\circ$ alongside the straight side must be filled along $DC$ of length $e-q<s$. No tile side starting at an angle at most $90^\circ$ is that short. Thus a hole edge starts there and goes down along $DC$, again giving two vertices of a vertical hole in the strip.

The arm therefore reaches $C$ exactly, supplying $120^\circ$ there, or possibly $90^\circ$ when $q=e$. In the remaining $30^\circ$ or $60^\circ$ the end against the bottom must be an acute tile angle. A hole filling $60^\circ$ would have a side on the free wall. Since the only bottom types are $s,q$, the neighbor is a reflected base tile meeting the marked one at their $C$ ends. If it too were marked, each of the two marked tiles would force a tile occupying at least $90^\circ$ at this end. Only $120^\circ$ lies between the two base tiles, so the two forced tiles would have to coincide. That tile would have a $120^\circ$ angle with two incident arms of length $e$ matching the two $BC$ sides. But every such angle has an arm $d<e$.

Thus **every marked tile has an unmarked partner at its acute end**. If there are $a$ base tiles, $r$ pairs of right ends, $u$ pairs of acute ends and $M$ marks, the two counts give

$$
 a-r\le M\le u.
$$

All the pairs are different adjacencies in the linear order of base tiles on the wall. Hence $r+u\le a-1$, a contradiction. This proves the lemma. $\square$

## 3. Short conclusion for odd tile count

Normalize the triangle side to one. In the two direction classes of the $30^\circ$ grid the tile has signed totals of absolute values $3s,q$ since $s-d+e=3s$. For odd $N$ both are rational by the [signed length lemma](triangle-case.md#2-signed-lengths-on-direction-classes). In particular $t=q/\sqrt3$ is irrational and neither $d$ nor $e$ is rational. The classes are consecutive, so [one frame dimension is rational](triangle-moments.md#2-a-rational-wall). Make it the width.

A free horizontal wall uses only $s,q$, since the other two lengths both have the same irrational component $t$. By Section 2 the triangle is vertical. Then both horizontal walls are free. The two strips of height $e/2$ from these walls each contain two vertices of that same triangle, and so have a common vertex. The height $H$ is at most $e$.

Take a free vertical wall. It cannot contain $e$, since there is also a $q$. It cannot contain $d$, since the obtuse-end count would force at least two $q$'s and $H\ge d+2q>e$. Applying the lemma after rotating the frame now forces a horizontal triangle, impossible. This suffices for the [odd tiling theorem](triangle-case.md).

## 4. Removing the restriction on the other wall sides

For the stronger assertion we work with a single hole. We may arrange that it is horizontal and choose a free horizontal wall as bottom. We continue to assume $d\ne s,2s$, postponing the exceptions to Section 5. The right-end argument of Section 2 remains unchanged, since a vertical hole is unavailable. We show why the acute-end argument still works for an arbitrary free wall, up to one explicit possibility when $q=e$.

Suppose first that $Y$ reaches $C$ with a $120^\circ$ angle. Only $30^\circ$ remains. The tile next to the original base tile is either the desired reflected base tile, or a neighbor $F$ with an $e$ along the bottom. In the latter case its coordinates, using (1), are

$$
 B_F=(-e,0),\qquad A_F=(-e-d/2,cd),\qquad R_F=(-3t/2,q/2).
$$

The vertex $P=A_Y=(-cd,d/2)$ lies inside the side $CR_F$. At $P$ the remaining sector runs from $90^\circ$ to $150^\circ$. A tile arm along $PR_F$ must pass through $R_F$, since its length is $q$ or $e$ and $q-d<\min(q,e)$. A hole filling this sector would be vertical. Thus a side goes straight through $R_F$ on the line $CR_F$.

At $B_F$ there remains $60^\circ$ above the bottom. As the wall is free, two acute tile angles fill this sector. One of their long arms follows $B_FA_F$ through $A_F$ because $d<\min(q,e)$. At $A_F$ the remaining sector is from $60^\circ$ to $120^\circ$. An arm along $A_FR_F$ cannot pass $R_F$, which already has a straight sector in a different direction. It has length at most $s$. Thus only a downward-pointing equilateral triangle can fill this gap, with side length $v\le s$. Let $V,K$ be its upper left and upper right vertices. The arm from $B_F$ continues straight through $V$ since $d+v\le t<\min(q,e)$.

* If $v=s$, then $K=R_F$ and the remaining sector at $K$ is $150^\circ$ to $180^\circ$. A tile of angle $30^\circ$ there must send a horizontal arm through $V$ since both its arms exceed $s$. This contradicts the straight side already passing through $V$.
* If $v<s$, the remaining sector at $K$ is $60^\circ$ to $180^\circ$. The arm along $KR_F$ is at most $s-v$. There is no second hole. The only possible arm is $d$, since $s,e,q$ are longer. Its $120^\circ$ angle forces a horizontal arm of length $s$ or $e$ through $V$, again impossible.

This excludes the neighbor with $e$ on the bottom. Hence whenever $Y$ gives $120^\circ$ the marked tile still has an unmarked base partner. In checking that both partners cannot be marked, the comparison in Section 2 uses only the two forced angles at $C$, each at least $90^\circ$, so it still applies.

If $q\ne e$ this finishes the pairing argument. When $q=e$, the count can fail only if some $Y$ arrives with a right angle. We examine exactly what this requires of the single hole.

### The coincident lengths $q=e$

In that case, when $Y$ arrives with a right angle, its other two vertices are

$$
 A_Y=(-s/2,cs),\qquad B_Y=B-(e,0).
$$

At $C$ the remaining $60^\circ$ must be filled by two acute tile angles, since the bottom is free. One arm along $CA_Y$ passes through $A_Y$. At $B$ the other acute tile next to $Y$ sends its horizontal arm exactly to $B_Y$, since both choices of length are $e$. Its angle there is at least $90^\circ$. Together with the $120^\circ$ of $Y$ this prevents any side from continuing straight through $B_Y$.

At $A_Y$ the gap runs from $60^\circ$ to $120^\circ$. The arm toward $B_Y$ can be at most $d$, and both arms of an acute tile are longer. The gap thus requires a downward-pointing horizontal hole with top side at height at most that of $B_Y$, namely $e/2=q/2$. Consequently each free horizontal wall, viewed as bottom, requires a hole pointing toward itself, with its opposite side within $q/2$ of the wall.

If both horizontal walls are free, the one hole cannot point toward both of them. If its horizontal side lies on one wall, the opposite wall is free and the required top side is a whole frame height from that wall. This height is at least $q$, since a vertical wall is free. This excludes the equal-length exception.

## 5. Rational ratios, including the two postponed cases

If $s/t$ is rational, normalize $t=1$. Then $s,d,e$ are rational and share one axis class on a tile. The remaining side $q=\sqrt3$ has the other class. In the global classes $A=\pm\mu_3$ and $B=\pm i\mu_3$, change the lengths by

$$
 a+b\sqrt3\longmapsto
 \begin{cases}
 ax+b\sqrt3\,y &\text{in }A,\\
 ay+b\sqrt3\,x &\text{in }B,
 \end{cases}
 \qquad a,b\in\mathbb Q .
$$

Extend the two coefficient functions rational-linearly to the span of all elementary lengths. Keep actual directions. Every tile is uniformly scaled by $x$ or by $y$ in these coordinates. Both types occur, since a horizontal free wall and a vertical free wall each contain a $q$. The triangle too is uniformly scaled by a real linear form in $x,y$, as all its equal edges are in one class. Each piece closes, and subdivisions of a straight side remain collinear. The [area identity](triangle-case.md#3-subdivisions-in-area-arguments) therefore holds for every $x,y$.

The sum of the new areas is a positive definite quadratic form, since both $x^2$ and $y^2$ occur with positive coefficients and the triangle adds a nonnegative square times its area. The frame contributes a product of two linear forms, which must vanish at some nonzero pair $(x,y)$. This contradiction covers every rational ratio $s/t$, in particular $d=s$ and $d=2s$. Together with Section 4 it proves the theorem without a parity assumption. $\square$

[Width divisibility and examples at the two exceptions](triangle-examples.md) · [Additional rectangles and the lower bound of 41](triangle-rectangles.md) · [Pentagonal tiles](triangle-pentagons.md) · [Main statements](triangle-case.md)
