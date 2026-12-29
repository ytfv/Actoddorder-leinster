# Prime-power multiplicity block reduction

Let f be a characteristic-zero monic CA polynomial of degree n, with integral roots in a valued algebraically closed field of residue characteristic p. Put q=p^v_p(n), n=mq. Write f=X^n+sum a_j X^(n-j), a_0=1. Then its reduction F is G^q for a monic degree-m polynomial G, and G satisfies the Hasse-CA condition in characteristic p.

Proof: induct on j from 1 to n. For q not dividing j, j<n, choose an integral common root r of f and D^[n-j]f. The derivative equation is sum_{i=0}^j binom(n-i,j-i) a_i r^(j-i)=0. Terms with i<j and q not dividing i vanish modulo the maximal ideal by induction. For i divisible by q, the binomial coefficient vanishes modulo p by Lucas, since n-i is divisible by q and j-i is not. The remaining term is a_j, so its reduction is zero. Thus F is a polynomial in X^q and is a qth power over the algebraically closed residue field. The Hasse identity D^[qk](G^q)=(D^[k]G)^q follows by expanding G(X+T)^q. Reducing the common roots for orders qk proves the claim.

Corollary: if the characteristic-p degree-m Hasse-CA conjecture holds, then characteristic-zero degree n CA holds. Indeed, a hypothetical nontrivial CA polynomial can be chosen over algebraic numbers using the normalized witness equations and the Nullstellensatz. Translate a root to zero and divide all roots by a nonzero root of minimal valuation. All roots are integral and at least one is a unit. Thus F has distinct roots 0 and 1, contradicting G being a pure power.

In particular m=1 proves the prime-power degree case. More generally any proven characteristic-p exclusion at degree m propagates to all degrees mp^a.

Limitation: the characteristic-p Hasse-CA statement is false in some degrees; for example X^3-X in characteristic 2 has D^[1]=X^2+1 and D^[2]=X, with common roots 1 and 0 respectively. Therefore the reduction is not a universal proof. The next obligation is to obstruct lifting surviving modular solutions, not merely to classify them.

This is an elementary reduction of a standard type; novelty is not claimed. Lean compilation has not been performed.
