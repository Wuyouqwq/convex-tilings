# Why seven pieces cannot suffice

[Fivefold and ninefold closure](Five-and-Nine.md) · [Square constructions](Five-Nine-Constructions.md) · [Exact sign checks](../../Code/Five-and-Nine/signs.py)

We prove that every convex tiling of a rectangle by at most seven pieces with $C_5=C_9=0$ consists of frame-parallel rectangles. The proof includes a shorter exclusion through six pieces that uses neither of the finite sign tables.

Suppose otherwise. Choose a counterexample with the least number $N\le7$ of tiles. Subdivide at every junction and suppress artificial degree-two vertices. The potential $P$ and the planes $W_c$ are those of [§§2–3 of the main paper](Five-and-Nine.md). Recall four facts.

* At a vertex of nonzero potential at most one step leads to a zero vertex.
* Adjacent nonzero vertices each having a zero neighbor have values in the same $W_c$.
* A whole nonzero component cannot have all its values in one $W_c$.
* Each face has at least four genuine sides. A four-step face is a parallelogram or a type II quadrilateral, with angles $72^\circ,72^\circ,72^\circ,144^\circ$ and all directions congruent modulo $36^\circ$.

## 1. Exits from a component

Contract the frame to a vertex and discard its boundary edges. Euler's formula gives cycle rank $N$ for the resulting graph. Equivalently, if there are $E$ internal steps and $V$ interior vertices, $N=E-V+1$.

An oblique edge has nonzero increment. Choose a connected component $G$ in the graph induced by $P\ne0$. Denote its vertex and edge counts by $v,e$ and put $f=e-v+1$. Every interior vertex originally has degree at least three. At most one edge per vertex of $G$ was lost, so the minimum degree in $G$ is at least two. If $f=1$, every vertex has degree two and an edge to a zero vertex. Going around the resulting cycle propagates a single class $W_c$, a contradiction. Hence $f\ge2$.

Delete $G$ and call the remaining components $H_j$, with $H_0$ containing the frame vertex. Let $f_j$ be their cycle ranks and $r_j$ their numbers of edges to $G$. Counting edges and vertices gives

$$
 N=f+r_0+f_0+\sum_{j\ne0}(r_j-1+f_j). \tag{1}
$$

For $j\ne0$ one has $r_j\ge3$. In the noncollinear case every extreme vertex of the convex hull of $H_j$ needs an edge going out of $H_j$, since the other rays there fit in an open semicircle. In the collinear case $a$ vertices have at most $a-1$ internal edges, leaving at least $3a-2(a-1)\ge3$ edges to $G$.

Now remove **only** $H_0$. Call the $r=r_0$ edges to that component exits, oriented outwards. Each joins a nonzero vertex to a zero vertex. Indeed its endpoint outside $G$ cannot have nonzero potential. Thus the exits are oblique and their roots are distinct. The remaining graph is connected and has minimum degree at least two. The exits lie on its unbounded side because $H_0$ reaches the frame.

Walk around this graph keeping it on the left. A chain comes in along one exit from the zero endpoint, follows the outer walk, and goes out on the next exit. At each intervening vertex it either continues straight or turns clockwise by less than $180^\circ$. The sector on the right is a corner of a convex tile, possibly a straight angle. Let $S$ be a chain's total clockwise turn. Then

$$
 \sum_{\text{chains}} S=180^\circ(r-2). \tag{2}
$$

The outer walk alone turns left through $360^\circ$. At each exit the transition from an outward to a returning step inserts a reversal. Omitting that reversal from the chain turns adds $180^\circ$ to the clockwise sum. For bridges and cut vertices the same calculation follows the outer boundary of a sufficiently thin neighborhood, counting each occurrence separately.

### A chain turns through at least $72^\circ$

Both endpoints have potential zero. For arbitrary angles $a,b$ this gives

$$
 \sum_{\text{steps}}\ell\sin2\theta\,\sin5(\theta-a)\sin2(\theta-b)=0. \tag{3}
$$

The product of the last two sines is half the difference of cosines of frequencies three and seven, so (3) is a real projection of the two coordinates of $P$.

If $S<72^\circ$ and the angular interval avoids the frame axes, take $a=b$ at its midpoint. The last two sines have the same sign away from the midpoint and the first has constant strict sign. Thus all steps would have to point in the midpoint direction, which cannot give zero total increment.

If $S\le72^\circ$ and the interval crosses a frame axis, rotate by a multiple of $90^\circ$ and reflect if necessary. Write the interval as $[-a,b]$, with $0<a\le b$, $a\le36^\circ$, $b<72^\circ$. Both extreme directions are oblique. On this interval

$$
 \sin2\theta\,\sin5\theta\,\sin2(36^\circ-\theta)
$$

is nonnegative. For $a<36^\circ$ it is positive at $-a$, contradicting (3) with an overall change of sign. If $a=36^\circ$ then $b=36^\circ$, and the only zeros are $-36^\circ,0,36^\circ$. The two nonzero columns on the end directions are independent and cannot cancel. Therefore $S\ge72^\circ$, and equality requires the entire interval to be in one open quadrant.

Combining with (2) gives $r\ge4$. Since $f\ge2$, (1) leaves no room for any $H_j$ with $j\ne0$. Thus the remaining graph is $G$ itself. Each of its bounded faces is a tile, since the removed component can reach the frame without crossing $G$. We have

$$
 f+r\le7.
$$

Write $l$ for the number of steps of the outer walk of $G$, counting bridges twice. Each chain contains at least three steps, including the two exits, since the exit roots are distinct.

## 2. A direct exclusion through six pieces

If $N\le6$, necessarily $f=2,r=4$. Degree counting gives $3v\le2e+4$, hence $v\le6$. The two bounded faces each have at least four steps, so they must share an edge. Convex tiles can share at most one elementary step. Indeed their intersection is collinear and the relative interior of a shared interval has both sides occupied, allowing no additional junction. Thus there are exactly six vertices and two genuine quadrilaterals. Each vertex has degree three including exits, so the four vertices off the shared edge are exit roots.

At both ends of the common edge the two face angles sum to at least $180^\circ$, as the remaining sector is a convex corner. If both tiles are parallelograms, the two sums add to $360^\circ$, so both equal $180^\circ$. Their union is convex and the internal edge cancels in both closure equations. An oblique exit remains, contradicting minimality.

At least one tile is therefore of type II. In either tile the edge opposite the common edge joins two exit roots. This edge must be oblique. Otherwise the two outward exits have equal increments, hence identical directions, and the three-step chain has $S=180^\circ$. Together with three other chains turning by at least $72^\circ$ this exceeds (2). By the three-step lemma the two exit roots of the type II tile have values in the class of that tile. All its increments belong to the same plane, including any zero increments. Hence both endpoints of the common edge are in that plane too. A second type II tile has the same class by the shared edge. For a parallelogram the opposite edge is parallel to the shared edge, and its two exit roots again have values in that plane by the three-step lemma. This puts all six values in a single $W_c$, a contradiction.

The rest of the proof raises the lower bound by one piece.

## 3. Short chains and a turning inequality

Take the outward direction of an exit modulo $90^\circ$, with residue $t$ in $(0,90^\circ)$. Number the five open intervals of length $18^\circ$ by $0,1,2,3,4$ in increasing order. Call the first **low** and the last **high**. If a chain starts and ends at exits of residues $t,t'$, then

$$
 t'\equiv t-S\pmod {90^\circ}.
$$

The reversal on the incoming exit has no effect on this congruence. When $S=72^\circ$ the chain remains in an open quadrant, so it goes from high to low.

### Three steps

If the middle step is frame-parallel then $S=180^\circ$ and $t'=t$, as in §2. Otherwise all three increments are nonzero. Their directions agree modulo $36^\circ$. No two can be parallel, since independence of distinct columns would then force all three parallel, and consecutive turns are strictly below $180^\circ$. Three parallel steps could only point the same way. Thus the turns $x,y$ lie in $\{36^\circ,72^\circ,108^\circ,144^\circ\}$.

Project onto the first complex coordinate in (1) of the main paper. After a common rotation, the directions can be written as $t,t-x,t-x-y$. The three signed two-row minors give the unique dependence up to scale. Multiplying them by a common nonzero factor, positivity of the lengths requires

$$
 \sin2t\sin3y,\quad -\sin2(t-x)\sin3(x+y),\quad
 \sin2(t-x-y)\sin3x
$$

to be nonzero and all of one sign. These signs are constant on each of the five open intervals. Testing the sixteen pairs of turns on each interval gives the following necessary possibilities.

| Start interval | $(S/36^\circ,\ \text{end interval})$ |
|---:|---|
| 0 | $(7,1)$ |
| 1 | $(3,0),(7,2)$ |
| 2 | $(6,0),(7,3)$ |
| 3 | $(4,0),(6,1),(7,4)$ |
| 4 | $(2,0),(3,3),(4,1),(6,2)$ |

At an interior interval boundary the nonzero sines keep their signs under small perturbations in both directions. Both adjoining tests must pass. In particular a turn of $108^\circ$ requires a high start or a low finish.

### Four steps

Write $x,y,z$ for the three clockwise turns, now allowing zero. For $S\le144^\circ$ we will use these restrictions.

1. Low to high implies $S>108^\circ$, $y>72^\circ$ and $x,z<36^\circ$.
2. Low to low with $S\le108^\circ$ implies $36^\circ<z<72^\circ$, $y+z>72^\circ$ and $x<36^\circ$. For high to high interchange $x,z$.
3. If $S\le108^\circ$, a low start forces a low finish and a high finish forces a high start.

Here is the finite sign proof of the first two assertions. Lift the initial direction to $(0,18^\circ)$. By $72^\circ\le S\le144^\circ$, the final direction is in $(-90^\circ,-72^\circ)$ for a low finish and $(-108^\circ,-90^\circ)$ for a high finish. Take one unit to be $18^\circ/5$. Keep each of the four angles' integer multiples of $18^\circ$ and replace its residue as follows. Leave zero fixed. Replace the distinct positive residues, in order, by the first available entries of $1,2,3,4$ units. Equal residues stay equal.

This operation preserves every comparison of an angle or an angle difference with a multiple of $18^\circ$. In particular it preserves the signs in (3) for $a,b$ taken among the angles, zero or the smallest positive residue. It also preserves all turn comparisons in assertions 1 and 2. Thus the finite list covers the continuous problem, including ties and straight steps.

In the transformed units the four angles in increasing order have the form

$$
 (d,v,w,a),\qquad d=b-25-5i,\qquad a,b\in\{1,2,3,4\},\qquad
 d\le v\le w\le a .
$$

Here $i=0,1$ means low or high finish, respectively. We allow all ordered integers $v,w$ in that range, even if their ranks have gaps. Let $\sigma(n)$ be the sign of $\sin(2\pi n/100)$. For each $A,B$ drawn independently from $d,v,w,a,0,1$ form the four signs

$$
 \sigma(2s)\sigma(5(s-A))\sigma(2(s-B)),\qquad s=d,v,w,a .
$$

Reject the tuple if for any such test exactly one strict sign occurs. A zero on all four columns gives no rejection. The [integer check](../../Code/Five-and-Nine/signs.py) gives

| Finish | Tuples tested | Retained | Inequalities on the retained tuples, in units |
|---|---:|---:|---|
| Low | 5,636 | 63 | $10<z<20,\ y+z>20,\ x<10$ |
| High | 7,956 | 26 | $x,z<10,\ y>20,\ a-d>30$ |

Here $x=a-w$, $y=w-v$, $z=v-d$. These necessary tests do not certify a positive-length realization. Reflection followed by reversal gives the high-to-high statement.

For assertion 3 assume a low start and $S\le108^\circ$. The final direction is negative. If below $-90^\circ$ it would be high, contradicting assertion 1. If in $[-72^\circ,0)$ use the projection

$$
 \sin2\theta\,\sin5\theta\,\sin2(36^\circ+\theta).
$$

It is nonnegative throughout the chain's interval and strictly positive at the initial step. The last direction cannot be an axis. The remaining possibility is a low finish. Reflecting and reversing gives the other implication.

### Summing over the exits

Give the five intervals the respective weights $g=0,2,1,1,3$ and give interior boundaries the mean of the two adjoining values. To a chain assign

$$
 B=180^\circ-S+36^\circ\bigl(g(t')-g(t)\bigr).
$$

The weights telescope, so (2) gives $\sum B=360^\circ$. Every chain has $B\le216^\circ$. On three steps the first table gives $B\le0$, also at endpoints by averaging. On four steps $B<180^\circ$. This follows at once when $S>144^\circ$. For smaller $S$, a weight increase at most two suffices except possibly at $S=72^\circ$, which always goes high to low. A larger weight increase requires low to high, hence $S>108^\circ$ by assertion 1.

The total number of steps over all chains is $l+2r$. The excess over three per chain is therefore $l-r$. If this were at most two, the only contributions beyond three-step chains would be at most two four-step chains or one five-step chain. Neither possibility can supply $360^\circ$. We have proved

$$
 l-r\ge3. \tag{4}
$$

## 4. The last two cycle ranks

### Two bounded faces

Here $f=2$ and $r\le5$. If the two faces share an edge, they share just one step by §2. Apart from its two endpoints, every outer vertex has degree two in $G$ and requires an exit. This gives $l-r\le2$. If there is no common edge, the two cycles meet at most in a vertex or are joined by a bridge path. Each has at least three degree-two vertices and thus needs at least three exits. Both cases are impossible.

### Three bounded faces

Here $f=3$, $r=4$ and $e=v+2$. From $3v\le2e+4$ we have $v\le8$. Each bounded face has at least four steps, so

$$
 7\le l\le2e-12=2v-8\le8. \tag{5}
$$

There is no three-step cycle. To see why the face bound alone needs this extra argument, suppose a triangular circuit surrounds $k$ vertices and $d$ edges other than its boundary. It surrounds $d-k+1$ faces. Hence

$$
 4(d-k+1)\le2d+3,\qquad 3k\le d+\binom{k}{2}.
$$

The latter counts incidences at the inner vertices, counting edges between two of them twice. Thus $d\le2k-1$ and $k\ge4$. But at most three bounded faces give $d\le k+2$, so $2d\le2k+4\le3k$. No end of an internal edge is available to join the circuit, a contradiction.

If $G$ has a bridge, each side contains a cycle and the outer walk has length at least ten. With no bridge, a repeated vertex splits the outer walk into two closed walks of at least four steps each. Equality at eight requires $v=8$ by (5) and hence degree three at every vertex after adding exits. A cut vertex incident with both closed walks needs degree at least four. Thus the outer walk is a simple cycle. We have $v=8$ and all degrees including exits equal three.

### Eight outer steps

There are two chords with distinct endpoints dividing the octagon into three quadrilaterals. On the middle quadrilateral the two shared edges are opposite. At either end of each chord the two adjacent face angles sum to at least $180^\circ$. Two parallelograms sharing a chord would merge as in §2, contradicting minimality. On a type II tile the $144^\circ$ angle must be at an endpoint of the chord. Otherwise the neighbor would have two adjacent angles of at least $108^\circ$, impossible for either type.

The middle tile cannot have its single obtuse angle on both opposite chords, so it is a parallelogram. The end tiles are of type II and have the same class, since the two chords are parallel. In each end tile the edge between the exit roots is oblique, as otherwise one chain would turn by $180^\circ$ and the other three by at least $72^\circ$ each. The three-step lemma therefore puts the values at both roots in the class of that tile. Its other edges propagate the class to the chord endpoints. This accounts for all eight vertices, contradicting the component lemma.

### Seven outer steps

The sole interior vertex $O$ has three spokes to outer vertices. There are no further chords. The three faces have four, four and five steps. Label the outer cycle

$$
 p,a,q,b,r,c,d
$$

in order, now using $r$ for a vertex. The spokes go to $p,q,r$ and the exits are at $a,b,c,d$. Let $A=paqO$, $B=qbrO$, $C=rcdpO$, allowing a straight angle in $C$. The chain from $c$ to $d$ has three steps. The others have four steps each.

The three-step chain must turn by $72^\circ$. Indeed the budget of $360^\circ$ leaves it at most $144^\circ$. If it turned by $144^\circ$, each other chain would turn by $72^\circ$, but successive high-to-low chains cannot meet. If it turned by $108^\circ$, all other turns would be at most $108^\circ$ each. The three-step table forces a low finish or high start. In the first case propagate low forward around the other three chains by assertion 3. In the second propagate high backwards. Neither two low ends nor two high ends can have residues differing by $108^\circ$ modulo $90^\circ$. The table leaves just $72^\circ$.

Thus $c$ is high and $d$ low. From $d$ back to $c$ at least one chain must exceed $108^\circ$ by assertion 3. Two such chains would exceed the total budget. Propagating low forwards and high backwards shows that the unique long turn goes low to high. Each other four-step chain is low to low or high to high.

Denote the angle of face $A$ at $O$ by $A_O$, and similarly elsewhere. We have

$$
 A_O+B_O\ge180^\circ,\qquad A_q+B_q\ge180^\circ .
$$

If both $A,B$ are parallelograms, merge them. If both are of type II, their two obtuse angles must occur one each at $O,q$. Then $A_p=B_r=72^\circ$ and $A_q+B_q=216^\circ$. At each spoke root the middle turn of the corresponding four-step chain is the sum of its two inner angles minus $180^\circ$. All three middle turns would be at most $72^\circ$, even allowing a straight angle in $C$. This contradicts the low-to-high requirement.

After reflection and reversal if necessary, $A$ is a parallelogram and $B$ of type II. Put $t=A_O=A_a$. Then

$$
 180^\circ-B_O\le t\le B_q .
$$

It follows that $B_r=B_b=72^\circ$ and the middle turn through $q$ is $y=B_q-t\le36^\circ$. The middle turn through $r$ is at most $72^\circ$. The low-to-high chain must therefore go through $p$ from $d$ to $a$. The next two chains are high to high.

Write $x$ for the first turn on the chain through $q$. At the exit root $a$, the angle $t$ is the sum of $x$ and the last turn on the chain through $p$, since the two outside sectors and $t$ make a full turn. The four-step restrictions give $t<72^\circ+36^\circ=108^\circ$. On the other hand $B_q=t+y\ge x+y>72^\circ$. This forces $B_q=144^\circ$, hence $t=144^\circ-y\ge108^\circ$. The contradiction finishes the proof. $\square$

## 5. A restriction at eight pieces

The preceding argument does not exclude all eight-piece tilings. It does exclude one possible outer cycle. Suppose a least counterexample has $N=8$ and a nonzero component with $f=r=4$. By (1) no other component besides $H_0$ remains after deleting $G$, and $f_0=0$. Thus all the arguments for (4) still apply. Now $e=v+3$ and $3v\le2e+4$, giving

$$
 v\le10,\qquad 7\le l\le2e-16=2v-10\le10 .
$$

If the outer walk is a simple ten-cycle, all ten vertices lie on it and all have degree three with exits included. The four bounded faces are quadrilaterals. Three chords with pairwise distinct endpoints divide the cycle, so a face meets at most two chords and any two on one face are opposite. The adjacency graph across the chords is a tree on four vertices of degree at most two, hence a path.

On each type II face the obtuse angle must lie on every shared chord, by the adjacent-angle argument of §4. The two middle faces of the path both have opposite shared chords, so both are parallelograms. They merge across their common chord as in §2, leaving oblique exits. This contradicts minimality. The conclusion here concerns only this ten-cycle configuration.

[Back to the theorem](Five-and-Nine.md) · [The two constructions](Five-Nine-Constructions.md)
