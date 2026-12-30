# Reproducing the shorter finite checks for the dyadic bound

[Mathematical reductions](../../../Paper/Dyadic-Areas/reductions.md) · [Shared arithmetic and original checks](../README.md)

These programs verify the finite steps in §§2–6 of the reductions. The paper proves the geometric coverage, including the deletion order in the acute case and the shared-arm restrictions in the seven case. The checks here use those results. The earlier local tables and the three geometric identity arguments remain part of the proof.

## Run the checks

Use Python 3.10 or later with the standard library. Keep this directory under `Code/Dyadic-Areas/` so that the shared Python modules one level up are available. From `Code/Dyadic-Areas/Reductions/` run the four commands below. They are independent and require no downloads, generated inputs or prior runs.

~~~sh
python -E -S -B -X utf8 acute_triples.py
python -E -S -B -X utf8 acute_neighbors.py
python -E -S -B -X utf8 acute_endpoints.py
python -E -S -B -X utf8 seven_factors.py
~~~

Expect exit status zero and final lines `OK 26543`, `OK`, `OK` and `OK 24 x 1`, respectively. Keep assertions enabled. All six scripts reject `-O` and `-OO`. For a discrepancy, record the Python version, the command, the last counts printed and the traceback.

## Acute case

Here $c=\sqrt2$. Each subdivision uses open intervals in $(1,c)$. The endpoints lie in $\mathbb Q(c)$ and cannot be the roots sought in this argument. Coefficient signs give necessary conditions for positivity. Sign variations bound the number of real roots from above.

### Three positions, §2

[acute_triples.py](acute_triples.py) groups the three columns by compatible valuations, starts with the two smallest groups and bisects to depth nine. On each of the 512 intervals it takes the least of the three bounds from the pairwise cross differences. A real configuration would require the sum of these minima to reach two. No triple does.

| $i,j$ | Distinct first pairs | Pair and interval with a possible third entry | Third entries counted over these intervals | Survivors |
|---|---:|---:|---:|---:|
| 0,0 | 2,416 | 0 | 0 | 0 |
| 0,1 | 12,542 | 471 | 8,672 | 0 |
| 1,0 | 4,351 | 6 | 10 | 0 |
| 1,1 | 5,022 | 106 | 1,056 | 0 |

The final 26,543 counts distinct ordered pairs evaluated across all three comparisons, with the polynomial cache shared between rows.

### Adjacent groups, §3.2

[acute_neighbors.py](acute_neighbors.py) starts with 96 records passing the slope and whole-interval tests. The sign restrictions on 256 intervals leave four distinct polynomials, all from $20021$. Each printed certificate gives the degree, constant coefficient, quadratic coefficient and the finite-field image $(p,c_0)$. The degrees are $7,9,9,11$. Each image preserves degree and is irreducible, contradicting the required even relative degree.

### Endpoints, §3.3

[acute_endpoints.py](acute_endpoints.py) first separates the sources prescribing $Q_{17}$ or $Q_{46}$ from the other two columns modulo $131071$. The first five lines correspond to $Q_{17}$ and the sixth to $Q_{46}$. Each line gives $i,j,g$ and the two image-set sizes. The program checks that the sets are disjoint. For the remaining sources it tests positivity on eight intervals before cross multiplication and then uses 128 intervals for the final sign tests.

| Approach | 0. Valuations | 1. Cross differences | 2. Slope | 3. Whole interval | Distinct equations left |
|---|---:|---:|---:|---:|---:|
| M, full-leaf end | 1,670 | 994 | 523 | 32 | 0 |
| S, short-arm end | 1,686 | 1,558 | 694 | 27 | 3 |

The numbered headings are the output counter keys. The program checks irreducible images of the three remaining polynomials and verifies all coefficients of the sextic. Section 3.3 excludes the two odd degrees and gives the two exact sign evaluations that locate a forbidden root of the sextic.

## Seven case

[seven_factors.py](seven_factors.py) calls [seven_arms.py](seven_arms.py) for the pairs of §4, recovers possible proper factors as in §5 and invokes [seven_terminal.py](seven_terminal.py) for §6. The counters have the following meanings.

| Quantity | Count |
|---|---:|
| Pairs with compatible arms | 236,997 |
| Pairs passing the necessary real-range tests | 234,729 |
| Formal identities, handled geometrically | 3 |
| Nonidentities passing the dyadic slope test | 14,763 |
| Distinct reduced polynomials of degree at least three, maximum degree 17 | 12,285 |
| Polynomial and proper-factor degree pairs after four small primes | 2,377 |
| Recovered factors passed to the whole-polynomial test, counting repetitions | 499 |
| Distinct candidates for the terminal check | 24 |

For each surviving degree the program uses both images of $c$ modulo $2^{61}-1$, checks the coefficient bound for unique recovery and tests divisibility exactly. The 24 candidates have degrees $3,4,5,6,7,8,14$ with respective counts $1,1,2,9,4,6,1$. A candidate need not itself be irreducible.

[candidates.txt](candidates.txt) fixes the row numbers in §7. Each line lists coefficient pairs $(a,b)$ for $a+b\sqrt2$ in ascending powers, starting with the constant term. The rows are in lexicographic order and numbered from one. The full run regenerates the list, checks equality row by row, then verifies one additional designated position per polynomial on the entire positive axis. A modular collision by itself never certifies equality.

Two optional commands isolate the pair counts and the terminal certificates.

~~~sh
python -E -S -B -X utf8 seven_arms.py
python -E -S -B -X utf8 seven_terminal.py
~~~

The first reports 236,997 pairs and three modular matches in the sum column. The second checks the supplied 24 rows directly and prints `OK 24 x 1`. Only the full `seven_factors.py` run verifies that the generated candidates agree with the supplied list.
