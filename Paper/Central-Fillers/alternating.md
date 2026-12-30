# Alternating classes and a pentagon with two acute angles

[Pentagon arithmetic](pentagon-classes.md) · [Area and rank](area-rank.md) · [Two holes in contact](touching.md)

We consider the cyclic pattern in which the equal sides in the two-side class are separated. The notation in this part is local. The counterclockwise vertex list, side lengths and interior angles are

$$
 L,R,D,E,C,\qquad LR=z,\quad LC=RD=h,\quad CE=c,\quad ED=d,
$$

$$
 \angle L=a,\quad \angle R=b,\quad \angle D=\beta,\quad
 \angle E=\gamma,\quad \angle C=\alpha.
$$

Call $LR$ the base, $LC,RD$ the legs, and $CE,ED$ the roof. The geometry uses radians. Labels use the right angle as unit, modulo $4\mathbb Z_{(2)}$.

## 1. Two possibilities for the roof

Reflect and rename the model if necessary. Either $z=c+d$, in which case the two roof steps agree in label when followed around the polygon, or $c=z+d$, in which case they have opposite labels. We call the second case **folded**, referring to the formal direction labels.

With $LR$ east, write $j$ for the directed label of $RD$. Its axis class is $\Delta\ne0$. The angle labels follow by ordinary balance and subtraction of successive directions.

| Case | $L$ | $R$ | $C$ | $D$ | $E$ |
| --- | --- | --- | --- | --- | --- |
| $z=c+d$ | $j$ | $2-j$ | $2-j$ | $j$ | $2$ |
| $c=z+d$ | $j$ | $2-j$ | $2-j$ | $j+2$ | $0$ |

In the first case merging the two roof steps gives the [four forbidden runs](holes.md#4-a-consequence-for-runs-of-equal-labels) for strictly separated holes. Thus in Theorem D the roof is folded. In Theorem E we shall keep both cases. In the folded case the [independence lemma](pentagon-classes.md#1-a-test-for-independence-of-three-lengths) applies to $h,z,d$ since the longest side of the three-side class has neighbors in different classes. The directions of the three sides in that class are pairwise nonparallel, as shown in the proof of the lemma.

The directions of the steps $CE,ED$ from $C$ to $D$ are

$$
 \phi=a+\alpha-\pi,\qquad \psi=\pi-b-\beta,\qquad
 \phi-\psi=\pi-\gamma>0 .
$$

Both are in $(-\pi,\pi)$. Computing the displacement from $C$ to $D$ along two paths gives

$$
 z+2h\sin\frac{a+b-\pi}{2}\,e^{i(a-b)/2}
 =c e^{i\phi}+d e^{i\psi}.
 \tag{1}
$$

For a folded roof $CD>c-d=z$ by the strict triangle inequality. It follows that $a+b>\pi$. Equality makes the legs parallel. If $a+b<\pi$, the two supporting rays of the legs meet at a point $F$ beyond both $C,D$ by convexity. Move at equal speed from $L,R$ along the rays until the first moving point reaches $F$. The distance between the two moving points is a convex function of time, starting at $z$ and ending at $|LF-RF|<z$. At time corresponding to distance $h$ it cannot exceed $z$.

Multiply (1) by $e^{-i(\phi+\psi)/2}$ and take imaginary parts, using $c-d=z$. We obtain

$$
 h\sin\frac{a+b-\pi}{2}\sin\frac{\beta-\alpha}{2}
 =z\sin\frac{\phi}{2}\cos\frac{\psi}{2}.
 \tag{2}
$$

Since $CE$ is not parallel to $LR$, $\phi\ne0$. Thus $\beta-\alpha$ and $\phi$ have the same sign. In particular neither $L+C$ nor $L+R$ is a straight angle.

These observations about a folded roof require no separation between holes. The rest of this page assumes strict separation, with no bound yet on the number of holes.

## 2. What three nonobtuse angles would imply

Recall that a [good side](holes.md#1-direction-labels-and-the-sides-on-a-wall) has two nonobtuse ends. The base is not good since $a+b>\pi$. If $LC$ is good, then $\phi<0,\ \beta<\alpha$ and

$$
 \alpha+\gamma>\beta+\gamma=2\pi-b-\phi>\pi .
$$

If $RD$ is good, then $\psi\ge0,\ \phi>0,\ \beta>\alpha$ and

$$
 \beta+\gamma>\alpha+\gamma=2\pi-a+\psi>\pi .
$$

Thus a good leg gives three nonobtuse angles, namely both its ends and the other lower roof angle. A good roof side cannot coexist with a good leg, since their classes differ.

Suppose there are three nonobtuse angles. Their sum exceeds $\pi$, each pair of different positions sums to more than $\pi/2$, and the other two angles cannot occur on a wall by [the corner count](holes.md#2-counting-genuine-corners). Hence all wall sides are good and every frame corner repeats one position at least twice. If a roof side is good, every wall segment has one $E$ end. The zero label of $E$ prevents it from filling a frame corner by repetition. A wall of $m$ segments therefore has $m$ such ends at $m-1$ divisions, making two $E$ ends meet somewhere. That division requires at least two class changes, since with only $E$'s the label sum is zero and a single change cannot return to the original class. Each of the two changes together with one $E$ exceeds a right angle, which is impossible.

There is consequently one good leg. Denote its base angle by $x$ and its roof end angle by $y$. The third nonobtuse angle is smaller than $y$ by (2). Therefore $x+2y>\pi$, in particular $y>\pi/4$. Every wall side is this leg, and all frame corners repeat $x$. Write $x=\pi/(2\ell)$, $\ell\ge2$. Two $y$ ends meet at some division as before. The third nonobtuse angle is greater than $\pi-x-y\ge x$, so the gap $\pi-2y<x$ is smaller than every target angle and must be zero. Thus $y=\pi/2$.

If $LC$ is good, $\angle C=\pi/2$ gives $j=1$. If $RD$ is good, $\angle D=\pi/2$ gives $j=3$. In both cases $\Delta=1$, and $C,D$ have labels differing by two. The angle $x$ has odd label and $\ell x$ is a right angle, so $\ell$ is odd and at least three.

## 3. A local obstruction at a hole

For this section only use $x$ as the unit for reading angles and residues. Write the good leg as $OP$, with angles $1,\ell$, and the other chain as $O,B_*,Z,T_*,P$. This is $L,R,D,E,C$ or $R,L,C,E,D$ according to which leg is good. The five interior angles in this order are

$$
 1,\quad 2\ell-y_0,\quad \ell-1+\sigma,\quad
 2\ell-t,\quad \ell,\qquad y_0+t=\sigma,\quad 0<\sigma<1.
 \tag{3}
$$

Indeed the two obtuse angles have positive deficits $y_0,t$, the angle at $Z$ is below $\ell$, and all five sum to $6\ell$. The base end labels sum to two even after multiplication by the odd number $\ell$, while $T_*$ has label zero. Hence

$$
 y_0\equiv1,\qquad t\equiv2,\qquad \sigma\equiv3
 \pmod{4\mathbb Z_{(2)}} .
 \tag{4}
$$

The four lengths along the chain are $z,h,q,q'$ with $|q-q'|=z$, and $OP=h$. Place $OP$ east and the other chain above it. In radians put $Y=xy_0$ and $U=xt$. The four directions are $x,\ x-Y,\ -\pi/2+U,\ -\pi/2$. Horizontal and vertical closure give

$$
 \begin{aligned}
 h(1-\cos(x-Y))&=z\cos x+q\sin U,\\
 q+q'&\ge h\sin(x-Y)>z\cos x\cot((x-Y)/2).
 \end{aligned}
$$

Since $0<x-Y<x\le\pi/6$, we have $h>6z$ and $q+q'>3z$. The difference of the latter two lengths has magnitude $z$, so $q>z$.

### The small angle of a hole forced by the end of a short side

Suppose $OB_*$ starts at $O$ against a longer target side with the same starting point. At $B_*$ the longer side continues straight. The gap has width $y_0<1$. This point cannot be on the frame, where $B_*$ is excluded. The smallest target angle is one. Thus by separation there is precisely one hole angle, of size $y_0$.

On the half-boundary starting at this acute corner and ending just before its opposite, the other exterior turns $\epsilon$ sum to $y_0$, since the starting turn is $2\ell-y_0$. At each of these other hole corners no target can continue straight, for it would leave an unfillable gap $\epsilon<1$. The target angles there sum to $2\ell+\epsilon$, with $0<\epsilon\le y_0$.

* A $T_*$ is impossible since $T_*+1>2\ell+y_0$ by $t+y_0<1$.
* With $B_*$ the only possibility is $B_*+1$, giving $\epsilon=1-y_0$. Indeed the next larger available angle exceeds $1+y_0$ and two extra units would already be too many.
* Otherwise we may use only integer angles and $Z$. Three $Z$'s exceed $2\ell+y_0$ as $\ell\ge3$ and $\sigma>y_0$. One $Z$ gives a positive excess at least $\sigma>y_0$. With two $Z$'s we need one further unit, since two more give excess $2\sigma>y_0$. This gives $Z,Z,O$ and $\epsilon=2\sigma-1$.

If the two possible positive excesses occur $m,n$ times respectively, then

$$
 y_0=m(1-y_0)+n(2\sigma-1).
$$

Equation (4) gives $n\equiv1\pmod4$, so $n\ge1$ and $2\sigma>1$. But the sum of one excess of each kind is $2\sigma-y_0>y_0$. Thus $m=0$. On both halves, except at the two opposite acute corners, the outside angles at every genuine hole corner are exactly $Z,Z,O$ in some order. Neither $B_*$ nor $T_*$ can occur at a change of target on the open side of a hole, since the remaining half-turn gap is less than one.

In particular **a side of length $z$ starting at $O$ cannot start against a side from $Z$**. Either side from $Z$ has length $h$ or $q$, greater than $z$, and would force the acute hole just analyzed. Follow that hole along the rest of the longer side. It cannot turn before the far end because a target would be straight there. It cannot reach or pass the far end, since that end is $B_*$ or $T_*$, forbidden at an ordinary hole corner and on an open hole side. The next corner cannot already be opposite the first, since a centrally symmetric polygon has at least four sides.

### Applying the obstruction at a frame corner

At a frame corner there are $\ell$ copies of $O$, each with one side of length $z$ and one of length $h$. Both wall sides are of length $h$. Since $\ell$ is odd, a $z$ side must start against an $h$ side. The resulting acute hole has one incident side along the rest of the $h$ side, of length at least $h-z>z$, as it cannot turn earlier.

The other incident side follows $B_*Z$ at least to $Z$. It cannot pass $Z$. Indeed at a change of target on an open hole side, a single $Z$ with integers cannot sum to $2\ell$, two $Z$'s would require $2\sigma$ integral despite $1<2\sigma<2$, and three are too many. The obtuse positions are already excluded. Thus the hole turns precisely at $Z$, with outside angles $Z,Z,O$.

The new $O$ must direct its $z$ side along the hole, since it cannot start against a side from either $Z$. Follow this $z$ side to $B_*$. The hole cannot turn prematurely, and $B_*$ cannot be on an open hole side or at an ordinary hole corner. It must therefore be the opposite acute corner. Two steps have led to the opposite corner, so the hole is a parallelogram. The side of length $z$ is opposite the original side of length at least $h-z>z$, a contradiction.

## 4. The only possible small angles

Return to radians and the original vertex names. Exactly two nonobtuse positions remain. They must be the ends of a good roof side. If it were $DE$, then $a,\alpha$ would be obtuse, so $\phi>0$ and (2) would give $\beta>\alpha$, impossible. Thus it is $CE$. We have $\beta>\alpha$ and therefore $a+\alpha>\pi$. Also $a+b>\pi$. A half-turn of targets cannot include $L$, since it needs another change of class, and $C$ is the smallest changing angle.

Suppose $\alpha+\gamma>\pi/2$. Then frame corners use only $C$, since copies of $E$ alone have zero label. Two wall ends $E$ cannot meet at a division, since at least two changing angles would be needed in addition. An $E$ end cannot meet an $R$ or $D$ end either. A second changing angle is necessary, and another obtuse angle is impossible. But with $C$ we have three different positions, whose sum exceeds $\pi$ since the other two pentagon angles sum to less than $2\pi$. Thus every wall end $E$ must meet an end $C$. All $C$ ends come from $CE$ since $L$ cannot occur on a wall. There are at least as many $E$ ends as $C$ ends, so none of the latter remain for frame corners.

We have proved, without a bound on the number of strictly separated holes,

$$
 \alpha+\gamma\le\pi/2,\qquad a,b,\beta>\pi/2,\qquad \phi>0 .
 \tag{5}
$$

In particular both $C,E$ are acute, there is no single-target frame corner, and the only possible wall sides are $CE,DE,RD$.

[Continue with area and rank](area-rank.md)
