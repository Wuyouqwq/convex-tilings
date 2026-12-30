# Integer polynomials in the areas of similar tiles

**You Wu**

[Papers](../README.md) · [Verification programs](../../Code/Area-Polynomials/README.md) · [Area results](../../Results/Areas.md)

**Why do five targets give both 8 and 2888?** Take five mutually similar convex nonrectangles in a square completed by rectangular fillers. Divide each target area by the sum of the five target areas. For each particular list of shares, an integer polynomial of total degree at most **8** gives $1/2$, and some list requires degree eight. A **single** integer polynomial required to give $1/2$ on every such ordered list has least degree **2888**. We determine both degrees also for every $2^{-k}$.

## The setting

Tile a unit square by $N$ mutually similar compact convex targets with nonempty interior, none a rectangle, and any finite number of positive-area rectangular fillers, possibly zero. Interiors are disjoint. There are no restrictions on filler directions, sizes, T-junctions or partial side contacts. The prototile may vary between tilings. For each target keep a specified similarity from the prototile, direct or reflected. Unless stated otherwise reflections are allowed.

Write $X_i$ for the target areas, $S=\sum_i X_i$ and $p_i=X_i/S$. The denominator excludes all fillers. We work with ordered lists and polynomials with **integer** coefficients in the $N$ shares, measuring total degree. For $k\ge1$ put

$$
 \delta_k(p)=\min\{\deg P:P(p)=2^{-k}\},\qquad
 U_N(k)=\min\{\deg P:P(p)=2^{-k}\text{ for every admissible }p\}.
$$

The same definitions and answers apply to completions of arbitrary rectangles, since a common rescaling and one more rectangular filler put such a tiling in a square without changing the shares. Using unnormalized target areas in place of the shares would make a uniform polynomial impossible. Shrinking the tiling into a corner and filling the rest lets all areas tend to zero, where the constant coefficient would have to equal $2^{-k}$.

## Theorem A. Choosing a polynomial for the given list

For $N\ge2$ put $d=2^{N-2}$ and, for a power of two $D$, define

$$
 b(D,k)=\max\left\{0\le j<k:j+\nu_2\binom{D+j-1}{j}<k\right\}.
$$

Here $\nu_2$ is the exponent of two. The largest possible $\delta_k$ is as follows.

| Targets | All copies direct | Reflections allowed |
|---|---:|---:|
| $N=2$ | $k$ | $k$ |
| $N=3$ | $2\lceil k/2\rceil$ | $2\lceil k/2\rceil$ |
| $N\ge4$ | $d+b(d,k)$ | $d+2b(d/2,k)$ |

For each fixed $N$ and each column, a single tiling with real algebraic coordinates works for all $k$. When $N\ge4$ the right column can be attained with **any prescribed positive numbers of direct and reflected targets** adding to $N$. One reflected quadrilateral suffices, even with distinct shares and no subset of whole targets of total share $1/2$. For even $N\ge4$ the mixed maximum can also be attained with largest-to-smallest area ratio arbitrarily close to one.

The two columns agree through $k=N-2$ for $N\ge4$. At $k=N-1$ the values are $d$ and $d+4$. Thereafter the second is strictly greater. For either expression $F(k)=aD+ab(D,k)$ the least period of $F(k)-ak$ is $2^{D-1}$.

## Theorem B. One polynomial for every list

Allow reflections and let the shape vary. The uniform degrees for $N=2,3,4,5$ at $1/2$ are respectively $1,5,175,2888$. More generally $U_2(k)=k$, [§9.2](09-uniform.md) gives the full three-target formula, and

$$
 U_4(k)=175+2(k-1),\qquad
 U_5(k)=2888+4\left\lfloor\frac{k-1}{2}\right\rfloor .
$$

All these uniform degrees remain the same on restricting to rational actual target areas. For example the first six exponents give

| $k$ | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---:|---:|---:|---:|---:|---:|
| Four targets, individual maximum | 4 | 4 | 8 | 8 | 12 | 12 |
| Four targets, uniform | 175 | 177 | 179 | 181 | 183 | 185 |
| Five targets, individual maximum | 8 | 8 | 8 | 12 | 16 | 16 |
| Five targets, uniform | 2888 | 2888 | 2892 | 2892 | 2896 | 2896 |

An optimal uniform polynomial is specified by a factor product in [Chapter 7](07-components.md) and one inverse modulo $2^k$ in [Chapter 9](09-uniform.md). A list-specific polynomial can exploit whichever relation holds at that list. A uniform one must account for 58 distinct irreducible hypersurfaces for four targets and 466 for five.

## Reading the proof

| Chapter | Main step |
|---|---|
| [1. The direction equation](01-directions.md) | A nonzero formal boundary record with at most five terms |
| [2. Individual lists and sign changes](02-degrees.md) | Exact divisibility of reciprocal coefficients, upper bounds and periods |
| [3. Sharp examples](03-examples.md) | Matching lower bounds in real tilings, including every split by handedness |
| [Supplement 3A](03a-near-equality.md) | Nearly equal targets for every even $N\ge4$ |
| [Supplement 3B](03b-parallelograms.md) | Upper bounds for parallelograms without fillers, including sharpness at two and three tiles |
| [4. Contact graphs](04-contacts.md) | Nonright corners, face angles and the four-target hole |
| [5. Five targets with four nonright angles](05-five.md) | Multiple contacts, whole shared sides and the surviving shapes |
| [6. Two axis pairs](06-two-axes.md) | Eighth-root relations and the obstruction to two mixed pairs |
| [7. The component equations](07-components.md) | Irreducibility, multiplicities, degree sums and the half-value polynomial |
| [8. Realizing open sets](08-realization.md) | Actual and rational area lists dense in every retained component |
| [9. Exact uniform degrees](09-uniform.md) | The common vanishing equation, modular inverse and all exponents |
| [10. Four targets by hand](10-four-by-hand.md) | A second proof of the four-target coefficient calculation |

## Scope of the finite checks

Theorem A and the four-target case of Theorem B have proofs by hand. The five-target half-value lower bound uses the open sets of Chapter 8 and algebraic divisibility. For the matching upper bound two multiple-contact cases use the [rotation enumeration](../../Code/Area-Polynomials/contacts.py) in §5.1. The geometry after enumeration is proved in Chapter 5. For the five-target result at all exponents a separate [finite-ring check](../../Code/Area-Polynomials/coefficients.py) proves the required coefficient nonvanishing using the propagation bound of §9.4. The [verification guide](../../Code/Area-Polynomials/README.md) gives the commands and expected output.

The area hypersurfaces describe the complex Zariski closure of the realizable lists. Membership alone is not asserted to decide geometric realizability. The uniform formulas here concern the stated completion model. Fixing a prototile or forbidding fillers can change the family of lists.

**Result entries.** [G0265 · Individual degrees and reflections](../../Results/Topics/G0265.md#t410034), [G0020 · Axis relations](../../Results/Topics/G0020.md#t130153), [G0021 · Four and five targets](../../Results/Topics/G0021.md#t130236), [G0022 · Area components](../../Results/Topics/G0022.md#t130320), [G0114 · Uniform dyadic values](../../Results/Topics/G0114.md#t240190).
