# Nearly equal targets can attain every mixed maximum

[Area polynomials](README.md) · [The four-tile construction](03-examples.md) · [Next. Contact geometry](04-contacts.md)

**Theorem.** Given even $N\ge4$ and $\varepsilon>0$, there is a square completion with real algebraic coordinates in which the largest target area divided by the smallest is below $1+\varepsilon$. The field of shares has degree $d=2^{N-2}$ over $\mathbb Q$, and for every $k\ge1$ the same list satisfies

$$
 \delta_k=d+2b(d/2,k).
$$

We first give open sets of realizable scales near equality. Uppercase letters in the constructions denote sums over disjoint groups of scales. The scales are not normalized until the final step.

## Four or six chords

For $N=4m$ split the four scales $a,b,V,w$ of [§3.3](03-examples.md) into $m$ summands each. Call the group sums $A,B,H,W$. We obtain a relatively open set on

$$
 (A-B)^2+H^2+\sqrt2(A-B)H-W^2=0. \tag{1}
$$

Taking $A=m-\eta$, $B=m+\eta$, $W=m$ with $\eta>0$ small gives $H\to m$ as $\eta\downarrow0$. Equal division within each group followed by a small perturbation on (1) makes all scales arbitrarily close to one.

For $N=4m+2$ with $m\ge1$ let $\omega=e^{\pi i/4}$ and take $v=1+it$, $P=(0,(1-t)(1-i)/2,v,it)$ as before. Use the six consecutive chord vectors

$$
 Av,\quad Wi\bar v,\quad iCv,\quad -Bv,\quad -H\omega v,\quad -iDv.
$$

Here $A,B,C,D$ have $m$ summands each and $W,H$ are single scales. Put $U=A-B+i(C-D)-\omega H$. Closure $vU+iW\bar v=0$ requires

$$
 |U|^2-W^2=0. \tag{2}
$$

At $A=B=C=D=m$, $W=H=1$, take $t=r=\sqrt2-1$. Near this point (2) also suffices, since $(1+it)/(1-it)=-iW/U$ determines a nearby real $t$ uniquely.

Write $z_j$ for the start of chord $j$, starting from $z_0=0$. Place

$$
 z_0+AP,\quad z_2-iW\bar P,\quad z_2+iCP,\quad
 z_3-BP,\quad z_5+H\omega P,\quad z_5-iDP.
$$

Each chord joins the two nonright corners of its tile. The half on its left has horizontal and vertical legs, the half on its right has diagonal legs. Only the second copy is reflected. At the base point the first three endpoints are

$$
 z_1=(m,mr),\qquad z_2=(m+r,mr+1),\qquad
 z_3=(m-mr+r,mr+1+m).
$$

Here $P$ is symmetric about its chord, and the last three tiles are the half-turn images of the first three about $z_3/2$. Put $X_0=m-mr+r>0$. The first three tiles lie in the following regions.

| Tile | Horizontal restriction | Vertical restriction |
|---|---|---|
| 0 | $x\ge0$ | $y\le mr$ |
| 1 | $x\ge m$ | $mr\le y\le mr+1$ |
| 2 | $x\ge X_0$ | $mr+1\le y\le mr+1+m$ |

Together with the half-turn these give strict horizontal separation for pairs $02,03,04,13,35$ and strict vertical separation for $14,15,24,25$, where the direction describes the separating line. Adjacent pairs $01,12$ are separated by a horizontal line through the common endpoint, $23$ by a vertical line, and the other three by the half-turn. These separations persist under small perturbations since the directions of the legs are fixed.

The chords form a strictly convex counterclockwise hexagon. Each open chord is interior to a tile and cannot be crossed by another tile. Thus the uncovered region inside has axial sides and the region outside has diagonal sides. Take a large square with diagonal sides, and use the vertex grid in the appropriate axes on each side of the hexagon. Rectangles complete the tiling. Splitting the four large tiles as before gives the claimed open set.

## The degree at a generic point

First consider the generic lower bound, where algebraicity is not required. Denote either quadratic in (1) or (2) by $Q$. It is a signed sum of three squares of independent linear forms and has rank three, so it is irreducible even over $\mathbb C$. Two labels with a nonzero cross term are joined in a graph. Its components are exactly the summands of $W$ and the remaining labels, since $H$ interacts with every other group outside $W$. Accordingly the distinct sign translates of $Q$ number $d=2^{N-2}$. None is the negative of another by the diagonal coefficients.

The product $K$ of these translates is an integral homogeneous polynomial of degree $d$ in the area variables $X_i=s_i^2$. Sign changes preserve it, and conjugating $\sqrt2$ to $-\sqrt2$ amounts to reversing all signs in $H$. It is monic in the area of any summand of $W$.

Choose the scales other than the last summand of $W$ algebraically independent over $\mathbb Q$ in the given open set and solve $Q=0$ for that last summand, which is possible since $W>0$. Such choices exist since the countable union of proper rational algebraic subsets of an open ball has measure zero. As a quadratic in the last summand over the rational function field in the others with constant field $\mathbb Q(\sqrt2)$, $Q$ is irreducible by its constant leading coefficient and Gauss's lemma. The algebraically independent specialization preserves this. Any polynomial over that constant field vanishing on the chosen list of scales must therefore be divisible by $Q$.

Write $S=\sum X_i$ and suppose $G$ of degree $e$ gives $2^{-k}$ at the normalized list. Then $S^e-2^kS^eG(X/S)$ after substituting the squares is divisible by $Q$ and hence by every sign translate. Their product divides it, and the quotient is even in every scale variable. Monicity gives an integral identity

$$
 S^e-2^kS^eG(X/S)=K(X)L(X),\qquad \deg L=e-d.
$$

The left side is nonzero modulo two. Now specialize **the identity** to one area $T$ from $A$, another $1-T$ from $H$, and zero elsewhere. Pairing the two signs of the cross term gives $K=(1-2T+2T^2)^{d/2}$. Modulo $2^k$ the specialization of $L$ must be its inverse

$$
 \sum_{j=0}^{k-1}2^j\binom{d/2+j-1}{j}(T-T^2)^j.
$$

The last surviving term has degree $2b(d/2,k)$, so $e\ge d+2b(d/2,k)$. This works at the same generic point for every $k$. To prove the algebraic-coordinate assertion we now replace genericity by control of all conjugates.

## Choosing algebraic scales

In (1) set $X=A-B,Y=0,\epsilon=1$. In (2) put $X=A-B,Y=C-D,\epsilon=-1$. Both equations read

$$
 X^2+Y^2+H^2+\epsilon\sqrt2(X+Y)H-W^2=0 .
$$

Reserve one scale $h$ in $H$ and write the others as $\sqrt2\,v_i$. Put $Z=\sum v_i$, zero in the six-chord case. On the nearby positive branch,

$$
 \sqrt2 h=\sqrt{2W^2-(X-Y)^2}-2Z-\epsilon(X+Y).
$$

Form one group from the positive scales entering $X,Y$ and the variables $v_i$, and another from the summands of $W$. Take one integer in each group, odd in $A$ and even in $W$. All other parameters are positive even multiples of square roots of distinct odd primes. These choices approximate any point in the stated open sets up to a common rescaling. Indeed multiply by a large common factor, round each parameter to the nearest allowed multiple, and solve for $h$ by continuity. The resulting scales and coordinates are algebraic.

Write $C_0$ for the sum of squared scales other than $h$, including $2v_i^2$ for each such term. Then

$$
 \begin{aligned}
 \theta^{-1}=C_0+h^2&=M-L\sqrt R,\\
 M&=C_0+2Z^2+2\epsilon Z(X+Y)+2XY+W^2,\\
 L&=2Z+\epsilon(X+Y),\qquad R=2W^2-(X-Y)^2.
 \end{aligned}
$$

The shares are integral affine expressions in $\theta$. Independent signs on the radicals give $2^{N-3}$ choices, equivalently signs in each of the two groups modulo overall reversal in that group.

The quadratic $(1-MT)^2-L^2RT^2$ is irreducible over the totally real multiquadratic field. Indeed $L\ne0$ by independence of the square classes. Signs can make $|X-Y|$ the sum of all scales in it without changing $W$. In the limit the two quantities are $2m,m$ or $4m,1$, respectively. Hence a conjugate of $R$ is negative in a sufficiently small neighborhood.

The conjugate quadratics are distinct. In (1) with $m\ge2$, the cross terms in $ZX$ connect the first group and those in $W^2$ connect the second. In (2) the first group is connected by $XY$ and the second consists of one term. Each group contains only one rational parameter and there are no cross terms between groups. Distinct products on these edges are in distinct square classes. Thus $M$ determines all relative signs. In (1) with $m=1$, the two values of $X^2(2W^2-X^2)$ differ, since equality would force the mean of the two values of $X^2$ to be $W^2$, contrary to parity.

The product is therefore the primitive minimal polynomial of degree $d$. Formally $M\equiv(X+Y)^2$ and $L^2R\equiv(X+Y)^4$ modulo two. Each factor has the form $1-2A_\gamma(T)$ and specializing the square parameters to their parities makes it $1-2T+2T^2$. The lower bound follows from [§2.2](02-degrees.md), and §2.3 gives the upper bound. A nonzero integer multiple of $\theta$ is a share, so the field of the shares is exactly $\mathbb Q(\theta)$.

**Result references.** [T410041](../../Results/Topics/G0265.md#t410041), [D410046–D410048](../../Results/Topics/G0265.md#d410046).
