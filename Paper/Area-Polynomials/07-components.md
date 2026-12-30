# 7. Equations for the area components

[Area polynomials](README.md) · [Previous. Two axes](06-two-axes.md) · [Next. Realizing open sets](08-realization.md)

Let $X_i=s_i^2$ denote **unnormalized** target areas and $S=\sum X_i$. In this chapter we count equations for the necessary conditions proved in Chapters 4–6. In Chapter 8 we show that every equation retained here is necessary for an exact description of the algebraic closure.

## 7.1. Squaring the coordinates

For a partition into two nonempty groups $I,J$, with $1\in I$, take $u_i=\omega^{a_i}$, $\omega=\exp(\pi i/4)$. Consider the polynomial

$$
 q(s)=\left|\sum_{i\in I}u_i s_i\right|^2
       -\left|\sum_{j\in J}u_j s_j\right|^2 .
$$

Expand on real variables **before** complexifying. The positive group's diagonal coefficients are one, its cross coefficients $2\operatorname{Re}(u_i\bar u_j)$, and the other block has their negatives. A witness with an empty group can be converted to one with a singleton by moving a term across. In case a single zero sum of eighth roots occurs, splitting the exponents by parity first gives $E_4$.

Each Gram block has rank one if all its directions are collinear and two otherwise. When both have rank one, $q$ is the difference of two squares of signed sums. Both linear factors have the same image under $\pi(s)=(s_1^2,\ldots,s_N^2)$ as $L=\sum s_i$. Otherwise the rank is at least three and $q$ is absolutely irreducible. A product of two linear forms has symmetric matrix of rank at most two.

Let $\mathcal O(q)$ be the set of distinct forms obtained from $q$ by changing coordinate signs. Define

$$
 \begin{aligned}
 F_q(s_1^2,\ldots,s_N^2)&=\prod_{p\in\mathcal O(q)}p(s),\\
 F_L(s_1^2,\ldots,s_N^2)&=\prod_{\delta_2,\ldots,\delta_N=\pm1}
       (s_1+\delta_2s_2+\cdots+\delta_Ns_N).
 \end{aligned} \tag{1}
$$

Use $F_q$ only for the irreducible quadratics. Both products are invariant under every sign change, including that of $s_1$ in the second product since the number of factors is even. They are therefore polynomials in $X$. For any complex $X$, choose square roots $s_i$. Vanishing of the product means that some choice of signs gives a zero of the original form. Thus each product cuts out exactly the image of its hypersurface. On positive real areas every square root is real and the signs are absorbed in the phases.

Each $F$ is absolutely irreducible. A proper factor in the area variables would pull back to a nonempty proper subset of the distinct irreducible factors in (1), up to constants. This subset would be invariant under coordinate sign changes, which act transitively on the associate classes.

Make a graph joining two labels when their cross coefficient in $q$ is nonzero, and count its components $c$ including isolated vertices. Preserving $q$ means using one common sign on each connected component. Hence

$$
 \deg_X F_q=|\mathcal O(q)|=2^{N-c},\qquad \deg_X F_L=2^{N-2}. \tag{2}
$$

Within one group the graph is connected unless precisely two perpendicular lines occur, in which case there are two components. Indeed, directions from separate components must be perpendicular and every further direction must be on one of these two lines.

The coefficients of $q$ belong to $\mathbb Z[\sqrt2]$. Conjugating $\sqrt2$ to $-\sqrt2$ changes exactly the cross terms whose exponents differ by an odd number. This is the sign change $s_i\mapsto(-1)^{a_i}s_i$, so it permutes the factors in (1). The product is integral, with each pure-power coefficient $\pm1$ and that of $X_1^{\deg F}$ equal to one. Modulo the ideal $(\sqrt2)$ the cross terms disappear and the diagonal signs agree. Since $(\sqrt2)\cap\mathbb Z=2\mathbb Z$, and since the analogous linear product reduces by squaring in characteristic two, we obtain

$$
 F(X)\equiv S^{\deg F}\pmod2. \tag{3}
$$

## 7.2. Exactly which equations coincide?

For two quadratic products to be associates, their pullbacks must share an associate pair of factors. The diagonal fixes the partition up to exchanging the groups, and the convention $1\in I$ fixes the overall sign. In each block the Gram matrices must then agree after the indicated coordinate sign changes. Equal Gram matrices give an isometry of the spans carrying each labeled vector to its mate, which extends to an orthogonal map of the plane. Since this sends an eighth root to an eighth root it is multiplication by an eighth root, possibly after complex conjugation.

Thus the equivalence rule is exact. In **each group independently**, reduce all exponents modulo four, translate all by the same amount, and optionally negate all. This is the action of the symmetries of a square on the four unoriented lines. Labels cannot be permuted. The linear product is distinct from all the quadratic products by factorization after pullback.

For $N=4$ discard the three partitions $ij\mid k\ell$ with an odd difference of exponents on each side. For example with $B=X_i+X_j-X_k-X_\ell$, $A=X_iX_j$, $C=X_kX_\ell$, their equations are

$$
 B^4-4B^2(A+C)+4(A-C)^2=0.
$$

These come from multiplying the four signs in $B+\sqrt2(\pm\sqrt A\pm\sqrt C)$. [Section 6.3](06-two-axes.md) shows why the remaining equations still cover all real tilings, even at exceptional intersections. For $N=5$ keep every type. For $N=3$ [§3.2](03-examples.md) leaves the linear product and the three Pythagorean relations $S-2X_i=0$. Thus one discards the three singleton-versus-odd-pair types there.

## 7.3. Counting with the labels fixed

For $j$ labels in one nonempty group the number of unoriented types is

$$
 n_j=\frac{4^j+2\cdot2^j}{8}.
$$

Indeed the identity fixes all assignments, two reflections each fix $2^j$, and the other symmetries fix none. Of these, $p_j=2^{j-1}-1$ use precisely two perpendicular lines, by unordered nonempty bipartition. Give this latter class weight $y$ and put $A_j(y)=n_j-p_j+yp_j$. For $N=2,3,4,5$, put $e=1$ if $N=3,4$ and zero otherwise. Then

$$
 R_N(y)=1+\frac12\sum_{j=1}^{N-1}\binom Nj
           (A_j(y)A_{N-j}(y)-1)-3e.
$$

The subtraction inside the sum removes the two collinear groups, replaced by the single $F_L$ at the start. The last term removes precisely the small exceptions. By (2) the coefficient of $y^\ell$ counts degree $2^{N-2-\ell}$, so the total degree is $2^{N-2}R_N(1/2)$. In particular the entries below can be checked by hand using $A_1=1,A_2=2+y,A_3=7+3y,A_4=29+7y$.

| $N$ | Linear | Quadratic | Quartic | Octic | Number of factors | Sum of degrees $h$ |
|---|---:|---:|---:|---:|---:|---:|
| 2 | 1 | 0 | 0 | 0 | 1 | 1 |
| 3 | 3 | 1 | 0 | 0 | 4 | 5 |
| 4 | 3 | 24 | 31 | 0 | 58 | 175 |
| 5 | 0 | 30 | 165 | 271 | 466 | 2888 |

For comparison the entire four-entry $E_8$ set would have 61 factors of total degree 187. The extra twelve degrees are exactly the three discarded quartics. The [coefficient program](../../Code/Area-Polynomials/coefficients.py) also counts the two larger rows by enumerating representatives.

Let $\mathcal H(X)$ be the product of the retained factors, one of each. Equations (1) and the equivalence rule specify this polynomial without expanding its coefficients. It is homogeneous of degree $h$ and $\mathcal H\equiv S^h\bmod 2$. The polynomial

$$
 \frac{S^h-\mathcal H(X)}{2}
$$

has integer coefficients and takes the value $1/2$ on all normalized lists by coverage. The two remaining questions are whether a smaller polynomial can work and what to use for $2^{-k}$.

**Result references.** [T130288–T130291](../../Results/Topics/G0022.md#t130288), [D130205–D130206](../../Results/Topics/G0022.md#d130205), [T130322–T130323](../../Results/Topics/G0022.md#t130322).
