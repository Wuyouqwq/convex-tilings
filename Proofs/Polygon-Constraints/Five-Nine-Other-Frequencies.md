# Two full spectra and infinitely many pairs of multipliers

[Main theorem](Five-and-Nine.md) · [The six-chain construction](Five-Nine-Constructions.md) · [Integer verification](../../Code/Five-and-Nine/spectra.py)

The odd spectrum of a tiling is the set of odd $m$ for which every tile closes at $m$. The two constructions below have different periods. In one of them ninefold redirection is an involution. In the other, applying it twice destroys closure.

| Square | Full odd spectrum | Second application of $T_9$ |
|---|---|---|
| 21 pieces | $\pm1,\pm5,\pm9\bmod120$ | Some faces fail to close |
| 37 pieces | $\pm1,\pm5,\pm9\bmod80$ | Every vector returns |

For any odd $m$ choose $j=m$ or $-m$ so that $j\equiv1\bmod4$. This preserves the closure question since $C_{-m}=\overline{C_m}$. The normalized multiplier fixes the axes and commutes with quarter-turns.

## 1. Reading all the frequencies of the smaller square

Use the arrows $a_0,a_1,a_2$ of the [21-piece example](Five-Nine-Constructions.md). All interior faces and both corner squares are centrally symmetric. The six outer displacement tests are rotations of a single equation, since shifting all three arrow indices by one in the weighted sum multiplies it by $\zeta=u(30^\circ)$ for every normalized $j$. Thus it is necessary and sufficient that

$$
 T_j(a_0)+\zeta^{-1}T_j(a_1)+\zeta^{-2}T_j(a_2)
   =L u(15^\circ).
$$

The two unit arrows have arguments $3^\circ j$ and $87^\circ j-60^\circ$. Their mean is the argument of the short arrow. The left side equals

$$
 \bigl(2\cos(42^\circ j-30^\circ)+\rho\bigr) u(45^\circ j-30^\circ),
 \qquad \rho=1-\cos12^\circ,\quad L=1+\cos12^\circ.
$$

If $j\equiv1\bmod8$, the unit factor is $u(15^\circ)$. We need $42j-30\equiv\pm12\bmod360$, or $7j\equiv5\pm2\bmod60$. The two classes modulo 60 are 1 and 9. Enforcing $j\equiv1\bmod8$ gives $j\equiv1,9\bmod120$.

If $j\equiv5\bmod8$, the unit factor is $-u(15^\circ)$. The cosine must equal $-1$, giving $7j\equiv35\bmod60$. Intersecting with $j\equiv5\bmod8$ gives $j\equiv5\bmod120$. Restoring the possible initial sign proves the first row. In particular $81$ is absent. The new convex tiling obtained by applying $T_9$ once does not itself close at nine.

## 2. A second square with seven reversals per quarter

Put

$$
 a=4.5^\circ,\quad \phi=22.5^\circ=5a,\quad
 q=\cot\phi=1+\sqrt2,\quad h=1/\sqrt2,\quad R=\sqrt{q^2+1},
 \quad b=R(1-\cos4a)/\sqrt2 .
$$

Each letter denotes one vector with the following direction and length.

| | $A$ | $B$ | $C$ | $D$ | $E$ | $F$ | $G$ |
|---|---|---|---|---|---|---|---|
| Angle | $a-90^\circ$ | $-45^\circ$ | $-a$ | $a$ | $45^\circ$ | $90^\circ-a$ | $45^\circ$ |
| Length | $q$ | $b$ | $q$ | $q$ | $b$ | $q$ | $\sqrt2 b$ |

Use two polygonal paths

$$
 S=(F/q,E,D,C,B,A/q),\qquad K=(iD/q,F,G,D,C/q).
$$

Write $\Sigma$ for the displacement. Then

$$
 \tfrac12\Sigma T_j(S)
 =q\cos(ja)+\sin(ja)+b\cos(45^\circ j)
 =R\cos((j-5)a)+b\cos(45^\circ j). \tag{1}
$$

At $j=1,5,9$ all three values coincide, since $R(1-\cos4a)=\sqrt2 b$. Denote the full original displacement by $L>0$.

Combine the steps of $S$ and $iS$, cancelling opposite lengths on each axis. Multiply the remaining lengths by $h$ and order them by decreasing direction. Since $h(q-1)=1$ and $h(q+1)=q$, this gives exactly $K$. For example the $45^\circ$ steps contribute $2hb=\sqrt2 b$ and the $-45^\circ$ steps cancel. The same vector identity holds after applying $T_j$ whenever $j\equiv1\bmod4$. In particular $\Sigma T_j(K)=hL(1+i)$ for $j=1,5,9$.

Center a square of side $(1+2h)L=qL$ at the origin. On the bottom side take the middle interval of length $L$. Follow it east and return along $S$ in reverse. Next follow the two frame intervals of length $hL$ around the southeast corner and return along $K$ in reverse. Repeat under quarter-turns. On the reversed $S$ the arguments increase from $90^\circ+a$ to $270^\circ-a$. On the reversed $K$ they increase from $180^\circ-a$ to $270^\circ+a$. Including the frame steps gives eight strictly convex heptagons.

### Reversing a subchain

If $v_1,\ldots,v_r$ have strictly increasing arguments spanning less than a half-turn, $r\ge2$, the sequence

$$
 v_1,\ldots,v_r,-v_1,\ldots,-v_r
$$

bounds a centrally symmetric convex polygon. Subtracting its oriented boundary from a walk containing the initial steps replaces that subchain by $v_r,\ldots,v_1$. Equal opposite consecutive vectors may be deleted.

The last step of $S$ cancels the first of $K$, and the last of $K$ cancels the first of $iS$. Start reading at the penultimate step of the preceding corner path, $-iD=A$. The remaining boundary has the four successive words $W,iW,-W,-iW$ with $W=AEDCBFG$. Perform each row of the table simultaneously in all four quarters. Cancellations occur across consecutive quarters.

| Current word | Reverse | After reversal | Cancel | New word |
|---|---|---|---|---|
| $AEDCBFG$ | $AE$ | $EADCBFG$ | | $EADCBFG$ |
| $EADCBFG$ | $AD$ | $EDACBFG$ | | $EDACBFG$ |
| $EDACBFG$ | $BF$ | $EDACFBG$ | | $EDACFBG$ |
| $EDACFBG$ | $ACF$ | $EDFCABG$ | | $EDFCABG$ |
| $EDFCABG$ | $BG$ | $EDFCAGB$ | $B+iE$ | $DFCAG$ |
| $DFCAG$ | $AG$ | $DFCGA$ | $A+iD$ | $FCG$ |
| $FCG$ | $CG$ | $FGC$ | $C+iF$ | $G$ |

The seven spans are

$$
 135^\circ-a,\quad90^\circ,\quad135^\circ-a,\quad180^\circ-2a,
 \quad90^\circ,\quad135^\circ-a,\quad45^\circ+a .
$$

All are strictly between zero and a half-turn and $C$ is strictly intermediate on the three-step subchain. The final four rotated copies of $G$ bound a square. For drawing coordinates, a current word $W'$ starts at $\Sigma W'/(i-1)$, because its last point is its first point rotated by $90^\circ$. Sum the steps preceding the reversed portion to obtain the next tile's starting point.

The winding-number argument of the [common assembly rule](Five-Nine-Constructions.md) applies. All shared segments pair as whole sides, giving no T-junctions. The count is $8+4\cdot7+1=37$. Every interior piece is centrally symmetric.

![The two thirty-seven-piece squares. Corresponding faces in the original and its ninefold redirection have the same colors.](Five-Nine-Reversals.svg)

*Figure 2.* Ninefold redirection changes $a$ to $40.5^\circ$ and preserves the inequalities governing the outer paths and all seven reversals. The frame, lengths and edge pairings are unchanged.

### The odd spectrum

The side piece requires (1) to equal $L/2$, and then the corner test follows from the cancellation identity for $K$. For $j\equiv1\bmod8$ this requires $\cos((j-5)a)=\cos4a$, giving $j\equiv1,9\bmod80$. For $j\equiv5\bmod8$ it requires $\cos((j-5)a)=1$, giving $j\equiv5\bmod80$. Restoring signs gives the second row of the table. All directions are multiples of $4.5^\circ$ and $9^2\equiv1\bmod80$, so two applications of $T_9$ restore every vector.

## 3. Infinitely many pairs beyond five and nine

**Proposition.** Let $5\le m<n$ with $m\equiv5\bmod8$ and $n\equiv1\bmod4$. There is a 37-piece convex square tiling with oblique seams that closes at both $m$ and $n$. If $n\equiv1\bmod8$, the $n$-fold redirection still gives a convex tiling.

Keep $q,h,\phi,R$ and the seven reversal rules, but choose

$$
 a=\begin{cases}
 45^\circ/(n+1)& n\equiv1\bmod8,\\
 45^\circ/(m+n)& n\equiv5\bmod8,
 \end{cases}
 \qquad
 b=\frac{R}{\sqrt2}\bigl(\cos(ma-\phi)-\cos(a-\phi)\bigr).
$$

We have $a<ma<45^\circ-a$. Thus $ma$ lies closer to $\phi$ than $a$ does, giving $b>0$. The half-displacement becomes $R\cos(ja-\phi)+b\cos(45^\circ j)$. It agrees for $j=1,m$ by the choice of $b$. In the first branch $na=45^\circ-a$ gives the first value again. The image angle is between $0$ and $45^\circ$ and preserves all strict orders. In the second branch $na=45^\circ-ma$ gives the second value. The remainder of the construction is unchanged. $\square$

In particular, coupling five with any larger multiplier congruent to one modulo four still allows oblique edges.

[Main theorem](Five-and-Nine.md) · [Angular separation](Five-Nine-Separation.md)
