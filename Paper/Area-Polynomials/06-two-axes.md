# 6. Two axis pairs and four closing chords

[Area polynomials](README.md) · [Previous. Five tiles](05-five.md) · [Next. Equations for the area components](07-components.md)

A convex polygon with only right angles is a rectangle. It cannot have just one nonright angle, by its angle sum. Chapters [4](04-contacts.md) and [5](05-five.md) therefore leave exactly two nonright angles. The two boundary chains joining their vertices each follow one pair of perpendicular axes. Their vector sums in counterclockwise traversal are $D,-D$, with $D\ne0$. Their axis pairs are distinct. Regard directions as unit complex numbers, with one pair represented by $\mu_4$ and the other by $g\mu_4$.

## 6.1. A conservation law on the physical axes

Divide all physical axis pairs into orbits under multiplication by $g$. In an orbit write the pairs as $hg^j\mu_4$. A direct copy with rotation in $hg^j\mu_4$ contributes opposite vectors to classes $j,j+1$. A reflected copy with orthogonal part $z\mapsto v\bar z$, $v\in hg^{j+1}\mu_4$, does the same, with the roles interchanged and the boundary traversal reversed. Summing the contributions at the start of each transition gives

$$
 C_j=hg^j(DU_j+g\overline D V_j).
$$

Here $U_j,V_j$ are sums of the scales in the two groups multiplied by fourth roots. Every tile appears once. Summing at a fixed physical pair gives zero, because the frame and every rectangle close separately on their own axes and subdivided internal sides cancel. Thus $C_j=C_{j-1}$.

On an infinite orbit or one with a missing transition, all these vectors vanish. Dividing out the common factor $hg^j$ before summing leaves the **same two coefficients** $D,g\overline D$ for every equation.

Suppose the order $r$ of $g$ modulo $\mu_4$ is finite. If it has an odd prime divisor $p$, put $a=r/p$ and take $\delta\in\mu_4$ with $\delta^p=g^r$. Then $\lambda=g^a/\delta$ is a nontrivial $p$th root. For each $0\le j<a$, multiply the equal vectors $C_{j+ka}$ by $\lambda^{-k}$ and sum over $0\le k<p$. The sum vanishes and, on removing the common factor, gives

$$
 D\sum_{k=0}^{p-1}\delta^k U_{j+ka}
 +g\overline D\sum_{k=0}^{p-1}\delta^k V_{j+ka}=0.
$$

These equations can again be added, giving $E_4$ on taking absolute values. If $r$ is even, subtract $C_{j+r/2}$ from $C_j$ for $0\le j<r/2$. This uses coefficients $1,-g^{r/2}$ within each sum, with $g^{r/2}\in\mu_8$, and gives $E_8$. These arguments handle all numbers of targets.

For four targets, if $E_4$ has not already been obtained, $r$ is a power of two and at least one orbit has all transitions occupied with the same nonzero vector. Thus $r\le4$. For $r=4$ each transition has exactly one tile, and taking the lengths of $C_j$ makes the four scales equal, giving $E_4$ again. We are left with $r=2$. Take $g=\omega=\exp(\pi i/4)$.

## 6.2. Four targets when the axes differ by $45^\circ$

If the nonright corners are adjacent, the chord between them lies on one of the axes. Choose it as the real axis. Then $g\overline D/D\in\mu_8$ and the preceding calculation gives a single zero sum of eighth roots times the scales. Separating even from odd exponents gives $E_4$.

Otherwise the open chords are inside their respective tiles. Take the four chords as edges and their ends as vertices. Every vertex belongs to at least two chords by integrality of the angles there, and interior intersections and repetitions are impossible. A simple graph of minimum degree two with four edges must be a four-cycle. Here it is a simple polygon. Orient it counterclockwise.

Each chord cuts its tile into two parts. A part on the inner side cannot cross another open chord, and it cannot go through another vertex in its interior. Thus it lies inside the polygon. If the corresponding chain contains $t$ right angles, the two end angles of this part sum to $t$ in right-angle units. Each $t\ge1$, while the four interior angles of the cycle sum to four. Thus every inner part is a right triangle and the two inward legs at each common endpoint lie on the same ray. In particular the cycle is strictly convex and its inside axes are common. The outside axes are also common by the $45^\circ$ difference.

For a pentagon the inner chain is distinguished by its one right angle, the outer chain having two. A fixed unit chord direction $\tau$ therefore gives all possibilities $\tau\mu_4,\bar\tau\mu_4$ after aligning the inner axes with the coordinate axes. Closure gives $E_4$.

For a quadrilateral the two nonright angles are supplementary and the axes differ by $45^\circ$, so the angles are $45^\circ,90^\circ,135^\circ,90^\circ$ in order. The axes may be interchanged. Absorb a common length factor into the normalization of the chord lengths $s_i$. Then

$$
 z_i=\tau\omega^{k_i}s_i\quad(i\in I),\qquad
 z_i=\bar\tau\omega^{k_i}s_i\quad(i\in J),\qquad \sum_i z_i=0, \tag{1}
$$

where by reflection and rotation we may choose $\tau=e^{ia}$, $0<a<\pi/4$. Neither endpoint value is possible for a chord of two nondegenerate triangles. This gives $E_8$. If a group is empty, splitting the zero sum by parity gives $E_4$.

## 6.3. The obstruction to two mixed pairs

The inward legs of a first-quadrant chord point up from its start and left from its end. The common-ray condition puts the next chord in the second quadrant, and so on. Write $w_j,h_j$ for the positive absolute coordinates of the chord vector in quadrant $j$. Closure gives

$$
 p=w_1-w_2=w_3-w_4,\qquad q=h_1-h_4=h_3-h_2.
$$

In order from the origin the vertices and the four inner right-angle points are

$$
 \begin{array}{cccc}
 (0,0)&(w_1,h_1)&(p,H)&(-w_4,h_4)\\
 (0,h_1)&(p,h_1)&(p,h_4)&(0,h_4),
 \end{array}
 \qquad W=w_1+w_4,\quad H=h_1+h_2 .
$$

The polygon has area $(WH-pq)/2$ by the determinant formula. Its four inner triangles have total area $\tfrac12\sum w_jh_j=(WH+pq)/2$. Disjointness therefore requires $pq\le0$. Conversely the four bounding boxes of the inner triangles separate along at least one axis for every pair when $pq\le0$, as proved also for longer chains in [§8.3](08-realization.md). The rectangle with the four inner right-angle points as corners then fills the remaining area $-pq$, possibly zero.

Put $m_j=h_j/w_j$, $t=\tan a$ and $v=\tan(\pi/4-a)$. For the quotient $m_1m_3/(m_2m_4)$ a term of $I$ contributes $t$ or $1/v$ according as its exponent in (1) is even or odd. A term of $J$ contributes $1/t$ or $v$. A quarter turn reciprocates the slope and changes quadrant parity together, so these rules do not depend on which of the two opposite directions is used. In particular if **both** groups consist of one even and one odd exponent, $m_1m_3=m_2m_4$.

Eliminating $w_4$ in the closure equations gives

$$
 (m_3+m_4)q=(m_1m_3-m_2m_4)w_2+m_3(m_1+m_4)p. \tag{2}
$$

Thus in this case $p,q$ have the same sign or are both zero. Only the latter is geometrically possible. It yields $s_1^2+s_3^2=s_2^2+s_4^2$ by summing squares of the coordinates, an $E_4$ relation.

This proves the full coverage assertion of Chapter 4. We can discard witnesses with two mixed pairs when counting component equations. Some points of those equations can still occur on other components.

**Result references.** [T130153](../../Results/Topics/G0020.md#t130153), [T130217–T130218](../../Results/Topics/G0021.md#t130217), [D130148–D130149](../../Results/Topics/G0021.md#d130148).
