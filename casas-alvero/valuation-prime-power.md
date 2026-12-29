# Valuation obstruction

Known prime-power case, reproduced rigorously; no novelty claim.

Work over C_p. Any complex counterexample gives an algebraic-number counterexample by the Nullstellensatz: impose polynomial equations for all witnesses, centroid zero, and one nonzero root scaled to 1. Embed the resulting number field into an algebraic closure of Q_p. Rescale by a root of maximal p-adic absolute value so all roots are integral and at least one is a unit.

Write f=x^n+sum_{j=1}^n binom(n,j)a_j x^(n-j), a_1=a_n=0. For each k<n a witness u_k satisfies 0=u_k^k+sum_{j=1}^k binom(k,j)a_j u_k^(k-j). Induction on k proves all a_k integral, because the coefficient of a_k is 1 and all witnesses are integral.

If n=p^e, every interior binomial coefficient is divisible by p. Reduction modulo the maximal ideal gives f=x^n, contradicting the existence of a unit root.

General degree: if n=sum n_i p^i, Lucas's theorem restricts surviving terms to j whose base-p digits are bounded by those of n. This gives a necessary nonzero residue root and a sparse residual polynomial. The missing step is to show the derivative witness constraints contradict such residual configurations for arbitrary n. Prime-power proof does not imply the general conjecture.
