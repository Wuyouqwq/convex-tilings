# Verifying the area-polynomial calculations

**You Wu** · [Paper and statements](../../Paper/Area-Polynomials/README.md) · [Code index](../README.md)

The two programs cover separate finite steps. Both use only the Python 3.10+ standard library. They have no input files, make no network requests and write only to standard output. From this directory run the following two commands.

~~~sh
python -E -S -B -X utf8 contacts.py
python -E -S -B -X utf8 coefficients.py
~~~

Use a Python 3 executable named `python3` if appropriate. Assertions check the results. The programs reject `-O` and `-OO`. Normal completion returns status zero.

## The five-center contact table

[contacts.py](contacts.py) checks [Chapter 5, §5.1](../../Paper/Area-Polynomials/05-five.md). It generates incidence lists, quotients by the five center labels, and enumerates every cyclic order of neighbors of the resulting bipartite graphs. The sphere test uses Euler characteristic two. Two contacts with equal incidence strings remain different vertices through every face test.

The output gives all 25 inputs. A row reports the number of sphere rotations before geometric exclusions, then the number of retained outer-face choices and their center counts. Global reversal and interchange of repeated ordinary point names are forgotten in the last count. The three rows with multiple points and at least four outer centers print the required face boundaries, using the first index of each repeated string. The expected final line is

~~~text
Verified 25 inputs, 12 planar types, 33 marked outer choices.
~~~

This computation is used in the five-target upper bound. The angle, length and disjointness arguments for the surviving graphs are given in Chapter 5. The program makes no claim that a surviving embedding is geometrically realizable.

## The coefficient check for every exponent

[coefficients.py](coefficients.py) checks [Chapter 7, §7.3](../../Paper/Area-Polynomials/07-components.md) and [Chapter 9, §§9.3–9.4](../../Paper/Area-Polynomials/09-uniform.md). It counts labeled components by representatives and independently by the one-group counting formula. It specializes the denominator in (4) of Chapter 9 to the truncated binary polynomial ring. Each printed parameter is encoded as an integer whose bit $i$ is the coefficient of $z^i$. In particular 7 represents $1+z+z^2$. The accompanying number is its multiplicity.

The program computes the inverse twice. One method divides successively by the linear factors. The other uses binary powers to build the denominator and solves the coefficient equations by convolution. Both work exactly, including the truncation at $z^L$.

| $N$ | Component counts by degree | Total degree | $u,L,P$ | Required indices | Largest order and positions |
|---|---|---:|---|---|---|
| 4 | $3,24,31$ of degrees $1,2,4$ | 175 | $19,27,64$ | 0–71 | 26 at 63 |
| 5 | $30,165,271$ of degrees $2,4,8$ | 2888 | $173,269,512$ | 0–607 | 268 at 510 and 511 |

No required coefficient vanishes. The two methods also agree through 135 and 1119 respectively, checking one extra period. The finite-to-infinite inference uses the denominator bound in §9.4. This program does not inspect any contact graph. For four targets [Chapter 10](../../Paper/Area-Polynomials/10-four-by-hand.md) proves the same nonvanishing without a program.

**Related entries.** [D130160](../../Results/Topics/G0021.md#d130160), [T130291](../../Results/Topics/G0022.md#t130291), [D240314–D240316](../../Results/Topics/G0114.md#d240314).
