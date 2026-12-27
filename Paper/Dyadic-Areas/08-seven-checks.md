# Finite checks for the seven case

[Main theorem](00-theorem.md) · [Common proof for quadrilaterals](03-quadrilaterals.md) · [Five marked positions](05-seven.md) · [Independent verification](../../Code/Dyadic-Areas/seven.py)

The geometry forces an equality that is not a formal identity. First we find every factor that could be the minimal polynomial among the expressions generated uniformly for all real parameter values. We then use a different choice of positions, allowing further positions to be added, to give a certificate for each candidate that no real tiling is possible. The two steps use different sets of regular multipliers. The first step need only cover all possibilities. The second must exclude them all.

## 1. A lower bound on the degree and five types of relations

Retain $c=\sqrt2,\ K=\mathbb Q(c),\ w=1+z,\ \ell=c+z$. Suppose for a contradiction that there is a tiling in the seven case with $\Delta<1$. By [Section 1 of the common proof](03-quadrilaterals.md), the chosen valuation above $2$ satisfies

$$
 V(2)=4,\qquad V(z)=1,\qquad 2<V(z^2-(2-c))<4. \tag{1}
$$

The [proposition on five marked positions](05-seven.md) gives two rational expressions that are defined and equal at $z$ and whose cross products have nonzero difference as a polynomial. Thus $z$ is algebraic. Let $D$ be the degree of its minimal polynomial over $K$. By Sections 3 and 4 of the common proof, at every place above an odd prime and under every real embedding, respectively, we have

$$
 v(w)=v(\ell)\le0,\qquad
 \sigma z>\sqrt{2-\sigma c}-\sigma c. \tag{2}
$$

Since $V(K^\times)=2\mathbb Z$, we have $D\ne1$. We next show that $D\ne2$.

Suppose $D=2$ and put $t=\sqrt{2-c}$. Since $V(z)=1$ and $V(K^\times)=2\mathbb Z$, the relative ramification index at this place above $2$ is already two, the full relative degree. Hence this is the unique such place, and quadratic conjugation preserves the valuation. Denote the other root by $y$ and put

$$
 U=(1+z)(1+y),\qquad B=(c+z)(c+y).
$$

Use a prime for the automorphism of $K$ sending $c$ to $-c$. By (2) and $z>0$, all four quantities $U,B,U',B'$ are positive, with $U>1+t-c>1/3$ and $B>ct>1$. From $V(U)=0$, $V(B)=2$, and (2) we obtain

$$
 1/U,\quad c/B\ \in\mathbb Z[c].
$$

Consequently $BB'\le2$, in particular $B'<2$. Under the other embedding of the base field, if the two roots are real, both exceed $c+\sqrt{2+c}$. If they are nonreal, $\sqrt{U'}$ and $\sqrt{B'}$ are the distances of either conjugate root from $-1$ and $c$, respectively. In either case $\sqrt{U'}+\sqrt{B'}\ge1+c$, whence $U'>1$. Now

$$
 0<\operatorname{Tr}_{K/\mathbb Q}(1/U)<3+1=4.
$$

The trace is an even integer and can only be two. A totally positive algebraic integer has norm at least one, so the arithmetic–geometric mean inequality forces both images of $1/U$ to be one, contrary to $U'>1$. Thus $D\ge3$.

First reduce each fraction in each column to coprime terms over $K[z]$. Since the denominator of the actual source is nonzero, so is the reduced denominator. For entries $x=N/B$ and $y=M/C$ from the left and right columns, write $P=NC-MB$ for the difference of the cross products. Every genuine candidate must have both ratios in the indicated interval and satisfy $P(z)=0$.

| Relation | Interval for both ratios | Pairs |
|---|---|---:|
| Different positions with the same $i$ | $(1,\infty)$ | 11,804 |
| $T$ versus $1$ | $(0,\infty)$ | 1,858 |
| $T$ versus $1+U^\pm$ | $(1,\infty)$ | 66,888 |
| $G$ versus $1-G^{-1}$ | $(0,1)$ | 98,596 |
| $T$ versus $1-H$ | $(0,1)$ | 865,828 |

The first four tables contain no identities. The three pairs of identities in the last table were handled by the angle and arm arguments in [05, Sections 4 and 5](05-seven.md). For positivity of fractions we use only sufficient conditions for exclusion. If neither the numerator nor the denominator has a sign change among its coefficients and their leading coefficients have opposite signs, the fraction cannot be positive on the positive half-line. To test for values greater than one, apply this test to $x-1$. For values between zero and one, test both $x$ and $1-x$.

## 2. Indices at the two endpoints

Write $X=z^2-(2-c)$. Every nonzero polynomial has a unique expansion $\sum_i(a_i+b_i z)X^i$. Put

$$
 h_i=\min(V(a_i),1+V(b_i)),\qquad
 E_2(P)=\min_i(h_i+2i,i),\qquad E_4(P)=\min_i(h_i+4i,-i).
$$

Order the pairs lexicographically and give a zero coefficient valuation infinity. We have $V(a+bc)=\min(4v_2(a),2+4v_2(b))$. There is no cancellation within a lowest term, since the valuations of $a_i$ and $b_i z$ have opposite parity. If $P(z)=0$, then at $\alpha=V(X)\in(2,4)$ the minimum of $h_i+\alpha i$ must be attained at least twice. Thus the second coordinates of the two indices $E_2,E_4$ have strictly positive sum. Indeed, we take the smallest minimizing index at the left endpoint and the largest at the right. If they agreed, that index would be the unique minimizer throughout the open interval.

Both $E_2$ and $E_4$ are additive under multiplication. Give $X$ an irrational weight sufficiently close to $2$ from the right or to $4$ from the left. Each factor then has a unique lowest term, and when a product is reduced using $z^2=2-c+X$, the lowest term on the right comes from $2-c$. Comparing the constant and first-order terms in the displacement from the endpoint proves additivity. Likewise, the sum or difference of two expressions with distinct indices has the smaller index. We may therefore use $E(N/B)=E(N)-E(B)$ for fractions.

The program uses this property to compute the two indices for many differences of cross products at once. In a column of fractions choose any reference entry $x_0$ and group the entries by $E(x-x_0)$, assigning entries identical to $x_0$ to the infinity group. For two entries in different groups the index of their difference is already known. Only entries in the same group require recursion. Finally add back the indices of the two denominators to obtain the index of the difference of the cross products. Identities in the infinity groups are checked directly. Expanding each pair separately and computing its indices would give the same result.

| Test passed | Count |
|---|---:|
| All pairs | 1,044,974 |
| Nonidentity with positive sum of the second coordinates | 58,258 |
| Real interval tests for the two columns separately | 37,891 |
| Positive root possible and degree at least three after removing powers of $z,w,\ell$ | 32,296 |
| Duplicates up to multiplication by $K^\times$ removed | 29,131 |

The maximum degree is 17. Powers are removed only by exact division. To normalize a polynomial, multiply it by the conjugate of its leading coefficient, divide out the common factor of all integer coordinates, and choose the sign making the leading coefficient positive. All polynomials $P$ below are normalized in this way.

## 3. Possible degrees of proper factors

Write $n=\deg P$. For each $P$ consider separately the whole polynomial, $D=n$, and a proper factor, $3\le D<n$. For the latter, first apply the following necessary tests to $P$.

1. For each of the two real embeddings of $K$, count sign changes in the region forbidden by (2). Start with the sign of the leading term at $-\infty$ and end at the boundary of the forbidden region. Insert $-c,-1$ for the embedding with $\sigma c>0$ and $-1,0,-\sigma c$ for the embedding with $\sigma c<0$, ignoring zero signs. Let $m$ be the larger count. At least $m$ roots must belong to the cofactor, so $D\le n-m$. The sign at the boundary is determined in a quadratic extension by comparing squares.
2. For odd $D$ the embedding with $\sigma c<0$ gives at least one real root greater than $\sqrt{2+\sqrt2}+\sqrt2>13/4$. For even $D$ the embedding with $\sigma c>0$ already gives the real root $z$, so it must give at least two real roots greater than $\sqrt{2-\sqrt2}-\sqrt2>-2/3$. Translate the polynomial in each case and apply Descartes' rule of signs.
3. For each of $17,23,31,41,47,71,73,79,89,97,103$, take both reductions of $K$ at the split prime, skipping a reduction if the leading coefficient vanishes. In every other reduction $D$ must be a subset sum of the degrees of the irreducible factors of the reduced polynomial, counted with multiplicity. Indeed, after division by the leading coefficient the polynomial is locally integral, and so are its monic factors. Compute successive greatest common divisors with $t^{p^i}-t$. Once all factors of smaller degree have been removed, this extracts the factors of degree $i$. Repeat the greatest common divisor calculation to count multiplicities. If the degree of the final unsplit factor is less than $2i$, include it directly.

This leaves 368 pairs $(P,D)$. Continue as follows. When the current degree equals $D$, proceed to Section 4. Stop immediately if the degree is less than $D$. For degree greater than $D$, try division in turn by the fixed list of 44 polynomials of degree at most seven in the verification program. As soon as a nontrivial factorization is found, recurse on both factors. Every successful division is verified by exact multiplication in $K[z]$. Thus the choice of the short list affects only the amount of work. No assumption that the list exhausts any class of factors is needed.

For the remaining checks use only $p=2^{17}-1=131071$, with $c\mapsto\pm512$. If $Q$ is the monic minimal polynomial, then

$$
 \frac{Q(-c)}{Q(-1)}=N_{K(z)/K}\left(\frac{z+c}{z+1}\right).
$$

By (2), the norm of this quantity down to $\mathbb Q$ has valuation zero at every odd prime. It is positive since the numerator and denominator are positive under every real embedding. Thus this rational number is an integral power of two. In both reductions at the split prime the program checks that the leading and constant coefficients of the current polynomial are units, then lists every monic divisor $f$ of degree $D$ of its reduction. The reduction of $Q$ must be among them, and neither $f(-1)$ nor $f(-\sigma c)$ can vanish for this divisor. Indeed, $Q$ and all its roots are locally integral here, so (2) forces both $w$ and $\ell$ to be units. Thus for some choice of one divisor in each reduction, the product of the two values $f(-\sigma c)/f(-1)$ must lie in

$$
 \{2^j\bmod p:0\le j<17\}.
$$

Grouping the different degrees to be tested for the same polynomial during recursion gives 306 factorizations. None of the 107 degree tests on unsplit polynomials admits such a pairing. Consequently every possible minimal polynomial has reached the branch in which the whole current polynomial is tested.

## 4. The whole polynomial and the final candidates

Apply the following tests only under the hypothesis that $P$ itself is a constant multiple of the minimal polynomial. For $b=-1,-c$, condition (2) gives

$$
 \frac{P(t)}{P(b)}
 =\prod_\beta\left(1+\frac{t-b}{b-\beta}\right)
 \in \mathbb Z[c,1/2][t],
$$

where the product runs over the roots of $P$ over $K$. Indeed, $v(b-\beta)\le0$ at every place above an odd prime, so all the coefficients are integral at these places. The program removes the power of two from the absolute norm of $P(b)$ and checks whether the remaining odd part divides both integer coordinates of every coefficient of $P$ multiplied by $\overline{P(b)}$.

Next check the chosen valuation as in Section 2. Use exact Sturm sequences to exclude repeated roots and roots in the forbidden regions for either real embedding, and determine separately whether there is a root in $0<z<c$ and in $z>c$. Specifically, start with $P,P'$ and take successive negative remainders, allowing multiplication by constants positive under both embeddings of the base field. Reject a polynomial with a nonconstant greatest common divisor. Take differences of the numbers of sign changes at $-\infty,\sqrt{2-\sigma c}-\sigma c,+\infty$, inserting $0,c$ as well for the positive embedding of the base field. At the quadratic radical, determine the sign of $a+b\sqrt{2-\sigma c}$ by comparing squares when the summands have opposite signs. The endpoint $c$ cannot be the root sought, since $D\ge3$. There is no need to isolate individual roots in each interval.

We now test only these whole polynomials. If a counterexample exists, its minimal polynomial must agree up to a constant factor with one of the polynomials submitted for testing on the corresponding interval. We need no claim that all the submitted polynomials are irreducible.

## 5. A lemma on real lengths for the final checks

**Choosing the regular values anew.** Retain the targets, comparison groups, sets $W,Z$, and four positions of [05, Sections 1 and 2](05-seven.md). We now allow a new choice, depending on the parameter, of finite sets of positive numbers $A=I_A\supseteq\{1,2,S/w^2\}$ and $E=I_E\supseteq\{1,2,S\}$. In this section and below let $M=m^2,\ S=1+w^2,\ h=\ell/w,\ d=\ell/m$, and use $V=E\cup M/E$ for a set unrelated to the chosen valuation. Write

$$
 X=hV^2/M,\qquad X_A=W\cup X,\qquad X_E=Z\cup V(h/A)^\pm.
$$

Set operations range over all choices of elements, allowing the same element to be chosen twice. The superscript $\pm$ adjoins reciprocals. For each actual key $(i,k)$ call position $\mathrm S$ *dangerous* if its multiplier lies in $W$, and call any of the other three positions dangerous if its multiplier lies in the corresponding set $X_A$ or $X_E$. A position among the latter three is *regular* if its multiplier already belongs to the corresponding set $A$ or $E$. Let $b$ count the dangerous positions and $r$ the regular positions. We require

$$
 b\le r\quad\text{or}\quad b=r+1\ \text{and the short perpendicular arm is not dangerous}. \tag{3}
$$

Collect all values $k-1$ from the second case in a set $J$, which may be enlarged to a finite set of positive numbers. Put

$$
\begin{gathered}
 N=A\cup J,\qquad U=W/A,\qquad U'=W/(A\setminus\{1\})\cup U^{-1},\\
 H=(X/A\cup Z/E)^\pm,\qquad T=H\cup(W/N)^\pm,\qquad G=\{u,h\}/N.
\end{gathered}
$$

If (3) holds and the following three conditions are satisfied, no real tiling is possible. Section 6.3 relaxes one sum-to-one test only when the two full vertices are of the same type.

$$
\begin{gathered}
 1\notin T,\qquad (1-H)\cap T=(1-G)\cap G^{-1}=\varnothing,\\
 (1+U')\cap T=\varnothing,\qquad
 (1+W)\cap\bigl(H\cup U^{-1}\cup(W/J)^\pm\bigr)=\varnothing.
\end{gathered}\tag{4}
$$

**Proof.** At each double mark give zero credit to the $r$ regular positions among the last three positions, one unit to each dangerous position, and half a unit to each remaining position. In the second case of (3), change the allocation at $\mathrm S$ to zero. All other original edges receive no credit. The rules do not overlap, since $1\notin T$ excludes a dangerous multiplier belonging to its corresponding regular set. Each double mark allocates at most two units. Assign the credit of each position to its unique far endpoint and discard any credit that goes to a nontarget.

Traverse the fan at a target and multiply, over its angles, the label of the outgoing edge divided by that of the incoming edge. Denote the product by $L$. Compare adjacent arms on the common rays within the fan and, at an interior T-junction, compare the two outer arms as well to complete a cycle. If all comparisons give equality, then $L=1$. If just one gives inequality, then $L$ is the label of the outgoing edge of the preceding angle divided by the label of the incoming edge of the following angle at that comparison. The factors for $A,E,D$ are respectively $h/a,m/e,d$ or their reciprocals, with $a,e$ the corresponding multipliers.

At a target with total credit zero, $L\in T$. Use $H$ for a full vertex and $(W/N)^\pm$ for an $ADD$. At a target with half a unit of total credit, the unique position with half a unit is not dangerous, and all other multipliers are regular. Indeed, if a zero-credit $\mathrm S$ occurs, it already accounts for the only multiplier at its $ADD$. If $L=1$ at a target with half a unit, solving for the multiplier at that position would put it in the corresponding dangerous set, a contradiction.

Charge only targets with total credit less than one. Charge half a unit for each unequal comparison, raising this to a full unit if the total credit is zero and there is just one unequal comparison. At each target the charge plus the credit is at least one. The total charge $C$ therefore satisfies

$$
 P\le C+2Q. \tag{5}
$$

**The two directions in a three-term group.**

Contraction preserves the signs of the original terms with just one exception. After a difference contraction the short perpendicular arm takes the sign of the long one. Comparisons across the two sides at a full vertex still involve opposite signs. If an $ADD$ contains a short perpendicular arm, that arm lies along the through axis. The next edge along the axis belongs to a $D$ and does not change sign. This comparison therefore changes from like to opposite signs, while the two comparisons within the fan retain opposite signs. Hence **every charged comparison of like signs lies on the axis of an ordinary $ADD$**, which has no short perpendicular arm. This also holds for reflected fans.

Suppose a group has $r_G$ internal division points other than $BB$ and undergoes $j_G$ difference contractions. It has $r_G+2-j_G$ terms left, at least two. With two terms the labels are equal. With at least four the total charge is at most the number of terms. To bound the group charge by $2(r_G-j_G)$, it remains to show that the charge for three terms is at most two.

If the budget is exceeded, all three comparisons must be charged, at least two with a full unit. The absolute values of the terms are $a,b,a+b$, with the first two of like sign. At each $ADD$ choose the direction entering $A$ along $AB$ and leaving it along $AD$. Thus $L=y/n$, where $y\in W$ and $n$ is the multiplier at $A$. Use the same convention for reflected tiles.

**A full charge at one like-sign and one opposite-sign comparison.** Let $b$ be the absolute value of their common term. Then the ratio $a/b$ at the like-sign comparison lies in $U^\pm$, and the ratio $(a+b)/b$ at the opposite-sign comparison lies in $T$. After the two tests for a difference of one in (4), the only combination of sources left unchecked has both points ordinary $ADD$ targets, both ratios equal to their respective forward products $L$, and the $A$ multiplier at the first point equal to one. Since the two ratios have the common denominator $b$, the shared term must be an incoming edge at both points. If it is the $BA$ edge at the first point, its label is unchanged and its other endpoint is $B$. If it is $DA$ or $DE$, its other end is an outgoing edge of $A$ or an $E$, respectively. None is possible.

**A full charge at both opposite-sign comparisons.** The ratios $a/(a+b),b/(a+b)$ sum to one. The first sum-to-one test in (4) excludes either point being a full vertex. Thus each of the three comparisons occurs at an $ADD$, with the like-sign comparison on the through axis.

At least one edge in the like-sign comparison starts at a $D$. It has not been contracted, and its far endpoint at another $ADD$ can only be an $A$. Thus the edge is $AD$. There the large term shared by the two fully charged comparisons starts at a $D$ and again ends at an $ADD$, so it too is an uncontracted $AD$. The other small term facing the $A$ end of the large term likewise starts at a $D$. Its other end is at the like-sign comparison, so it too can only be $AD$. This argument checks the three endpoints directly and requires no assumption that at most one position of a given double mark receives zero credit.

Both full charges therefore occur at a transition from the $AD$ of $A$ to the $DA$ of $D$. The first $D$ must be entered along $DA$ and left along $DE$, giving a factor $1/d$, while the other $D$ gives $d$ or $1/d$. Both forward products lie in $G$, with the $AD$ of $A$ smaller at one point and larger at the other. Dividing the two small terms by the large one thus gives one number in $G$ and one in $G^{-1}$, contrary to the second sum-to-one test in (4).

The charge in each group is therefore at most $2(r_G-j_G)$. Since $\sum_G r_G=R$ and $\sum_G j_G=Q$, we have $C\le 2R-2Q$, contradicting $P>2R$ from [05](05-seven.md) together with (5). $\square$

## 6. Testing an entire interval at one integer

Let $c=\sqrt2,\ K=\mathbb Q(c)$. The argument below applies only under the hypothesis that $P\in\mathbb Z[c][X]$ is a constant multiple of the minimal polynomial of $z$ over $K$. Write

$$
 t=10007,\qquad P(t)=a+bc,\qquad n\mid \lvert a^2-2b^2\rvert,\quad
 C\equiv-a/b\pmod n.
$$

Take $n>2$ and require that $b$ and the leading coefficient of $P$ be units under this reduction. Then $C^2\equiv2$ and $P_C(t)\equiv0\pmod n$, where $P_C$ denotes the image under $c\mapsto C$. Every polynomial over $\mathbb Z[c]$ that vanishes at $z$ is divisible by $P$ over $K$. Pseudo-division requires multiplication only by a power of the leading coefficient, so every such polynomial vanishes under this reduction. For each fraction used it suffices to verify that its denominator is a unit modulo $n$. Starting from the full absolute norm, the program repeatedly divides out common factors with $4096!\,b$ and with the image of the leading coefficient. On encountering another nonunit denominator it divides out the common factor with that denominator and starts again. Removing small prime factors in advance serves only to speed up the computation. If the modulus is insufficient or any check fails, no exclusion may be inferred. The modulus need not be prime, and no reduction need be matched to a particular real root.

### 6.1. Sources of danger throughout the interval

Put $w=1+z,\ \ell=z+c,\ M=(2-c)z^2,\ g=w^2,\ S=1+g,\ B=S/g$, and

$$
 h=\ell/w,\quad u=M/(w\ell),\quad W=\{u,h,h\ell^2/M\},\quad
 Z=\{\ell(\ell^2/M)^j:-2\le j\le1\}.
$$

Write $a_y=1+1/(g(1+y)),\ e_y=1+1/(1+y),\ p=h e_h/2,\ r=Ma_u/(hS)$. Denote the regular multipliers by $A=I_A,\ E=I_E$. The initial lists are $A=(1,2,B),\ E=(1,2,S)$. For each specified $i,k$, adjoin the multiplier at the position in the right column to the regular values. We say that this key is *covered*.

| $i$ | $k$ | Position |
|---|---|---|
| $0,1$ | $1+y,\ y\in W$ | $\mathrm O$ |
| $0,1$ | $1/(1-u),1/(1-p)$ | $\mathrm E$ |
| $1$ | $1/(1-r)$ | $\mathrm E$ |
| $1$ | $h-1/g$, only for $z>c$ | $\mathrm L$ |

The first row gives $e_y$ in $E$ and $a_y$ in $A$. We have $1<h<c,\ 0<u<1$. From $h^2<2$ we obtain $h(2+h)/(1+h)<2$, that is, $2p<2$. From $M/h=gu$ we obtain $Ma_u/h=gu+u/(1+u)<S$, so $0<r<1$. The condition in the last row follows from

$$
 gh-S=(c-1)w-1=(c-1)(z-c).
$$

**Retaining multiplicities.** Equal residues do not imply equal real values. List the sources as multisets. Let $V=E\sqcup(M/E)$ and write

$$
 X=\{hxy/M:x,y\in V\},\qquad
 X_A=W\sqcup X,\qquad
 X_E= Z\sqcup\{xh/a,xa/h:x\in V,\ a\in A\}.
$$

Use unordered pairs in $X$, allowing an entry to be chosen twice. In $X_A$, remove one occurrence of $h e(M/e)/M=h$ for each $e\in E$, since $W$ already contains $h$. In $X_E$ remove one copy each of $h,M/h,Mh/2,2/h$. Indeed, each of the first two comes from both $(e,a)=(1,1),(2,2)$, and each of the last two from both $(1,2),(2,1)$. Make these deletions only when generating dangerous sources. The sum-to-one test still uses the full $X$.

The first row of the initial table covers every dangerous key at $\mathrm S$. For the other three positions the sources for each $i$ are as follows. Each subtraction removes one occurrence of each indicated entry, never all entries with the same residue.

| $i$ | $\mathrm L$ | $\mathrm E$ | $\mathrm O$ |
|---|---|---|---|
| $0$ | $X_A-\{h,u,p\}$ | $X_E-\{h,u,2p\}$ | $X_E$ |
| $1$ | $X_E-\{h,u,p,r\}$, also removing $h/B$ for $z>c$ | $X_E-\{M/h,Ma_u/h,gh\}$ | $X_A$ |

The reasons for these deletions are as follows.

* The multiplier at $\mathrm L$ is less than one, excluding $h$ and, in the upper interval, $h/B$. The entries $u,p,r$ are already covered wherever listed. In $X_A$ the entry $p$ comes from $e_h,M/2$. In $X_E$ the entries $u,p,r$ come respectively from $(M/S)B/h,\ e_hh/2,\ (M/S)a_u/h$.
* The multiplier at $\mathrm E$ exceeds $1+g^i$. We have already proved $h,u,2p<2$ and $M/h,Ma_u/h<S$. The entry $gh=Sh/B$ is less than $S$ in the lower interval and covered by the last row in the upper interval.

For every remaining source $x$, recover $k$ according to its column by

$$
 k_{\rm L}=1/(1-x),\qquad k_{\rm E}=(x-1)/g^i,\qquad
 k_{\rm O}=1/(g^i(x-1)).
$$

Record the multiplicity of $(i,j,R)$, where $j=k-1$ and $R$ is the position of the source. There is no need to decide whether these values of $k$ actually exceed one.

### 6.2. Adding positions according to multiplicity

At each step take **one** source from a triple $(i,j,R)$ of positive remaining multiplicity and choose a different position $D\in\{\mathrm L,\mathrm E,\mathrm O\}$. With $k=1+j$, adjoin the multiplier at that position to $A$ or $E$, rebuild the multisets of Section 6.1, and subtract one occurrence for each source selected so far. If several sources have the same residue, any one may be chosen, since only its residue is used subsequently.

More precisely, over the reals choose a specific formal source at each step. Activate the new label to cover it only if all earlier labels it uses are active and its $k$ satisfies $k>1$. Otherwise the source cannot give rise to an actual danger, and the added label is only a placeholder for modular computation. Any later source using a placeholder label is itself only a placeholder. The initial table and the fixed deletions in Section 6.1 are justified by specific equalities or inequalities. Adding a label always preserves the old sources. For each new self-pairing $e(M/e)$ only the newly added occurrence is removed. Thus by induction every uncovered actual danger is represented by a remaining source. Even if two unequal sources are congruent, subtracting one cannot inadvertently remove the other. The program must choose at each step from the sources then remaining. A final list with interdependent choices alone would not suffice.

Require that all covered keys $(i,j)$ have distinct residues and that residues be distinct within each of $A,E$. For any $(i,j)$ the remaining sources must point to at most one position, and their $j$ must lie outside the image of $W$. Let $J$ consist of the residues of all remaining $j$. Now check (4), allowing the relaxation in Section 6.3. Since $1\notin T$, no position made regular is dangerous. Thus each actual key has at most one covered dangerous position and at most one further uncovered dangerous position. When the latter occurs, $\mathrm S$ is not dangerous and the residue of $k-1$ is already in $J$. This suffices for (3). The actual set $J$ need contain only the required positive numbers, and the modular test uses a superset of their images. All sum and difference tests exclude coincidences, since equality over the reals implies equality of the corresponding residues.

If the program encounters a conflict in the test for danger at multiple positions or in a sum or difference test, it tries only the values of $j$ involved in the conflict, adding at most three positions. The search order has no bearing on correctness. Success is reported only after every check passes.

### 6.3. Examining the large term only when both vertices are of type $AEE$

Suppose a sum $x+y=1$ occurs with $x\in H,\ y\in T$. Apply the following relaxation only when all sources on both sides belong to $(X/A)^\pm$. The program examines ordered pairs. Combinations in which either side also has a source in $(Z/E)^\pm$, $U^\pm$, or $(W/J)^\pm$ remain subject to the original test.

Both vertices are then of type $AEE$, and the third point is an ordinary $ADD$. There is no short perpendicular arm, so none of the three terms is a difference. An original edge $AB$ or $EB$ with unchanged label ends at a $B$ at its other end and cannot lead to a target. Neither $AEE$ has a $D$, so the shared large term can only be an axial sum. Its endpoint multipliers $\alpha,\beta$ are both different from one and satisfy $1/\alpha+1/\beta=1$. Axial edges of different types have length ratio $w^2$ or $kw^2$, so in that case neither multiplier is two.

The other end of each small term is at the ordinary $ADD$. If a small term is an axial sum, its other end must be an $A$. If the small term at the full vertex is then $AB$, both perpendicular arms end in angles of seven units and must have equal lengths, so the $AB$ multiplier is two. If it is $EB$, its multiplier is at least $1+w^2$. We use only that this multiplier is neither one nor two.

For $a\in A,\ s,t\in V$ put $L=hst/(aM)$. Label $M/e$ as a forward $E$, entered along $EB$, and $e$ as a reverse $E$, left along $EB$. The two $E$ angles may be interchanged freely. The following rules give a superset of the possible ends of the large term, with multiplier one omitted.

* For $L$ the large term is incoming. Each forward $E$ can give $(E,e)$. If there is a forward $E$ or a reverse $E$ with multiplier neither one nor two, we may also have $(A,a)$, since the small term preceding entry along $AB$ must be $ED$ or an admissible $EB$.
* For $1/L$ the large term is outgoing in the forward traversal. Each reverse $E$ can give $(E,e)$ provided that the other $E$ is also reverse, or $a=2$, or the other $E$ is forward with multiplier neither one nor two. Indeed, the small term is then the incoming arm of the next angle.

Enumerate these ends and test only the necessary conditions on the large term given above. Distinct residues within each regular list ensure that one and two are identified correctly. Sources of the same ratio may coincide, and all are retained.

## 7. Results

The counts below are grouped by the number of added positions. For every successful branch all conditions were checked again starting from the initial table.

| Parameter range | None added | One added | Two added | Three added | Total |
|---|---:|---:|---:|---:|---:|
| $z>c$ | 1 | 16 | 5 | 2 | 24 |
| $0<z<c$ | 2 | 8 | 1 | 0 | 11 |

Five cases in the upper interval used the test in Section 6.3 for full vertices of the same type. None in the lower interval did. All 35 cases yielded a contradiction at $10007$. For any actual counterexample, Section 3 would have retained its minimal polynomial if it occurred as a proper factor, and Section 4 would have retained its actual interval. Sections 5 and 6 exclude all real tilings in that interval for the candidate polynomial. This rules out $\Delta<1$ in the seven case. $\square$

The [main program](../../Code/Dyadic-Areas/seven.py) calls, in order, the routines for the [five-position tables](../../Code/Dyadic-Areas/seven_tables.py), [quadratic field and real-root arithmetic](../../Code/Dyadic-Areas/seven_real.py), [finite-field arithmetic](../../Code/Dyadic-Areas/seven_mod.py), and [final checks](../../Code/Dyadic-Areas/seven_check.py). Coefficient pairs are recorded in ascending order of degree.
