# A convex pentagon with angle sequence 24756 cannot tile a parallelogram

**Theorem.** Let a convex pentagon have vertices $A,B,E,C,D$ in cyclic order, with respective interior angles $2,4,7,5,6$ in units of $\pi/8$. No finite collection of similar copies of this pentagon tiles a parallelogram with nonempty interior. Here a tiling means that the closed tiles cover the parallelogram exactly and have pairwise disjoint interiors. Reflections, partial edge contacts, and multiple tiles meeting at a point are allowed. The parallelogram may be a rectangle.

**Proof.** Suppose such a tiling exists. We first use the boundary of the parallelogram to find contacts that must occur, then normalize the minimum scale associated with one class of contacts to one. The proof compares actual lengths throughout. We distinguish two cases according to the relative lengths of $CD$ and $AD$. Both use the same restrictions on small tiles and the same rules for tracing contacts back from the $C$ end to the $B$ end.

## 1. Reading angles along a line

Normalize the prototile by $BE=1$ and put

$$
 r=EC,\quad s=CD,\quad w=AB,\quad \ell=AD,\quad
 q=\cos(\pi/8)+\sin(\pi/8)=1/\sqrt{2-\sqrt2},\quad \delta=\sqrt2-1.
$$

Orient $AB$ horizontally to the right and traverse the boundary counterclockwise. The successive edge directions are $0,4,5,8,10$ in the same angular units. Closure gives

$$
 \ell=\sqrt2+qr,\qquad w=1+s+qr=\ell+s-\delta . \tag{1}
$$

Thus $w>\max(1,r,s)$, $\ell>\max(1,r)$, $\ell/w<\sqrt2$, and $r\ell<w^2$. The last inequality follows from $(1+qr)^2-r\ell=1+(2q-\sqrt2)r+q(q-1)r^2>0$. We shall need only the bounds $1.3065<q<1.307$, which follow by squaring the radical expression.

A capital letter $X$ denotes a tile, and $x$ or $u_X$ denotes its linear scale relative to the prototile. Write $X.CD$ for the entire edge directed from $X.C$ to $X.D$. Two edges are said to abut or face each other if they are in contact along a segment of positive length on a common ray. Abutting edges have a common start if they issue from the same point in the same direction. Equality of directed edges means that both their initial and their terminal points coincide. Expressions such as $DCC$ specify only the multiset of angles. We call $AB$ and $AD$ the two **arms**, both directed from $A$.

### 1.1. Protected angles and carrier edges

A tile vertex in the relative interior of another tile's edge is a **T-junction**. We call the latter edge the **through edge** and its supporting line the **axis**. The through edge is unique, since otherwise the two inward half-planes would overlap or already fill a full turn. An interior junction with no through edge is a **full vertex**. The only decompositions of a straight angle into tile angles are

$$
 BB,\quad AD,\quad AAB,\quad AAAA .
$$

This applies both on the side of a T-junction occupied by tile vertices and at noncorner points of the boundary. Two consecutive corner angles of the parallelogram also sum to a straight angle. Thus $C$ and $E$ occur neither on the boundary nor in the relative interior of any edge. We call them **protected angles**. The full vertices containing a protected angle are precisely of the following types:

$$
 AEE,\quad BCE,\quad AACE,\quad DCC,\quad ABCC,\quad AAACC . \tag{2}
$$

In particular, $D$ and $E$ cannot coincide. When two edges have a common start, a protected endpoint of one prevents the other from extending beyond it. We can infer coincidence of the endpoints directly from protection only when both endpoints are protected.

An edge $BE$, $EC$, or $DC$ is a **carrier edge** if it contains an entire arm of a tile on the opposite side, directed from $A$ toward a protected endpoint of the edge. The tile to which the carrier edge belongs is its **parent tile**. The arm may start in the relative interior of the edge or stop short of its protected endpoint. Either direction is allowed on $EC$, whereas on $BE$ and $DC$ the arm must point toward $E$ and $C$, respectively.

Only $AB$ and $AD$ can lie along the boundary. If $D$ occurs at a noncorner boundary point, the straight-angle decompositions force $DA$ to lie on the boundary. For every tile edge on the boundary, count $+1$ at its $A$ end and $-1$ at its other end. The total is zero. At an acute corner of a nonrectangular parallelogram there can only be a single $A$. An obtuse corner cannot consist of a single $D$, since this would put $DC$ on the boundary. Thus the acute corners contribute four in all, and each obtuse corner, of type $AB$ or $AAA$, contributes a nonnegative amount. A corner of a rectangle cannot consist of a single $B$, so all four corners are of type $AA$ and contribute eight in all. Among noncorner boundary points, only $BB$ can contribute negatively. Hence a $BB$ must occur in the interior of a side of the parallelogram. There the two $BA$ edges run along the boundary, and the two $BE$ edges have a common start and end. At their common $E$, an $A$ fills the remaining angle, with its arms running along the two $EC$ edges toward $C$. Both edges are therefore carrier edges, and one carries an $AB$.

### 1.2. Arms that stop short and the ensuing contacts

Trace the contacts on the opposite side of an entire edge. At a protected angle, a full vertex, or a T-junction with a different axis, the opposite edge cannot extend farther. If two collinear segments meet and an edge on the opposite side passes through their junction, that edge must straddle the junction, with no change of edge there. If a $B$ reaches $X.A$ along $X.BA$ and $X.AD$ lies on the through axis, then the $B$ must lie between two $A$ angles, and its $BE$ faces an $A$. Knowing only that the axis differs from the line of $X.AB$ does not suffice for this conclusion. Each continuation advances a positive distance, and there are only finitely many junctions along the way.

An arm **stops short** if its terminal angle $B$ or $D$ lies in the relative interior of a collinear edge on the opposite side. An edge passing through $B$ along the line of $BE$ does not count as $AB$ stopping short. When $D$ stops short, an $A$ fills the remaining angle, with its arms running forward and along $DC$ of the original tile. When $B$ stops short, there are just three continuations.

* In $AAB$, one $A$ sends an arm along $BE$ of the original tile toward $E$, and the other sends an arm forward along the axis.
* In $BB$ with coincident $BE$ edges, the two tiles have equal scale, and the angle filling the gap at their common $E$ makes both $EC$ edges carrier edges.
* In a mixed $BB$, the new tile has its $BA$ along $BE$ of the original tile and continues along the axis with its $BE$. If the original tile has scale $u$, the new tile has scale at most $u/w$.

One further continuation will recur. If $X.EC=Y.BE$ and $Y.EC=Z.BE$, then $y=rx$, $z=r^2x$, and at $X.C=Y.E=Z.B$, the edge $Z.BA$ runs along $X.CD$. If $wr^2>s$, then $Z.BA$ passes through $X.D$. This pattern cannot continue indefinitely. Two consecutive tiles traverse their common edge in the same direction in their respective cyclic orders, with their interiors on opposite sides, so the handedness alternates. The turns from $BE$ to $EC$ alternate between $+\pi/8$ and $-\pi/8$. All steps therefore follow just two directions separated by $\pi/8$, and the projection onto the sum of the two unit direction vectors increases strictly.

## 2. A preliminary lower bound in the long-side case

**Lemma 1.** If $s\ge\ell$, then $r^2\ge w$.

Suppose to the contrary that $s\ge\ell$ and $r^2<w$. By (1),

$$
 w>\ell>\max(1,r),\qquad w>2,\qquad m_0=r^2/\ell<r,\qquad 2m_0<w .
$$

For $\ell\ge2$ the last inequality follows from our contrary assumption, and for $\ell<2$ it follows from $r<1$.

We say that $X.D$ is **crossed** if the $BA$ of another tile passes through $X.D$ with $X.DC$ on the axis. For this section only, select entire arms $P.AB$ pointing toward a protected endpoint of a carrier edge. On $BE$ and $EC$ select all such arms. On $DC$ select only those for which $P.D$ is not crossed. The boundary $BB$ ensures that this selection is nonempty. **Temporarily normalize the minimum scale of the selected tiles $P$ to one.** Call an edge short if its entire length is less than $w$.

On a short $BE$ or $EC$, an arm starting at $A$ toward a protected endpoint must be $AD$. If it stops short, the next segment again starts at $A$. Thus the only possible arrival is $D$ at $C$, and no such arm can point toward $E$. Neither end of a short $EC$ can face a $BA$, since we could read the contact in reverse. If $AB$ of a tile of scale $\le1$ stops short, the continuation must be a mixed $BB$. Indeed, $AAB$ would put a short $BE$ opposite an $A$, and coincident $BE$ edges would put an $AB$ on a short $EC$.

### 2.1. The starting point of a short $EC$

Put $M_0=\max(1,r)$. We first show that for $x\le M_0$, the edge $X.EC$ cannot face an $A$ at its $E$ end in either of two situations. In the first, a $C$ also occurs at $X.E$. In the second, $X.EB$ coincides with an entire $EC$ with the same orientation.

Suppose otherwise and choose the least $x$ among counterexamples of both kinds. Since $rx<w$, the last segment must be $Q.AD$. Write $m=u_Q\le rx/\ell<x$. At $Q.D=X.C$, the remaining angle is $Y.C$. If $Y.CD$ runs along $Q.DC$, then $y\le m$, and the protected endpoint of $Y.CE$ lies inside the longer $X.CD$. Hence $Y.CE=Q.DC$. At $Q.C=Y.E$, the short edge $Q.CE$ faces an $A$ or a $B$, leaving only $Q.CE=Z.BE$. The tile $R$ filling the gap at the common $E$ has one arm along $Z.EC$ and the other along $Q.EB$. Denote the length of the latter by $L$. Since $Z.EB=Q.EC$, the new starting point is of the second kind. If $r\le1$, then $z=rm<x$, already a contradiction.

Thus $r>1$ and $m\le m_0$. We claim that $L>m$. Otherwise, if $R.AB$ runs along $Z.EC$, then $u_R\le m/\ell<1$, contrary to the minimum scale of the selected tiles. If $R.AD$ runs along $Z.EC$, then $u_R\le m/w$, and this arm stops short on $Z.EC$, which has length $r^2m$. Let $K$ fill the remaining angle. If $K.AB$ runs along $R.DC$, then $k\le su_R/w<1$ and $K.AD$ runs along $Z.EC$ toward $C$. Either $K.D$ reaches the endpoint or $K.DA$ lies on the axis, so in neither case is $K.D$ crossed. If $K.AD$ runs along $R.DC$, then $k\le su_R/\ell<1$ and $K.AB$ runs along $Z.EC$. Both alternatives contradict the minimum scale of the selected tiles.

Consequently an edge passes through $Q.B$ along $Q.EB$. No $AD$ can precede $Q.AD$, for then the preceding tile's $DC$ would run along $Q.AB$. Its protected endpoint could lie neither inside that segment nor at $Q.B$, and extending beyond $Q.B$ would give a second through axis. Thus $Q.A=X.E$ and $m=rx/\ell$.

Trace the opposite side of $Q.AB$ from $Q.A$. No edge can extend beyond $Q.B$. By (2) the initial angle must be $A$, $C$, or $E$. Neither $CE$ nor $EC$ has a possible endpoint, and $CD$ can only stop short and be followed by an $A$. If we start with $P.EB$, two $E$ angles are already present, so this must be a starting point of the second kind. By the defining condition, $P.EC=X.EB$, whence $x=rp$ and $m=m_0p$. Since $wm_0>1$, the point $P.B$ lies inside $Q.AB$. A continuation with $BA$ would have scale $<m<wp$, so its $BE$ would fall short of the end of $P.BA$. A $BE$ would have nowhere to end. Thus the continuation starts at $A$. Each time an $AD$ stops short or an $AAB$ occurs, we continue from an $A$. At a $BB$, a $BE$ has nowhere to end, whereas a $BA$ gives two coincident $BE$ edges and hence an $AB$ on a short $EC$, since $rm<w$. The final segment therefore ends at $V.B=Q.B$, with $v\le m$.

Here $V.BE$ runs along the remainder of the arm of $R$, so $m<L\le m+v\le2m$. The arm $R.AD$ can neither stop short on the short $V.BE$ nor end at $V.E$. Thus the arm is $R.AB$, with $u_R\le2m/w<1$. If it stops short, the continuing edge of the mixed $BB$ ends at $V.E$, again giving an $AB$ on a short $EC$. Hence $R.B=V.E$, and $H.C$ fills the gap. If $H.CD$ runs along $R.BE$, then $D$ stops short, again giving a forbidden arm toward $E$. Therefore $H.CE=R.BE$, and at the common $E$ the edge $R.EC$ faces an $A$. Since $R.EB=H.EC$, this is again a starting point of the second kind, but $u_R\le2rx/(w\ell)<x$, a contradiction.

### 2.2. Crossings and a selected arm of minimum scale

Suppose $x\le1$. Now $X.EC$ can never face an $A$ at its $E$ end. Otherwise the argument of §2.1 for the last segment $Q.AD$ again gives $Q.CE=Z.BE$. Thus $Z.EC$ faces an $A$ at its $E$ end, with $z=rm\le r^2/\ell<M_0$, contradicting the second case of §2.1. Nor can $X.CE$ face an $A$ or a $B$ at its $C$ end. Only $BE$ remains to be checked, and $X.CE=Y.BE$ makes $Y.EC$ face an $A$ at its $E$ end with $y=rx\le M_0$, again contradicting the second case. If a $C$ occurs at $X.E$ and $X.EC$ faces an $A$ or a $B$ there, the only possibility is $X.EC=Y.BE$. At $Y.E=X.C$ we have $y=rx\le M_0$. The first case of §2.1 rules out $A$, and $ry=r^2x<w$ rules out $BA$ by reading in reverse. Hence $Y.EC=Z.BE$. If $r\le1$, the process could continue indefinitely, contrary to §1.2. Thus $r>1$, $wr^2>s$, and $X.D$ is crossed.

The angle filling the gap at $X.D$ now sends an arm along $X.DA$. We consider just two possibilities for the destination. In the first, $X.A$ coincides with an $E$. In the second, $X.A$ lies inside a $BE$ or $EC$, with $X.AB$ on the axis and the remaining segment of the axis away from $X.B$ pointing toward $E$. In both cases no opposite edge can extend beyond $X.A$.

If a segment $U.AD$ stops short and the next tile places its $AB$ along $U.DC$, that tile has scale $\le su/w<1$ and its $AD$ points toward $X.A$. If this $AD$ stops short, its $DA$ lies on the axis. If it reaches $X.A$, there is either a protected angle there or a through edge $BE$ or $EC$. In neither case is its $D$ crossed, contrary to minimality. Thus the next segment toward $X.A$ must be $AB$. An $AD$ can reach $X.A$ only in the second case. Then $U.DC$ ends with the remaining segment of the axis, forcing $U.CE$, with $u\le x$, to face an $A$ or a $B$ at its $C$ end, which is impossible. If an $AB$ reaches $X.A$, then in the second case the $B$ lies between two $A$ angles and its short $BE$ faces an $A$, while in the first case the angle sum is impossible. The only remaining possibility is that an $AB$ of scale $\le\ell x/w<1$ stops short and a mixed $BB$ continues with $W.BE$ to $X.A$. This is possible only in the first case, and $u_W\le\ell x/w^2$.

Return to a selected $P.AB$ of scale one. If it stops short, the continuing tile $Y$ of the mixed $BB$ has $y\le1/w$, and $Y.E$ reaches the protected endpoint. If this endpoint is an $E$, then $Y.EC$ faces an $A$, already excluded. If it is a $C$, then $Y.D$ is crossed. Since $Y.BA$ runs along $P.BE$, the preceding paragraph gives $Y.A=P.E=W.E$ and $u_W<1$, whereas coincidence of the two $EC$ endpoints requires $u_W=1$.

Thus $P.B$ reaches the protected endpoint. The edge $P.BE$ cannot face an $A$ or a $C$. Indeed, $CE$ would make $P.EC$ face an $A$ at its $E$ end, while $CD$ would stop short and give a forbidden arm toward $E$. Hence $P.B=H.C$, and $Y.E$ fills the gap. If $Y.EB$ runs along $P.BE$, then $y\le1$. For a carrier edge $H.DC$ we obtain $h=y$, contrary to $sh\ge w$. For $H.EC$ we obtain $sh\le ry\le r$, contrary to $rh\ge w$. Thus $Y.EC=P.BE$, $P.E=Y.C$, and $P.D$ is crossed. By our selection the carrier edge must be $H.EC$, so the preceding argument leaves only $P.A=H.E=W.E$ with $u_W\le\ell/w^2$. Hence $W.EC$ runs along $H.EB$, but $ru_W\le r\ell/w^2<1<h$, a contradiction. This proves Lemma 1.

## 3. Small tiles and two terminal angles

We now discard the temporary normalization of §2. For the rest of the proof, **normalize the minimum scale among the parent tiles of all carrier edges to one**. A tile of scale strictly less than one is a **small tile**. Write

$$
 k_0=\min(w,\ell),\quad K_0=\max(w,\ell),\quad
 b=w/r,\quad d=\ell/r,\quad \rho=w/\ell,\quad \lambda=s/\ell .
$$

We call $s<\ell$ the short-side case and $s\ge\ell$ the long-side case. In both cases

$$
 s^2<w\ell^2 . \tag{3}
$$

In the short-side case this follows from $w>1$. In the long-side case Lemma 1 gives $s<w\le r^2<\ell^2$.

### 3.1. Two forbidden configurations at protected endpoints

The $AD$ of a small tile cannot stop short, since its own $DC$ would then be a carrier edge. The $BE$ of a small tile cannot face an $A$ or a $C$ at its $B$ end. In the case of a $C$, contact with $CE$ would bring the two $E$ angles together and make the small tile's $EC$ a carrier edge. In contact with $CD$, the $D$ could only stop short, making the small tile's $BE$ a carrier edge. Nor can the $BE$ edges of two small tiles have a common start. The $DC$ of a small tile cannot face an $A$ at its $D$ end, and its $EC$ cannot face an $A$ or a $BA$ at either end, since a $BA$ contact can be read in reverse. These observations exclude two full-edge contacts.

1. **$V.DC=T.BE$ with $v<1$.** At $V.C=T.E$, by (2) the only possibility for $V.CE$ is a common start with $R.BE$, so $u_R=rv$. But $R.BA$ also runs along $T.EC$, requiring $wrv\le rt=rsv$, contrary to $w>s$.
2. **$V.DC=T.DC$ with $v<1$.** The two tiles have equal scale, and six units remain after the two $C$ angles. Neither $CE$ abuts an $A$, so only a $D$ can fill the gap. Its $DA$ runs along one of the $CE$ edges without extending beyond $E$. Reading in reverse gives a carrier edge of a small tile.

The reverse direction is also useful. If $V$ is small and $V.CD$ abuts an edge incident to an $E$ at the $C$ end of $V.CD$, then $V.CE$ can only share a start with $R.BE$. The common $E$ makes $R.EC$ a carrier edge, so $rv=u_R\ge1$.

**Terminal angle $B$.** Suppose $T.B=F.D$, that $T.BA$ abuts $F.DA$ or $F.DC$, that $t<\min(s,\ell,w)$, and that $T.BE$ can neither face an $A$ nor share a start with another $BE$. Then

$$
 T.BA\ \text{must abut}\ F.DC,\qquad st/\ell\ge\ell f . \tag{B}
$$

Indeed, only a $K.D$ can fill the remaining six units. A filling by $AAA$ is immediately impossible. With $AB$, the only possibility is for $T.BE$ to abut the incoming tile's $BA$. This tile has scale at most $t/w<1$, yet its $BE$ faces an $A$. Now $K.DC=T.BE$ would give $k=t/s<1$, contrary to the first forbidden configuration. Thus $K.DA$ runs along $T.BE$ and $k\le t/\ell<1$. The edge $K.DC$ cannot abut $F.DC$ by the second forbidden configuration. It must run along $F.DA$, and its protected endpoint cannot lie inside the segment, giving (B).

**Terminal angle $D$.** Let $V$ be a small tile and $V.D$ a full vertex. If $sv\ge\ell$, assume in addition that $V.DA$ does not abut an $A$ at its $D$ end and that no opposite edge can extend beyond $V.A$. Then $V.D$ must be of type $DCC$.

Consider the contact along $V.DC$, using (3). An $A$ would give a carrier edge of a small tile, and a $BE$ or $DC$ would give one of the two forbidden configurations, since the protected endpoints must coincide. For $T.BA$ we have $t\le sv/w<\min(v,s)$, incompatible with the requirement $st/\ell\ge\ell v$ of (B). For $J.DA$ we have $j\le sv/\ell$. The two $D$ angles cannot be completed by $AA$, since $J$ is small if $sv<\ell$, and otherwise the additional hypothesis applies. Thus $T.B$ fills the gap. If $T.BE=J.DC$, we already have a contradiction when $J$ is small. Otherwise $s>\ell$, and since the opposite edge cannot extend beyond $V.A$, we have $wsj\le\ell v$, again giving $j<1$. This leaves only $T.BA$ along $J.DC$, but

$$
 t\le sj/w\le s^2v/(w\ell)<\ell v ,
$$

so $T.E$ lies inside $V.DA$. The angle sum now leaves only $DCC$.

### 3.2. A $BA$ read in reverse

First we rule out $V.BA$ running along $U.BE$ toward $U.E$ with $V.A=U.E$ and

$$
 wv\le u,\qquad v<1,\qquad rv<1 . \tag{4}
$$

No arm can start at an $A$ along $V.DA$ toward $V.A$. It cannot extend beyond $V.A$, and neither $B$ nor $D$ can end there with the $A$ and $E$ already present. Whenever an arm stops short, another $A$ continues the path, unless some $J.AB$ stops short at a $BB$. With coincident $BE$ edges the two tiles have equal scale and $j\ge1$, so $\ell v\ge2w$, contrary to $\ell<2w$. In a mixed $BB$, the continuing edge $W.BE$ must reach $V.A$. Coincidence of the endpoints of the two $EC$ edges forces $u_W=u$. Also $wu\le j$, so $\ell v\ge(w^2+1)u$, contrary to $\ell v<\sqrt2u$.

Thus there is no through edge at $V.D$. The two possible axes would respectively make $V.DC$ a carrier edge or give the forbidden arm just described. Nor is $V.D$ on the boundary, since $V.A$ and $V.C$ are interior points and no corner of the parallelogram contains a $D$. By the terminal-angle result for $D$, the vertex $V.D$ is of type $DCC$.

At this $DCC$, the edge $V.DC$ cannot abut $J.CE$, since $rv<1$. Thus $J.CD$ runs along $V.DC$. It cannot extend beyond $V.C$, and stopping short would make $V.DC$ a carrier edge, so the endpoints coincide. Hence $j=v$. The remaining $K.C$ must place its $CE$ along $J.CE$, since a $CD$ stopping short on $J.CE$ would again give a carrier edge. Along $V.DA$, the edge $K.CD$ can neither pass nor meet $V.A=U.E$, yet stopping short gives the forbidden arm, a contradiction.

**Lemma 2.** Under either of the following conditions, no $V.BA$ can start at any point of $U.BE$ and run along it toward $U.E$, two $BE$ edges of scale $u$ cannot have a common start, and $U.AB$ cannot stop short.

$$
 \text{(i)}\quad u<1,\qquad
 \text{(ii)}\quad w>\ell,\quad u<\min(\ell,b).
$$

Consequently, an arm starting at $A$ along $BE$ or $CE$ toward $E$ requires an available length of at least $w$.

We prove (i) and the length bound first, then (ii). In either case we can exclude an arm starting at $A$ along $U.BE$ toward $E$. In (i) a small tile has no carrier edge, and in (ii) we use $u<w$ and the length bound. A common start of the two $BE$ edges is already excluded in (i). In (ii) the tile filling the gap at the common $E$ is small, since $ru<w$. By (i) both its arms would have to reach the ends of the two equal $EC$ edges, yet $w>\ell$. Thus if $U.AB$ stops short, only a mixed $BB$ remains, so it suffices to exclude the stated $V.BA$ contact.

The inequality $v\le u/w$ gives (4), using $r<w$ in (i) and $u<b$ in (ii). Hence $V.A$ lies inside $U.BE$. Only the following continuations toward $U.E$ remain.

* With $J.BA$ or $J.DA$ we have $j\le u/k_0<1$, yet $J.BE$ or $J.DC$, respectively, faces an $A$.
* With $J.BE$ we have $J.E=U.E$, so $j,u\ge1$ and only (ii) needs consideration. The intervening $A$ has one arm along $V.AD$ that cannot extend beyond $V.D$ of the small tile. Its scale is at most $v<1$, yet its other arm stops short on $J.BA$.
* With $J.DC$ we have $J.C=U.E$, and $J.DA$ cannot extend beyond $V.D$, so $j\le v$. The edge $J.CE$ cannot face an $A$. A $BA$ on $U.EC$, read in reverse, gives an arm toward $E$, excluded directly in (i) and by $ru<w$ in (ii). Only $R.BE=U.EC$ remains, and $R.BA$ along $J.CE$ requires $rj\ge wru$, contrary to $j\le v$.

Once (i) is proved, the length bound follows. If the available length were $<w$, every $AB$ along the way would belong to a small tile and could not stop short. Ending at $E$ would make its $BE$ face a $C$, also impossible. Each $AD$ could only stop short and be followed by an $A$, contradicting finiteness. Applying this bound in (ii) completes the argument.

## 4. Reading in reverse and the four contacts at the $C$ end

In the long-side case, (1) and Lemma 1 give

$$
 \begin{gathered}
 r^2\ge w\ge1+\sqrt2+2qr,\qquad r>3.3,\quad \ell>5,\quad w>9,\\
 1\le\lambda,\qquad \lambda+0.9<\rho<\lambda+1,\qquad
 1.9<\rho<b\le r<\ell,\quad b>2q .
 \end{gathered} \tag{5}
$$

### 4.1. From $C$ to $B$ and then to $A$

**The following estimate (R) assumes $r>1$.** In this range $w<\ell^2$, since $w<2\ell<\ell^2$ in the short-side case and $w\le r^2$ in the long-side case. Thus if $w>\ell$, then $\rho<\min(\ell,b)$.

Suppose $T.CE=Z.BE$. At $T.E=Z.E$, the tile $X$ filling the gap has one arm of length $L$ along $T.EB$ and the other along $Z.EC$. Then

$$
 L\ge\min\{w,\ r^2t\min(w/\ell,\ell/w)\}. \tag{R}
$$

If the second arm reaches the endpoint, compare the two arms directly. If it stops short, then $x\ge1$. For the first arm to be shorter than $w$, we would need $w>\ell$ and the second arm to be $AB$, but Lemma 2 gives $x\ge\min(\ell,b)>\rho$.

* If $t\le1$ and $r^2\ge\ell$, then $L>2t$. In the short-side case use $r>2$, $\ell>4$, and $1/2<w/\ell<2$. In the long-side case use (5).
* In the short-side case, if $t\le1$ and $r^2\ge w$, then $L>(2+s/w)t$. Here $r>1.84$, $w>3.4$, and $\ell>3.8$. For $w\ge\ell$ substitute directly, and for $w<\ell$ use $\ell/w<1.2$ and $s<\delta$.
* In the long-side case, $t<w/2$ alone suffices for $L>2t$, since $r^2\ell/w\ge\ell>5$.

**Rule for reading in reverse.** Suppose an edge passes through $T.B$ along $T.EB$, with length $>t$ remaining beyond $T.B$, and no edge opposite $T.BA$ can extend beyond $T.A$. Trace the contacts from $T.B$ along $T.BA$. If a $BB$ starts with $BA$, the incoming tile has scale at most $t$, so its $BE$ cannot cover the remaining length. A $BE$ goes directly to $T.A$. Otherwise the junction is $AAB$ and we start at an $A$. If $t<1$, or if $w>\ell$ and $t<\min(\ell,b)$, then no $AB$ along the way can stop short. Whenever an $AD$ stops short, we again start at an $A$, so such a path can end only with $B$ or $D$. Under these scale restrictions we have two consequences.

* If an edge passes through $T.A$ along $T.AD$, a $B$ between the two $A$ angles would make a $BE$ of length at most $t<w$ face an $A$. Thus only $D$ can arrive.
* If $T.AB$ lies between the two $A$ angles of a T-junction, the angle abutting it at the destination is already known to be $A$. All three terminal angles $E,B,D$ are impossible.

The second exclusion remains valid in the long-side case for $t<\min(w,2b)$. If an $AB$ stops short along the way, an $AAB$ makes a short $BE$ face an $A$, a mixed $BB$ leaves the continuing $BE$ nowhere to end, and coincident $BE$ edges require room for two equal long arms of total length at least $2wb$. For this exclusion we can also replace the lower bound on the remaining length of the through edge at the start by the sole requirement that it end at a $D$. Indeed, if an initial $BB$ uses $BA$ and the accompanying $BE$ extends beyond that $D$, the angle filling the gap gives an arm toward $E$ with remaining length at most $t<w$. If the $BE$ does not extend beyond $D$, it has nowhere to end.

### 4.2. Table of contacts

Suppose an arm of a small tile $P$ lies on a carrier edge of a parent tile $H$ and points toward a protected endpoint. By Lemma 2 and §3.1 it must end at $H.C$. If $P.B=H.C$, the remaining seven units must be $Y.E$, since $CA$ would make $P.BE$ face an $A$ or a $C$. If $P.D=H.C$, the remaining angle is $Y.C$. This gives four possibilities.

| Row | Terminal angle | Abutting edges from the common point | Necessary relation |
|---|---|---|---|
| I | $P.D$ | $Y.CD$ along $P.DC$ | $y\le p$ |
| II | $P.B$ | $Y.EB$ along $P.BE$ | $y\le p$ |
| III | $P.D$ | $Y.CE=P.DC$ | $ry=sp$ |
| IV | $P.B$ | $Y.EC=P.BE$ | $ry=p$ |

In row II we actually have $y=p$. If $y<p$, consider the continuation from $Y.B$ along the small tile's edge $P.BE$ toward $P.E$. Starting at an $A$ would give the small tile a carrier edge, as would continuing with $BE$ to $P.E$, and Lemma 2 has excluded $BA$. In row IV, at $Y.C=P.E$, the edge $P.EB$ already abuts $Y.CE$, so the small tile's $P.EC$ can only abut $Z.BE$, giving $z=rp$.

Suppose $r\le1$. In row III the small-tile restrictions at $P.C=Y.E$ force $P.CE=Z.BE$, but $z=rp<1$ and the common $E$ makes $Z.EC$ a carrier edge. In row IV we have $P.EC=Z.BE$ and $z=rp<1$, so at $Z.E$ the next tile must again place a $BE$ along $Z.EC$. The scale never increases, so every tile in the sequence is small, contrary to finiteness as in §1.2. This also covers $r=1$.

### 4.3. Row IV in the direction of $DC$

At $P.B=G.C=Y.E$, suppose $P.BA$ runs along $G.CD$, $Y.EC=P.BE$, and $Y.EB$ runs along $G.CE$. This is the configuration of row IV, with $y=p/r$. We exclude it simultaneously in the following three settings.

| Setting | Hypotheses |
|---|---|
| Short-side case, $g=1$ | $s<\ell,\ r>1,\ g=1,\ p\le s/w$ |
| Short-side case, $g<\rho$ | $s<\ell<w,\ r>2,\ 1\le g<w/\ell,\ p\le sg/w$ |
| Long-side case | $p<b,\ g<bd,\ 3p<r^2g$, and an arm starting at $A$ toward $E$ requires length at least $wd$ |

The additional length bound in the last row is proved separately in §6.1. Here we allow $P.A$ to lie on the extension of $G.CD$.

In all three settings we have $y<1$ (using $b\le r$ in the last), $rg>y$, and $\ell y<\min(w,\ell)$. Along $G.CE$, the continuation from $Y.B$ toward $G.E$ cannot start at an $A$ or use $BA$. The latter, read in reverse, would be an $AB$ stopping short. In the first two settings $rg<w$, so its scale would be less than one. In the last $rg<wd$, so its scale would be less than $d<b$. Both contradict Lemma 2. Thus we must continue with $J.BE$ to $G.E$. The common $E$ gives $j\ge1$, and we have

$$
 w(j-y)>sy .
$$

In the first setting use $s/w<3/5$, $y\le s/(rw)<3/5$, and $\ell/w<1.2$, all following from $r>1$ and $s<\ell$. In the second $y<1/2$, and in the last $j=rg-y>2y$.

Hence $J.BA$ passes through $Y.A$ along $Y.AB$. No arm can start at an $A$ along $Y.DA$ toward $Y.A$. Its scale would be at most $\ell y/\min(w,\ell)<1$, so it would have to reach $Y.A$. An arriving $B$ between two $A$ angles would make a short $BE$ face an $A$. For an arriving $D$, the incident $DC$ would have length at most $sy$, putting its protected endpoint inside $J.BA$.

Thus $Y.D$ admits no through edge and does not lie on the boundary. Also $Y.DA$ does not abut an $A$ at its $D$ end, and the through edge at $Y.A$ has a different axis from $Y.DA$. By §3.1, $Y.D$ must be of type $DCC$. Now suppose $AA$ fills the gap at $Y.C=P.E$. Starting at an $A$ along $Y.CD$, every $AB$ has scale at most $sy/w<1$ and cannot stop short. Each $AD$ that stops short is followed by an $A$, yet neither $B$ nor $D$ can arrive at the $DCC$ vertex $Y.D$. If instead a $B$ fills the gap, a $BA$ along $P.EC$, read in reverse, points toward $P.E$. This is excluded in the first two settings because $P$ is small, and in the last by $rp<wd$. Thus $P.EC=Z.BE$, but $Z.BA$ has length $wr^2y>sy$ and would pass through $Y.D$, a contradiction.

**Lemma 3.** In the long-side case, once the above length bound holds, suppose $P.B=G.C$ and $P.BA,G.CD$ have the same direction. Then

$$
 p<b,\qquad g<bd,\qquad 3p<r^2g,\qquad p<g+1
 \quad\Longrightarrow\quad p=g . \tag{6}
$$

In particular, $p<g<b$ is impossible. Indeed, a remaining $CA$ would make $P.BE$ or $G.CE$ face an $A$, whereas $p,rg<wd$. Thus $Y.E$ fills the gap. The last row of the preceding table has already excluded $Y.EC=P.BE$. If $Y.EB$ runs along $P.BE$, then $Y.EC=G.CE$ gives $y=g\le p$. If $p>g$, the segment remaining at $Y.B$ has length $p-g<1$. We cannot start at an $A$ or continue with $BE$, since a common $E$ would make the small tile's $EC$ a carrier edge. If we continue with $BA$, the incoming tile has scale at most $(p-g)/w$ and its $BE$ must cover $Y.BA$. Thus $w^2g\le p-g$, incompatible with $w^2g>r^2g>3p$. Hence $p=g$.

### 4.4. Full-edge contact in row III on $EC$

Let $H.EC$ be a carrier edge of a parent tile of scale one, and suppose row III occurs, with $P.AD$ pointing toward $H.C$ and $p\le r/\ell<1$. We have $P.D=H.C=Y.C$ and $P.DC=Y.CE$, whence $P.CE=Z.BE$. The edge $Z.EC$ becomes a carrier edge, so $rp=z\ge1$. Since $\ell p\le r$, we obtain $r^2\ge\ell$ and then $r>2$, as $4<\sqrt2+2q$. By (R), an edge passes through $P.B$ along $P.EB$ with remaining length $>p$.

If $P.A$ lies inside $H.EC$, the axis is the line of $P.AD$, so reading $P.BA$ in reverse we must find a segment $J.AD$ reaching $P.A$. Then $J.DC$ ends at $H.E$, so

$$
 \ell j\le wp,\qquad r=\ell p+sj,\qquad j\le\frac{rw}{\ell^2+sw}<1 .
$$

For the last inequality put $a=1+qr>r$. Then $(r-s)w=(r-s)(a+s)\le ra<\ell^2$. At $J.C=H.E$, the edge $J.CE$ can only abut $BE$, so an edge also passes through $J.B$ along $J.EB$ with remaining length $>j$. If $J.A=P.B$, then $J.AB$ lies between two $A$ angles. By §4.1, reading $J.BA$ in reverse, only $B$ or $D$ could arrive, incompatible with the adjacent $A$ already present. If $J.A$ lies inside $P.BA$, the preceding tile's $DC$ runs along $J.AB$ toward $J.B$. Its $C$ cannot lie along the way or at the T-junction $J.B$, nor can the edge extend farther and give a different through axis. Thus $P.A=H.E$.

Reading $P.BA$ in reverse, neither $B$ nor $D$ can coincide with the $A$ and $E$ already present. By §4.1 only $K.BE=P.BA$ remains. We have proved

$$
 \begin{gathered}
 H.EC=P.AD,\quad P.DC=Y.CE,\quad P.CE=Z.BE,\quad K.BE=P.BA,\\
 p=r/\ell,\quad y=s/\ell,\quad z=r^2/\ell\ge1,\quad u_K=wp .
 \end{gathered} \tag{7}
$$

## 5. Exclusion of the short-side case

Suppose $s<\ell$. Take any parent tile $H$ of scale one and let an arm of $P$ start along its carrier edge toward a protected endpoint. Since $k_0>\max(1,r,s)$, we have $p<1$, so §4.2 applies.

### 5.1. Only row III on $EC$ remains

A carrier edge $H.BE$ would force an arm of a small tile to arrive at $E$, already excluded. If the carrier edge is $H.DC$, in rows I and II the other two $EC$ edges end together, giving $1=y\le p$, a contradiction. In row III, $Y.CD$ runs along $H.CE$ and $Y.D$ must stop short, giving an arm toward $H.E$ with less than $w$ remaining. Row IV has been excluded for $r\le1$, and for $r>1$ the first setting of §4.3 applies.

Thus the only possible carrier edge of a parent tile of minimum scale is $H.EC$. In row I, $Y.CE$ runs along $H.CD$. The point $H.D$ can neither meet nor pass $Y.E$, and stopping short would make the small tile's edge $Y.CE$ a carrier edge, also impossible.

**Rows II and IV.** Here $P.B=H.C$ and $wp\le r$. In row II, $R.C$ fills the gap at $P.E=Y.B$. If $R.CD$ runs along $P.EC$, it cannot stop short, so $P.C=R.D$ or $R.E$. In row IV we already have $P.C=Z.E$ and $P.EC=Z.BE$. If $P.CE$ faces an $A$ or a $B$ at its $C$ end, only $BE$ is possible since $P$ is small. The common $E$ gives $rp\ge1$, hence $r^2\ge w$. But (R) would then give a through edge at $P.B$, which is impossible.

If $P.D$ is a full vertex, then $sp<\ell$ forces it to be of type $DCC$ by §3.1. If the $C$ abutting $P.DC$ uses $CE$, then $P.CE$ must face an $A$ or a $B$ at $P.C$. Thus it must use $CD$. Its $D$ cannot stop short, since this would give the small tile a carrier edge, so it reaches the endpoint, giving another $DCC$. Here the other $C$ abutting $P.CE$ must likewise use $CE$, since a $CD$ stopping short would give the small tile a carrier edge. But $P.E$ already has another $B$ or $C$ and cannot accommodate a second $E$. Thus an edge passes through $P.D$ along $P.DC$, since $P.A$ and $P.C$ are interior points and a small tile's $AD$ cannot stop short.

Let $J.A$ fill the gap at $P.D$ and follow its arm along $P.DA$. We have $j\le\ell p/\min(w,\ell)<1$ by $r\ell<w^2$. Since $P.A$ lies on $H.EC$, this arm must end at $P.A$. Neither arrival at $H.E$ nor arrival with a $B$ between two $A$ angles is possible. Thus $P.A$ lies inside $H.EC$, $J.AD=P.DA$, $J.C=H.E$, $(w+s)p=r$, and $j=p$. The edge $J.CE$ can only abut $BE$, so $rp\ge1$ and $r^2\ge w$. By (R), an edge passes through $J.B$ along $J.EB$ with remaining length $>(1+s/w)p$.

Follow $J.BA$ and then $P.DC$ to $P.C$, a total length of $(w+s)p$. An opposite edge straddles the junction $J.A=P.D$ along the same axis. If a $BB$ at $J.B$ continues with $BA$, the incoming tile has scale at most $(1+s/w)p$, so its $BE$ cannot cover the remainder of the through edge. A $BE$ would have to reach $P.C$, making $P.CE$ face an $A$ or a $B$, already excluded. Thus we start at an $A$, and each time an $AD$ stops short we continue from an $A$. Every $AB$ along the way has scale at most $r/w<1$ and cannot stop short. If the terminal angle were $D$, there would have to be another $C$ abutting $P.CE$ at $P.C$, but the angle there is already $R.D$, $R.E$, or $Z.E$. The neighboring tiles on the two sides must be distinct, since two convex tiles with disjoint interiors cannot share two noncollinear edge segments.

Thus the last segment is $W.AB$, with $W.B=P.C$. In row IV, $W.BE=Z.EC$ would require $u_W=r^2p>(1+s/w)p$. In row II only $P.C=R.E$ remains, with $u_R=p$. Since $W.BE$ abuts $R.EB$, we have $u_W\ge p$. If the inequality is strict, $R.B$ lies inside the small tile's edge $W.BE$. Continuing toward $W.E$ with an $A$ or a $BE$ would give the small tile a carrier edge, while $BA$ contradicts Lemma 2. Thus $u_W=p$. The point $W.A$ is exactly $sp$ from $J.B$, strictly inside $J.BA$. The preceding segment is $F.AD$, with $\ell f\le sp$. But $F.DC$ runs along $W.AD$ and $sf<\ell p$, putting a protected endpoint inside an edge, a contradiction.

### 5.2. The two remaining segments in row III

By (7), $r>2$, $\ell>4$, $y=s/\ell<1$, and $z=r^2/\ell\ge1$. Put $c_*=\max(1,\rho)$. Then $0.89<\rho=1+y-\delta/\ell<2$.

At $P.E=Z.E$, one arm of the tile $X$ filling the gap runs along $P.EB$ beyond $P.B$, and the other runs along $Z.EC$, so $k_0x\le r^2p$. The edge $K.BA$ continues from $P.B$ along the first arm for a length of $w^2p$ and must extend beyond its endpoint. Indeed, if $w\ge\ell$, then $K_0/k_0=w/\ell$ and $r^2<w\ell$. If $w<\ell$, then $\ell/w<1.2<q^2<w^2/r^2$. In either case $K_0x<w^2p$. Thus the arm of $X$ along $P.EB$ must stop short.

**Scale bound.** Neither arm of a tile of scale less than $c_*$ can stop short. We need only prove this for $\rho>1$. In this case an $AB$ can stop short only at scale at least $b=w/r>\rho$, with $b<\ell$. If there is a carrier edge $DC$ of scale less than $\rho$, choose one whose parent tile $G$ has minimum scale among them. If it carries an $AD$, the tile supplying that arm has scale at most $yg<g$. Stopping short would give a carrier edge $DC$ of still smaller scale, so the arm reaches the endpoint. When $D$ reaches the endpoint, only the odd-numbered rows of the table are possible here as well. Row I requires $g\le yg$, while in row III the added $CD$ stops short on $G.CE$ and the continuation requires length at least $w>rg$. If the carrier edge contains an $AB$, the tile supplying it has scale at most $sg/w<y<1$, so this arm also reaches the endpoint. Row II requires $g<1$, and the second setting of §4.3 has excluded row IV. Thus no such carrier edge exists. Since an $AD$ stopping short would make its own tile's $DC$ a carrier edge, the scale bound follows.

Moreover, when $\rho>1$, the tile $X$ whose arm just stopped short has scale at least $\rho$. Its other arm lies on $Z.EC$, so $rz\ge\ell\rho=w$. Thus $Y.B$ lies inside $Z.BA$ with remaining length

$$
 L=wz-y>wy,\qquad L>w\rho\ \text{if }\rho>1 .
$$

Indeed, for $\rho\le1$ we have $y\le\delta/\ell<0.11$, while for $\rho>1$ we have $z\ge b=\rho d>\rho q$ and $w(b-\rho)>1$.

The point $Y.D$ lies inside $H.CD$ with length $g=s(1-y)$ remaining toward $H.D$. Let $U.A$ fill the gap at $Y.D$, and denote the lengths of its arms along $Y.DA$ and toward $H.D$ by $m,n$, respectively.

**Suppose $m\le s$.** Since $\rho>y$, we have $u\le y/\min(1,\rho)<1$. Thus $m=s$, $n\ge g$, and $n=\rho s$ or $s/\rho$. Since $\rho(1-y)<1$, equality $n=g$ is possible only with $U.B=H.D$ and $u=y$. This contradicts (B), since $sy/\ell<\ell$.

If $n>g$, let $F.A$ fill the gap at $H.D$. Its arm along the remaining segment cannot extend beyond the endpoint of the small tile's arm, and its other arm runs along $H.DA$. If $\rho\le1$, then $f\le y/\rho^2<1$ and the latter arm stops short on $H.DA$, which is impossible. Thus $\rho>1$ and $f\le(n-g)/\ell<\rho y<\rho$, so neither arm can stop short. If $F.AB$ runs along the remaining segment, then $f<y<1$, again impossible. Hence $F.AD$ covers the remaining segment exactly, $f\ge1/\rho$, and $n>\ell f\ge\ell/\rho>s/\rho$. Thus $u=y$, $U.B=F.D$, and $U.BA$ abuts $F.DA$, again contradicting (B). In both applications of (B) we have $y=s/\ell<\min(1,s)$.

**Suppose $m>s$.** An edge passes through $Y.A$ along $Y.AD$. Reading back from $Y.B$, by §4.1 we must start with an arm of $V.A$ along $Y.BA$. Since $v\le c_*y<c_*$, it must reach the endpoint, so $V.D=Y.A$ and $v=\rho y$. The other angle $J.A$ sends one arm from $Y.B$ along the segment of length $L$. Its other arm abuts $V.AB$ and cannot extend beyond $V.B$.

If $J.AB$ abuts $V.AB$, then $j\le v<c_*$, yet $\ell j\le wy<L$, which is impossible. Thus $J.AD$ runs along $V.AB$ and $j\le\rho v$. For $\rho\le1$ we again get $wj\le wy<L$, which is impossible. Hence $\rho>1$. Now $j>\rho$, since otherwise $wj\le w\rho<L$, whereas an $AB$ stopping short requires scale at least $b$.

An $AD$ arriving along $V.AB$ cannot end at $V.B$. This follows precisely from (B), since $v<\rho<\min(\ell,w,b)$, $v/s=\rho/\ell<1$, and $V.BE$ can neither face an $A$ nor share a start with another $BE$. Since $V.AB$ cannot stop short either, $J.D$ stops short. The two arms of the angle $T.A$ filling the gap point toward $V.B$ and $J.C$, and neither can extend beyond its destination. Hence

$$
 t\le \rho v-j<(\rho-1)v<v<\rho ,
$$

so both arms must reach their destinations. By (B) only $T.B=V.B$ is possible, whence $T.AD=J.DC$, giving $t=yj>y\rho=v$, a contradiction. This exhausts the short-side case.

## 6. Continuations in the long-side case

Henceforth assume $s\ge\ell$ and use (5). Now $d<b$, and Lemma 2 gives the lower bound $b$ on the scale of an $AB$ that stops short.

### 6.1. Restrictions on extending beyond $B$

Suppose a small tile $X$ has an arm running from $X.A=J.E$ along $J.EB$, and $wj>x$.

* The arm $X.AD$ can neither end at $J.B$ nor extend beyond it. In the former case a $B$ already abuts $X.DA$ at $X.D$, and there is a protected angle at $X.A$, contrary to the terminal-angle result for $D$ in §3.1. In the latter case continue from $J.B$. In a $BB$, a $BE$ cannot end at or before $X.D$, while extending beyond it would make the small tile's arm stop short. With $BA$ the incoming tile has scale $<x$, so its $BE$ cannot cover $J.BA$. Thus we continue from an $A$ of scale $<x$, and either $B$ or $D$ must arrive exactly at $X.D$. This is again a full vertex with no $A$ abutting $X.DA$ there, again contradicting the result for $D$.
* If an edge passes through $X.B$ along $X.EB$ with remaining length $>x$, then $X.AB$ cannot extend beyond $J.B$. As before, we continue from $J.B$ with an $A$. Every $AB$ has scale $<x$ and cannot stop short, and whenever an $AD$ stops short another $A$ continues. Only $B$ can arrive, but its $BE$ cannot cover the remainder of the through edge.

**Mirror pairs.** Two tiles form a **mirror pair** if their $EC$ edges have a common start and end. If their common scale is $m\ge1$, the angle $X.A$ filling the gap at the common $E$ must have $x\ge1$. Otherwise $X.AD$ cannot stop short and must reach or pass the end of the $EB$ along which it runs, contrary to the first restriction. In particular, for each tile of a mirror pair of scale one, an edge passes through $B$ along $EB$ with remaining length at least $\ell-1>4$.

**Length toward $E$.** For $p<d=\ell/r$, the edge $P.BE$ cannot face $J.C$ at its $B$ end. Indeed, if $J.CD$ stops short, an arm points toward $P.E$ with remaining length $<w$. Thus $J.CE=P.BE$ and $j=p/r$. The tile $X$ filling the gap at the common $E$ has one arm along $P.EC$. Since $rp<\ell$, we have $x<1$, so this arm reaches the endpoint. Its other arm runs along $J.EB$ and has length at least $\ell rp/w>j$, with $wj>p>x$. By the first restriction it can only be $X.AB$.

Hence $X.D=P.C$, and $Y.C$ fills the gap. If $Y.CD$ runs along $X.DC$, then $y\le x<p$ and $ry<sp$, putting the protected endpoint inside $P.CD$. Thus $Y.CE=X.DC$, and at $X.C=Y.E$ the edge $X.CE$ can only abut $BE$. By (R), an edge passes through $X.B$ along $X.EB$ with remaining length $>x$, contrary to the second restriction.

Thus the available length toward $E$ must be at least $wd$. Otherwise every $AB$ has scale $<d<b$ and cannot stop short, while arrival at $E$ with a $B$ would make its $BE$ face a $C$. Along the way each $AD$ could only stop short and be followed by an $A$, contradicting finiteness. Lemma 3 now applies unconditionally in the long-side case.

### 6.2. Carrier edges $DC$ and an $AB$ between two $A$ angles

Suppose $g<b$ and start at an $A$ along $G.DC$ toward $G.C$. Every $P.AB$ has $p\le sg/w<g<b$. By Lemma 2 it cannot stop short, and by Lemma 3 it cannot reach the endpoint. Thus the entire path consists of $AD$ edges. Whenever a nonfinal segment $T.AD$ stops short, the next tile's $AB$ extends along $T.DC$ toward $T.C$. The contact just excluded shows that $t\ge b$.

At the end of the last segment $P.AD$, the angle $Y.C$ fills the gap at $P.D=G.C$. If $Y.CD$ runs along $G.CE$, then $Y.D$ stops short, giving an arm along the remaining segment toward $G.E$, contrary to $rg<w$. Hence

$$
 Y.CE=G.CE,\qquad Y.CD\ \text{runs along}\ P.DC,\qquad y=g\le p . \tag{8}
$$

Thus the parent tile $G$ must have a mirror partner. The first segment has scale at least $g$, and if the available length is less than $\ell b$, there is only one segment. In particular, when $s=\ell$, any carrier edge $DC$ of scale $g<b$ must be covered exactly by an entire $AD$ of the same scale.

**Lemma 4.** Suppose $F.A$ is one of the two $A$ angles at a T-junction of type $AAB$, the edge $F.AB$ lies on the interior ray separating these two angles, and

$$
 1\le f<\min(\ell,2b,w/2),\qquad rf<wd . \tag{9}
$$

Then $F$ has no mirror partner, $F.CE$ cannot face an $A$ or a $BE$ at $F.C$, and $F.CD$ cannot abut an edge incident to a $D$ at $F.C$. If also $f<b$, then $F.DC$ cannot be a carrier edge.

**Proof.** If $F.CE$ abuts a $BE$ at its $C$ end, (R) and the second exclusion of §4.1 give a contradiction. If $F$ has a mirror partner, the arm from the angle filling the gap along $F.EB$ has length at least $\ell>f$. If it is $AB$, the remaining length is $>f$, and otherwise the endpoint is $D$, giving the same contradiction. An $A$ facing $F.CE$ at its $C$ end would contradict $rf<wd$. If $F.CD$ abuts an edge incident to a $D$ at its $C$ end, the other $C$ of the $DCC$ faces $F.CE$. A $CD$ stops short, leaving too little length toward $E$, and a $CE$ gives a mirror pair. Finally, for $f<b$, (8) excludes a carrier edge $DC$. This proves the lemma.

We shall frequently use two choices of scale satisfying (9). The first is $1\le f\le\rho$, since $\rho<b\le r<\ell$ and $r\rho<w$. The second is $f=\rho+1$ when $s=\ell$. In this case

$$
 1.9<\rho<2,\quad b>2q>2+1/\rho,\quad
 1+1/\rho<q^2<d^2,\qquad \rho+1<bd , \tag{10}
$$

so $r(\rho+1)<wd$, and the remaining bounds also hold.

### 6.3. Reading back from $B$ at scale one

Let $Q$ have scale one, and suppose an edge passes through $Q.B$ along $Q.EB$ with remaining length $>1$. If the first segment in reading back along $Q.BA$ is $V.AD$ with $v\le\rho$, then $V.A$ is the middle angle of the $AAB$, with $V.AB$ between the two $A$ angles. For $v<1$, a small tile has no carrier edge. For $1\le v\le\rho$, apply Lemma 4. In either case $V.DC$ cannot be a carrier edge, so $V.AD$ cannot stop short on $Q.BA$.

If an edge passes through $Q.A$ along $Q.AD$, then by §4.1 we must start from $Q.B$ along $Q.BA$ with an $A$ and arrive with a $D$. Any $AB$ has scale at most one and cannot stop short, so the first segment is an $AD$. The preceding paragraph gives

$$
 V.AD=Q.BA,\qquad v=\rho,\qquad V.D=Q.A . \tag{11}
$$

**Corollary 5.** Under the above conditions at $Q.B$, an arm starting at $Q.D$ from an $A$ along $Q.DA$ cannot extend beyond $Q.A$.

Otherwise the arm passes through $Q.A$ along $Q.AD$, and $V.DC$ in (11) runs along the remainder of that arm. If the arm is $U.AD$, then $U.D$ stopping inside $V.DC$ gives a carrier edge, while coincident endpoints make $V.CD$ abut $U.DA$. Both contradict Lemma 4. If the arm is $U.AB$, protection of $V.C$ gives

$$
 wu-\ell\le s\rho,\qquad u\le\lambda+1/\rho<\rho<b .
$$

Thus $U.AB$ cannot stop short, while coincident endpoints give $U.B=V.C$ with $U.BA,V.CD$ in the same direction, contrary to Lemma 3. Here $U.A$ lies on the extension of $V.DC$.

## 7. Exclusion of the long-side case

### 7.1. Two paths meeting at $H.A$

We say that a tile $Q$ of scale one has a **long remainder at $B$** if an edge passes through $Q.B$ along $Q.EB$ with remaining length $>2$. Every tile of a mirror pair of scale one has this property.

**Lemma 6.** Suppose $H$ has a long remainder at $B$. Then the following assertions hold.

1. If $H.DA$ coincides exactly with an entire arm of $F$ starting at $F.A$, that arm must be $F.AD$, and an edge passes through $F.B$ along $F.EB$ with remaining length greater than one.
2. If $s=\ell$, there cannot be two tiles $H,P$ of scale one, each with its own mirror partner, such that $H.DC=P.AD$.

Let $Q$ have a long remainder at $B$. Trace the opposite side of $Q.BA$ from $Q.B$, a distance $w$. In part 2 we also allow an additional segment of length $\ell$, provided a through edge straddles the junction along the same axis. If no opposite edge can extend beyond the destination, the terminal angle must be $E$, $B$, or $D$. If an initial $BB$ uses $BA$, the scale is $\le1+1/\rho<2$, so the accompanying $BE$ cannot cover the remainder. A $BE$ leads directly to the destination. Otherwise we start at an $A$. Every $AB$ along the way has scale $<b$ and cannot stop short, and whenever an $AD$ stops short another $A$ continues.

A path ending with $D$ must consist of a single segment. For a path of length $w$ this follows directly from the first paragraph of §6.3. If the length is $w+\ell$ and some $G.AD$ immediately precedes the final segment $T.AD$, then $T.AB$ runs along $G.DC$ toward $C$, so §6.2 gives $g\ge b>\rho$. Thus $t\le1+\rho-g<1$, and $T.AB$ must reach the endpoint, which gives $g=\rho t<\rho$. Consequently a tile arriving with $D$ has scale $\rho$ or $\rho+1$, with its $AB$ between the two $A$ angles at the start, and satisfies Lemma 4.

In part 2 the point $O=H.D=P.A$ must be a T-junction. It cannot be on the boundary, since then $P.AB$ would lie on the boundary, yet there is a through edge at $P.B$. If it were a full vertex, take the path of length $w$ from $P.B$. A terminal $E$ is incompatible with $H.D$. A terminal $D$ leaves an $A$, making the last tile's $DC$ a carrier edge, contrary to Lemma 4. If the terminal angle is $B$, its tile has scale at most one. The length bound toward $E$ and Lemma 2 exclude both a remaining $AA$ and a common start of two $BE$ edges. Only another $B$ abutting the first $BE$ with its $BA$ remains. Its scale is at most $1/w$, putting the protected endpoint of its $BE$ inside $H.DA$. Thus $P.B,O,H.A$ are collinear in that order, and the opposite side cannot change edges at $O$.

In both parts we now consider two paths at $H.A$. One comes from $H.B$ and has length $w$. In part 1 the other is the given entire arm along $H.DA$, of length $\ell$. In part 2 the other comes from $P.B$ through $O$ and has length $w+\ell$.

The two paths cannot both end at $H.A$. Whenever a $B$ arrives, its tile has scale at most $1+1/\rho<b$, so its $BE$ can neither face an $A$ nor share a start with another $BE$. If both paths end there, convexity makes the incoming tiles distinct, and the two terminal angles together with $H.A$ total at least ten units, so this can only be a full vertex. If one terminal angle is $E$, both must be $E$, but coincidence of the endpoints of the two $EC$ edges would require equal path lengths. Without an $E$ there are three possibilities.

* Two $D$ angles leave an $A$, making the $DC$ of the last tile on the path of length $w$ a carrier edge, contrary to Lemma 4.
* One $D$ and one $B$ leave $AA$ or $B$. The former makes a short $BE$ face an $A$. In the latter case the two $BE$ edges cannot have a common start. Using $BA$ gives the incoming tile scale at most $(1+1/\rho)/w<1$, yet its $BE$ must end together with the terminal tile's $DC$, of length at least $s$.
* With two $B$ angles, neither short $BE$ can face an $A$, so only $K.D$ can fill the gap. The edge $K.DC$ ends together with one $BE$, and $K.DA$ does not extend beyond the other. Thus $sk\le1+1/\rho<s$ and $k<1$, contrary to the first exclusion of §3.1.

Hence one path extends beyond $H.A$ and the other ends there. A terminal $E$ cannot occur at a T-junction, and a terminal $B$ in the middle would again make a short $BE$ face an $A$. Thus only $D$ can arrive. Denote the terminal tile by $F$. In part 1 it is the given tile, with $f=1$. In part 2 we have $f=\rho$ or $\rho+1$.

### 7.2. Following the path through $H.A$ to $F.C$

Continue the path that passes through $H.A$ along $F.DC$ to $F.C$. Its total length is

$$
 M=\begin{cases}
 w+s,& f=1,\\
 2w+\ell,& f=\rho,\rho+1 .
 \end{cases}
$$

For $f=1$, if $F$ has a mirror partner or $F.CE$ abuts a $BE$ at its $C$ end, the mirror-pair result of §6.1 or (R), respectively, already gives the conclusion of part 1. In all remaining cases, $F.CE$ faces neither an $A$ nor a $BE$ at its $C$ end, and $F.CD$ does not abut an edge incident to a $D$ there. For $f>1$ this is Lemma 4. For $f=1$ the first restriction follows from $r<w$ and the cases just settled. For the second, at a $DCC$ the other $C$ would either place a $CD$ along $F.CE$ and stop short, leaving too little length toward $E$, or use $CE$ and give a mirror pair.

For $f=1$ we have $M/w<2<b$. For $f>1$, (10) gives $M/w=2+1/\rho<b$, and the starting point is the $B$ of a tile with a mirror partner, with remainder greater than four. Thus if an initial $BB$ uses $BA$, the accompanying $BE$ is too short. If $L.BE$ reaches $F.C$, then $u_L=M$ and $F.CE$ can only abut $I.BA$, but $wi\le rf$ while $I.BE=L.EC$ gives $i=rM$. Thus we start at an $A$, no $AB$ can stop short, and a terminal $D$ has already been excluded. Only arrival with $T.AB$ remains. Now

$$
 t\le M/w<b,\qquad f<bd,\qquad 3t<9<r^2f,\qquad t<f+1 ,
$$

so (6) gives $t=f$. The total length preceding the last segment is therefore

$$
 M-wf=\begin{cases}
 s,&f=1,\\
 \ell(1+2\rho-\rho^2),&f=\rho,\\
 \ell(1+\rho-\rho^2),&f=\rho+1 .
 \end{cases}
$$

In the last two rows $1.9<\rho<2$, so the third value is strictly negative and the first two are strictly between zero and $w$. Each positive value forces the initial $AD$ to stop short inside the first $BA$, contrary to the first paragraph of §6.3. This proves Lemma 6.

### 7.3. Exclusion of parent tiles of scale one

An edge $BE$ of scale one cannot be a carrier edge, since the length required toward $E$ is at least $w$.

**Carrier edge $DC$.** Suppose $Y$ has scale one and a mirror partner. Then $Y.D$ cannot lie inside an edge $G.DC$ with $g<b$ and $Y.DC$ pointing toward $G.D$. Otherwise the angle filling the gap at $Y.D$ sends an arm along $G.DC$ toward $G.C$, so $g\ge1$. By §6.2 the initial arm is $T.AD$ with $t\ge g$. Thus $T.AB$ runs along $Y.DA$ beyond $Y.A$, contrary to Corollary 5, since §6.1 guarantees a through edge at $Y.B$ with remaining length at least $\ell-1$.

Take a carrier edge $H.DC$ of scale one. Since $s<w<\ell b$, §6.2 gives a single segment $P.AD$ with $1\le p\le\lambda<b$, $P.D=H.C=Y.C$, $Y.CE=H.CE$, and $Y.CD$ along $P.DC$. If $p>1$, then $Y.D$ lies inside $P.DC$ with $Y.C=P.D$, contrary to the preceding paragraph. Thus $p=1$, and $R.C$ fills the gap at $Y.D=P.C$. If $R.CD$ runs along $P.CE$, then $R.D$ stops short, leaving too little length for the resulting arm toward $P.E$. Hence $R.CE=P.CE$, so $R$ also has scale one and a mirror partner, and $R.CD$ runs along $Y.DA$.

If $s>\ell$, then $Y.A$ lies inside $R.CD$. By (11), $V.D=Y.A$, $v=\rho$, and $V.DC$ runs along the remainder of $R.CD$. Since $s\rho>s-\ell$, the point $R.D$ lies inside $V.DC$ with $R.DC$ pointing toward $V.D$. Applying the restriction at the start of this case to $R,V$ gives a contradiction. If $s=\ell$, then $H.DC=P.AD$, and $H,P$ both have scale one and mirror partners, contrary to part 2 of Lemma 6.

**Carrier edge $EC$.** Let $H.EC$ be a carrier edge of scale one. The tile $P$ supplying the initial arm has $p\le r/\ell<1$, so the arm must reach $H.C$. Apply the table in §4.2. Rows I and II give $y\le p$, but the other edge of $Y$ running along $H.CD$ is an $EC$ of length $ry<s$, putting a protected endpoint inside $H.CD$.

In row IV we have $Y.EC=P.BE$, $y=p/r\le1/w$, $P.EC=Z.BE$, and $z=r^2y$. The point $Y.D$ lies inside $Z.BA$. Let $U.A$ fill the gap, with an arm of length $m$ along $Y.DA$ and the other arm pointing toward $Z.A$. If $u\ge1$, then $m\ge\ell\ge\ell wy$. If $u<1$, the other arm cannot stop short, so $wu\ge wz-sy$ and $m\ge\ell(r^2-s/w)y$. In both cases

$$
 m>\ell y+s\rho y .
$$

Indeed, $s/\ell^2<1/q^2<0.6$, so $r^2-s/w>w-1>1+sw/\ell^2$. At the other end $Y.B$ lies inside $H.CD$ with remaining length $s-y>y$. Since an edge passes through $Y.A$ along $Y.AD$, reading back along $Y.BA$ must end with a $D$ by §4.1. The incoming tile has scale at most $\rho y$, so its $DC$ cannot cover $m-\ell y$, a contradiction.

Thus only row III remains. By (7) in §4.4, $y=\lambda\ge1$ and $z=r^2/\ell\ge\rho$. At $K.E=H.E$, the edge $K.EC$ runs along $H.EB$ and has length $wz$. At $Z.B=Y.E$, the edge $Z.BA$ runs along $Y.EB$ and also has length $wz$. Thus $Q=H$, and also $Q=Y$ when $\lambda=1$, has a long remainder $wz-1>2$ at $B$.

* If $s>\ell$, then $H.D$ lies inside $Y.CD$, and $U.A$ fills the gap. By Corollary 5 the arm along $H.DA$ cannot extend beyond $H.A$. If it stopped short, we would have $u<1$, so it must end at $H.A$. Part 1 of Lemma 6 gives $U.AD=H.DA$ and $u=1$, with an edge passing through $U.B$ along $U.EB$ and remaining length greater than one. Thus $U.AB$ cannot stop short, and since $U.B$ is a T-junction and $4+6>8$, it cannot end at $Y.D$ either. It must extend farther. From $Y.D$ the angle filling the gap sends an arm along the remaining segment toward $U.B$, a total distance less than $w$. Every $AB$ has scale $<1$ and cannot stop short, and whenever an $AD$ stops short another $A$ continues. Since $U.B$ is a T-junction with a different axis, only $B$ can arrive, but its $BE$ has length less than one and cannot cover the remainder of the through edge.
* If $s=\ell$, then $H.CD=Y.CD$. If a $B$ fills the gap between the two $D$ angles, its $BE$ has length at least $\ell$, so its $BA$ extends along some $Q.DA$ beyond $Q.A$, where $Q=H$ or $Y$. By (11), a tile of scale $\rho$ covers $Q.BA$ exactly with its $AD$, but its $DC$ has length only $w$ and cannot cover the remaining length $\ge w\ell-\ell$. Thus two $A$ angles fill the gap. By Corollary 5 and the fact that arms of small tiles cannot stop short, the arms along $H.DA$ and $Y.DA$ both reach their endpoints. Part 1 of Lemma 6 makes both tiles cover these edges exactly with their $AD$ arms, each at scale one. Hence the two $AB$ edges have a common start and end. But at the two $B$ angles a through edge extends beyond one $EB$ by strictly more than one, so the protected endpoint of the other $BE$ must lie inside the through edge.

Thus no parent tile has scale one, contradicting existence in §1.1 and the normalization in §3. This proves the theorem. $\square$
