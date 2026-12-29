# Unrestricted attack log: prime-factor dichotomy and its limitation

**Date:** 2026-12-29 05:03 UTC  
**Branch:** `research/casas-alvero-unrestricted-audit-20261229-0503`  
**Base:** `research/casas-alvero`  
**Status:** proved conditional corollary of the checked bivariate Frobenius/radical estimate; not a new unrestricted theorem and not a solution.

## 1. A useful prime-factor specialization

Let (n=mp+u), with (p) prime and (1\le u<p). Assume (p\ge 2u-2), and assume the characteristic-(p) degree-(m) Hasse-CA problem has only monomial solutions. Let a nontrivial characteristic-zero CA polynomial of degree (n) be algebraized and reduced at a suitable place above (p), with the integral-model transfer hypotheses of the existing checkpoint.

Write its residue polynomial as
[
F(X)=H(X,X^p),\qquad \deg_X H\le u,\quad \deg_Y H=m.
]
Remove the full (Y)-only factor (Q(Y)), and let (m_0) be the (Y)-degree of the residual (H_0). Let (J) be the radical of (H_0), with (a=\deg_XJ\le u) and (d=\deg_YJ\ge\lceil m_0/u\rceil).

If (m_0>0), the audited resultant argument gives
[
r_F\ge d(p-2a+2)+a
\ge \left\lceil\frac{m_0}{u}\right\rceil(p-2u+2)+u
\ge p-u+2.
]
The second inequality uses (p\ge2u-2), so the lower bound is minimized at (a=u); the last uses (m_0\ge1).

If (m_0=0), the residue has full Frobenius form
[
F(X)=A(X)Q(X^p),\qquad \deg A=u,\quad \deg Q=m.
]
If every root of (A) were also a root of (Q(X^p)), all witnesses for the relevant Hasse derivatives would descend to (Q). The product/Lucas identities then make (Q) a degree-(m) Hasse-CA polynomial. By the stated hypothesis, (Q) is monomial, and the assumed root containment makes (F) monomial, contrary to nontriviality. Therefore at least one root of (A) is not a root of (Q(X^p)). Its multiplicity in (F) is at most (u).

Thus, under the transfer and degree-(m) hypotheses, a nontrivial characteristic-zero candidate with fewer than (p-u+2) distinct residue roots must have an original root label of multiplicity at most (u). The original-label conclusion follows because a residue block of total weight at most (u) cannot contain a label of larger multiplicity.

## 2. The particularly transparent large-prime case

For (p>2n/3), write (n=p+u). Then (m=1), (u=n-p<p/2), and the degree-one CA assertion is immediate. The dichotomy specializes to
[
r<p-u+2=2p-n+2
\quad\Longrightarrow\quad
\text{some original root has multiplicity at most }n-p.
]
Equivalently, if every root multiplicity exceeds (n-p), then the distinct-root count must satisfy (r\ge2p-n+2).

This is a clean quantitative restriction in degrees with a prime factor exceeding (2n/3). It is not uniform in all degrees: many integers have no prime factor in this range.

## 3. Why this does not close the unrestricted gap

There are two escape routes, both genuine.

1. **No suitable large prime factor.** If the largest prime factor of (n) is small relative to (n), the above specialization has no small (u) and gives no strong distinct-root lower bound. Choosing an unrelated prime with (n=mp+u) generally makes (m) larger, and then the degree-(m) CA hypothesis is itself a substantive dependency.
2. **Full Frobenius factorization.** Even when (p) is excellent, the alternative (m_0=0) does not force a contradiction. It only forces a low-multiplicity root (at most (u)) unless one can prove that the (A)-factor's roots are all shared with (Q(X^p)), or derive an additional marked-witness incompatibility.

The first branch is a root-count estimate; the second is a multiplicity escape. Neither gives an unconditional contradiction for arbitrary (n) and arbitrary (r). In particular, iterating the estimate at several primes is not justified by the unmarked residue profiles: the same original labels and the same derivative witnesses must be tracked through all reductions.

## 4. Next precise lemma target

A genuinely global continuation would need to prove at least one of the following:

- a prime-selection theorem ensuring a prime (p\mid n) (or another admissible prime) with (u=n\bmod p) small enough relative to the actual root count and multiplicity profile;
- a cross-prime theorem showing that the low-multiplicity (A)-only witness forced by one full-Frobenius reduction cannot be reconciled with the marked witness equations at a second prime;
- a characteristic-zero argument ruling out the full-Frobenius alternative without assuming a classification of degree-(m) CA polynomials for unbounded (m).

No such lemma is proved here. The existing tensor lower-rank obstruction, p-adic cluster-depth estimates, and cross-prime marked-witness constraints remain independent partial tools; none has yet supplied this missing global step.

## 5. Reproducibility and scope

This note is a symbolic derivation from the exact bound and full-factor descent recorded in `bivariate_frobenius_radical_bound.md`. It introduces no computation-dependent assertion, no new axiom, and no Lean theorem. The inequalities can be checked directly from
[
r_F\ge d(p-2a+2)+a,\quad d\ge\lceil m_0/u\rceil,\quad a\le u.
]
It should be treated as a focused corollary/attack log, not as independent verification of the underlying resultant theorem or the p-adic transfer.

**Conclusion:** no full proof or counterexample has been found. The unrestricted Casas–Alvero conjecture remains open.
