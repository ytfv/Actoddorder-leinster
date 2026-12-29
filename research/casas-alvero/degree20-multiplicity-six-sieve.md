# Degree-20 multiplicity-six sieve: independent regression

**Status:** exact necessary-condition computation for the selected multiplicity slices; not an exclusion of any root-multiplicity profile and not a proof of degree 20. Any claim that these slices exhaust degree 20 is conditional on the unverified M ≤ 6 claim in Jandhyala's AI-generated Hexagon v1 submission.

The existing `degree20_multiplicity_sieve.py` implements two filters for a selected root of multiplicity $m$:

1. The centroid condition modulo $19^2$, with witness labels in $\{0,1\}$.
2. The complete label conditions from the reduction modulo $5$ to (x^{10}(x-1)^5(x+1)^5), with labels in $\{-1,0,1\}$.

The source-reported control cases (which should themselves be independently audited) are:

| $m$ | Candidates modulo $19^2$ | Labels modulo $5$ | Compatible survivors |
|---:|---:|---:|---:|
| 7 | 226 | 47,319 | 153 |
| 8 | 119 | 15,471 | 72 |

I independently reimplemented the recurrences and exhaustive finite enumerations. The independent implementation reproduces both control triples exactly. Applying the same sieve at $m=6$ gives:

| $m$ | Candidates modulo $19^2$ | Labels modulo $5$ | Compatible survivors |
|---:|---:|---:|---:|
| **6** | **494** | **137,522** | **347** |

The $m=6$ result is now a regression assertion in `test_degree20_multiplicity_sieve.py`. Reproduce it with:

```sh
python3 -m unittest discover -s research/casas-alvero -p "test_*.py" -v
python3 research/casas-alvero/degree20_multiplicity_sieve.py --m 6
```

## Interpretation and next obligation

The 347 surviving subsets are not counterexamples. They are only compatible with these two necessary-condition filters. The sieve does not yet impose all characteristic-zero witness equations, and it does not combine the conditions across every distinct root.

The next mathematically meaningful step is to intersect these surviving label patterns with the residual elementary-symmetric equations
[
e_s(\Delta_j)=0,qquad s=1,\ldots,14,
]
for the actual multiplicity profile and all possible witness choices. Any exclusion must end in an exact, independently checkable certificate (for example, a unit-ideal certificate after saturation by root differences).

The $m=6$ extension is a new computational regression result, not a theorem. Its value is that the finite sieve can now be used as a reproducible front-end to the residual algebraic elimination, with the $m=7,8$ source-reported control counts guarding against indexing or recurrence errors. The source is an AI-assisted, computer-assisted preprint and is not peer reviewed. Its author reports two independent implementations and mutation testing; our matching regression counts still do not constitute an independent audit of the full multiplicity bound.
