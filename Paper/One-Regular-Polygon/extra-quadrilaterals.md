# Four axes and at most two more tiles than hole sides

[Extra rectangles](extra-rectangles.md) · [Normal tables](extra-directions.md) · [Equal counts](extra-equal-counts.md)

**Theorem.** Let $p\ge7$ be prime. Suppose a regular $p$-gon, rectangles and $N$ similar copies of a convex quadrilateral tile a rectangle. Assume the quadrilateral has no parallel sides, exactly two adjacent nonobtuse angles and at least one of them acute. If the scales are commensurable, then $N\ge p+3$.

There is **no parity hypothesis**. Normalize the scales to positive integers and suppose $N\le p+2$. Write $x,y\le1$ for the two angles at the unique base and $z,w>1$ for the other two, using right angles as units.

## 1. The lengths cannot all be commensurable

The four exposed right angles together use at most $2N$ base corners. At one such point therefore

$$
 ax+cy=1,\qquad 1\le a+c\le N/2<p
$$

for nonnegative integers $a,c$. If a base angle is irrational, any integer combination of $x,y$ having rational value has coefficient pair proportional to $(a,c)$. Its value thus belongs to $\frac1g\mathbb Z$ for $g=\gcd(a,c)$.

At a junction let $X,Y,Z,W$ be the four angle counts and $e$ the hole-vertex indicator. Substituting $w=4-x-y-z$ gives

$$
 (X-W)x+(Y-W)y+(Z-W)z\equiv4e/p\pmod1 .
$$

Put $k=Z-W$ and fix its value $k_0$ at one hole vertex. If a base angle is irrational then $k_0\ne0$ since $p\nmid g$. Eliminate $z$ between this vertex and the general junction. The resulting rational combination of $x,y$ has denominator dividing $g$, hence $p\mid k-ek_0$. At ordinary points $|k|\le3$ and at hole vertices $|k|\le2$ since the angles counted are obtuse. Consequently $k=ek_0$ everywhere. This contradicts $\sum k=0$.

Both base angles are therefore rational. Rotate the base normal to one. Its two neighboring normals are roots of unity. If $z$ is irrational then $Z=W$ at every point. At a hole vertex the reduced denominator $p$ on the right requires a base angle with denominator divisible by $p$. Hence some ratio of the first three normals has order divisible by $p$. If $z$ is rational all four normals are roots of unity, and the same argument gives such a ratio among the four.

Suppose all four lengths were commensurable and write them in rational units. Decompose the finite group of root directions as $\mu_m\times\mu_{p^a}$, $p\nmid m$. Use **index** for the exponent in the second factor. The minimal polynomial in [the prime row lemma](extra-directions.md) shows that a relation over $\mathbb Q(\mu_m)$ involving fewer than $p$ indices vanishes separately at each index.

If all four normals are roots of unity, ordinary length-weighted closure uses fewer than $p$ indices and at least two index groups. One group has at most two terms. A single vector or two nonparallel vectors cannot cancel.

If only the three specified normals are known to be roots, take the squared modulus of their length-weighted sum, equal to the remaining length squared. With just two index groups, the sum within the two-term group is nonzero, producing a nonzero cross coefficient at their difference. It and its inverse are distinct since the group has odd order. With three distinct indices there are three unordered differences up to sign. At least one occurs just once. Otherwise all three would be the same up to sign, giving three equally spaced elements and thus an element of order three in the $p$-group. An unpaired difference yields a nonzero coefficient.

The squared equation has at most seven indices, so only $p=7$ with exactly seven occupied positions could escape separate vanishing. In that case every nonzero difference occurs once and the seven coefficients must agree. The constant one is real. Removing the seventh-power components, every cross coefficient is consequently real, forcing the ratios of the three normals into $\pm\mu_{7^a}$. Each base angle is then an integer multiple of $2/7^a$ in right-angle units, so no combination can sum to one. We have shown that the lengths are not all commensurable.

## 2. A vanishing table of minors

Write $q_j,\ell_j$ for the four true outward normals and lengths, with base normal one. Use the signed algebra and placement tables of the [direction lemmas](extra-directions.md). We have

$$
 AF+BF^*=-[v]H,\qquad F=\sum_j\ell_j[q_j],\qquad
 H=\sum_{j=0}^{p-1}[\zeta^j],\qquad\zeta=e^{2\pi i/p}.
$$

The unique base and the four scans prescribe four placement factors $1,i,-1,-i$. As in the prime row lemma keep the free generators as Laurent variables, substitute any character on $\mu_m$ taking $-1$ to $-1$, and then substitute a primitive root in the $p$-power factor.

The resulting $A,B$ cannot both vanish. The four prescribed factors have the same $p$-index. Hence all placements together use at most $N-3<p$ indices. If both tables vanished, each index coefficient would vanish already before the primitive-root substitution. Replacing that root by one would give zero left side and nonzero right side in the unit-length coordinate.

Separate the lengths in a rational basis containing one before substitution. At the primitive root the right side is zero. For any two length coordinates $a,b$ the rows $(F_a,F_a^*)$ and $(F_b,F_b^*)$ annihilate the same nonzero column $(A,B)^{\mathsf T}$. Their determinant vanishes. By the minimal polynomial and the character inversion of the prime row lemma, the determinant before substitution is constant on every signed row $\pm u\mu_p$.

Regard $\ell_j$ as a column of rational coordinates and let $\ell_j\wedge\ell_k$ denote the vector of all its two-row minors with $\ell_k$. Collecting the determinant equations gives a table constant on every row,

$$
 C=\sum_{j<k}(\ell_j\wedge\ell_k)
       \bigl([q_k/q_j]-[q_j/q_k]\bigr). \tag{1}
$$

We claim that $C=0$. It is antisymmetric under star and has at most twelve signed positions. A nonzero row must coincide with its inverse, since two different full rows would require at least $2p>12$ positions. The only self-inverse rows are the identity row and $i\mu_p$ up to sign. Indeed $u^2\in\pm\mu_p$ implies $u\in\mu_{4p}$. The identity row vanishes by antisymmetry.

Pairs of axes with ratio in $\pm i\mu_p$ give a bipartite graph. In each coset of $\mu_{4p}$ the two parts are its two signed rows. On four axes there are at most four such pairs. For $p\ge11$ their contributions at at most eight positions cannot fill a row.

For $p=7$ a nonzero row requires four pairs, one for the perpendicular ratio and one for each of the other three inverse pairs. Hence the four axes form a complete bipartite graph with two on each side. The differences within the two parts cannot be the same up to sign and inversion. If they were, order the two pairs in the same step direction. The differences across corresponding endpoints would be repeated. Thus the two within-part differences are each unique, so their minors vanish by (1) on the identity row. The two lengths within either part are proportional over $\mathbb Q$.

After common rotation and absorbing signs into lengths, write the normals in the two parts as $\zeta^a,i\zeta^b$ respectively. In each coordinate the $2\times2$ matrix of cross minors has rank at most one by the within-part proportionalities. But the bracket for a cross pair is

$$
 [i\zeta^{b-a}]+[i\zeta^{a-b}] .
$$

Choose a nonzero coordinate of the common row coefficient. Three cells of that matrix must equal the same nonzero number and the perpendicular cell must equal half that number. This has rank two, a contradiction.

Therefore $C=0$. In particular any pair of edges whose normal ratio is unique up to sign and inversion has rational length ratio. This includes a unique perpendicular pair, whose bracket is $\pm2[i]$. The vanishing argument used only the unique base, four different axes, prime $p\ge7$, commensurability and the bound on the count.

## 3. What a zero minor table forces on four axes

Directions in this section are axes modulo sign. Let $G$ be the group generated by the ratios of the four axes. It contains the axes of $i$ and of $\zeta$. To see this, multiply the adjacent normal ratios or their inverses as the target sectors at an exposed right angle are traversed. Modulo a half-turn the product is the axis of $i$. At a hole vertex remove the whole right-angle factors and use the hole turn to get the axis of $\zeta$.

The group is finitely generated with a nontrivial element of order two, so it admits a surjective homomorphism to $\mathbb Z/2$. Choose one normal for origin and color the axes by this homomorphism. Both colors occur, because the ratios generate $G$. Ratios within one color are distinct from ratios across colors, even after inversion.

Two further facts will be useful.

* At most one pair is perpendicular. Adjacent perpendicularity can occur only at a right base angle. Opposite perpendicularity requires a sum of consecutive angles equal to one or three. Since a mixed pair of one base and one upper angle has sum strictly between one and three, this requires $x+y=1$, incompatible with a right base angle.
* The four genuine normals with their positive lengths cannot be invariant under a reflection. Their circular order reconstructs the convex polygon up to translation, giving it a reflection axis. The unique base and its opposite side would each have to be preserved, hence parallel.

When changing a normal's representative below, absorb a minus sign into its length. This preserves (1). In particular a reflection preserving these signed pairs gives an actual symmetry after restoring the positive lengths.

### Three axes of one color and one of the other

Let $q_4$ be the singleton. If all three cross differences are unique, all four lengths are commensurable, contrary to §1. Otherwise relabel so $q_4^2=\pm q_1q_2$. A given difference from a fixed axis has at most two possible other axes, so the third cross difference is unique. Thus $\ell_3,\ell_4$ are commensurable. The two repeated cross minors must both be nonzero. If one vanished the other would vanish as well and all four lengths would be commensurable.

The inner differences $q_1/q_3,q_2/q_3$ therefore have nonzero minors. They must represent the same difference up to sign and inversion, as only one other inner pair is available to cancel them. Hence $q_3^2=\pm q_1q_2$. Normalize to

$$
 q_3=1,\qquad q_4=i,\qquad q_1=t,\qquad q_2=t^{-1}.
$$

The group generated by $t,i$ contains the axis of $\zeta$, so $t$ has finite order divisible by $p$. The bracket for $t^{-1}$ is the negative of that for $t$, whereas the brackets for $it$ and $i/t$ agree. The difference $t^2$ is distinct from $t$ up to sign and inversion. Thus (1) gives

$$
 (\ell_1-\ell_2)\wedge\ell_3=0,\qquad
 (\ell_1+\ell_2)\wedge\ell_4=0 .
$$

Since $\ell_3,\ell_4$ are commensurable, so are all four, a contradiction.

### Two axes of each color, with commensurable lengths in one color

Equation (1) gives commensurability in the other color as well. Choose representatives $1,t,h,k$ in the two pairs, arranging that $h,k$ are not perpendicular. Write the lengths as $aX,bX,cY,dY$ for nonzero rationals $a,b,c,d$ and rationally independent $X,Y$. Every cross minor is nonzero. The four cross differences

$$
 \begin{pmatrix} h & k\\ h/t & k/t\end{pmatrix}
$$

must therefore pair up, with equality of differences understood up to sign and inversion.

* Pairing down the columns requires $h^2=\pm k^2$, impossible.
* Pairing along the rows requires $hk=\pm1$ and $t=\pm i$. Change signs so $hk=1$. The products along the two rows are $1,-1$, respectively. Their difference classes are distinct, since otherwise a column pairing would work. Equation (1) would require both $c=d$ and $c=-d$.
* Pairing diagonally requires $hk=\pm t$. Otherwise the two equalities would read $k=\pm ht$, $h=\pm kt$, making $h,k$ perpendicular. Normalize to $hk=t$. The inverse differences in (1) give $ac=bd$ and $ad=bc$. Thus $b/a=d/c=\pm1$. The reflection $z\mapsto(b/a)t\bar z$ preserves the actual normals with lengths, again impossible.

### Neither pair of lengths is commensurable

The two inner differences must agree, so take the axes to be $1,t,h,ht$ with signed lengths $A,B,C',D$. Neither $t$ nor $h$ is perpendicular to the first axis, as that would give two perpendicular pairs. In the list of cross differences $h,h,ht,h/t$, the last two cannot agree up to sign and inversion. If neither agrees with $h$, uniqueness gives $D=uA,C'=wB$ for nonzero rationals $u,w$. The two repeated differences impose

$$
 A\wedge B+C'\wedge D=0,\qquad
 A\wedge C'+B\wedge D=0 .
$$

Hence $uw=1$ and $u=w$, giving a forbidden reflection $z\mapsto uht\bar z$. The only remaining possibility is $t=\pm h^{\pm2}$. After rotation the four axes have the form

$$
 1,\quad h,\quad h^2,\quad h^3 . \tag{2}
$$

## 4. Four axes in arithmetic progression

This last exclusion holds for **every odd $p\ge7$**, every positive count and arbitrary real scales. It needs only the stated angle type and (2).

The group of axes is cyclic generated by $h$ and contains elements of orders two and $p$. It must be finite. Let the acute angle from the first axis to the axis of $h$ be $\theta=m/d$ in lowest terms. Then $p\mid d$, and $m$ is odd, since the subgroup of angles modulo two must contain one. The axes are distinct, so the generator is not perpendicular.

Up to cyclic permutation and reversal the index orders on the actual boundary are $0123,0312,0132$. The interior angles modulo two are consecutive index differences times a common signed step. The first order gives three equal angles. The second gives a pair of equal opposite angles. Both contradict the requirement that the two nonobtuse angles be exactly one adjacent pair. For the last order the angles form the multiset

$$
 \theta,\qquad 2\theta,\qquad 2-\theta,\qquad 2-2\theta .
$$

The value $1/2$ for $\theta$ is impossible because $p\mid d$.

If $\theta<1/2$, only $\theta,2\theta$ can occur at the exposed right angles. This forces $m=1$. Score the four displayed angles by $1,2,-1,-2$. At a point the total $D$ satisfies

$$
 D\equiv (4d/p)e\pmod d .
$$

At an ordinary point $D\ge-6>-d$. A hole vertex admits at most one more obtuse angle, since each target obtuse angle is at least $2-2/d$. Thus $D\ge-2>4d/p-d$ there.

If $\theta>1/2$, at most one $\theta$ can be used to fill a right angle, and after one $\theta$ the remainder is half the other acute angle. Therefore only $2-2\theta$ is used. We have $2(d-m)\mid d$, hence $d-m=1$ by coprimality, and $d$ is even, so $d\ge2p$. Score the displayed angles now by $-1,-2,1,2$. The same congruence holds. Every negative-score angle equals the absolute value of its score times $1-1/d$, so $D\ge-4>4d/p-d$.

Both cases force $D\ge(4d/p)e$ everywhere. Summation contradicts the zero total score of every tile. This excludes (2) and proves the theorem. $\square$

[Extra rectangles](extra-rectangles.md) · [The case of equal counts](extra-equal-counts.md)
