# Exact finite computations for the dyadic bound

[Theorem](../../Paper/Dyadic-Areas/00-theorem.md) · [Proof outline and chapters](../../Paper/Dyadic-Areas/README.md)

Use Python 3.10 or later with assertions enabled. The eleven files in this directory use only the standard library and require no input files or network access. From this directory, run any of the following independently.

~~~sh
python -E -S -B -X utf8 angles.py
python -E -S -B -X utf8 acute.py
python -E -S -B -X utf8 seven.py
~~~

Each program should exit successfully and end with **OK**. Omit the optimization flags that disable assertions.

## What the programs check

* [angles.py](angles.py) cuts the same integer slices for four and five angles. The final lists consist of three quadrilateral points and, for pentagons, a segment and four isolated points. [Chapter 1](../../Paper/Dyadic-Areas/01-angle-reduction.md) continues the geometric reduction.
* [acute.py](acute.py) runs [arithmetic](acute_base.py), [initial configurations](acute_first.py), [pairs of registrations](acute_pairs.py) and [paths](acute_paths.py). The four main batches contain 37,557, 54,468, 1,686 and 6,013 cross products. The endpoint filters leave 26 and 37 equations for the two types. The rules and remaining tests are in [Chapter 7](../../Paper/Dyadic-Areas/07-acute-checks.md).
* [seven.py](seven.py) generates the [five-position tables](seven_tables.py), uses [real and dyadic arithmetic](seven_real.py) and [finite-field arithmetic](seven_mod.py), then runs the [terminal tests](seven_check.py). The initial 1,044,974 pairs include identities. There are 29,131 distinct polynomials after reduction. The terminal list consists of 24 upper and 11 lower polynomial–interval pairs. These counts are explained in [Chapter 8](../../Paper/Dyadic-Areas/08-seven-checks.md).

The 35 pairs count candidates indexed by a polynomial and a parameter interval. They need not give distinct irreducible polynomials. The geometric coverage arguments are in the paper.


## Related proofs

The [shorter finite tests](Reductions/README.md) call arithmetic routines from this directory. The [proof by hand](../../Paper/Dyadic-Areas/Hand/README.md) gives the local case analyses directly. See [all computations](../README.md) for the separate classification of quadrilaterals.
