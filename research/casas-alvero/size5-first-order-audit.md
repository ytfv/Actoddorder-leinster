# Audit of degree-20 five-support residue sieve: apparent gap resolved

**Date:** 2026-12-29  
**Status:** The suspected missing active-subset cases are ruled out by a simple-root Hensel argument. The original all-active condition G(U)=0 is necessary. The five supports in size5_taylor.py are therefore not missing the zero-residue cases. This note corrects the earlier diagnostic audit; it does not claim that the remaining five-support cases have all been excluded.

## The apparent issue

The normalized reduction modulo 19 has roots with residues 0 and 1. At first sight, this seems to allow a proper nonempty subset A⊊U of coefficient indices to have witnesses reducing to 1, with the remaining witnesses reducing to 0. A relaxed exact enumeration of this possibility leaves 32 supports and 53 pairs (U,A).

That relaxation omits an important fact: zero is a simple root of the reduced polynomial, and zero is already an exact root of the original polynomial.

## Why every support-index witness reduces to 1

Write
\[
f(x)=\sum_{m=0}^{20}\binom{20}{m}b_mx^{20-m},
\quad b_0=1,\ b_1=b_{20}=0,
\]
and suppose the support is S=U∪{19}. Normalize at the 19-adic valuation so all roots are integral and at least one root is a unit. Since 19 divides \binom{20}{m} for 2≤m≤18, the reduction is
\[
\bar f(x)=x^{20}+20\bar b_{19}x.
\]
The unit-root condition forces b_19 to be a unit. Let y_19 be the common root of f and f' (equivalently, of the first Hasse derivative). Its equation is
\[
\sum_{m=0}^{19}\binom{19}{m}b_my_{19}^{19-m}=0.
\]
If y_19 were in the maximal ideal, every term except b_19 would lie in that ideal, impossible. Hence y_19 is a unit; scale it to 1. Its derivative equation gives b_19≡−1 (mod 19), and therefore
\[
\bar f(x)=x^{20}-x=x(x-1)^{19}.
\]

Now let m∈U and let y_m be its CA witness. It is a root of f, so its residue is either 0 or 1. But 0 is a simple root of \bar f, since \bar f'(0)=-1. Hensel's lemma says there is exactly one root of f in the residue class 0. Since f(0)=0 exactly, that unique root is 0 itself. If y_m reduced to 0, it would follow that y_m=0. The normalized derivative equation at y_m=0 has constant term b_m, so it forces b_m=0, contrary to m∈U being in the actual support. Thus every y_m with m∈U reduces to 1.

This proves that the active subset A is necessarily all of U. The all-ones recurrence used in size5_taylor.py is the correct one for every actual five-support CA candidate.

## Correct first-order condition

With every y_m≡1, the recurrence
\[
b_m=-\sum_{j<m}\binom mj b_jy_m^{m-j}
\]
reduces to the all-ones recurrence c_m(U). Eliminating b_19 between f(1)=0 and f'(1)=0 gives
\[
-1+\sum_{m\in U}W(m)b_m=0,
\quad
W(m)=\frac{\binom{20}{m}-20\binom{19}{m}}{19}.
\]
Reduction modulo 19 gives G(U)=0. Thus the original filter in size5_taylor.py is justified. Its five U values are the correct survivors of this particular first-order necessary condition, after the elementary 2-, 5-, and 17-filters.

## Diagnostic script and correction

size5_first_order_audit.py intentionally computes the over-relaxed subset count (32 supports, 53 pairs) as a diagnostic. Those pairs are not actual CA scenarios: every proper subset A⊊U includes an index whose witness would reduce to 0, which the simple-root Hensel argument rules out. Do not cite the 32/53 count as an enlargement of the true candidate frontier.

The remaining work is to audit the subsequent Taylor, finite-field, and Hensel-lifting eliminations for the five actual supports. No degree-20 solution or full Casas–Alvero proof is claimed.
