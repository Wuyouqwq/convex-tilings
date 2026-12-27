# Two obstructions for composite regions of Reid tiles

Use the Reid quadrilateral $H$ of area $7/2$ in [Common approximation](Joint-Approximation.md). An integer rectangle $U\times V$ tiled by $H$ satisfies $7\mid UV$. Whether $3\mid UV$ is necessary in general remains open. The result here assumes that the tiling has been grouped into particular **simple orthogonal regions with integer vertices**. Subdivide at all T-junctions. There is no assumption that every tiling admits such a grouping.

A star is a $4\times4$ square missing its southwest and northeast unit corner squares, or a rotated or reflected copy. Its area is fourteen. A straight chain of length $k\ge1$ has area $21+7k$ and the boundary word specified below. This formulation needs only the boundary word and area, so the internal decomposition of a chain may be arbitrary. A $3\times7$ or $7\times3$ six-tile rectangle is allowed in any number. More generally one may add any region with trivial boundary word and area divisible by three.

**Results.**

* When all stars and chains use one compatible orientation class, the number of stars equals the sum of the chain lengths. In particular $3\mid UV$.
* When there are no chains, there are no stars either, even with unrestricted orientations. Likewise chains without stars are impossible in arbitrary orientations.

## Boundary words

In $G=\langle a,b\mid a^7=b^7=1\rangle$ label unit east and north steps $a,b$ and the reverse steps by inverses. Read each boundary counterclockwise up to cyclic starting point. The outer rectangle word is trivial since $7\mid UV$. Cutting along a tree of paths from a basepoint to the individual faces, the internal steps cancel with their reverses. Thus a product of conjugates of the region words is the identity.

The two star orientations give

$$
R=a^3b^3a^{-1}ba^{-3}b^{-3}ab^{-1},\qquad
R'=\tau(R^{-1}),\qquad \tau(a)=a,\quad \tau(b)=b^{-1}.
$$

Combine consecutive powers of the same generator into a single syllable. The standard chain word is

$$
w_k=a^4(ba^3)^{k-1}ba^6b^3a^{-4}(b^{-1}a^{-3})^{k-1}b^{-1}a^{-6}b^{-3}.
$$

Set $A=a^3,\ t=bA,\ D=ab^{-3}A^{-1}$ and $[x,y]=xyx^{-1}y^{-1}$. Multiplying and combining adjacent powers gives

$$
A w_k A^{-1}=[t^k,D^{-1}],\qquad
[t^k,y]=t^{k-1}[t,y]t^{1-k}[t^{k-1},y].
$$

Since $w_1$ is a cyclic shift of $R^{-1}$, a chain contributes $k$ conjugates of $R^{-1}$. Rotating or reflecting a chain and its accompanying star applies the same change of generators, with word inversion for reversed orientation. The compatible alternatives are therefore $R$ for stars and $R^{-1}$ for chain factors, or $R'$ and $(R')^{-1}$ throughout.

We prove that an identity among conjugates of $R^{\pm1}$ contains equally many of each sign, and that a nonempty identity among conjugates of $R,R'$ is impossible. The first assertion gives the desired count and area remainder $2\#\mathrm{stars}+\sum k\equiv0\pmod3$. Inverting an identity gives the chain-only case of the second assertion.

## A spherical counting argument

Suppose an assertion fails and minimize the number of factors in a counterexample. Place the cyclic words on the coherently oriented boundary circles of a punctured sphere. Join presentation complexes of the two cyclic groups by an interval with basepoint at its midpoint. Map the punctured sphere into this space, taking each syllable from the midpoint to its corresponding complex and back. To obtain the map, cut along paths to the holes, read the conjugators along these paths and fill the remaining disk using the identity.

Take the transverse inverse image of the midpoint, a system of arcs and circles. Cut along any circle and cap by constant disks. For the first assertion at least one side retains an imbalance, for the second at least one side is nonempty. Minimality removes all circles separating holes, and a disk without holes can be replaced by a map into one side. Collapse each hole to a vertex with eight incident ends. Every complementary region belongs to one cyclic group, with exponent sum zero modulo seven on its oriented boundary.

If the graph is disconnected, join two of its components incident to one region. Cut an arc in each component and reconnect the ends across a narrow band in the region, matching the two sides of each color. The two boundary components of the region merge, and the opposite regions merge, preserving their exponent conditions. No cut edge is a bridge since the component degrees are even. Repetition gives a connected graph with disk regions. The new regions can still be mapped into the cyclic complexes because their boundary sums vanish.

Pass to the dual spherical map. Its faces are octagons, allowing repeated vertices and multiple edges. Vertex types $a,b$ alternate around each face. Exponents around a vertex sum to zero modulo seven, excluding degree one. At degree two the exponents are opposite. In the first assertion a meeting of $R$ and $R^{-1}$ at such a vertex aligns both cyclic words inversely, since the four exponents for a given generator are distinct. Merge the two holes along the adjacent arc and freely cancel the merged word. Capping it removes two opposite factors and preserves the imbalance, contradicting minimality.

No two degree-two vertices are adjacent. Otherwise a consecutive pair of syllables would cancel against its reversed pair on the next face. After the preceding cancellation argument the first assertion needs only equal signs. For the second, the consecutive exponent pairs beginning with $a$ in $R,R'$ are respectively

$$
(3,3),(-1,1),(-3,-3),(1,-1),\qquad
(-1,-3),(3,1),(1,3),(-3,-1).
$$

None is the negative reverse of a pair beginning with $b$ in either word. Simultaneous inversion handles two negative signs.

Let $v_d$ count degree-$d$ vertices and let $E_0$ count edges with both endpoints of degree at least three. Since $8F=2E$, Euler's formula gives

$$
E_0=E-2v_2=v_3-\sum_{d\ge5}(d-4)v_d-8. \tag{1}
$$

## One orientation class

At a degree-three vertex the exponents must all have the same sign and absolute values $3,3,1$. Reverse signs to take them positive. In $R^{\pm1}$ the neighbors of exponent $3$ on a face are $\{-1,3\}$, and those of $1$ are $\{-1,-3\}$. The edge between the two $3$ corners cannot end at degree two. At most one of the other two can do so because the $1$ corner has only one neighboring $-3$. Thus every degree-three vertex contributes at least two ends to $E_0$. This gives $E_0\ge v_3$, contradicting (1).

## Stars in both orientations

Use just $R,R'$. Order the corners at a vertex so that the successor on one face meets the predecessor on the next. Rotate axes to make the vertex type $a$, exchanging the star orientations if necessary. The triples of predecessor, current exponent and successor for positive entries are as follows. Negate a whole triple for its negative.

| Symbol | Predecessor | Exponent | Successor |
|---|---:|---:|---:|
| $A$ | $-1$ | $3$ | $3$ |
| $B$ | $-3$ | $3$ | $1$ |
| $C$ | $-3$ | $1$ | $-1$ |
| $D$ | $1$ | $1$ | $3$ |

An edge ending at degree two requires the successor and next predecessor to be opposite. Counting those adjacencies in each cyclic order gives

| Order | $AAC$ | $ABC$ | $BAC$ | $BBC$ | $AAD$ | $ABD$ | $BAD$ | $BBD$ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Maximum | 1 | 1 | 2 | 0 | 0 | 1 | 2 | 1 |

Only $BAC,BAD$ and their negatives can contribute fewer than two ends to $E_0$. For each actual deficit follow the edge between $B,A$ through its degree-two endpoint and out along the next edge. On the $B$ face the successive values are $3,1,1$ and backwards on the $A$ face they are $3,-1,1$. The destination therefore contains the adjacent pair $C,D$ with equal exponent one, or their simultaneous negatives. Its degree is at least four. Assign the missing end to that pair.

Each such pair can receive only once, since the reverse two-edge path is unique. Pairs share no corners since $C$ comes first and $D$ second, likewise for the negative pair. Thus a degree-$d$ vertex with $d\ge5$ receives at most $\lfloor d/2\rfloor\le2(d-4)$ assignments. At degree four every assignment is offset by an actual $E_0$ end. For one assignment write the order $C,D,X,Y$. If all other edges led to degree two then the predecessor of $X$ would be $-3$ and the successor of $Y$ would be $3$. Both current values would be positive, yielding a total of four, six or eight, never divisible by seven. Two assignments require $C,D,-C,-D$, and neither remaining edge can lead to degree two.

Consequently $2E_0\ge2v_3-2\sum_{d\ge5}(d-4)v_d$, still contradicting (1).

## Where this stops

Chains that change their end pattern need not have the word $w_k$. For instance two possible cap paths have words $\ell_0=ba^{-3}b^{-3}a^4b$ and $\ell_1=a^{-1}b^{-4}a^3b^3a^{-1}$. A transition can leave a conjugate of $\ell_0\ell_1^{-1}$, cyclically reduced of length ten. Also, when both orientations and both signs occur, consecutive degree-two vertices may no longer be excluded. Equation (1) then loses its first equality. Neither argument establishes the general three-divisibility assertion.
