# Parameterised ZM-family investigation

## Literature input

De Medts--Maróti, *Perfect numbers and finite groups*, Theorem 5.7 and
Corollary 5.9, gives for a Zassenhaus metacyclic group
\[
\mathrm{ZM}(p,n,r),\qquad p\text{ prime},\quad
\operatorname{ord}_p(r)=\alpha,
\]
the formula
\[
\delta(\mathrm{ZM}(p,n,r))
 =\delta(n)+\frac{\delta(n/\alpha)}{p\alpha}.
\]
Here the ZM-triple hypotheses include \(\gcd(p,n)=1\),
\(r^n\equiv1\pmod p\), and \(r\not\equiv1\pmod p\).

Take \(n=3^t\) and \(\alpha=3\). Since
\[
\delta(3^t)=\frac{3^{t+1}-1}{2\cdot3^t},
\]
the formula becomes
\[
\delta_t(p)=
\frac{3^{t+1}-1}{2\cdot3^t}
+\frac{3^t-1}{2p\cdot3^t}
=\frac32+\frac1{2p}-\frac{p+1}{2p\cdot3^t}.
\]
This is the arithmetic formalised in Leinster/PrimeKernelTower.lean.

## What this rules out

For each fixed prime kernel p, \(\delta_t(p)\) is strictly increasing in t.
Therefore a fixed cyclic correction group C cannot make
\(\mathrm{ZM}(p,3^t,r)\times C\) Leinster for two different t: the
required correction ratio \(2/\delta_t(p)\) changes strictly with t.

This recovers, in a prime-kernel setting, the obstruction already found for
the fixed 1729-core tower. Increasing only the 3-power complement is not an
infinitude construction.

## Remaining infinitude problem

The parameter p must vary. For every prime p congruent to 1 modulo 3, choose
r modulo p of exact order 3. The remaining arithmetic problem is to find
infinitely many such p and integers c_p coprime to 3p satisfying
\[
\delta(c_p)=\frac{2}{\delta_t(p)}
\]
for some allowed t (or to replace the cyclic correction by a second explicitly
classified group whose ratio supplies the reciprocal).

This is a serious Diophantine constraint, not a consequence of Dirichlet's
theorem alone. The present file does not claim it has been solved. A viable
infinitude proof must provide a parameterised construction of the correction
factors and prove their coprimality, as well as formalise the ZM normal-subgroup
formula and the product splitting argument.

## Research sources

- De Medts and Maróti, *Perfect numbers and finite groups*, especially
  Section 4 (cyclic extension method) and Theorem 5.7 / Corollary 5.9:
  https://cage.ugent.be/~tdemedts/preprints/leinster.pdf
- Their Section 4 explicitly describes the correction-factor search as the
  equation \(\delta(n)=2/\delta(G)\) with prescribed prime exclusions.
