# Blue polygons and yellow equilateral triangles in a square

[The two minimum theorems](../../Paper/Odd-Area/Blue-Minimum.md) · [Computations](../README.md)

The [coverage proof](../../Paper/Odd-Area/Blue-Minimum.md#4-why-the-search-covers-every-tiling) reduces the two problems to 50 triples $(B,H,k)$. The smaller statement, with exactly three yellow triangles, uses 20 of them. The programs below expose two different checks.

* [check.py](check.py) audits every complete record in [faces.txt](faces.txt), including a reconstruction of the equations and an exact check of the equality layout. It uses Python 3.10 or later and the standard library.
* [search.py](search.py) builds [frames.cpp](frames.cpp) with `g++` supporting C++17. It generates the search tree without consulting the retained records, calls the Python checker, then compares the branch counts and the complete multiset of records with the published data. This is the procedure for checking the earlier eliminations as well.

Run the commands from this directory with assertions enabled. No network access or third-party Python modules are needed.

## 1. Audit the records

```text
python -B check.py
python -B check.py --three
```

The first command checks all 4,528 records. The second checks the 720 with $H=3$. The indicator on each line of [counts.tsv](counts.tsv) is a count of records with a particular algebraic conclusion. The following totals include multiple labelings.

| Final test | All 50 branches | 20 with $H=3$ |
| --- | ---: | ---: |
| Full column rank after closure | 4,048 | 592 |
| Nonzero row with all coefficients of one sign | 316 | 60 |
| Impossible sum of neighboring pentagon sides | 4 | 4 |
| Area of five inscribed triangles too large | 8 | 0 |
| Three sides forced equal despite unequal angles | 88 | 0 |
| Blue angles determined as $15^\circ,15^\circ,150^\circ$ | 60 | 60 |
| Two equal sides enclosing $150^\circ$ | 4 | 4 |

In each of the last two rows the checker reads the actual incidence triples. Their combined signature contains each choice of yellow wall and each assignment of four independent reading signs once. The final coordinate check uses all 28 pairs of pieces. No geometric tolerance is involved.

The checker reads the number of recursive calls from the table. It cannot infer this number, or whether the tree was exhausted, from completed records alone. In particular the largest branch produces no record at all.

## 2. Regenerate the search

Choose a new output directory outside the source tree. For example, from this directory the following commands put the calculations beside the repository. The first calculation is a subset of the second. Separate output directories make them independent.

```text
python -B search.py ../../../blue-three --three --workers 4
python -B search.py ../../../blue-all --workers 4
```

For either run the last line should say

```text
All branch counts, face records and both row spaces agree.
```

The smaller run visits **40,779,210** states. The full run visits **3,624,286,077**. Of those, **3,445,925,319** belong to the single case $(7,1,4)$, with zero retained records. Allow substantially more time for the full run. A state is an invocation of `solve`, counting a shared prefix once in a split branch.

The driver uses at most the requested number of concurrent jobs, between one and six. It keeps individual job outputs in `progress/` under the chosen directory. Executables are placed in a temporary directory for the duration of the calculation. When a whole run succeeds, `counts.tsv` and `faces.txt` are written in canonical order. The generated records can be audited again independently of compilation.

```text
python -B check.py ../../../blue-all
```

To continue an interrupted run in the same directory, add `--resume`. To extend a completed three-yellow run to all cases, use its directory with `--resume` and omit `--three`. Reuse is restricted to matching C++ source and job names. Use only your own unchanged progress files. Choose a fresh directory when an entirely new enumeration is required.

```text
python -B search.py ../../../blue-all --workers 4 --resume
```

### How the split works

By default the two cases $(7,1,4)$ and $(7,1,3)$ use 128 and eight jobs respectively. Set `--parts 1` for a single traversal per case. With $p$ parts, every process enumerates the same prefix to depth four. Number the calls at depth four from zero in traversal order. Process $i$ handles precisely the subtrees whose number is $i$ modulo $p$. Only process zero counts calls at smaller depths. Every complete record in a split case has depth at least four because the four corners give distinct faces. Thus taking the union with multiplicities gives exactly the unsplit result. The split does not depend on timing.

For a small direct invocation on a POSIX system, the following compiles only the triangle version and runs the case $(2,3,3)$.

```text
g++ -std=c++17 -O3 -Wall -Wextra -DDIMENSION=3 frames.cpp -o ../../../blue-faces
../../../blue-faces 2 3 > ../../../blue-sample.txt
```

The status on standard error is `done 1190 leaves=12`. The optional last two arguments are the number of parts and the zero-based part index. Retain the assertions. Every product in integer elimination is preceded by magnitude checks. The Python calculation uses integers of arbitrary precision, including pairs of integers for quadratic coefficients.

The [individual part counts](parts.tsv) make a smaller test possible even for $(7,1,4)$. For example, compile the four-sided version and run part zero of 128.

```text
g++ -std=c++17 -O3 -Wall -Wextra -DDIMENSION=4 frames.cpp -o ../../../blue-quads
../../../blue-quads 7 1 128 0
```

This should report `done 20536569 leaves=0`. For another part change only the last argument to an integer from 0 to 127. These counts include the shared prefix in part zero alone. With the default split a full run compares all 128 counts separately and writes a matching `parts.tsv`. A different split is compared at the level of the complete branch.

## 3. Reading the certificate

Each `case B H k` block of [faces.txt](faces.txt) has the same key as a row of [counts.tsv](counts.tsv). An empty case block contains no complete records. Within a block two lines beginning `angles` and `lengths` specify a pair of row spaces shared by the subsequent records. A vertical bar separates rows. Each row is primitive integral, in pivot order, with a positive pivot.

* An angle row contains $k$ coefficients followed by the right side, in units of $30^\circ$. Index $i$ refers to the true corner between prototype sides $i$ and $i+1$ modulo $k$.
* A length row is homogeneous. It has the $k$ prototype side coefficients, one coefficient per yellow triangle, then the coefficient of the common square side. These are the seam equations before the optional two closure rows.

Each remaining line starts with $B$ reading signs. It encodes one complete record, with junctions in traversal order separated by vertical bars. A token `i.s` means vertex $i$ receives the contact from its preceding neighbor on side $s$. A star marks a straight angle. The first $B$ vertex numbers, starting at zero, denote blue pieces. The next $H$ denote yellow triangles. The last four denote the walls in cyclic order. The side facing the next neighbor advances by the sign at a blue corner, by one at a yellow corner, and by zero at a straight angle or wall.

For example the first junction of the first record is `5.0 6.0 2.0 0.0` in the case $(2,3,3)$. Vertices 5 and 6 are successive walls. Vertex 2 is yellow, contributing two units of angle. Vertex 0 is the first blue, read positively, contributing $x_0$. Thus $x_0+2=3$ at that corner.

The code for `reconstruct` in [check.py](check.py) recovers every angle equation from this notation. It checks opposite contact readings, one cyclic link at each graph vertex, connectivity, Euler's formula, all corner labels and the junction budget. The C++ length calculation follows each contact through straight junctions. The independent Python calculation builds components on whole tile sides and colors each component by its two banks. Their row spaces must agree on every record. The checker then applies the [algebraic tests](../../Paper/Odd-Area/Blue-Minimum.md#6-results-of-the-finite-search) and [recovers the layout](../../Paper/Odd-Area/Blue-Minimum.md#7-reading-the-equality-picture).
