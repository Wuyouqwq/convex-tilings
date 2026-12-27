# 4. Triangles and two separated comparisons

[Contents](README.md) · [Previous — Angular reduction](02-angles.md) · [Next — Eight directions](04-eight-directions.md)

This part proves strictness for the five exceptional triangular lists of Part 3 when $N\ge5$. Write the angles as $x_j\pi/M$, $x_1\le x_2\le x_3$, put $s_j=\sin(j\pi/M)$, and normalize the lengths and area to

$$
\lambda=(a,b,1)=(s_{x_1},s_{x_2},s_{x_3})/s_{x_3},\qquad S=ab s_{x_3}/2.
$$

Suppose $1\le s_i^{\rm tile}\le t\le\sqrt{R_N}$ where $R_N=1+4/(N-1)^2$. The frame area is at most $F_N=NSR_N$. Axis distance means the shorter distance modulo $M$.

## 4.1. Three independent rows

In the notation of Part 2 the prototile axes are $(0,-x_3,x_2)$. Choose three independent comparison rows on different axes with lengths $X_1,X_2,X_3$. Multiply the columns by $a,b,1$ and divide each row by its length. The resulting rows are differences of nonnegative rows with sums in $[1/t,1]$. Every two-column projection lies in the hexagon with vertices $\pm e_1,\pm e_2,\pm(e_1-e_2)$, so each two-row minor has absolute value at most one. Replacing the first column by the sum of all columns and expanding gives

$$
ab\le 3(1-1/t)X_1X_2X_3
$$

since the initial determinant is a nonzero integer. For any three distinct axes the product of the three angle sines is at least $s_1^2s_2$. Applying Part 2, (4) to the three pairs and using $1-1/t\le2/(N-1)^2$ gives

$$
1\le\frac{9N^3R_N^3}{2(N-1)^4}
       \frac{s_{x_1}s_{x_2}s_{x_3}}{s_1^2s_2}. \tag{1}
$$

The right side decreases with $N$. In the order $112,125,134,259,457$, at $N=11,21,21,191,191$ respectively it is below $0.68,0.65,0.92,0.52,0.96$. We treat the remaining ranges by two independent length estimates.

## 4.2. Finding distant discrepancies

Write $w_i$ for the total row on axis $i$, and $v$ for one comparison row. For a weight $p$ with exactly two odd entries, let $r$ be the largest power of two dividing the distance of their corresponding axes. Modulo $2r$, each triangle contributes once to each residue in a pair $h,h+r$. Some pair occurs an odd number of times. In both residues there is an axis with $p\cdot w_i$ odd, so there are two actual comparisons with $p\cdot v$ odd at distance at least $r$.

For the following lists there is also a nonzero total row modulo two at distance at least $r$ from *any* prescribed axis.

| $x$ | $r$ | Octal digits $J_0,\ldots,J_{M-1}$ |
|---|---:|---|
| 125 | 2 | 00037573 |
| 134 | 2 | 00003333 |
| 259 | 3 | 0000002377117732 |
| 457 | 4 | 0000000013377331 |

Read each digit in bits of weights $1,2,4$. Direct substitution gives, for all $c$ and $\epsilon=\pm1$,

$$
J_{c,1}+J_{c-\epsilon x_3,2}+J_{c+\epsilon x_2,3}\equiv1\pmod2.
$$

For positive sign the integer sum is one except for three at $c=3,4$ in the first row and $c=7,8$ in the third. Reflection symmetry of the cyclic strings covers the other sign. Hence $\sum_i J_i\cdot w_i=1$ modulo two, also after each cyclic shift. Shift the initial run of at least $2r-1$ zeros to cover the prescribed axis and the $r-1$ positions on either side.

## 4.3. An interval table

For positive integral weights put

$$
A_p=\max_j p_j/\lambda_j,\qquad B_p=\min_j p_j/\lambda_j,\qquad
E_p=A_p-B_p/\sqrt{R_N}.
$$

On either side of a length $X$ the sum with weights $p$ lies in $[B_p X/\sqrt{R_N},A_p X]$. Thus odd $p\cdot v$ forces $X E_p\ge1$. In the following table $p$ is the first listed weight. With one weight use the first separation rule above. With three they form a binary basis. First find an odd $p$ discrepancy by Part 2, then a distant nonzero row by the digit table, detected by some listed $q$. The product inequality forces

$$
1\le C(N)=\frac{F_N E_p}{s_r}\max_{q\in\mathcal P} E_q. \tag{2}
$$

| $x$ | Odd $N$ | $r$ | $\mathcal P$ | Upper bounds at endpoints |
|---|---|---:|---|---|
| 112 | 5–9 | 2 | $(3,3,4)$ | 0.70, 0.32 |
| 125 | 5–7 | 2 | $(1,2,3)$ | 0.92, 0.82 |
| 125 | 9–19 | 2 | $(7,13,17),(2,4,5),(1,2,3)$ | 0.79, 0.49 |
| 134 | 7–11 | 4 | $(3,7,8)$ | 0.91, 0.66 |
| 134 | 13–19 | 1 | $(5,12,13)$ | 0.40, 0.22 |
| 259 | 9–23 | 3 | $(5,11,13),(2,4,5),(1,2,2)$ | 0.99, 0.93 |
| 259 | 25–189 | 3 | $(23,50,59),(5,11,13),(7,15,18)$ | 0.70, 0.96 |
| 457 | 11–45 | 4 | $(5,6,7),(18,21,25),(6,7,8)$ | 0.96, 0.95 |
| 457 | 47–189 | 4 | $(57,67,79),(62,73,86),(23,27,32)$ | 0.53, 0.81 |

Endpoint bounds suffice. With $z=4/(N-1)^2$, each $NR_NE_p E_q$ is a nonnegative linear combination of $Nf(z)$ for

$$
f(z)=1+z,\quad 1+z-\sqrt{1+z},\quad 2+z-2\sqrt{1+z}.
$$

These are increasing convex functions of $z$, and $2z'+Nz''=8(N+2)/(N-1)^4>0$. Differentiation proves convexity in $N$, preserved by the maximum. For reproducible rational bounds, the floors of $10^8\sin(j\pi/16)$ for $j=1,\ldots,8$, obtained by half-angle formulas, are

$$
19509032,\ 38268343,\ 55557023,\ 70710678,\ 83146961,\ 92387953,\ 98078528,\ 100000000.
$$

Use the floors and their successors for lower and upper bounds, retaining the exact last value. For $\lambda_j$ use the ratio of opposite endpoints. In $E_q$ use lower lengths for the maximum and upper lengths for the minimum, with $\lfloor 10^8/\sqrt{R_N}\rfloor/10^8$ multiplying the latter. Use an upper bound for $F_N$ and a lower one for $s_r$. This gives the displayed contradictions to (2).

## 4.4. The small cases

For $N=5$ and $M=16$ only $3\pi$ of true angles remain outside the frame corners. At most one full turn without a straight-through edge is possible. A row with an odd entry must come from such a point. For $259$, among the nonnegative solutions $2i+5j+9k=32$ only $(1,6,0)$ gives $-2i+3j-k>0$. Such a row must occur by full rank and the positive mean. It needs six tiles. For $457$, solving $4i+5j+7k=32$ shows that $k>2$ requires $(1,0,4)$ while $j>2$ requires $(0,5,1)$ or $(3,4,0)$. Both strict inequalities are needed on some rows. This needs two full turns.

In each remaining case compare the unscaled length sums on the two sides. Their ratio is at most $\sqrt{R_N}$ and together they use at most $N$ edges.

* For $134$, $N=5$, sums below $1.57$ are $a,2a,b,1,3a,a+b,a+1,4a$. The possible unequal pairs by ratio are $(b,1),(a+b,a+1),(a+1,4a)$, the last needing six edges. A nonzero comparison has length at least one and a comparison odd in the first column has length at least $1.57$. The digit table gives $F_N\ge1.57s_2>1.11$, whereas $F_N<1.105$.
* For $259$, $N=7$, sums below $1.76$ are $a,2a,b,1,3a,a+b,a+1,4a,2a+b,2b$. The possible unequal pairs are $(4a,2a+b),(2a+b,2b)$. The two lower bounds become $1.56,1.76$, giving $F_N\ge1.56\cdot1.76s_3>1.52$ whereas $F_N<1.262$.
* For $457$, $N=7,9$, sums below $1.55$ are $a,b,1,2a$ and no unequal pair qualifies. Weights $(1,1,1)$ and $(5,6,7)$ respectively give lengths at least $2.28,2.86$. The distant comparison has length at least $1.55$. The products with $s_4$ exceed $2.49,3.13$, whereas $F_N<2.332,2.867$ respectively.

For three triangles the total true angle outside the corners is $\pi$, so there is just one extra true vertex position. A triangle with all vertices at frame corners has half the area. Otherwise every tile uses the extra position, which cannot be an interior T-junction since the through tile has no true vertex there. The opposite wall is undivided and its incident triangle has its apex on the first wall. Again one tile has half the area. Thus $R\ge2$. [Part 8](07-equality.md) analyzes equality.
