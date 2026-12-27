# A uniform polynomial relation over the integers and the optimal degree

[Main theorem](00-theorem.md)

Fix $N\ge 2$. Let $\mathcal P_N$ be the set of all ordered lists of area fractions arising from tilings of a nonrectangular parallelogram by $N$ mutually similar convex tiles whose prototile is not a parallelogram. For $n\ge 1$, let $U_N(n)$ be the least total degree of a polynomial $P$ with integer coefficients such that

$$
P(p)=2^{-n}\qquad (p\in\mathcal P_N).
$$

Set $U_N(n)=\infty$ if no such polynomial exists. The polynomial may depend only on $N$ and $n$.

**Theorem.** The following four statements are equivalent. By the main theorem, all four hold.

1. For every list $p$ and every additive valuation above $2$ on its field of area fractions, normalized by $\nu(2)=1$, we have $\Delta=-\min_i\nu(p_i)\ge 1$.
2. There is a single relation valid for every list,

   $$
   H(2;p)=0,\qquad H(Y;X)=1+\sum_{j=1}^e H_j(X)Y^j,
   $$

   where each $H_j$ is a homogeneous polynomial of degree $j$ with integer coefficients.
3. For every $n$ we have $n\le U_N(n)\le n+O_N(1)$.
4. For each list $p$ separately, one can obtain $2^{-n}$ as the value at $p$ of a polynomial with integer coefficients of total degree at most $n+O_p(1)$. It suffices to require this for all sufficiently large $n$.

## 1. An ideal at the origin

Fix $p$ and put

$$
B=\mathbb Z[2p_1,\ldots,2p_N],\qquad
I=(2p_1,\ldots,2p_N)B.
$$

For this list, statement 1 is equivalent to $I=B$. Indeed, if $I$ is proper, take a maximal ideal $\mathfrak m$ containing it. By the local ring lemma in the proof of the [main theorem](00-theorem.md), there is a valuation ring dominating $B_{\mathfrak m}$. Each $2p_i$ has positive valuation, and so does $2=\sum_i 2p_i$. Taking the value of $2$ as the unit gives $\nu(p_i)>-1$ for every $i$, a contradiction to statement 1. Conversely, if such a valuation exists, all elements of $B$ have nonnegative valuation and all elements of $I$ have strictly positive valuation. Hence $1\notin I$.

Expanding an expression for $1\in I$ and grouping terms by total degree gives the relation in statement 2 for this particular list. This also explains the constant term $1$. The criterion asks whether the area fractions, all multiplied by $2$, generate the unit ideal in $B$.

## 2. A single relation for all lists

Fix the number of sides of the prototile. Use as variables the vertices of the prototile and of the frame, the matrices and translation vectors of the similarities, and the area fractions. Determinant inequalities express convexity and the prescribed cyclic orientation. The two columns of each similarity matrix must be nonzero, orthogonal and of equal length. All tile vertices must lie in the frame. Require each pair of tiles to be weakly separated by a line, introducing its coefficients as additional variables. Require also that the area of each tile equal its area fraction times the area of the frame, and that the fractions sum to one. These conditions already imply coverage. If a finite union of closed tiles missed a point of the frame, it would miss a subset of positive area in the frame. Polynomial conditions also suffice to exclude rectangular frames and parallelogram prototiles. The opening argument of the [angle reduction](01-angle-reduction.md) bounds the number of sides by five, independently of any valuation. Thus the realization data form a finite union of semialgebraic sets.

Partition these data into finitely many connected real-analytic semialgebraic manifolds. On each piece choose a point outside the zero sets of all polynomials in the area fractions with rational coefficients that do not vanish identically on that piece. Such a choice is possible because each of these zero sets is relatively closed with empty interior, there are only countably many polynomials, and the manifold is a Baire space. Section 1 gives a relation with integer coefficients at the chosen point. By the choice of the point, the relation holds throughout the piece. Multiplying the relations for all the pieces preserves the constant term $1$ and the equality between the degree of homogeneity in $X$ and the exponent of $Y$ in each term. This proves statement 2. If a symmetric polynomial is desired, one can also take the product of the relations obtained by permuting the variables in all possible ways, with no division by $N!$.

## 3. A recurrence and a family attaining the bound

Put $C_j(X)=[Y^j]H(Y;X)^{-1}$. Since the constant term of $H$ in $Y$ is $1$, each $C_j$ is again homogeneous of degree $j$ with integer coefficients. Take

$$
P_n(X)=\frac{1-H(2;X)\sum_{j=0}^{n-1}2^j C_j(X)}{2^n}.
$$

Before the substitution $Y=2$, the numerator $1-H(Y;X)\sum_{j=0}^{n-1}Y^j C_j(X)$ is divisible by $Y^n$ in the polynomial ring. Thus $P_n$ has integer coefficients. Its degree is at most $n+e-1$, and its value on every list is exactly $2^{-n}$.

The same nonrectangular frame gives the lower bound for every $N$. Take the parallelogram with vertices $(0,0),(1,0),(0,2),(-1,2)$ and bisect it along its vertical diagonal. Leave one half intact. In the other half, repeatedly choose one of the right triangles and draw the altitude to its hypotenuse. Each step adds one tile. The two new triangles are similar to their parent and have areas in the ratio $1:4$. Thus for every $N\ge 2$ there is a rational list with one entry equal to $1/2$ and all remaining entries of the form $4^a/(2\cdot 5^b)$. Its minimum $2$-adic valuation is exactly $-1$. The value on this list of any polynomial with integer coefficients of total degree less than $n$ must have valuation strictly greater than $-n$. This proves sharpness both of the constant $1$ in the valuation bound and of the coefficient of $n$ in the degree bound.

## 4. The converse for individual lists

Statement 3 immediately implies statement 4. To deduce statement 1 from statement 4, fix a list and a valuation, choose $j$ minimizing $\nu(p_j)$, and put

$$
A=\mathbb Z[p_i/p_j:1\le i\le N],\qquad
s=\sum_i p_i/p_j=1/p_j,\qquad x=s/2.
$$

The valuation is nonnegative on $A$. Suppose that $P_n(p)=2^{-n}$ and $\deg P_n\le n+C$ for $n\ge n_0$, where we may take $C$ to be a nonnegative integer. Then

$$
s^C x^n=s^{n+C}P_n(p)\in A.
$$

Consequently $A[x]$ is a submodule of the finitely generated $A$-module

$$
s^{-C}A+\sum_{0\le l<n_0}Ax^l.
$$

Since $A$ is Noetherian, $A[x]$ is finite as an $A$-module. Thus $x$ is integral over $A$, and $\Delta-1=\nu(x)\ge 0$.

This argument avoids taking limits in an arbitrary ordered value group. The additive constant in the uniform bound may depend on $N$. Even for fixed $N\ge 3$, the equality $U_N(n)=n$ cannot hold for all $n$. The list constructed above has unequal entries. If a polynomial of degree at most one with integer coefficients takes a constant value on all permutations of that list, interchanging two unequal entries in any two positions shows that all its linear coefficients are equal. Since the entries sum to one, the constant value must be an integer. Hence $U_N(1)>1$.
