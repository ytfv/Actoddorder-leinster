# Quantitative coset escape from rational split stabilizers

Unconditional for a Zariski-dense nonidentity-unipotent-free (NIU) subgroup M of SL2(Q). Does not assume a noncentral rational split element. No solution of the Springer gap is claimed.

## 1. Two-collision bound

Conjugate any rational line v to infinity. If its stabilizer has a noncentral element, that element is split semisimple (its two rational eigenvalues are unequal); after a rational upper triangular change of coordinates its two eigenlines are infinity and 0. The entire stabilizer is diagonal: any other upper triangular element has a commutator with the noncentral diagonal that is upper unitriangular, necessarily identity by NIU. Let W be the positive rational eigenvalues in this stabilizer, so D(w)=diag(w,w^-1) lies in M for w in W. If the stabilizer is central, W={1} and the claimed index bound is immediate.

The rational eigenpair set is the set of lines fixed by some noncentral split element. It has an M-equivariant partner map f. Indeed if two such elements fix the same line, their upper triangular commutator is unipotent, so they commute and share both eigenlines; hence the partner is unique and f is a fixed-point-free involution.

Fix an all-entry-nonzero g in M (ZD), and write m for its Möbius action. Fix rational x nonzero with m(x) finite nonzero, so E_x: v^2=m(xu^2)/m(x) is a smooth genus-one curve with rational points P=(1,1), Q=(-1,1). Choose x such that Q-P has infinite order; this exists by the generic non-torsion + Mazur argument recorded in the earlier torus notes. In detail, over an algebraic extension of Q(X), these curves identify via U=sqrt(X)u, V=sqrt(m(X))v with the fixed elliptic curve V^2=m(U^2). With origin at (0,sqrt(m(0))), U->-U is negation, and Q-P maps to -2R for the generic point R=(sqrt(X),sqrt(m(X))), which is nontorsion. Mazur bounds rational torsion orders uniformly, so for each possible order the vanishing locus of its multiple section is finite, and all but finitely many rational smooth parameters work.

Consider rational points (u_i,v_i) with u_i,v_i finite nonzero, m(xu_i^2) finite nonzero, and distinct u_i^2. Assign each point the pair of classes (|u_i|W,|v_i|W).

**Claim: every class pair has at most two points.** Suppose three points have the same class pair. For any baseline j among them let x_j=xu_j^2, t_i=(u_i/u_j)^2, s_i=(v_i/v_j)^2. Then m(t_i x_j)=s_i m(x_j), and the matrix h_i=g^-1 D(|v_i/v_j|)^-1 gD(|u_i/u_j|) belongs to M and fixes x_j. For i != j it is noncentral, since both diagonal matrices cannot be conjugate projectively by an all-entry-nonzero matrix unless both central; |u_i/u_j| !=1. Hence all three x_j belong to the partner set, and so do m(x_j). There is a baseline j for which y=f(x_j) is finite nonzero, since the three x_j are distinct and f injective. Equivariance implies m(t_i y)=s_i f(m(x_j)) for each i, as projective equality. If f(m(x_j)) were 0 or infinity, the right side would be independent of i, while the left side consists of three distinct values. Therefore it is finite nonzero. Substitute s_i=m(t_i x_j)/m(x_j), obtaining
m(t_i y)=c m(t_i x_j), c=f(m(x_j))/m(x_j).
Both sides are Möbius functions in t; agreement at three distinct values implies identity. At t=0, m(0) finite nonzero implies c=1. Injectivity then gives y=x_j, contradicting NIU.

## 2. Height bound

Let U_X be the free abelian subgroup of Q_{>0}^* on all primes at most X, and let I(X)=[U_X:W∩U_X], allowing infinity. Then for some c>0 depending only on M's chosen mixing matrix and fixed elliptic parameter, and all sufficiently large X,
```
I(X) >= c (log X)^(1/4).
```

Take P as origin on E_x and use multiples nQ (n=1,...,N). These points are distinct. The maps u,v are rational functions on this fixed genus-one curve, and u^2 is nonconstant of finite degree, so discard the finitely many invalid points and retain at least c0 N distinct u_i^2. Standard canonical height theory gives h(u_i),h(v_i) <= C N^2, where h is the absolute logarithmic rational height. To see this using a Weierstrass model, h(x_E(nQ))=2n^2 hhat(Q)+O(1); the cubic equation bounds h(y_E(nQ))=O(h(x_E(nQ))+1), and expressing u and v rationally in these coordinates gives the asserted bound by elementary height inequalities. Reference: Silverman, The Arithmetic of Elliptic Curves, Ch VIII §9. Thus all prime factors of reduced numerators and denominators are <= exp(CN²). In U_X/(W∩U_X), if I(X) is finite, there are at most I(X)^2 paired classes, each containing at most two of our retained points. For N=floor(sqrt(log X/C)), c0 N <=2 I(X)^2 yields the bound. Infinite I(X) satisfies it trivially.

## 3. Rational vectors and limitations

For a fixed nonzero rational vector e on the chosen line, positive scalar multiples r e and s e are in the same M-orbit iff s/r is in W: any witness must preserve their common line, and the eigenvalue map records exactly this scaling. Consequently the family of rational vector M-orbits meeting {r e:r∈U_X} has cardinality I(X); at least c(log X)^(1/4) such orbits admit representatives with all scalar prime factors <=X. The same proof actually bounds their representatives' rational heights by X, after changing constants: use the u_i,v_i themselves (at least one projection has at least sqrt(c0 N/2) distinct classes), rather than arbitrary elements of U_X.

This is a lower bound on independently distinguishable scalar classes, not on the number of omitted prime generators individually: W might have infinite index while containing large powers of each prime. Nor does it imply that these countably many rational vector orbits are closed locally. Full finite-adelic and finite-coordinate real density permits each dense orbit to intersect every open set, with no control on denominators or the exact equality of vectors. The fixed-core finite-dimensional representation pinning hypothesis has not been shown to bound the number of these orbit classes. A putative finite bound on the latter would indeed contradict NIU, but deriving such a bound remains the missing step.
