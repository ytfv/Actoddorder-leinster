# Degree-20 audit: initial deductions and remaining obstruction

**Date:** 2026-12-29  
**Status:** first-pass independent derivation; no degree-20 proof claimed.

## 1. Exact witness parametrisation

For a monic polynomial of degree \(d\), use the binomial basis
\[
f(X)=\sum_{i=0}^{d}\binom di b_iX^i,
\qquad
N_k(X)=\frac{(d-k)!}{d!}f^{(k)}(X)
=\sum_{i=k}^{d}\binom{d-k}{i-k}b_iX^{i-k}.
\]
In characteristic zero, \(N_k\) and \(f^{(k)}\) have the same zeros.

Suppose \(0\) is a root of exact multiplicity \(m\ge2\). Then
\[
b_0=\cdots=b_{m-1}=0,\qquad b_m\ne0.
\]
For every \(k<m\), choose the witness \(y_k=0\). For each \(m\le k<d\), choose any common-root witness \(y_k\) for \(f\) and \(N_k\). The equation \(N_k(y_k)=0\) solves for the coefficient \(b_k\):
\[
\boxed{b_k=-\sum_{i=k+1}^{d}\binom{d-k}{i-k}b_i y_k^{i-k}.}
\]
Thus, starting from \(b_d=1\), the coefficients are uniquely determined by the witness tuple, in descending order \(k=d-1,d-2,\ldots,0\). For \(k<m\), setting \(y_k=0\) forces \(b_k=0\), as required.

If the polynomial is nontrivial, choose a second root distinct from 0 and scale it to 1. The remaining equations are exactly
\[
f(y_k)=0\quad(m\le k<d),\qquad f(1)=0,
\]
together with \(b_m\ne0\). This gives a finite-dimensional exact algebraic system for every possible witness assignment. It is a parametrisation, not yet an elimination proof.

The independent exact-arithmetic implementation is in 'casas-alvero/degree20/witness_system.py'. It checks the triangular recursion and derivative normalisation over Fraction; it does not claim exhaustive search.

## 2. Consequence of the December 2026 multiplicity result

Jandhyala's December 2026 preprint proves that a hypothetical degree-20 counterexample has no root of multiplicity 7 or larger. Hence, after choosing a root of maximum multiplicity, only
\[
m\in\{2,3,4,5,6\}
\]
remains. The paper excludes \(m=10,9,8,7\) using reductions at \(2,5,17,19\) and a finite case analysis. Its theorem does not address \(m\le6\).

Source: https://hexagonmath.org/pdf/2612.04894v1 (Theorem B; Sections 5–9).

## 3. Recycling-set restriction

Niedbala Giraudin's November 2026 reduction-and-descent theorem gives, for degree 20, that every characteristic-zero CA-polynomial has type at least 3: choose \(p=2^{31}-1\), which the paper verifies does not divide \(N_{20}\), and apply its transfer theorem with \(e=0\). Since type is one less than the minimum size of a recycling set, any hypothetical degree-20 counterexample requires at least four distinct roots to witness all derivative orders.

Source: https://hexagonmath.org/pdf/2611.00040v1, Theorem 1.2, Theorem 1.3, Proposition 4.3.

This is a useful independent constraint, but not enough to settle degree 20. It rules out a common witness assignment using at most three roots; it does not bound the total number of roots or force the witness set to have exactly four elements.

A separate theorem of Castryck–Laterveer–Ounaïes proves that every complex CA-polynomial has at least five distinct roots (Theorem 13 of <https://arxiv.org/abs/1204.0450>). Thus a degree-20 counterexample, if one exists, has at least five distinct roots, while each root has multiplicity at most 6. This does not by itself reduce the multiplicity-profile search very much, but it gives an additional condition when classifying the roots outside a minimal recycling set.

## 4. Audit of the published multiplicity computation

The public archive is https://github.com/jvvk/mathematics/tree/casas-alvero-degree-twenty-v1/casas-alvero-degree-twenty. It contains the paper, both implementations, outputs, and mutation suites. Its verify/MANIFEST.md records 26 numbered Checks and a reproduction sequence.

Important audit facts from the manifest:

- The second implementation has several missing individual transcripts (including some scripts explicitly marked NOT FOUND); some arguments are supported by progress files or regenerated summaries instead.
- Some attempted computations timed out or were superseded. The full-reproduction sequence deliberately excludes these runs.
- The total-count msolve cross-check for c20full was not completed.
- Two independent implementations and mutation tests are valuable evidence, but neither implementation is a proof assistant kernel. We will reconstruct the finite claims and seek small exact certificates.

These are audit obligations, not evidence that the theorem is false. The first priority is to reproduce the stated output and independently check the algebra behind each certificate.

## 5. Immediate attack plan

1. Independently reproduce the reduction at each of \(2,5,17,19\), starting from the exact witness recursion above.
2. Audit the degree-20 multiplicity argument before relying on \(m\le6\); map every numbered Check to a finite ring, ideal, and certificate.
3. Combine \(m\le6\) with the minimum recycling-set size \(4\). Enumerate the witness assignments up to relabelling, retaining multiplicity and coincidence constraints rather than assuming a fixed four-root set.
4. For each surviving assignment, eliminate the witness variables exactly or derive a valuation obstruction. Keep all computations reproducible and mutation-tested.
5. In parallel, investigate whether the finite-field transfer can be strengthened from type at least 3 to type at least 4 in degree 20. A proof that no degree-20 CA-polynomial of type at most 3 exists over one suitable finite field would transfer to characteristic zero.

## 6. Caution about theorem statements

Theorem 1.3 of the reduction-and-descent preprint states type **at least** 3. The caption of its Table 1 says type \(>3\), which is stronger; do not silently use the table caption as the theorem. The exact theorem statement and its proof are the current basis for this project.


## 7. New multiplicity-six sieve

The independent extension of the published p=5/p=19 sieve to m=6, together with the two-branch p=17 companion analysis for every J containing 17, is documented in M6_SIEVE.md and implemented in sieve_m6.py, p17_m6_b18zero.c, and check_p17_m6_extension.py.

The first two primes leave 340 compatible centroid sets after the necessary low-witness restriction. The p=17 analysis classifies all 168 sets containing 17: 157 are compatible with at least one residue branch and 11 are excluded (all 11 contain both 17 and 18), leaving 329. A 19-adic cyclotomic lowest-form argument then excludes nine of the 166 patterns with first unit index 6, using the degree-20 type bound. The current list has 320 candidate centroid sets. This is not a proof of the degree-20 case.
