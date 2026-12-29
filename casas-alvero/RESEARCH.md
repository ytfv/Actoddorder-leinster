# Casas–Alvero research programme

**Status date:** 2026-12-29  
**Working branch:** `research/casas-alvero-degree-20`  
**Scope:** independent investigation of the characteristic-zero Casas–Alvero conjecture. This work is isolated from the repository's existing odd-order Leinster-group project.

## 1. Exact problem

Let $K$ be a field of characteristic zero and let $f\in K[X]$ be monic of degree $d\geq 1$. Assume
\[
\gcd(f,f^{(i)})\ne 1\qquad(1\leq i\leq d-1).
\]
The Casas–Alvero conjecture asserts that there is an \(a\in K\) such that
\[
f(X)=(X-a)^d.
\]
Equivalently, every derivative order has at least one common root with $f$; the witness root may depend on the derivative order. In characteristic zero, replacing ordinary derivatives by Hasse derivatives changes no vanishing conditions.

A counterexample means a polynomial satisfying all the common-root conditions and having at least two distinct roots.

## 2. Verified status and literature boundary

The unrestricted characteristic-zero conjecture is still treated as open in the literature located for this project as of 2026-12-29.

- Graf von Bothmer–Labs–Schicho–van de Woestijne (2007) prove the result in degrees that are prime powers or twice prime powers: <https://arxiv.org/abs/math/0605090>.
- Castryck–Laterveer–Ounaïes (2014) establish additional constraints and the degree-12 case: <https://doi.org/10.1090/S0025-5718-2014-02809-3>.
- Schaub–Spivakovsky develop resultant-ideal and bad-prime methods: <https://arxiv.org/abs/2312.08742> and <https://arxiv.org/abs/2411.13967>.
- Soham Ghosh's current version (v3, 2026-11-10) is explicitly **conditional**. Its Theorem A assumes Hypothesis L, a uniform local Łojasiewicz estimate for a parameterised family. The paper proves useful generic-coefficient estimates, but does not establish Hypothesis L at every required grid point. It is not an unconditional solution: <https://arxiv.org/abs/2501.09272>.
- Mohammad F. Marashdeh (2026-08-12) gives a descent-set obstruction and records the known degree families; it explicitly treats the conjecture as open: <https://arxiv.org/abs/2608.14726>.
- Vamshi Jandhyala (December 2026) states that the smallest open degree is 20 and proves a new computer-assisted multiplicity bound: every root of a hypothetical degree-20 counterexample has multiplicity at most 6. The proof uses reductions at 2, 5, 17, 19 and a long finite case analysis, independently recomputed in two implementations. The paper and archived programs are the immediate audit target: <https://hexagonmath.org/pdf/2612.04894v1>; data: <https://doi.org/10.5281/zenodo.25166146>; code archive: <https://github.com/jvvk/mathematics> (tag `casas-alvero-degree-twenty-v1`).
- Castryck–Laterveer–Ounaïes prove that every complex CA-polynomial has at least five distinct roots: <https://arxiv.org/abs/1204.0450>.
- David Niedbala Giraudin's reduction-and-descent theorem proves that every degree-20 characteristic-zero CA-polynomial has type at least 3, so a hypothetical counterexample needs at least four roots in a minimal recycling set: <https://hexagonmath.org/pdf/2611.00040v1>.

**Important:** older references sometimes say degree 24 is the first open case. That is stale: the December 2026 degree-20 paper explicitly treats degree 20 as the smallest open degree. Do not repeat the older threshold without checking current sources.

## 3. Immediate target: degree 20

We will first independently reconstruct the degree-20 exclusion. A proof in degree 20 is a meaningful attack on the smallest remaining degree, but it is not by itself a proof of the full conjecture.

The Jandhyala paper's key degree-20 statement is:

> Every root of a hypothetical counterexample of degree 20 has multiplicity at most 6.

Its proof outline, to be checked rather than accepted on trust:

1. Translate a root of multiplicity $M$ to 0 and scale so the coefficients and roots are integral at a chosen prime.
2. Use the binomial-normalised expansion
   \[
   f(X)=\sum_{i=0}^{20}\binom{20}{i}b_iX^i,
   \qquad
   N_k(X)=\frac{(20-k)!}{20!}f^{(k)}(X)
   =\sum_{i=k}^{20}\binom{20-k}{i-k}b_iX^{i-k}.
   \]
3. For each derivative order $k$, choose a witness $y_k$ with $f(y_k)=N_k(y_k)=0$, and derive the exact recursion
   \[
   b_k=-\sum_{i>k}\binom{20-k}{i-k}b_i y_k^{i-k}.
   \]
4. Transfer the conditions to residue fields at 2, 5, 17 and 19, retaining higher p-adic digits where the first reduction is insufficient.
5. Audit the finite witness-pattern classification for $M=10,9,8,7$. The paper reports 12, 50, 119, 226 admissible patterns at 19 before the reduction at 5, leaving 7, 14, 72, 153 respectively.
6. Reproduce every numbered computational Check, then independently verify its exact algebraic conclusion. Prefer certificates (Groebner bases, ideal-membership identities, finite-field factorisations, and truncated-series identities) that can be checked by a small trusted kernel.

The displayed degree-20 paper reports two independent implementations and mutation tests. Our audit must still reproduce the definitions and outputs independently; merely citing the paper or copying its code is not verification.

## 4. First mathematical tasks

### A. Reconstruct the witness system

- Derive the binomial-normalised coefficient recursion from $N_k(y_k)=0$, with all index conventions explicit.
- Verify translation and scaling invariance of the CA property, multiplicities, and witness equalities.
- Prove the number-field specialisation step for a hypothetical complex counterexample, including the inequations needed to preserve two distinct roots.
- Re-derive the $p$-integrality normalisation and the reduction lemma for $d=nQ$, $Q=p^a$, using Hasse derivatives after reduction.

### B. Audit degree 20 in a reproducible way

- Obtain the exact archived programs, outputs, and mutation suite from the cited Zenodo/GitHub archive.
- Map every paper Check to its input, exact ring/field, ideal, computation, and output.
- Reimplement the checks with a genuinely independent representation and algorithm where feasible.
- Identify which conclusions can be converted to explicit certificates and checked in Lean.
- Treat all unverified computational claims as provisional; record discrepancies and resolve them before using the multiplicity bound.

### C. Close the remaining degree-20 cases

Once the multiplicity bound (M\leq6) is independently established, enumerate all multiplicity partitions of 20 with largest part at most 6 and at least two distinct roots. Combine the exact witness equations with the root multiplicity constraints. Search for a contradiction using exact elimination, valuations, and the resultant/ideal structure. A finite computation is acceptable only with a transparent exhaustive search space and checkable certificates.

### D. Attack the general conjecture in parallel

- Understand the regular-sequence reformulation of the CA property and the precise gap isolated as Hypothesis L in Ghosh v3.
- Determine whether the uniform Łojasiewicz estimate follows from a stronger algebraic criterion (e.g. flatness, finite morphism, integral dependence, or a uniform bound on local intersection multiplicity) for the specific family (Q_{u,\mathbf c}).
- Study the descent-set/MacMahon determinant reduction and the bad-prime transfer mechanism for new degree families.
- Do not mistake a generic open-set estimate for the required estimate at every point of the finite grid \(\mathscr G_n\).

## 5. Research discipline

- Stay on the Casas–Alvero conjecture. Do not switch to unrelated problems.
- Distinguish a theorem, a conditional theorem, a conjectural lemma, a finite search, and a verified certificate.
- Never infer a universal result from a bounded computation.
- Preserve exact arithmetic; avoid floating-point evidence for algebraic claims.
- Every proposed lemma must include hypotheses, quantifiers, field/characteristic assumptions, and a proof or a clearly labelled proof gap.
- For computer-assisted arguments, record software versions, commands, inputs, outputs, and independent checks.
- Do not claim the conjecture is solved until the characteristic-zero statement is proved in all degrees with no unproved analytic or computational hypothesis.

## 6. Next concrete deliverables

1. Fetch and inventory the December 2026 degree-20 archive.
2. Write a line-by-line audit of its normalisations, reductions, and degree-20 case split.
3. Implement a clean exact-arithmetic witness-system generator for degree 20.
4. Produce independently checkable certificates for the finite cases $M=10,9,8,7$.
5. Determine whether the (M\leq6) bound plus the remaining multiplicity-pattern equations yields a complete degree-20 contradiction.


## 7. New multiplicity-six computation

The independent extension of the published p=5/p=19 sieve to a root of multiplicity 6 yields 137,522 admissible 5-adic labels, 494 sets satisfying the 19-adic centroid congruence, and 340 compatible centroid sets after the necessary low-witness restriction. The two-branch p=17 companion analysis classifies all 168 sets containing 17: 157 are compatible with at least one residue branch and 11 are excluded (all 11 contain both 17 and 18). Then a 19-adic cyclotomic lowest-form argument excludes nine of the 166 patterns with first unit index 6, using the degree-20 type bound. The current list has 320 candidate centroid sets.

The computation reproduces the published multiplicity-7, 8, 9 and 10 sieve tables as regression checks. It is a necessary-condition reduction, not an exclusion of multiplicity six. Details and the exact eliminated sets are in [degree20/M6_SIEVE.md](degree20/M6_SIEVE.md); code is in [degree20/sieve_m6.py](degree20/sieve_m6.py) and [degree20/lowest_form_m6.py](degree20/lowest_form_m6.py).

No claim of a completed proof is made in this initial dossier.
