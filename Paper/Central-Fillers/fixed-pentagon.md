# One symmetric pentagon for all sufficiently large odd counts

[Main statements](README.md) · [Construction by paths and exchanges](construction.md)

**Proposition.** For each odd integer $q\ge9$ there is a single reflection-symmetric convex pentagon for which every sufficiently large odd number $N$ of copies can tile a square together with parallelograms. Translations and rotations suffice. The least denominator of the angle equations is exactly $q$ in every one of these tilings.

We use the [path construction](construction.md#2-paths-and-permitted-exchanges). Two modifications are needed. A symmetric pentagon provides fewer offsets than the pair of reflected lists used there, so we prescribe a new order in which to generate directions. We also reserve enough length in the middle of the paths to allow two different target counts.

## 1. Four offsets

Put

$$
 m=(q-1)/2,\quad \delta=\pi/(2q),\quad
 I=\{-m,\ldots,q+m\},\quad
 \lambda=\frac{1-\cos(4\delta)}{\cos\delta}.
$$

Here $0<\lambda<1$. Write $i(a)$ for a step of length $a$ in direction $i\delta$. Above a horizontal base of length two place the chain

$$
 4(1),\quad 1(\lambda),\quad (-1)(\lambda),\quad (-4)(1).
$$

The vertical displacements cancel and $\cos(4\delta)+\lambda\cos\delta=1$. Strictly decreasing slopes yield a strictly convex pentagon symmetric in the perpendicular bisector of the base. For $q=9$ the offsets are $40^\circ,10^\circ,-10^\circ,-40^\circ$. Every expansion replaces a length-two segment at a center

$$
 p\in J=\{4-m,\ldots,q+m-4\}
$$

by the four steps translated in direction index by $p$. Upward and downward expansions are related by a half-turn. No reflection is needed.

## 2. Two choices in the central part

Rotate the pentagon by $4k\delta$ for $0\le k<q$. Using directed indices modulo $4q$ with $E_{i+2q}=-E_i$, put $Z=\sum_{k=0}^{q-1}E_{4k}$. Translation of indices by four preserves $Z$, and translation by two negates it since $2q\equiv2\pmod4$. Consequently

$$
 \sum_{k=0}^{q-1}
 \bigl(2E_{4k}-E_{4k+4}-E_{4k-4}
             -\lambda E_{4k+1}-\lambda E_{4k-1}\bigr)=0 .
$$

Reducing all indices to $I$ as in [the central substitution](construction.md#3-a-central-substitution-with-exactly-n-targets), the combined lower and upper chains have equal length in every direction. This remains true if we add any one copy and its half-turn, since their signed lists cancel.

Take $S$ to be the increasing word of the combined lower lengths for the larger list of $q+2$ copies. For that list we rearrange it by upward exchanges into the lower chains, replace them by the upper chains and sort into decreasing order. For the smaller list we leave the surplus lengths unused during the replacements and include them in the final sort. Both processes give $S\longrightarrow RS$, one with $q$ and the other with $q+2$ targets. The same word $S$ is used in both.

## 3. When to expand each direction

Assign an integer $e_p\ge0$ to each center in $J$, with $e_0=0$. For $i\in I$ put

$$
 k_i=\min\{e_p:p\in J,\ |p-i|\in\{1,4\}\},
$$

including zero as an extra option for $i=0$. We want all $k_i$ finite and

$$
 k_p<e_p\quad(p\in J,\ p\ne0),\qquad
 k_i-k_{q-i}\ \text{strictly increasing in } i .
 \tag{1}
$$

For $q=9$ take, in order from $p=0$ to $9$,

$$
 (e_p)=(0,2,8,6,5,8,9,18,13,12).
$$

Direct minimization for $i=-4,\ldots,13$ gives

$$
 \begin{aligned}
 (k_i)&=(0,2,8,0,0,0,2,5,0,2,8,6,5,8,9,18,13,12),\\
 (k_i-k_{9-i})&=(-12,-11,-10,-9,-8,-5,-4,-3,-2,2,3,4,5,8,9,10,11,12).
 \end{aligned}
$$

For $q\ge11$ take $e_p=-p$ for $p\le0$ and $e_p=2p-1$ for $p>0$. Each nonzero center is supplied by the adjacent center one step nearer zero. Comparing the four possible suppliers gives

$$
 k_i=
 \begin{cases}
 -i-4 & i\le-5,\\
 1 & |i|\in\{2,3\},\\
 0 & |i|\in\{0,1,4\},\\
 2i-9 & i\ge5 .
 \end{cases}
$$

For the two outer ranges the nearest supplier to zero is four indices toward zero. For the central range the centers $-1,0,1$ suffice and only the indicated indices can first appear at zero. Every forward difference of $k$ is at least $-1$ and it is two from index five onward. For adjacent indices $i,i+1$ in $I$, at least one of $i,q-i-1$ is at least five. The sum of the forward differences at these two indices is positive, which proves (1).

Starting with direction zero, process centers in increasing order of $e_p$, recording a word after each distinct stage $4e_p$. At each center first repeat and sort the current word enough times to have more than two units of that letter. Expand two units and retain the rest. The first inequality in (1) guarantees that every required center is already present. These operations introduce exactly the four specified offsets and lose no previous letter. Their initial lengths are integers. The first stage containing letter $i$ is $a_i=4k_i$. From direction $q$ use downward operations with centers $q-p$ in the same order. By symmetry the first stages there are $b_i=4k_{q-i}$. Hence

$$
 (b_i-a_i)-(b_j-a_j)\ge4\qquad (i<j).
$$

This is precisely the hypothesis of [the prefix estimates](construction.md#6-controlling-every-prefix). The auxiliary word for forcing even denominators can be omitted here. Choose $T$ larger than the recorded stage numbers and form the batches there using the two families just obtained. Those estimates use only the finite words, their initial directions and the first-stage inequalities. The [central extraction](construction.md#7-from-the-two-boundary-paths-to-the-central-word) therefore works for the fixed $S$ of Section 2, with the same outer paths and the same square in both cases. The outer target counts are equal on the two sides by the half-turn. We obtain two tilings with odd counts $N_0,N_0+2$ of exactly the same pentagon at the same scale.

## 4. From two counts to all large odd counts

The two counts are coprime. For $N\ge(N_0-1)(N_0+2)$ choose $0\le l<N_0$ with $l(N_0+2)\equiv N\pmod{N_0}$. Then $N-l(N_0+2)$ is a nonnegative multiple of $N_0$. Place that many targets using the first type of square, and use $l$ squares of the second type. The equal squares placed side by side form a rectangle that can be completed to a square by a rectangular filler if necessary.

Every side direction belongs to the $\delta$ grid, so the least denominator $d$ divides $q$. Suppose now that $N$ is odd. The [denominator lemma](denominators.md#2-two-entries-in-a-direction-label) applies with odd part $d$ and requires a partner for the base. Its offset $j\in\{-4,-1,1,4\}$ must satisfy $j\delta\in (2\pi/d)\mathbb Z$. If $d<q$, then $0<|j|d<4q$ and this is impossible. Hence $d=q$ for every such odd count. $\square$
