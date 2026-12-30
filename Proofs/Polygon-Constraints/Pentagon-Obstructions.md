# Pentagons in a convex quadrilateral

[Polygon constraints](README.md) · [Small dissections](Small-Dissections.md)

**Abstract.** Counting actual junctions gives at least as many triple junctions as tiles. On the boundary, the cyclic order imposes additional constraints that angle sums alone miss. We describe the reduction for arbitrary real angles, give two independent obstructions using directed seams and show where equality of corresponding lengths enters the congruent problem.

## 1. Why the pentagon is the last case

Every member of a finite convex partition of a polygonal convex region is polygonal. For a given tile intersect the frame with the closed half-planes containing the tile obtained by weakly separating it from every other member. The resulting polygon contains the tile. If it contained an additional point, the convex hull of that point and a small interior disk in the tile would contain an open set outside the tile. Some other member would meet it in its interior, contradicting separation.

Measure angles in units of $\pi$. For congruent convex tiles of $k$ sides in a quadrilateral, form a group at each vertex. At a T-junction omit the through-going angle. Combine the four frame corners into one group. A group of $b$ true angles with sum $m$ has $m=1$ or $2$ and $b\ge m+1$. The combined corner group has $b\ge4$. Thus

$$
\sum (b-m)=2N,\qquad \sum m=(k-2)N.
$$

There are at most $2N-1$ groups because the combined corner group uses at least two units of the first sum. Hence $(k-2)N\le4N-2$ and $k\le5$. A triangle can be doubled by a half-turn about the midpoint of a side to give a parallelogram. Any exclusion for quadrilaterals therefore applies to triangles too.

For $k=5$ we have $\sum(2m-b)=N$. The only positive contributions are the interior junctions where exactly three true angles fill a full turn, each contributing one. Their number $T$ satisfies $T\ge N$, even when the lengths vary.

**Supply rule.** If a position occurs twice in a triple, or appears on the frame, some actual triple omits it. Otherwise its consumption would exceed its supply of $N$. At least four positions participate in triples. Indeed if only three were used, $T=N$ and their supplies would be exhausted. Equality forces all frame corners to be single. A single frame corner brings both cyclic neighbors of its position onto the frame, which requires at least three available positions.

## 2. Scope of the real-angle classification

The full case split using the supply rule, ordinary boundary junctions and the fixed cyclic order yields the following necessary multisets. Their order in the table has no cyclic significance.

| Family | Interior angles in units of $\pi$ | Parameter range |
| --- | --- | --- |
| A | $(1/2,1/2,1/2,u,v)$ | $u+v=3/2$, both greater than $1/2$ |
| B | $(1/3,1/3,2/3,u,v)$ | $u+v=5/3$, both greater than $2/3$ |
| C | $(t,1/2,1-t,(1+t)/2,1-t/2)$ | $0<t<1/2$ |
| Fifths | $(2,2,3,4,4)/5$ | fixed |
| Ninths | $(2,4,6,7,8)/9$ | fixed |

All entries are strictly between zero and one. In particular two distinct positions are supplementary. The corresponding list of possible frame multisets is as follows, in degrees.

| Two supplementary pairs | No supplementary pair |
| --- | --- |
| $45,45,135,135$ | $45,45,112.5,157.5$ |
| $45,90,90,135$ | $45,90,112.5,112.5$ |
| $60,60,120,120$ | $60,60,90,150$ |
| $60,90,90,120$ | $72,72,72,144$ |
| $90,90,90,90$ | $80,80,80,120$ |

**Extent of the reduction.** The complete congruence exclusion for quadrilaterals, combined with Section 1, leaves only triangles and quadrilaterals as congruent convex tiles of triangles or quadrilaterals. Its proof needs both the real-angle classification and separate metric exclusions. For the right column the discrete cases have denominators $5,6,8,9,10$. For the left column each supplementary pair may be grouped as a straight angle, which excludes any position absent from every straight sum. The generic C argument must be separated from $t=1/3,1/4$. The [full classification and metric exclusions](All-Quadrilaterals.md) prove the two tables and finish the argument for arbitrary convex quadrilaterals. The proofs below establish particular branches independently, without inferring a general impossibility from the tables alone.

## 3. A synchronized boundary excludes the ninths family at every scale

**Proposition.** No convex quadrilateral can be tiled by similar copies of a pentagon with angles $(40,80,120,140,160)$ degrees, in any fixed cyclic order.

**Boundary reduction.** In units of $20^\circ$ write $(a,b,c,d,e)=(2,4,6,7,8)$. The only straight sum is $ad$. If two frame angles are supplementary, both pairs must split as $a,d$. There are only two boundary labels and every corner is single, violating the neighbor rule.

Otherwise the unordered frame sums are
$(2,2,6,8),(2,4,4,8),(2,4,6,6),(4,4,4,6)$.
At an ordinary frame junction the two end labels are $a,d$. Counting their difference on a wall gives three rules.

* Two ends labeled $a$ are impossible.
* Ends $a,J$ with $J\in\{b,c,e\}$ require an edge $aJ$ at the $J$ end. If $ad$ is absent this is the whole wall.
* Two ends $J,J$ require $Ja,Jd$. Then $ad$ is absent since a five-cycle has no triangle. The wall consists of those two edges.

Here are details of the short boundary check. The possible words for corner sizes $2,4,6,8$ are respectively $(a)$, $(b,aa)$, $(c,ab,aaa)$ and $(e,ac,bb,aab,aaaa)$. A word records the ordered tile sectors, so one also allows permutations. In the first three rows no corner contains $d$.

| Corner sums | If $ad$ is present, write $J$ for the other neighbor of $a$ | If $ad$ is absent |
| --- | --- | --- |
| $2,2,6,8$ | The two $a$ corners must be opposite. Both other corners need $J$ on both flanks, impossible for the words of sizes 6 and 8 together. | The two single $a$ tiles bring at least $2(2+4+6)>18$ units to the corners. |
| $2,4,4,8$ | Necessarily $J=b$. In $abUVd$ the choice $U=e$ leads from a single $b$ to $e$ and then an unavailable $c$. For $U=c$, both neighboring single $b$ corners require $c$ but only one fits. | The possible neighbor pairs for $a$ are $ce,be,bc$. The first overfills 8, the second forces $c$ via the single $b,e$. The last forces $abdec$ and two single $b$ corners using $bd$ at both ends of their common wall. |
| $2,4,6,6$ | The label $e$ is absent. With $J=c$, the two single $c$ corners lead to $e$ directly or via the single $b$. With $J=b$, a single $b$ also leads to $e$, so the corner words are $a/ab/aa/ab$. Each $ab$ would have to use $b$ on both flanks. | The single $a$ needs neighbors $b,c$, with $c$ single and not adjacent to $e$. This forces $abedc$. Then $b$ cannot be single and the remaining $ab$ must face $a$ on both sides. |

In the last row put the size-six corner first. If $j$ of the three size-four corners are $aa$, two adjacent $aa$ are impossible. With two separated $aa$ the size-six corner must be $c$ and $a$ neighbors $b,c$. Neither of the single $b,c$ can neighbor $e$, leaving $e$ only one possible neighbor. For $j=0,1$ a wall with two single $b$ ends forces $b$ adjacent to $a,d$. The only exception to the presence of this wall is a middle $aa$. Then $b$ neighbors $a$ and cannot neighbor $e$, and a second neighbor $c$ would bring two copies of $c$ to the size-six corner. Thus $b$ again neighbors $a,d$.

Only $abdce,abdec$ remain. A single $c$ would force $e$ onto the frame. Every boundary edge is $ab$ or $bd$. Write $m$ for the number of ordinary boundary junctions. Counting $bd$ gives $m\ge3-j$. Counting the two ends of every edge by type $b$ versus $a,d$ gives $m=3-2j$ for a mixed $ab$ corner and $m=2-2j$ for $aaa$. Thus $j=0$, the words are $ab/b/b/b$ and there are seven whole boundary edges.

**Metric proof.** At each of the three ordinary $ad$ junctions the inward edges end at $c,e$ in some order. Neither may end in the interior of the other since no straight sum contains it. The edges match completely.

More generally let a convex $n$-gon frame have one mixed $a+b$ corner and $n-1$ single $b$ corners. Suppose its first wall is one $ab$, all others a $bd$ followed by an $ab$, with synchronized inward edges. Write $x,y$ for the lengths of $ab,bd$ and $\eta$ for the ratio of the other side at $d$ to the other side at $a$. The corner tiles have successive scales $1,\eta,\ldots,\eta^{n-1}$. Let $R$ rotate by $\pi-b$ and $v_j=R^jv_0$, with $v_0$ the first wall direction. Closure gives

$$
V=xv_0+\sum_{j=1}^{n-1}(y\eta^{j-1}+x\eta^j)v_j=0,
$$

$$
V-\eta RV=xv_0+yv_1-\eta^{n-1}(y+x\eta)v_n=0.
$$

The first two vectors sum to the first tile's diagonal from $a$ to $d$. Since $a+nb=(n-2)\pi$, the vector $v_n$ points along the other side issuing from $a$. A true diagonal cannot lie along that side. Taking $n=4$ proves the proposition. $\square$

## 4. A strictly advancing seam

Let $(A,B,C,D,E)=(2,4,5,6,7)\pi/8$ in the order $ABCED$. There is no tiling of a $45^\circ$ parallelogram, even with independently chosen lengths.

**Proof.** The edge $AB$ is parallel and codirected with $DE$ since the exterior turns at $B,C,E$ sum to $\pi$. No straight sum contains $E$, and no full sum contains both $D,E$ because the remainder $3\pi/8$ is impossible.

From a single $A$ corner follow the side $AD$ along the wall. At $D$ the supplement is $A$. A continuation by another $AD$ moves strictly forward. It cannot end at the next frame corner with a single $D$, for the adjacent $DE$ would put $E$ on the frame. Eventually the continuation uses $AB$. The inward $AD$ now runs along the previous $DE$ toward $E$. It stops strictly earlier, by the two forbidden sums.

At the resulting T-junction the missing $A$ is filled by a third tile. Its two sides follow the residual $DE$ and the new $DE$, with directions $u,v$ separated by $45^\circ$. Whichever it chooses for $AD$ stops strictly before the opposite $E$, producing the same situation. Codirection preserves the pair $u,v$ up to exchange. The scalar product with $u+v$ increases strictly at each step, impossible on a finite vertex set. $\square$

The same proof works for arbitrary $ABCED$ if $A$ is uniquely smallest, $A+D=\pi$, no straight sum contains $E$ and no full sum contains $D,E$ together. In a triangle or quadrilateral with a frame angle $A$, a terminating single $D$ would force $E$ into the remaining frame angles whose total is zero or $\pi$.

For the displayed eighths, the stronger boundary classification for $ABCED$ gives a rectangle with all corners $AA$ and all boundary sides of type $AB$. Further length tests exclude $BC/AB,DE/AB\in[6/19,1/3]$ simultaneously on all tiles. In the similar case they give scale ratio $>21$ and $N\ge32$, strengthened to $N\ge44$ when $DA>DE$. These bounds require the additional length tests.

## 5. Two large adjacent angles

Take the cycle $XUVPQ$ with angles $(120,60,60,u,300-u)$ degrees and $120<u<180$. Every frame angle is a sum of $60^\circ$ units unless it contains a large angle. A large angle cannot occur at an ordinary frame point, and if one occurs at a corner the other three corners have sum below $240^\circ$ and must each be $60^\circ$, forcing a straight corner. Thus the frame has two $60^\circ$ and two $120^\circ$ angles.

At every endpoint of $PQ$ exactly two large angles and a $60^\circ$ meet. One large angle alone cannot be completed by multiples of $60^\circ$, and three exceed a full turn. Put a wall horizontally below the frame and consider a lowest endpoint of any $PQ$. Below that level all edges are ordinary, hence their directions propagate from the wall in multiples of $60^\circ$ by crossing seams away from vertices. Some incident ray points down. It cannot be a cut edge. If it bounded the $60^\circ$ sector, its other ray would be horizontal or downward and that tile would have a cut endpoint strictly lower. Thus the downward ray separates the two large angles. Each side of the $60^\circ$ sector is covered by a cut at least as long, because a large corner cannot stop on a through edge.

Extend $VP$ and $XQ$ to meet at $R$. The resulting isosceles trapezoid $XUVR$ gives

$$
UV=XR+VR=XQ+QR+VP+PR>PQ .
$$

Every $60^\circ$ angle touches $UV$. The lowest endpoint argument therefore forces some $UV$ to be no longer than a different tile's $PQ$, impossible under congruence. More generally, if $m$ is the shortest true side in the whole tiling, the displayed identity gives $UV>PQ+2m$. Consequently $(\max PQ-\min PQ)/m>2$. This illustrates precisely where cross-tile equality matters.

## 6. Other discrete exclusions

For the angles $(30,90,120,135,165)$ degrees use labels $a,b,c,d,e$ in that order. In units of $15^\circ$ the straight words are $bb,aac,aaab,a^6$. Full words are unions of two straight words or $ccc,abcc,bdd,a^3dd,a^2de,aee$. If $a,b$ are nonadjacent, each boundary edge uses at least one of $c,d,e$. With $M$ boundary edges the $M-4$ ordinary frame points supply at most one each and the four corners together at most two such sectors, counted at most twice each. Equality forces every ordinary point to be $aac$ and two single large corners with neighbors $a,b$. Two $c$ corners force two $b$ sectors, exceeding a full turn. In the other cases the corner word is $a^3dd$ or $a^2de$, with no place for $b$.

The remaining orders admit the following zero-sum tile weights. They give small local tests for the endpoint-transfer proof.

| Cycles | Weights on $a,b,c,d,e$ | Only negative junction |
| --- | --- | --- |
| $abdce,abecd,abedc$ | $(2,0,-1,0,-1)$ | $ccc$ |
| $abced$ | $(2,2,-2,-1,-1)$ | $ccc$ |
| $abcde$ | $(2,0,0,-1,-1)$ | $bdd$ |
| $abdec$ | $(2,2,0,-3,-1)$ | $bdd$ |

The transfer must stop at the first ending side. For example in the second row each $cb$ transports two units of negative weight. Two coincident but unequal $cb$ sides deliver **four** units at the nearer $b$. The straight words there are $bb$ or $aaab$, with capacity at least four. A second unequal arrival is impossible since the through edge is unique, and an equal pair would require two unused $bc$ incidences. The other rows likewise require reception checks. Zero total weight per tile alone does not establish an exclusion.

The remaining questions for varying lengths include which of the ten necessary frame multisets are realizable, and which can occur when only a few distinct scales of one pentagon are allowed.
