# Degree 20: exclusion of the exactly-four-distinct-roots case

**Status:** exact computer-assisted proof of this restricted case, conditional on the published degree-20 root-multiplicity bound. This is not a proof of the full Casas–Alvero conjecture, nor a proof that degree 20 has no counterexample.

## Statement

Assume the degree-20 multiplicity theorem of Jandhyala: every root of a hypothetical degree-20 Casas–Alvero counterexample has multiplicity at most 6. Then there is no degree-20 Casas–Alvero polynomial with exactly four distinct roots.

The computation uses only the necessary Casas–Alvero conditions for Hasse derivative orders 17, 18, and 19.

## Reduction to five multiplicity patterns

Suppose a monic degree-20 polynomial has exactly four distinct roots. An affine change of variable and multiplication by a nonzero scalar preserve the common-root conditions, so label the roots as
[
\alpha_1=0,\quad \alpha_2=1,\quad \alpha_3=u,\quad \alpha_4=v,
]
with (u,v\notin\{0,1\}) and (u\ne v). Write
[
f(X)=X^{m_1}(X-1)^{m_2}(X-u)^{m_3}(X-v)^{m_4}.
]
The root multiplicities are positive integers at most 6 and sum to 20. Up to ordering, there are exactly five possibilities:
[
(6,6,6,2),\quad (6,6,5,3),\quad (6,6,4,4),\quad
(6,5,5,4),\quad (5,5,5,5).
]
For each pattern, order the roots by nonincreasing multiplicity before applying the affine normalization. This covers every unordered four-root configuration; when multiplicities tie, the tied roots may be labelled arbitrarily.

## Exact equations

For (i\in\{17,18,19\}) and (j\in\{1,2,3,4\}), set
[
E_{i,j}(u,v)=D^{[i]}f(\alpha_j),
]
where (D^{[i]}f) is the (i)-th Hasse derivative. The coefficient-extraction identity
[
E_{i,j}(u,v)
=[T^i],f(\alpha_j+T)
=[T^{i-m_j}]\prod_{k\ne j}(T+\alpha_j-\alpha_k)^{m_k}
]
computes these values exactly over (\mathbb Z[u,v]).

A Casas–Alvero polynomial must satisfy, for each of the three derivative orders, at least one of the four root evaluations being zero. The common root is allowed to differ with the derivative order. Thus there are (4^3=64) witness assignments for each multiplicity pattern, or 320 assignments in total.

For a fixed assignment ((j_{19},j_{18},j_{17})), the equation
[
E_{19,j_{19}}(u,v)=0
]
is a nonzero affine-linear equation in (u,v). Solve it for one variable. Substitute into (E_{18,j_{18}}) and (E_{17,j_{17}}), obtaining two univariate polynomials in the remaining variable. Clear denominators and divide out their integer contents; these operations multiply the equations only by nonzero constants and do not change their common roots.

If the two resulting univariate polynomials had a common complex root, their resultant would be zero. The exact calculation gives a **nonzero integer resultant in all 320 assignments**. Therefore none of the assignments can occur, even before imposing the additional distinctness conditions (u,v\notin\{0,1\}) and (u\ne v).

The computation also cross-checks every Hasse-derivative evaluation against direct differentiation (f^{(i)}/i!).

## Reproduction

Run from this directory:
```bash
python degree20_four_root_obstruction.py
```
It requires SymPy and uses exact rational/integer arithmetic only. It writes
`degree20_four_root_certificate.csv`, containing all 320 witness assignments,
the linear elimination equation, the two reduced univariate polynomials, and
the corresponding nonzero resultant. The script aborts if any resultant
vanishes or any expected case is missing.

The run reports:

| Multiplicity pattern | Witness assignments | Nonzero resultants |
|---|---:|---:|
| (6, 6, 6, 2) | 64 | 64 |
| (6, 6, 5, 3) | 64 | 64 |
| (6, 6, 4, 4) | 64 | 64 |
| (6, 5, 5, 4) | 64 | 64 |
| (5, 5, 5, 5) | 64 | 64 |
| **Total** | **320** | **320** |

The calculation is exact and reproducible, but it is not yet independently formalized in Lean. It should be treated as a computer-assisted proof of this restricted case.

## Consequence and boundary

Combining the exclusion above with the degree-20 recycled-root restrictions of Marashdeh and Massri leaves at least five distinct roots in any hypothetical degree-20 counterexample. The present calculation does **not** treat five or more distinct roots, and it does not settle degree 20.

It also does not use the derivative conditions of orders 1 through 16; orders 17–19 alone suffice to exclude the four-root strata under the multiplicity bound.

## Sources

- V. Jandhyala, [Root multiplicities of hypothetical Casas–Alvero counterexamples: degree twenty and the degrees (8p^a)](https://arxiv.org/abs/2612.04894), 2026. The degree-20 theorem bounds every root multiplicity by 6.
- D. Marashdeh, [A descent-set obstruction for the Casas–Alvero conjecture](https://arxiv.org/abs/2608.14726), 2026. Gives a lower bound on the number of recycled roots in a hypothetical counterexample.
- C. Massri, [The Casas–Alvero conjecture for three recycled roots in degree 20](https://arxiv.org/abs/1806.09561), 2018. Excludes the three-recycled-root case in degree 20.

## Research log

### 2026-12-29

- Derived the five four-root multiplicity patterns from the multiplicity bound.
- Enumerated every independent choice of witness roots for derivative orders 19, 18, and 17.
- Eliminated one variable using the order-19 equation and computed exact univariate resultants.
- All 320 resultants are nonzero; direct derivative checks agree with the coefficient-extraction implementation.
- No statement is made about configurations with five or more distinct roots.
