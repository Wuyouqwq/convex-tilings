# Why three is special

**You Wu**

In a finite convex polygonal tiling of a rectangle, replace each directed step $\ell e^{i\theta}$ by $\ell e^{im\theta}$, with $m$ odd. Suppose the new walk around **each** tile closes. Does this force every original tile to be a rectangle parallel to the frame?

| Absolute multiplier | Fewest tiles in a counterexample, for any prescribed frame ratio |
|---|---|
| $1$ | Two |
| $3$ | No counterexample |
| $5$ | Five |
| At least $7$ | Two |

Changing sign conjugates all the moments, so use the sign $r$ of the multiplier for which $r\equiv1\pmod4$. This choice fixes the four axial directions. The case $1$ is immediate. For $3$ apply the [third moment inequality](Third-Moment.md). If $|r|\ge7$, cut a small corner off the rectangle along a line of direction $2\pi/|r-1|$. Since $|r-1|\ge8$, this cut is sloping, yet its direction is fixed.

## 1. Five pieces in a square

In the following constructions angles are in degrees and $e(t)$ denotes the unit vector of argument $t$. Put $v=e(37.5^\circ)$, $w=e(7.5^\circ)$ and $B=v+w$. Draw a square centered at zero with its right wall passing through $B$. For $j=0,1,2,3$ draw the inner square with vertices $i^jv$ and join each vertex to $i^jB$. This makes four congruent outer pentagons and one square.

The fivefold change exchanges $v$ and $w$ in the drawing. Indeed, the spoke $B-v=w$ becomes $v=B-w$, and the inner side $(1-i)v$ becomes $(1-i)w$. Quarter-turns commute with the change. Thus all five walks close, and the new walks actually tile the original square.

![The two tilings of a square related by multiplying every directed angle by five.](../../Figures/fifth-moment.svg)

**Equal areas are possible.** More generally, for $0<t<15^\circ$ put

$$
P=e(t+30^\circ),\quad P'=e(5t-30^\circ),\quad
s=\frac{\sin(30^\circ-2t)}{\sin2t},\quad B=\frac{e(3t)}{2\sin2t}.
$$

Then $B=P+s e(t)=P'+s e(5t)$, and the argument of $(1-i)P'$ is five times that of $(1-i)P$. With $a=\operatorname{Re}B$ a typical outer tile has vertices $P,B,a(1+i),iB,iP$. Its successive edge directions are $t,90^\circ,180^\circ,270^\circ+t,345^\circ+t$. For the second tile replace the first, fourth and last by $5t,270^\circ+5t,285^\circ+5t$. Each sequence turns strictly to the left by less than a half-turn at every corner and goes around once. The spokes extend outward in disjoint quarter sectors. The oriented boundaries of the five convex pieces cancel inside and traverse the frame once, giving a tiling in each case.

The inner square has area two, and the other pieces have equal areas. Its area fraction is $1/(2a^2)$ with $a=1/(4\sin t)-\sin t$, which decreases from infinity to $1/\sqrt2$. Every fraction strictly between zero and one occurs. Take $\sin t=(\sqrt{14}-\sqrt{10})/4$ for five equal areas. The five tiles are not all congruent.

## 2. Five pieces in every rectangle

Rotate the coordinate system so that the frame axes have arguments $45^\circ$ and $135^\circ$. In these coordinates

$$
h(\ell e(\theta))=\ell(e(5\theta)+e(\theta))=2\ell\cos(2\theta)e(3\theta)
$$

vanishes on the frame. It is enough to assign vertex values $G$ with differences $h$ along each edge, since these differences telescope and the original edges close.

Take $0<p<r\le15^\circ$, $u=45^\circ-p$, and $s=30^\circ-p-r$. The four points

$$
P_0=e(u+3r),\qquad P_1=e(u+180^\circ-3r),\qquad P_{j+2}=-P_j
$$

form a rectangle with axes $u,u+90^\circ$. On these axes $h$ is multiplication by $\lambda=2\cos(2u)e(2u)$. Put

$$
Q_0=P_0+\frac{\sin 2p}{\sin 2(r-p)}e(u+r),\qquad
Q_1=P_1+\frac{\sin 2p}{\sin 2s}e(u+120^\circ-r),\qquad Q_{j+2}=-Q_j .
$$

Substitution gives $h(Q_j-P_j)=-\lambda P_j$. Assign $G(P_j)=\lambda P_j$ and zero on the frame. We only need a frame through the points $Q_j$ with the correct aspect ratio.

In the frame axes $(\xi,\eta)$, the first two points $Q_j=(\xi_j,\eta_j)$ satisfy

$$
\begin{aligned}
\xi_0&=\cos(3r-p)+\frac{\sin2p}{2\sin(r-p)},&
\eta_0&=\sin(3r-p)+\frac{\sin2p}{2\cos(r-p)},\\
-\xi_1&=\cos(3r+p)+\frac{\sin2p}{2\cos s},&
\eta_1&=\sin(3r+p)+\frac{\sin2p}{2\sin s}.
\end{aligned}
$$

Termwise comparison gives $\xi_0>-\xi_1>0$ and $\eta_1>\eta_0>0$. Take the frame $|\xi|\le\xi_0$, $|\eta|\le\eta_1$. Each spoke goes outward within its own quadrant, increasing both absolute coordinates. Relative to the inner axes its direction at the first or second corner is $r$ or $120^\circ-r$, respectively. Both lie strictly within the corresponding outward quadrants, so the four regions outside the inner rectangle are convex. At $r=15^\circ$ the frame is square. With $p$ fixed and $r$ decreasing to $p$, the width tends to infinity while the height stays positive and bounded. Continuity gives every aspect ratio up to a quarter-turn. Rescaling gives every size.

## 3. Why four tiles cannot suffice

Return to horizontal and vertical frame axes. Along every directed segment $e$ let the displacement increment be the new step minus the old one. These increments sum to zero on each face and vanish on the frame. Subdivide at junctions. Summing over the faces inside a simple circuit proves path independence, so the increments are differences of a displacement $d$ which is zero on the frame. Interpolate it linearly along each segment. A sloping edge ensures some vertex moves, since the fifth power fixes only axial directions.

**An interior circuit.** For $e=q-p$, length preservation gives

$$
e\cdot d(q)=e\cdot d(p)-\tfrac12|d(q)-d(p)|^2.
$$

From a moving vertex $p$ take an outgoing edge with $e\cdot d(p)<0$ if possible. Otherwise the rays are in a closed half-plane. Convexity leaves no gap greater than a straight angle, so both opposite boundary rays occur. Use the one on which a fixed generic linear coordinate increases. Choose that coordinate nonconstant on every edge.

At the next vertex the displacement is still nonzero, since the displayed identity gives either a negative projection or the same nonzero displacement. Each step has integral

$$
\int_p^q d\cdot dx=\tfrac12 e\cdot(d(p)+d(q))\le0,
$$

and equality forces the generic coordinate to increase. A first repetition gives a simple interior circuit with strictly negative integral. Cancellation inside the circuit produces a tile disjoint from the frame with nonzero boundary integral.

**No triangle can be that tile.** A triangle whose transformed walk closes is carried to a congruent triangle, as all lengths agree. In the orientation-preserving case $4\theta$ would be constant modulo $360^\circ$ on its three sides, giving at most two axes. In the orientation-reversing case the map on that tile is a reflection followed by a translation. In coordinates along the reflection axis the displacement is $(a,b-2y)$, the gradient of $ax+by-y^2$. Its integral around the triangle is zero, including any subdivisions of its sides.

The interior tile just found must therefore have at least four genuine sides. Each shares a segment with another tile. The same convex neighbor cannot share intervals with two distinct sides, since its intersection with the interior tile would then contain a nondegenerate triangle. Counting the interior tile and its neighbors proves the lower bound five.
