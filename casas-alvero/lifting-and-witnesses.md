# Exact witness elimination and lifting
Literature: https://arxiv.org/abs/2608.14726 (Marashdeh, descent-set obstruction); https://arxiv.org/abs/2307.05997 (bad primes).

Write f(x)=sum_{j=0}^n binom(n,j)b_j x^(n-j), b_0=1. Choose witness r_k for derivative order n-k, 1<=k<n. Then b_k=-sum_{j=0}^{k-1} binom(k,j)b_j r_k^(k-j). This follows by dividing the derivative by its leading coefficient. Normalize r_1=0 and b_n=0. Substitution yields homogeneous equations f(r_k)=0 in r_2,...,r_{n-1}. A nonzero solution is equivalent to a counterexample: if all witnesses zero, the recurrence forces all b_k zero; if f=x^n all witnesses zero. This is an exact alternative to resultants, not a new general proof.

## Local lifting certificate
For any fixed degree use a chart in witness space with a unit coordinate set to 1. Use the above integer polynomial equations E_i=f(r_i) after substitution. At a modular solution u over a finite residue field, an unramified lift modulo p^2 must satisfy J(u)v=-E(u0)/p mod p, where u0 is a chosen lift and J is the Jacobian. A left-kernel vector violating this equation excludes such a lift. This does NOT exclude ramified lifts: their first perturbation can have valuation less than 1, and nonlinear terms may contribute at order p. Any universal proof must handle ramification or produce a characteristic-zero ideal certificate directly.

## Correction to earlier modular example
The polynomial x^p(x-1) is a valid positive-characteristic counterexample. Its Hasse derivative of order p is x-1, and order 1 is x^p. Other intermediate derivatives vanish. The example does not contradict the normalized support restriction because its derivative of order p has root 1; translating to that root gives the centered form.

## Status
No general lifting obstruction established. No Lean compilation. The witness elimination is known in the cited literature. Next: seek certificates uniform over witness partitions, not just isolated unramified modular points.
