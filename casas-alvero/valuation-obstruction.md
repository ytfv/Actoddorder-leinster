# Valuation obstruction

Let f=x^n+sum_{j=1}^{n-2}a_j x^j be a nontrivial normalized CA polynomial over algebraic numbers. Such algebraic coefficients exist if any complex counterexample exists, by the Nullstellensatz and localization at a nonzero coefficient.

Fix a prime p and extend its valuation to the splitting field. Scale roots so all have nonnegative valuation and at least one is a unit. Write f=sum_{j=0}^n a_j x^j with a_n=1. All coefficients are integral. Let m be the smallest index with a_m a unit. Then 1<=m<n: otherwise reduction would be x^n and every root would reduce to zero.

At a shared root r of f and its m-th Hasse derivative, reduce the equation
0 = a_m + sum_{j=m+1}^n binom(j,m)a_j r^{j-m}.
Since a_m is a unit, r must be a unit and at least one j>m has both a_j and binom(j,m) units.

More generally for every unit coefficient a_i with 1<=i<n, there is a larger unit coefficient a_j with binom(j,i) nonzero modulo p. Iterating reaches n. By Lucas's theorem each step is coordinatewise nondecreasing in base-p digits, so every unit coefficient index i is digitwise bounded by n. Equivalently p does not divide binom(n,i).

Consequently the reduction of f is supported only on the base-p digit subindices of n. This recovers the prime-power case immediately, since there are no interior nonzero digit subindices. For general n it restricts possible reductions but does not eliminate them. The proof does not assume a common normalization for distinct primes.

Next target: combine this support restriction with the remaining derivative equations in the residue field and lifting constraints. A proof that every prime choice admits only monomial reductions would suffice, but is not established.

Status: proved elementary obstruction; novelty not established; no Lean verification yet.
