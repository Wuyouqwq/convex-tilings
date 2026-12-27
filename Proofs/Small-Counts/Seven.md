# Seven orthogonal copies and the corners of the box

Continue the [orthogonal argument](Orthogonal.md) at unit scale. We have a nonrectangular hypothetical prototype, four corner tiles, and three other tiles, each touching at most one wall. At least one wall has two pieces. Such a wall uses different prototype axes, so the placements are mixed. The matrix sum $V$ has no zero entry and $|\det V|=7$. At a four-to-three split all total section lengths are multiples of $1/7$. At a five-to-two split the two minority matrices agree.

Call a box corner **occupied** if it belongs to the tile. The four corner placement matrices cannot sum to zero. Otherwise the three remaining matrices would either give a zero entry or a determinant of magnitude at most five. There are at least two distinct corner sources. Indeed, with just one, its two arms sum to one and have unequal lengths. In cyclic order an outgoing long arm cannot be followed by an outgoing short one, since two long arms would face each other. Thus all four placements differ successively by a quarter-turn, giving zero sum.

Whenever both ends of a box side are occupied and one is used as a source, wall connectivity fills the side.

## Adjacent sources

If all box corners are occupied, opposite sources would fill the whole boundary. Hence in this case there are just two adjacent sources, both incident arms are full at each and the two spans sum to one by a two-piece wall. This case has no gaps. Treat it together with the case of exactly two occupied box corners, adjacent to each other.

Call their common side the base, of length $a$, the perpendicular span $h$ and the two perpendicular arms $b\ge c$. The numbers of walls with two bases and with two perpendicular arms agree. If each wall has one base, all four bases run in the same cyclic sense. Their inward normals cancel, so the remaining three tiles must use both base axes since $V$ has no zero entry. This forces the four-to-three split.

**No gaps.** Every wall has one base and $b=c=1-a$. Take counterclockwise outgoing bases. The arms at their far endpoints are

$$
\{a\}\times[0,b],\quad [a,1]\times\{a\},\quad
\{b\}\times[a,1],\quad [0,b]\times\{b\}.
$$

If $a<b$ these enclose $[a,b]^2$, too small to contain a tile, although a tile interior must enter it and cannot cross its boundary. If $a>b$, an interior horizontal base strictly crosses both abscissae $b,a$, since no remaining tile touches a wall. To miss the vertical arms its height lies in $[b,a]$. The corresponding vertical base must then cross it. Equality $a=b$ is excluded by the half-length bound.

**A gap estimate.** With gaps there are only two occupied corners and $h>b$. Put the bottom left tile's base on the bottom, its short arm $c$ on the left. If the left gap is $[c,e]$ with $e\le b$, then

$$
h\le a. \tag{G}
$$

Suppose $h>a$. The tile $T$ filling the lower end of the gap cannot use its long arm. Using its short arm would place its long arm at $x=a$ overlapping the bottom left arm $[0,b]$ on the same side. Using the base places its whole box below height $b$, so it cannot pass that arm to reach $x=h$. Thus it contacts by the side opposite its base, in a box $[0,h]\times[t,t+a]$ with $0<t<c$, since neither contact endpoint is a box corner and $T$ misses bottom. Join a point inside the wall contact through the tile interior to its first crossing of $x=a$. This arc cuts off the bottom left tile in the strip $0\le x\le a$ below a maximum $M<t+a$. Hence $h\le M<t+a$. But the arm pointing left from $(h,t)$ has length at least $c$, and $h-c<a<h$, $0<t<b$, so it crosses the bottom left tile's long arm. This proves (G).

**One base on each wall, with gaps.** Both sources occur, so a two-piece wall must use the longer arm and $a+b=1$. Put a gap on the left with bases running counterclockwise. The gap is $[c,b]$, and (G) gives $a\ge h>b$, so $a>1/2$. Its lowest filling tile again cannot use the short arm by overlap, and neither the long arm nor the base fits. Thus its full base is at $x=h$. Just to the left of that line it supplies $a$. The bottom left, top left and top right tiles are present, as is a remaining tile with horizontal base, whose box starts at most at $b<h\le a$. The total is at least $a+4/7>1$.

**Two bases on one wall.** Now $a<1/2$. Some mixed wall is filled by two arms. If $a+c=1$, the wall with two perpendicular arms would receive at least $2c>1$. Thus $b=1-a>1/2$. A wall with two perpendicular arms cannot use two long ones, or two short ones since the far long arms would overlap on the same side. Its pair is $b,c$, with $b+c<1$, and the two tiles are half-turn images. Two such walls would cancel the four corner matrices. Hence there is one double-base wall, say the bottom, and one double-arm wall.

If the latter is the top, the top tile whose far arm has length $b$ puts that arm at height $1-a=b$. It blocks the bottom tile on that side from reaching its height $h>b$ within its width $a$. Otherwise put the double-arm wall at left. Only the top right base is vertical. A long inner arm of the top left tile at $x=a$ would block the top right tile in the top strip of height $a$ from reaching $x=1-h<a$. Thus the bottom left tile has long inner arm and short outer arm. The left gap is $[c,a]$, and (G) gives $h\le a$, impossible.

## Three occupied corners

Write $A=(0,0),B=(w,0),C=(0,h)$ with $w\ge h$. At least two sources occur, so $AB,AC$ are full. The vertical arm at $B$ has length $b<h$, the horizontal one at $C$ length $c<w$. A two-piece wall gives $w>1/2$. If $w=h$ every wall needs a short arm, forcing all four sources to be $B$ or $C$. Each tile would contain its opposite box corner, contrary to the alternating-arc test on any wall.

If two adjacent tiles both have wall span $w$, the same test requires one source to be $A$, and its neighbour can only use the short arm $c$ of $C$. Put this wall at bottom with $A$ on the left. The right tile has a full top arm $[1-w,1]$ at $y=h$. A tile must fill some of $[w,1-c]$ since equal axes cannot fill the wall. If vertically long, its bottom contact has an endpoint with a vertical arm of length $w$, crossing the right tile's top arm. If horizontally long, its bottom contact must be $c$ and its full top arm overlaps that same arm from the same side.

Thus every wall has one span of each kind. Reflect to make outgoing arms use the long axis. A two-piece wall gives $w+h\ge1$. If strict, any $A$ or $C$ receives an incoming arm of length $h$, so its predecessor must be $C$. At least one $A$ or $C$ occurs, forcing all four to be $C$ by iteration. Hence $w+h=1$.

There is a gap, since otherwise only $A$ occurs. Put any gapped wall $X\to Y$ at bottom, with $X$ on the left. A vertically long filling tile has a full vertical arm at $x=d$ starting from its contact and running to height $w$. If $d<w$, then $X=C$ and the arm crosses the left tile's full top arm at height $h$. If $d>w$, then $Y=B$ and the arm from $(d,w)$ overlaps the right tile's top arm $[w,1]$ on the same side. For $d=w$, extending left gives $X=C$ and overlap just southwest of $(w,h)$. Extending right reaches the right wall, forbidden for a filling tile.

Every filler is therefore horizontally long with box $[u,u+w]\times[0,h]$, $0<u<h<w$. If $X=B$ the full vertical arm at $x=w$ cuts through this box from top to bottom, blocking the filler. Thus $X=A$ or $C$. The left tile has a full horizontal arm $[0,w]$ at top or bottom. The filler's full vertical arm must be at its right end, since at $u$ its interior would overlap the left tile. There is only one filler. Coincident right arms overlap and distinct right arms separate one filler from part of its box.

The full horizontal arms of the left tile and filler must be at different heights since $2w>1$. The two tiles are half-turn images with bottom lengths $w,c$ in either order. Therefore $Y=B$, $b+c=h$, and they enclose the boundary of $[0,w+c]\times[0,h]$. Any further tile entering would have to lie entirely there and touch bottom because its height is at least $h$. Hence

$$
h(1-b)=2/7.
$$

Every $C$ is followed by $B$, since $C$ always starts a gap. The four corner tiles and the filler give three horizontal and two vertical placements. In a five-to-two split the top left corner cannot be $C$ because its successor $X$ is not $B$. The bottom right $B$ and the top left $A$ or $B$ then send the directed short axis $AC$ respectively left and right, contradicting identical minority matrices. In a four-to-three split $h$ and $b$ are wall contact lengths on the seventh grid. But $(7h)\,7(1-b)=14$ has no factorization with both factors integers from one to six.

## Two opposite occupied corners

Both are used, so each box side has just one nonfull contact arm. The larger span exceeds $1/2$. No adjacent pair can both take that span along the same wall by the alternating-arc test. Thus the spans differ and every wall receives the larger span exactly once. Outgoing arms all follow the same prototype axis.

Put a two-piece wall at bottom with the left piece at least as long as the right. Use the bottom left tile $P$ as prototype in $[0,w]\times[0,h]$, with sources $O=(0,0),Q=(w,h)$. Write $a,b,c,d$ for bottom, left, top and right arms. If the bottom right corner comes from $Q$, the right tile is $TP$ for

$$
T(x,y)=(y+1-h,w-x).
$$

Then $a+d=1$, giving $a>1-h$ and $d>1-w$. The arm $\{1-h\}\times[w-1,w-1+d]$ of $T^2P$ crosses the bottom arm of $P$ strictly, so their interiors intersect.

This is impossible for a quarter-turn $T$. Write $\Omega=\operatorname{int}P$. Disjointness of $\Omega,T\Omega$ implies that $\Omega\cup T^2\Omega$ misses its quarter-turn image. The rotation centre lies outside $\Omega$. A point in $\Omega\cap T^2\Omega$ and its diametrically opposite point both lie in $\Omega$. Join them there by a polygonal arc and append its half-turn image. The resulting loop winds an odd number of times around the centre, since the first arc changes argument by an odd multiple of $\pi$. Subdivide at crossings and overlap endpoints, discard backtracking and decompose into simple circuits. Some circuit surrounds the centre. It and its quarter-turn image are disjoint and both surround the centre, hence strictly nested, impossible after four rotations.

Every two-piece wall therefore uses the same source at its two ends. On our chosen wall $a+b=1$, $a\ge b$. The outgoing and incoming lengths are $(a,b)$ at $O$ and $(c,d)$ at $Q$. A transition $O\to Q$ occurs. Rotate it to the left wall, with the upper corner giving $a$ and the lower $d$. Distinct sources cannot fill it, so $d<b$, with gap $[d,b]$. The lower corner tile is $B=-P+(w,h)$.

A filler uses $c$ or $d$, since its contact is shorter than $b$. As $w,h>b$, its occupied box corner must be at the lower endpoint of that contact, at height $t$. Using $d$ would place it at $B+(0,t)$, overlapping the arm of length $b$ at $x=w$ on the same side since $0<t<b$. Thus the uppermost filler uses $c$. Its diagonal arc joins $(0,t)$ to $(h,t+w)$ while the upper corner tile's arc joins $(0,1)$ to $(h,1-w)$. Since $1-t=a+c<2w$, their ends alternate in the strip of width $h$. This is the final contradiction.

The prototype must be rectangular. The [rectangular weight argument](Foundations.md) gives seven parallel strips.
