# Audit 03 — degree-20 multiplicity profiles: combine both root bounds

**Status:** exact combinatorial bookkeeping only. This is not a new exclusion
result and does not prove the degree-20 Casas–Alvero case.

## Source theorems

Jandhyala's December 2026 preprint, Theorem B, states that every root of a
hypothetical degree-20 Casas–Alvero counterexample has multiplicity at most
6. The preprint describes its degree-20 theorem as computer-assisted, using
reductions at 2, 5, 17 and 19 and 26 finite checks carried out by two
independent implementations. It is a preprint, not yet peer reviewed.

Reference: V. Jandhyala, *Root multiplicities of hypothetical Casas–Alvero
counterexamples: degree twenty and the degrees 8p^a*, v1 (13 December 2026),
Theorem B and §§5–10:
https://arxiv.org/abs/2612.04894

There is a second, independent constraint which must not be omitted:
every hypothetical characteristic-zero CA counterexample has at least
**five distinct roots**. This was proved by Laterveer and Ounaïes.

Reference: R. Laterveer and M. Ounaïes, *Constraints on hypothetical
counterexamples to the Casas-Alvero conjecture*, 2012, Theorem 13:
https://arxiv.org/abs/1204.0450

## Two different profile counts

If the root multiplicities of a degree-20 polynomial are
\[
m_1,\ldots,m_r\leq 6,\qquad m_1+\cdots+m_r=20,
\]
then
\[
20\leq 6r,
\]
so Jandhyala's bound alone forces \(r\geq\lceil20/6\rceil=4\).
The order-one common-root condition also forces a repeated root. These
weaker conditions give **281** integer-partition profiles.

However, the five-distinct-root theorem is an additional published
constraint. Combining it with Jandhyala's multiplicity bound gives the
actual necessary profile set
\[
m_1+\cdots+m_r=20,\qquad 1\leq m_i\leq6,\qquad r\geq5,
\]
which has **276** profiles. The earlier working note was right to impose
five roots; its justification should cite Laterveer–Ounaïes, not claim that
five follows from Jandhyala's multiplicity bound alone.

The exact p=5 reduction imposes a further residue-cluster condition: the
root multiplicity parts must partition into bins of sums 5, 10, and 5.
This leaves **236** profiles; see degree20_p5_residue_partition.md for
the derivation and exact dynamic-programming check.

The four-root profile \((6,6,6,2)\) illustrates the distinction: it is
allowed by the multiplicity bound alone, but excluded by the independent
five-root theorem.

Also, the number of distinct roots is not automatically the number of
*recycled roots* used as common-root witnesses for the derivative orders.
Massri's degree-20 theorem additionally excludes counterexamples with a
recycling set of at most three roots (type at most two), so a degree-20
counterexample would need a minimal recycling set of at least four roots.
This is a constraint on the witness set, not a substitute for the
five-distinct-roots theorem. Keep these notions separate.

## Exact enumeration

A profile is a nonincreasing tuple of positive integers summing to 20, with
each part at most 6. The script's default min_roots=4 records the weaker
consequence of Jandhyala's theorem plus the order-one condition; setting
min_roots=5 incorporates the Laterveer–Ounaïes theorem. The exact generator
and unit tests are:

- degree20_profiles.py
- test_degree20_profiles.py

The results are:

| Maximum part | At least 4 parts | At least 5 parts | p=5-compatible |
|---:|---:|---:|
| 2 | 10 | 10 | 9 |
| 3 | 33 | 33 | 31 |
| 4 | 64 | 64 | 55 |
| 5 | 84 | 83 | 81 |
| 6 | 90 | 86 | 60 |
| **Total** | **281** | **276** | **236** |

The five-root lower bound is sharp at the level of integer partitions; for
example, \((6,6,4,2,2)\) has five parts and maximum part six. This does
**not** say that such a profile is compatible with the Casas–Alvero witness
equations.

## What this does not accomplish

The 236 profiles are only possible multiplicity partitions after applying
both cited root-count and multiplicity theorems and the p=5 residue-cluster
condition. They do not enumerate the
derivative-witness assignments, impose the common-root equations, or replace
Jandhyala's 26 checks. In particular, this count is not a new exclusion
result for degree 20.

The immediate next task is to mark the p=5 residue cluster of the witnesses
for derivative orders 5, 10, and 15, and combine those marked constraints
with the p=17 and p=19 equations. In parallel, recover the exact 26-check
case split from Jandhyala's paper and archived code, then independently
audit whether a formal certificate can be extracted for each finite
computation. Do not re-run an unmarked partition enumeration and describe it
as progress on the conjecture.

## Reproducibility

Run:

~~~sh
python -m unittest discover -s research/casas-alvero -p 'test_*.py' -v
python research/casas-alvero/degree20_profiles.py
~~~

These tests validate only the integer-partition enumerator. They do not
validate either cited theorem or any algebraic-geometric claim.
