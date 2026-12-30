# Two square tilings from six chains

[Fivefold and ninefold closure](Five-and-Nine.md) · [Lower bound](Five-Nine-Lower-Bound.md) · [Exact calculations](../../Code/Five-and-Nine/README.md)

The first construction uses three elementary vectors and gives the minimum of six oblique directions. The second loses some symmetry to reduce the number of pieces. We write $u(\theta)=\exp(i\theta)$, and apply $T_m$ to a list of steps term by term, including $T_m(0)=0$.

![Two square tilings with thirteen and twenty-one pieces, followed by the ninefold image of the latter.](Five-Nine-Squares.svg)

## 1. A common assembly rule

Read subscripts modulo six. Choose $w_j,v_j,b_j$ with $b_{j+3}=-b_j$ and put

$$
 K_j=(w_j,-v_{j-2},b_j,v_j,-w_{j+1}),\qquad D_j=\sum K_j .
 \tag{1}
$$

Delete zero steps. Require that each chain's displacement be the same for $m=1,5,9$. The six displacements sum to zero by cancellation. Starting at $P_0$, put $P_{j+1}=P_j+D_j$. For each $j$ walk from $P_j$ to $P_{j+1}$ in two axis-parallel steps making a left turn, then return along $K_j$ in reverse. These six outer faces close at all three multipliers because the frame directions stay fixed. In both examples two rectangles complete the corners of a square.

Subtracting the outer faces from the square leaves the six chains in cyclic order. Cancel the final and initial steps $-w_{j+1},w_{j+1}$ of consecutive chains. The resulting words are $(-v_{j-2},b_j,v_j)$.

If two consecutive steps $a,c$ have positive determinant, removing the parallelogram with steps $(a,c,-a,-c)$ replaces $a,c$ by $c,a$ in the remaining walk. Apply two rounds of swaps.

1. Exchange $v_j,-v_{j-1}$ at the junctions. Starting at $b_j$ the word now reads $(b_j,-v_{j-1},v_j)$.
2. Exchange $v_j,b_{j+1}$. After every $b_j$ the steps $v_{j-1},-v_{j-1}$ cancel.

If a step in a swap is zero, omit that swap and its parallelogram. What remains is a centrally symmetric hexagon with steps $b_0,\ldots,b_5$, strictly convex whenever the first three directions increase strictly within a half-turn. All the interior pieces close at every odd multiplier.

For explicit coordinates let $Q_j=P_j+w_j$. The two swaps above start respectively at

$$
 Q_{j+1}-v_j,\qquad Q_{j+1}-v_j-v_{j-1}.
$$

The hexagon starts at $Q_0-v_4-v_5$.

**Why this is a tiling.** In each application check that the outer faces turn strictly left once with each turn less than a half-turn, the swaps have positive determinants, the hexagon has the stated order, and the axis-parallel steps with the corner rectangles give exactly the frame. A closed walk whose edge directions increase through one turn with all gaps below a half-turn bounds a strictly convex polygon. For example, taking determinants against one edge in cyclic order gives positive then negative contributions summing to zero, so the polygon stays in that edge's supporting half-plane.

The oriented boundaries of these convex faces add to the square boundary. At any point off the edges the winding number is therefore one inside the square and zero outside, and is the sum of the indicators of the polygon interiors. Taking closures gives the tiling. Each interior edge has been paired as a whole with an opposite edge. Both sides of its relative interior are already occupied, so there can be no T-junction.

## 2. Twenty-one pieces which survive ninefold redirection

Set

$$
 \rho=1-\cos12^\circ,\qquad L=1+\cos12^\circ,\qquad
 \zeta=u(30^\circ)
$$

and define a sequence indexed by all integers by

$$
 a_0=u(3^\circ),\quad a_1=\rho u(45^\circ),\quad
 a_2=u(87^\circ),\qquad a_{j+3}=ia_j .
$$

For $m=1,5,9$ consider

$$
 T_m(a_0)+\zeta^{-1}T_m(a_1)+\zeta^{-2}T_m(a_2).
$$

The three lengths are $1,\rho,1$. Their directions are as follows.

| $m$ | First | Second | Third |
|---:|---|---|---|
| 1 | $3^\circ$ | $15^\circ$ | $27^\circ$ |
| 5 | $15^\circ$ | $195^\circ$ | $15^\circ$ |
| 9 | $27^\circ$ | $15^\circ$ | $3^\circ$ |

Thus all three sums are $Lu(15^\circ)$, since $2\cos12^\circ+\rho=2-\rho=L$. Increasing all three subscripts by one multiplies the sum by $\zeta$, because $T_m(a_{j+3})=iT_m(a_j)$ and $\zeta^3=i$.

To implement these auxiliary rotations using actual steps, take

$$
 w_j=\tfrac12a_{2j+1},\qquad b_j=a_{2j-1},\qquad
 v_j=\tfrac{\sqrt3}{2}a_{2j-2}.
$$

Writing $k=2j-4$, the resulting chain is

$$
 K_j=\left(\tfrac12a_{k+5},\tfrac{\sqrt3}2a_{k+4},a_{k+3},
           \tfrac{\sqrt3}2a_{k+2},\tfrac12a_{k+1}\right).
$$

Combining steps three indices apart gives coefficients $i,\tfrac12+i\tfrac{\sqrt3}2,\tfrac{\sqrt3}2+\tfrac i2$ on $a_k,a_{k+1},a_{k+2}$. These are $i$ times $1,\zeta^{-1},\zeta^{-2}$. The same combination holds after each of the two redirections. Hence all three readings give

$$
 D_j=i\zeta^k Lu(15^\circ)=Lu(-15^\circ+60^\circ j). \tag{2}
$$

### The frame and the turns

Put $h=L\sin15^\circ$, $s=2L\cos15^\circ$. Use the square $[0,s]^2$ with $P_0=(h,h)$. For the first three axis-parallel paths use south then east, east then north, north then west. Reverse both directions in each of the other three paths. Since $\cos15^\circ-\sin15^\circ=\cos45^\circ$,

$$
 P_1=(h+s/2,0),\quad P_2=(s,s/2-h),\quad P_3=(s-h,s-h).
$$

The other points follow by a half-turn. Add squares of side $h$ at the southwest and northeast corners.

In each chain the arrow indices decrease by one at a time. The first and last directions for the first three chains are

| $j$ | Original | After $T_9$ |
|---:|---|---|
| 0 | $45^\circ,-87^\circ$ | $45^\circ,-63^\circ$ |
| 1 | $93^\circ,-3^\circ$ | $117^\circ,-27^\circ$ |
| 2 | $177^\circ,45^\circ$ | $153^\circ,45^\circ$ |

For the first row, for instance, the axis steps have arguments $-90^\circ,0^\circ$, and the returning chain in the original has arguments increasing from $93^\circ$ to $225^\circ$. The next copy of the first argument is $270^\circ$. Reading the other rows in the same way verifies all outer turns for both drawings. Indeed $T_9$ changes the three initial angles to $27^\circ,45^\circ,63^\circ$, preserving strict order, quarter-turns and antipodes.

The index increases in the two swaps are four and three respectively. Six steps of the index give a half-turn, so every swap has positive determinant. The central hexagon uses consecutive odd indices. The number of tiles is

$$
 6+2+6+6+1=21 .
$$

For the original tiling the six oblique axes are $3^\circ,45^\circ,87^\circ$ and their quarter-turns. All occur. By (2) the vertices $P_j$ are unchanged under $T_9$, and the same edge pairings work in the redirected figure. There are no new vertex identifications. Each vertex of the original has one cyclic fan of faces, or a fan bounded by the frame. The positive sectors of an interior fan in the new drawing turn through at least one full turn and cannot overlap by the winding-number argument. They therefore occupy the whole neighborhood. The same argument at a boundary point uses the fixed frame rays and the available interior sector. This proves preservation of incidences.

The fivefold image behaves differently. In particular $93^\circ,87^\circ,45^\circ$ become $105^\circ,75^\circ,225^\circ$. Convexity in the original boundary order cannot persist, by the middle multiplier lemma.

## 3. A thirteen-piece square

We now take $v_0=v_1=v_3=0$ and keep the other steps nonzero. Write $D_j=X_j+iY_j$. The last two columns are drawing coordinates accurate to within $0.002$. The exact specification is given below.

| $j$ | Steps of $K_j$ | Axis steps | $X_j$ | $Y_j$ |
|---:|---|---|---:|---:|
| 0 | $w_0,-v_4,b_0,-w_1$ | E, N | 19.169 | 1.379 |
| 1 | $w_1,-v_5,b_1,-w_2$ | E, N | 1.355 | 61.636 |
| 2 | $w_2,b_2,v_2,-w_3$ | N, W | −43.376 | 4.366 |
| 3 | $w_3,-b_0,-w_4$ | W, S | −18.957 | −0.998 |
| 4 | $w_4,-v_2,-b_1,v_4,-w_5$ | W, S | −5.048 | −25.490 |
| 5 | $w_5,-b_2,v_5,-w_0$ | S, E | 46.857 | −40.892 |

The equations impose

$$
 s=X_0+X_1+X_5=Y_0+Y_1+Y_2 .
$$

Take $P_0=(X_5,0)$. Then $P_2,P_3,P_5$ lie on the east, north and west sides of $[0,s]^2$. Use $P_1$ and the southeast corner as opposite vertices of a rectangle of dimensions $(X_1,Y_0)$. Use $P_4$ and the northwest corner for another of dimensions $(-X_4,-Y_3)$. The displacement bounds show that the rectangles are disjoint and inside the square. Their boundary portions and the six paths give precisely the square frame after the common segments cancel.

In the first round only $(v_5,-v_4)$ is swapped. In the second round the pairs are $(v_2,-b_0),(v_4,-b_2),(v_5,b_0)$. With the central hexagon the count is

$$
 6+2+1+3+1=13.
$$

The outer faces have $6,6,6,5,7,6$ sides. This proves that allowing a single heptagon can defeat rigidity.

### The exact equations

In the following order define twelve vectors

$$
 z_j=(-i)^{k_j}p_j(1+it_j)(1+t_j^2)^4/(2t_j).
$$

All decimals in this table are rational numbers. Fix $p_5,p_6,p_8$. Allow each of the other 21 coordinates to vary by at most $10^{-11}$ about its displayed center.

| $j$ | Vector | $k_j$ | $t_j$ at center | $p_j$ at center |
|---:|---|---:|---:|---:|
| 0 | $w_0$ | 1 | −0.2445554512910356 | 0.4470406667571069 |
| 1 | $w_1$ | 1 | 0.6105209709881670 | −0.1194037691263227 |
| 2 | $w_2$ | 2 | 0.2185978392766064 | 0.5073664135651931 |
| 3 | $w_3$ | 3 | −0.3133232095079503 | 0.4490257472312426 |
| 4 | $w_4$ | 4 | −0.7105838063358072 | −0.0921133790290265 |
| 5 | $w_5$ | 4 | 0.1070404197884865 | 1 |
| 6 | $b_0$ | 0 | 0.0105249912337619 | 0.385 |
| 7 | $b_1$ | 1 | −0.0267187772588706 | 1.1407527537991471 |
| 8 | $b_2$ | 2 | −0.0164349605979633 | −1.374 |
| 9 | $v_2$ | 1 | 0.1556144795593859 | −0.8318947942909904 |
| 10 | $v_4$ | 3 | −0.9898863828846721 | 0.0490936730042538 |
| 11 | $v_5$ | 3 | 0.0102020423610133 | −0.8071490622766445 |

Let $M$ be the $6\times12$ integer matrix given by the signed occurrences of these vectors in the chain table. Thus $D=Mz$. Put

$$
 U_{mj}=(-i)^{k_j}p_j(1+it_j)^m(1+t_j^2)^{(7-m)/2},\qquad m=3,7.
$$

Define $f$ by the left sides of the real equations obtained from

$$
 (MU_m)_j=0 \quad (0\le j\le4,\ m=3,7),\qquad
 \frac{X_0+X_1+X_5-Y_0-Y_1-Y_2}{1000}=0.
 \tag{3}
$$

The ten complex equations give twenty real equations. Each column of $M$ sums to zero, so the sixth chain satisfies both remaining complex equations automatically.

Throughout the box $(-1)^{k_j}p_jt_j>0$. Thus the true direction of $z_j$ is $k_j\pi/2+\arctan t_j$. For $z=\ell u(\theta)$,

$$
 \frac{1}{2i}(T_5(z)-z,\ T_9(z)-T_5(z))
   =\ell\sin2\theta\,(u(3\theta),u(7\theta)).
$$

Here $\ell\sin2\theta=p(1+t^2)^{7/2}$ and $i^{3k}=i^{7k}=(-i)^k$. Substitution gives precisely $U_{3j},U_{7j}$. Thus (3) enforces the required displacement equalities.

### Existence and uniqueness in the box

Use the maximum norm on vectors and maximum absolute row sum on matrices. Let $c$ be the box center and $A=f'(c)^{-1}$. [The rational calculation](../../Code/Five-and-Nine/thirteen.py) expands the polynomials $U_m/p$, differentiates them, and uses rational elimination on the full Jacobian. It gives

$$
 \|f(c)\|_\infty<10^{-13},\qquad \|A\|_\infty<33 .
$$

For completeness, the real or imaginary polynomial coefficients used by the calculation are obtained by summing

$$
 \binom{m}{a}\binom{(7-m)/2}{b}
 \Re\bigl(i^{a-k-r}\bigr)
$$

at degree $a+2b$, for $r=0$ or $1$ respectively. The last equation uses $g=(1+t^2)^4/(2t)$ and $g'=g(8t/(1+t^2)-1/t)$.

Throughout the box $0.01<\lvert t\rvert<1$ and $\lvert p\rvert<2$. An absolute coefficient sum of at most $128$ for $U_m/p$ gives first and second derivative bounds $896$ and $5376$. A real equation has at most five terms. The sum of the absolute values of all its second partials is at most

$$
 5(2\cdot5376+2\cdot896)=62720 .
$$

For the frame equation put $R=(1+it)(1+t^2)^4$. Its absolute coefficient sum is at most $32$ and its first two derivatives are bounded by $288,2304$. Differentiating $pR/(2t)$ gives

$$
 \lvert z_{tt}\rvert<7\cdot10^7,\qquad
 \lvert z_{tp}\rvert<175000,\qquad z_{pp}=0.
$$

For example the first bound follows from $2304\cdot100+2\cdot288\cdot100^2+2\cdot32\cdot100^3$. Each of the 24 real and imaginary coordinates has coefficient of absolute value at most $1/1000$ in the last equation, by the signed chain table. Thus the sum of absolute second partials for every equation is less than $2\cdot10^6$.

For $F(x)=x-Af(x)$ the derivative vanishes at $c$. The Lipschitz constant on the box is at most

$$
 33\cdot2\cdot10^6\cdot10^{-11}<0.001 .
$$

The center moves less than $33\cdot10^{-13}$. Adding $0.001$ times the radius still gives less than the radius. The closed box is therefore mapped into itself by a strict contraction. Its unique fixed point is the required zero of $f$.

### Strict geometric inequalities

The same derivative bounds at first order give $\lvert z_t\rvert+\lvert z_p\rvert<10^6$. A chain displacement varies by less than $5\cdot10^{-5}$. At the center every component is within $0.001$ of its displayed drawing value by rational substitution.

Directions lifted to the real line can be ordered lexicographically as $(k,t)$ because $\lvert\arctan t\rvert<45^\circ$. Reversal adds two to $k$, a full turn adds four, and frame axes have $t=0$. The distinct center slopes, including zero, differ by more than $10^{-5}$. Every comparison below therefore holds throughout the box.

* Begin with each frame pair $(j,0),(j+1,0)$, where the six initial indices are $0,0,1,2,2,3$. Append the reversed, negated chain and return to the first direction. Lift each new direction to the first strictly greater than its predecessor. Each step increases by less than two quarter-turns, and the last direction is exactly $(j+4,0)$.
* In each of the four listed swaps, the same comparison places the second direction strictly between the first and its antipode.
* The ordered angles of $b_0,b_1,b_2,-b_0$ are strictly increasing.

These finite comparisons are included in the rational certificate. Hence §1 gives a genuine tiling at the exact root. The box certifies a single example, with no claim of global uniqueness.

[Back to the theorem](Five-and-Nine.md) · [Full spectra and other pairs](Five-Nine-Other-Frequencies.md)
