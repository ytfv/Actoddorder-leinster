# Theta-lifting research programme for odd-order Leinster groups

## Status and scope

This is a research route, not an established proof of infinitude. The formal Lean module Leinster/ThetaArithmetic.lean records one exact local-factor calibration. It does not assert that a theta lift has those coefficients, and it does not assume the desired infinitude statement.

The group-theoretic reduction in research/infinitude-barrier.md remains decisive: because the cyclic correction factor may be $u=1$, it is enough to construct infinitely many pairwise non-isomorphic nonabelian odd-order Leinster groups. A theta construction for the correction equation is useful only if it yields unbounded, genuinely different groups.

## 1. Exact arithmetic target

For $A=C_q\\rtimes C_p$, with distinct odd primes and $p\\mid q-1$, the normal-subgroup sum is
$$D(A)=1+q+pq.$$

For a coprime cyclic factor $C_u$, the required identity is
$$D(A)\\sigma(u)=2|A|u,\\qquad \\frac{\\sigma(u)}u=\\frac{2pq}{1+q+pq}.$$

If $u=\\prod_\\ell \\ell^{e_\\ell}$, then
$$\\frac{\\sigma(u)}u=\\prod_{\\ell\\mid u}(1+\\ell^{-1}+\\cdots+\\ell^{-e_\\ell}).$$

Every prime dividing $u$ must be odd and coprime to $pq$.

The Lean calibration theorem checks the exact rational identity
$$\\frac{\\sigma(3^4)}{3^4}\\frac{\\sigma(11^2)}{11^2}\\frac{\\sigma(19^2)}{19^2}\\frac{\\sigma(113)}{113}=\\frac{2\\cdot7\\cdot127}{1+127+7\\cdot127}.$$

This is only an arithmetic calibration, not by itself a proof that the associated group is Leinster.

## 2. What theta lifting actually supplies

The relevant classical framework is the Siegel--Weil formula: under appropriate hypotheses, a weighted genus average of theta series is an Eisenstein series. Fourier coefficients of the Eisenstein series can factor into local representation densities. See the Siegel--Weil exposition at https://math.berkeley.edu/~avizeff/quals/Siegel-Weil.pdf and the Arizona Winter School notes at https://swc-math.github.io/aws/2009/09HankeNotes.pdf.

This is promising because it converts a global coefficient into a product of local arithmetic quantities. But it does **not** automatically identify those quantities with
$$1+\\ell^{-1}+\\cdots+\\ell^{-e_\\ell}.$$

Nor is the quasimodular form $E_2$ automatically an ordinary theta lift. Any use of $E_2$, a regularised theta integral, or a Siegel--Weil identity must state the precise weight, group, representation, convergence/regularisation hypotheses, and normalisation.

## 3. Concrete proof obligations

A viable construction must prove all of the following, in order.

1. **Choose the quadratic space and lattice.** Specify the global quadratic space, lattice (or lattice coset), Schwartz function, and dual pair.
2. **Prove the applicable theta/Eisenstein identity.** State the exact Siegel--Weil range and any regularisation needed. Do not label a coefficient comparison a theta lift without this identity.
3. **Compute every local factor.** At each finite prime, calculate the local Whittaker integral or representation density, including bad primes and normalising constants.
4. **Match the divisor-sum Euler factors.** Prove that the resulting coefficient, after a fixed explicitly stated normalisation, equals $\\sigma(u)$ (or $\\sigma(u)/u$) for the chosen indices. An asymptotic comparison or a resemblance of Euler products is insufficient.
5. **Impose the group coprimality and oddness constraints.** Prove $u$ odd and $\\gcd(u,pq)=1$, while $p,q$ remain distinct odd primes with $p\\mid q-1$.
6. **Prove infinitude of distinct groups.** Produce unbounded group orders and prove pairwise non-isomorphism, then verify the normal-subgroup sum for every member.

## 4. Lean formalisation plan

- Leinster/ThetaArithmetic.lean formalises the rational prime-power factor and one exact calibration identity.
- Next formalise finite Euler products and the implication from a proved coefficient formula to the exact sigma equation.
- Keep analytic theorems as explicitly stated hypotheses only while developing interfaces; do not use them to claim the final theorem.
- The final infinitude theorem must have no sorry, added axioms, or hypotheses equivalent to the desired infinitude statement.

## 5. Current conclusion

The theta route gives a principled local-density framework, but the central bridge remains unproved: construct an actual theta/Eisenstein coefficient whose local factors are precisely the required divisor-sum factors, and then show that the resulting parameters yield infinitely many distinct odd-order nonabelian Leinster groups. Until that bridge and the group construction are proved, the infinitude theorem remains open in this project.

## Update: exact finite-field type-II construction

A more concrete route is now documented in
\`research/finite-field-type-II-theta-orbit-count.md\`. For the natural
matrix-space action of
\(\mathrm{GL}(V)\times\mathrm{GL}(W)\) on
\(\mathbb C[\operatorname{Hom}(W,V)]\), inducing from the stabiliser of a
nonzero vector in \(W\) gives an aggregate big theta lift whose dimension is
exactly
\[
\Phi_m(Q)=\sum_{j=0}^{m}{m\brack j}_Q Q^j.
\]
The proof is an orbit classification by pairs \((U,v)\), \(U\leq V\),
\(v\in U\).

This replaces the earlier speculative requirement to manufacture this
particular polynomial from local representation densities. It does not
remove the remaining obligations: identify every term of the full
normal-subgroup-sum formula, connect the resulting polynomial factors to
the exact Diophantine equation, and prove infinitely many admissible
parameters. The action convention and possible determinant-character
normalisations must be kept explicit.
