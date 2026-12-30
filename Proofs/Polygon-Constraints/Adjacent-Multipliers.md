# Two neighboring odd multipliers

**You Wu**

Take the frame horizontal and vertical and all tilings finite. For a polygon traversed counterclockwise write $C_m=\sum \ell e^{im\theta}$, summing over its directed sides. In a convex tiling of a rectangle, $C_5=0$ on every piece does not force the pieces to be rectangles. Neither does $C_7=0$. [Examples for individual multipliers](Odd-Multipliers.md) take five and two pieces respectively. What if both equations hold?

**Theorem.** Let $n\ge2$ be even. On every piece require

$$
C_{n-1}=C_{n+1}=0.
$$

* For $n\equiv2\pmod4$ this is equivalent to all the pieces being rectangles parallel to the frame.
* For $4\mid n$ it is equivalent to every edge having direction in $(2\pi/n)\mathbb Z$, measured from a side of the frame.

Thus five and seven together force rectangles. The second case also forces rectangles for $n=4$, whereas for $4\mid n$ and $n\ge8$ a single oblique cut in an allowed direction suffices.

## An edge test

Subdivide the drawing at all junctions. Assign a real increment to each directed segment, additive under subdivision and negated by reversal. Suppose the increments vanish on the frame and sum to zero around each piece. Suppose also that, for some nonconstant linear function $L$ of position, the increment is nonnegative when $L$ increases and zero when $L$ stays constant.

Then every increment is zero. Indeed the face circuits generate all cycles, so the increments are differences of a potential constant on the boundary. Perturb $L$ slightly so that it is constant on no edge, keeping all its strict comparisons. This is harmless since edges formerly level have zero increment. At an interior vertex there are now rays leading both up and down. Otherwise one sector would exceed a half-turn, contrary to convexity. Extend any increasing edge in both directions along increasing edges. The graph is finite, so we reach the frame at both ends. The increments along this path are nonnegative and sum to zero.

**Proof of the theorem.** Average the $(n+1)$st transform with the conjugate of the $(n-1)$st. The result on each side is

$$
\tfrac12(e^{i(n+1)\theta}+e^{-i(n-1)\theta})\ell
=\cos(n\theta)(dx+i\,dy).
$$

Put $w=\cos(n\theta)$ and $\sigma=(-1)^{n/2}$. The two assignments

$$
(1-w)\,dx,\qquad (1-\sigma w)\,dy
$$

satisfy the edge test with the horizontal and vertical coordinates respectively. Consequently $dx\ne0$ requires $w=1$, and $dy\ne0$ requires $w=\sigma$. When $\sigma=-1$ there can be no oblique edge. When $\sigma=1$ we must have $e^{in\theta}=1$ everywhere. Conversely the two transforms on the indicated grid are conjugation and identity. On frame-parallel rectangles opposite sides cancel for every odd multiplier. $\square$

## How much of the third moment is needed?

For $z=(x,y)$ let $T_m(z)$ preserve length and multiply the argument by $m$. Then

$$
\frac{z-T_{-3}(z)}4=\frac{xy}{x^2+y^2}(y,x).
$$

By the edge test either one of the two coordinate equations for $C_{-3}=0$ alone suffices. In any other projection $h=(h_1,h_2)$, cut the frame along a chord parallel to $(h_1,-h_2)$. Even the individual edge differences vanish in that projection.

There is an equivalent test using **cubes of projected unit directions**. Ordinary closure and $4\cos^3 t=3\cos t+\cos3t$ show that

$$
\sum\ell\cos^3(\theta-\psi)=0
$$

tests the projection of $C_{-3}$ along $(\cos3\psi,-\sin3\psi)$. It forces rectangles exactly for $\psi\in30^\circ\mathbb Z$.

For any fixed test one piece can be omitted, by cancellation on the whole drawing. Two omissions permit an oblique cut. If each tile can choose its own coordinate test, a tiling with at most three pieces still has a common test with at most one omission. Four pieces suffice to defeat this rule. Join the center of a square to all four vertices. The top and bottom triangles pass the horizontal test, and the other two pass the vertical test.

For five alone, no single projection works. Project $z-T_5(z)$ onto the axis of angle $\varphi$. For an edge of length $\ell$ the result is $2\ell\sin(2\theta)\sin(3\theta-\varphi)$. The frame directions kill the first factor. Of the three unoriented directions killing the second, at least one is oblique. Cutting the rectangle along such a chord gives a two-piece example.

## Five and seven require exactly two real equations

Here we count fixed real linear tests on the two complex moments, the same tests on all pieces. For a unit vector $v=(x,y)$ put $E=v-T_5(v)$ and $G=v-T_{-7}(v)$. Ordinary closure allows us to test the length-weighted sums of $E$ and $G$. Direct expansion gives

$$
E=4xy\big(y(4x^2-1),x(4y^2-1)\big),\qquad
G=2(x^2-y^2)(E_x,-E_y).
$$

For $h=(2,23)$ require the two sums projected along $h$ to vanish. The reason for the choice is the factorization

$$
h\cdot(2E+G)=16x^2y^2(2x+3y)(3x^2-16xy+23y^2).
$$

Three times the last factor is $(3x-8y)^2+5y^2$. Apply the edge test to the length-weighted left side with $L=2X+3Y$. The only possible oblique direction is now $(3,-2)$. On its unit vector $h\cdot E\ne0$. The increment $\ell h\cdot E$ vanishes on the axes, and on the remaining line has a fixed sign in one orientation. A second application, with $L$ increasing in that orientation, excludes the line.

Finally a single real linear test has the form $\sum\ell(A\cdot E+B\cdot G)=0$. At $\pm30^\circ$ the two difference vectors are horizontal with the same values for both signs. At $\pm60^\circ$ they are vertical and change sign. By continuity the scalar vanishes somewhere in $[30^\circ,60^\circ]$ or $[-60^\circ,-30^\circ]$. A cut in that direction passes the proposed test.

[Polygon constraints](README.md) · [Third moment](Third-Moment.md) · [Record G0103](../../Results/Topics/G0103.md)

The [fivefold and ninefold tests](Five-and-Nine.md) give a different answer when the multipliers are four apart.
