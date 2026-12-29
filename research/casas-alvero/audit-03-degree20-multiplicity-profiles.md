# Audit 03 — degree-20 multiplicity profiles: correct the finite count

**Status:** exact combinatorial bookkeeping only. This is not a new exclusion
result and does not prove the degree-20 Casas–Alvero case.

## Source theorem

Jandhyala's December 2026 preprint, Theorem B, states that every root of a
hypothetical degree-20 Casas–Alvero counterexample has multiplicity at most
6. The preprint describes its degree-20 theorem as computer-assisted, using
reductions at 2, 5, 17 and 19 and 26 finite checks carried out by two
independent implementations. It is a preprint, not yet peer reviewed.

Reference: V. Jandhyala, *Root multiplicities of hypothetical Casas–Alvero
counterexamples: degree twenty and the degrees 8p^a*, v1 (13 December 2026),
Theorem B and §§5–10:
https://arxiv.org/abs/2612.04894

## What follows immediately

If the root multiplicities of a degree-20 polynomial are
\[
m_1,\ldots,m_r\leq 6,\qquad m_1+\cdots+m_r=20,
\]
then
\[
20\leq 6r,
\]
so \(r\geq\lceil20/6\rceil=4\). Thus the multiplicity theorem forces at
least **four distinct roots**, not five.

In characteristic zero, the order-one common-root condition
\(\gcd(f,f')\ne1\) also forces at least one repeated root. Combining these
necessary conditions gives **281** integer-partition profiles.

The earlier working note in this conversation asserted at least five roots
and quoted 276 profiles. That was too strong: 276 is the count only after
adding the extra restriction \(r\geq5\), which is not a consequence of
Theorem B. The correct unrestricted lower bound gives **281** profiles.

Also, the number of distinct roots is not automatically the number of
*recycled roots* used as common-root witnesses for the derivative orders.
No lower bound on the size of a chosen recycling set follows merely by
counting multiplicity parts. Keep these notions separate.

## Exact enumeration

A profile is a nonincreasing tuple of positive integers summing to 20, with
each part at most 6, at least four parts, and at least one part at least 2.
The last condition is forced by the order-one derivative condition. The
exact generator and unit tests are:

- `degree20_profiles.py`
- `test_degree20_profiles.py`

The results are:

| Maximum part | Profiles with at least 4 parts | Profiles with at least 5 parts |
|---:|---:|---:|
| 2 | 10 | 10 |
| 3 | 33 | 33 |
| 4 | 64 | 64 |
| 5 | 84 | 83 |
| 6 | 90 | 86 |
| **Total** | **281** | **276** |

The four-root lower bound is sharp at the level of integer partitions: for
example, \((6,6,6,2)\) is a profile with four parts. This does **not** say
that such a profile is compatible with the Casas–Alvero witness equations.

## What this does not accomplish

The 281 profiles are only possible multiplicity partitions after applying
Theorem B and the order-one condition. They do not enumerate the
derivative-witness assignments, impose the common-root equations, or replace
Jandhyala's 26 checks. In particular, this count is not a new reduction of
the degree-20 problem.

The useful next task is to recover the exact 26-check case split from
Jandhyala's paper and archived code, then independently audit whether a
formal certificate can be extracted for each finite computation. Do not
re-run a looser partition enumeration and describe it as progress on the
conjecture.

## Reproducibility

Run:

```sh
python -m unittest discover -s research/casas-alvero -p 'test_*.py' -v
python research/casas-alvero/degree20_profiles.py
```

These tests validate only the integer-partition enumerator. They do not
validate the paper's multiplicity theorem or any algebraic-geometric claim.
