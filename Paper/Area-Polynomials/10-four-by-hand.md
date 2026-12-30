# 10. Four targets without a finite-ring computation

[Area polynomials](README.md) · [Previous. Uniform degrees](09-uniform.md) · [Verification guide](../../Code/Area-Polynomials/README.md)

We prove by hand that every $C_m$ in (4) of [Chapter 9](09-uniform.md) is nonzero when $N=4$. The four-target geometry also avoids the five-label contact table, so this gives a calculation-free route in the sense that no program is required.

Work in characteristic two with $S=0$, or equivalently with $X_4=X_1+X_2+X_3$. Set

$$
 P=\prod_{i<j}(1+X_iX_jT),\qquad
 R=\prod_{i\ne j}(1+X_i(X_i+X_j)T).
$$

In a split into pairs, if one pair has an odd difference of line indices, the other is perpendicular or collinear. These contribute multiplicities one and two respectively for the first pair. In a three-against-one split with an odd difference, one of the three terms, say $i$, is of parity opposite the other two. The other two are collinear or perpendicular, each giving multiplicity two since the three-label graph is connected. If $j$ is the singleton then $a_E=X_i(X_i+X_j)$ by $S=0$. Thus

$$
 D_4=P^3R^4 .
$$

Write $e_j$ for the elementary symmetric functions in the four variables. Use the abbreviations

$$
 A=e_2T,\qquad B=e_3^2T^3,\qquad C=e_4T^2 .
$$

Pairing the six factors of $P$ by complementary indices gives three factors $1+(X_iX_j+X_kX_l)T+C$. The three middle coefficients have sum $e_2$, pairwise product sum $e_1e_3=0$, and product $e_3^2$ by expansion using $e_1=0$. Hence

$$
 P=(1+A+C)(1+C^2)+B .
$$

Let $(PR)^{-1}=\sum_{m\ge0}g_mT^m$, $g_{-1}=0$. Then $D_4^{-1}=P(\sum g_mT^m)^4$. The coefficients with indices $4m,4m+1,4m+2,4m+3$ respectively are

$$
 W_m,\qquad e_2W_m,\qquad e_4W_m,\qquad e_3^2g_m^4,\qquad
 W_m=g_m^4+e_4^2g_{m-1}^4.
$$

Since $e_4=X_1X_2X_3(X_1+X_2+X_3)$ is not a square in the fraction field, $g_m\ne0$ forces $W_m\ne0$. It suffices to prove $g_m\ne0$ for every $m$.

## 10.1. Two specializations

First set $X_4=0$. Then $C=0$, $P=1+A+B$. For $i,j\le3$, $i\ne j$, the factor $X_i(X_i+X_j)$ equals $X_i$ times the third variable. These six factors give $P^2$. The remaining nonconstant factors are $1+X_i^2T$, $i\le3$, giving $1+A^2+B$. Thus $R=P^2(1+A^2+B)$. In the formal variables $A,B$, modulo $B^4$,

$$
 \frac1{PR}\equiv
 \frac{(1+A)^4(1+A+B)(1+A^2+B)^3}{1+A^{16}}. \tag{1}
$$

Indeed, multiply the two denominators $(1+A+B)^3$ and $1+A^2+B$ up to fourth powers and then take a common denominator $(1+A)^{16}$. Coefficients in $A,B$ give valid tests because $e_2,e_3^2$ after specialization are algebraically independent. With $X_3=X_1+X_2$, the leading monomials of $e_2^a e_3^{2b}$ in lexicographic order are $X_1^{2a+4b}X_2^{2b}$, all distinct.

Second put $(X_1,X_2,X_3,X_4)=(x,x,y,y)$. Here $B=0$, $e_2=(x+y)^2$, $e_4=(xy)^2$. These last two are algebraically independent by the same leading-monomial test. Of the twelve ordered pairs four give zero parameters, and each of the two remaining parameters occurs four times. Hence

$$
 R=(1+x(x+y)T)^4(1+y(x+y)T)^4=1+A^4+A^4C^2 .
$$

Using $P=(1+A+C)(1+C^2)$ and expanding through $C^2$ gives

$$
 [C^2]\frac1{PR}
 =\frac{(1+A)^9+(1+A)^{11}+A^4(1+A)^7}{1+A^{16}} . \tag{2}
$$

For example, with $u=1+A$ the terms before taking a common denominator are $u^{-7},u^{-5},A^4u^{-9}$.

## 10.2. The sixteen residue classes

Give $A,B,C$ weights $1,3,2$. Expand the numerators of (1) and (2) modulo two. Since both denominators are $1+A^{16}$, the following monomials have coefficient one in the indicated specializations of $g_mT^m$.

| $m\bmod16$ | Detected monomial | Equation |
|---|---|---|
| $0,1,2,3,8,9,10,11$ | $A^m$ | (1) |
| $4,5,12,13$ | $A^{m-3}B$ | (1) |
| $7,14$ | $A^{m-6}B^2$ | (1) |
| $15$ | $A^{m-9}B^3$ | (1) |
| $6$ | $A^{m-4}C^2$ | (2) |

For instance the $B^0$ part of the first numerator is $(1+A)^{11}$, and the pure $A^2$ coefficient of the second numerator is one. Neither numerator reaches $A$-degree sixteen. This covers every $m$, proving the required nonvanishing and the four-target formula.

**Result reference.** [D240316](../../Results/Topics/G0114.md#d240316).
