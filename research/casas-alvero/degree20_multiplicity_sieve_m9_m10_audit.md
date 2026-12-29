# Independent reproduction of the degree-20 multiplicity-nine and -ten first sieve

**Status:** exact reproduction of the first-stage finite enumeration (the four-prime sieve's Check 2) for multiplicities 9 and 10. This does **not** reproduce or prove the later local/lifting checks that exclude those multiplicities, and it does not establish the global bound M ≤ 6.

## What was added

The existing `degree20_multiplicity_sieve.py` already reproduced the published first-stage counts for multiplicities 7 and 8, and extended the same recurrence to multiplicity 6. I extended the same exact integer/modular enumerator to multiplicities 9 and 10 and added regression checks for the full Check 2 data.

There are two source-specific restrictions:

- **Multiplicity 10:** the p=5 argument gives y_15=b_15=0 exactly, so index 15 is omitted from the centroid-witness subset J. It remains zero in the coefficient recurrence.
- **Multiplicity 9:** the valuation argument in the source forces the residue of y_9 to be nonzero. The checker keeps the complete raw label count, then applies s_9≠0 only when computing the used labels compatible with J.

The mathematical justification for these two restrictions is imported from Section 5.2 of V. Jandhyala, *Root multiplicities of hypothetical Casas–Alvero counterexamples: degree twenty and the degrees 8p^a*, Hexagon v1 (20 December 2026). The new checker independently recomputes the finite combinatorial arithmetic, not those valuation lemmas.

## Reproduced counts

The ordered triple below is (sets satisfying the 19² centroid congruence, raw p=5 labels, kept sets after the 5/19 compatibility test).

| Multiplicity m | 19² sets | Raw p=5 labels | Used labels | Kept sets | First-unit-index counts among kept |
|---:|---:|---:|---:|---:|---|
| 10 | 12 | 2,268 | 2,268 | 7 | 10: 6, 11: 1 |
| 9 | 50 | 5,427 | 3,159 | 14 | 9: 5, 10: 5, 11: 3, 12: 1 |
| 8 | 119 | 15,471 | 15,471 | 72 | 8: 42, 9: 12, 10: 11, 11: 4, 12: 2, 14: 1 |
| 7 | 226 | 47,319 | 47,319 | 153 | 7: 74, 8: 46, 9: 13, 10: 11, 11: 4, 12: 3, 13: 1, 14: 1 |
| 6 | 494 | 137,522 | 137,522 | 347 | 6: 182, 7: 80, 8: 49, 9: 16, 10: 11, 11: 4, 12: 3, 13: 1, 14: 1 |

The m=10 and m=9 rows match the published Check 2 counts, including the used-label totals and first-unit-index distributions. In addition, the tests compare the *entire sets* of 5-adic label assignments and the entire 19²-compatible centroid subsets against the archived second implementation in Jandhyala's repository (the latter uses a distinct equation-(8) expression and `itertools.combinations`). The full sets agree for both m=9 and m=10, and the kept subsets agree as well. The m=7 and m=8 rows reproduce its remaining controls. The m=6 row is the repository's additional extension and is not a published source control.

## Reproduction

From `research/casas-alvero/`:

```bash
python -m unittest -v test_degree20_multiplicity_sieve.py
python degree20_multiplicity_sieve.py --m 10 --check-control
python degree20_multiplicity_sieve.py --m 9 --check-control
```

The implementation uses exact integer binomial recurrences, exhaustive finite tuples over {0,1,-1}, and bit-mask subset compatibility. It makes no floating-point computations and imports no computer algebra system.

## Boundary of the result

This only validates one finite enumeration stage of the external multiplicity argument. The subsequent p=17, Newton-polygon, lowest-form and higher-digit lifting checks for multiplicities 10, 9, 8 and 7 are separate proof obligations. In particular, these regressions do not establish that all roots in a hypothetical degree-20 counterexample have multiplicity at most 6. The unrestricted Casas–Alvero conjecture remains open.

Source: [Jandhyala, Hexagon v1, Section 5.2 and Check 2](https://hexagonmath.org/2612.04894v1).
