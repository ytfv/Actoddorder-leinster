# Perfect-core route: support and local action constraints

Status: unconditional constraints on any prospective finitely generated perfect rational NIU subgroup, but no existence theorem from full H and no contradiction for the remaining support case.

## 1. Every nontrivial rational perfect subgroup is unbounded at 2 and 3

Let J≤SL₂(Q) be perfect and nontrivial (finite generation not needed). Suppose J were bounded in SL₂(Q_p) for p=2 or3. A bounded subgroup stabilizes a p-adic lattice, so after GL₂(Q_p) conjugation it lies in SL₂(Z_p). All finite congruence quotients of SL₂(Z_p) are solvable for p=2,3: their mod p groups SL₂(F₂)=S₃ and SL₂(F₃) (order 24) are solvable, and the deeper congruence kernels are finite p-groups. A perfect group maps trivially to a solvable group. Thus J maps trivially into every finite congruence quotient, hence is trivial by Hausdorffness/separation of the congruence filtration, contradiction.

Consequently J is unbounded at both 2 and3. In particular any finite denominator support S with J≤SL₂(Z[1/S]) must contain 2 and3. There is no nontrivial perfect subgroup of a *single-prime-support* rational determinant-one group, even without NIU. This is more restrictive than mere Zariski density.

The restriction is sharp without NIU: SL₂(Z[1/6]) is finitely generated and perfect. Elementary matrices generate over this localization of Z, and for D=diag(2,1/2), upper root commutator [D,U(t/3)] gives U(t) since 2²−1=3 is a unit; likewise on lower roots with inverse scaling. Thus every generator lies in the derived group. Of course this example contains unipotents.

## 2. Finitely generated perfect NIU groups cannot be locally discrete

A nontrivial rational perfect subgroup is automatically nonabelian, infinite and Zariski dense (proper algebraic subgroups of SL₂ are finite or virtually solvable; rational finite subgroups of SL₂ are cyclic of small order, and a perfect virtually solvable group maps into a finite perfect quotient but in degree two the proper algebraic cases here give only solvable possibilities).

Assume J finitely generated and NIU. If discrete at a nonarchimedean factor, J acts on its locally finite tree with finite stabilizers and has finite quotient graph on the minimal subtree (finite generation). Thus virtually free, with finite cyclic vertex stabilizers of orders dividing 4 or6, projectively C₂ or C₃. A rational discrete subgroup cannot be a nontrivial perfect one. For clarity in the projective graph of finite groups, a nontrivial edge group is cyclic of prime order 2 or3 and equals the adjacent nontrivial vertex groups; collapse such edges. Any remaining cycle of nontrivial equal edge groups gives a stable-letter exponent quotient. If no cycles survive, the graph reduces to free product of free and finite cyclic factors, with nonzero abelianization unless trivial. A trivial projective group would mean central J, impossible perfect nontrivial. This also covers torsion.

If real discrete, projective J is a finitely generated Fuchsian group, NIU means no parabolic elements. The noncompact case is free product of free and finite cyclic factors, with nontrivial abelianization. In the compact case its orbifold signature has genus g≥0 and cone orders only 2 or3 (rational traces). If g>0 its abelianization maps onto Z^(2g). If g=0, hyperbolicity requires at least four cone points because a triangle of orders ≤3 cannot have reciprocal sum <1. At least two cone points then have the same prime order (2 or3), and the sphere relation leaves nontrivial finite abelianization at that prime. Again no perfect group.

Thus any prospective fg perfect NIU rational subgroup is real dense and nondiscrete at both 2 and3. Its nonarchimedean closure at those two primes has nonzero Lie algebra invariant under Zariski-dense J, hence full Lie algebra, so open; combined with unboundedness from section 1 it is the whole local SL₂(Q_p). It therefore acts at each p=2,3 with one-edge quotient of the Bruhat–Tits tree and vertex amalgams of indices p+1.

The corresponding abelianization sequence for J=A*_C B only says
  H₁(C)→H₁(A)⊕H₁(B)
is onto if J is perfect. Even when the vertices are free, finite-index edge rank is generally large enough that surjectivity is not contradicted by rank alone (for common index d and equal vertex rank r, edge rank is 1+d(r−1)). At p2 and p3 the compact vertex images are individually residually solvable and nontrivial, but compatible edge maps can kill their characters; the arithmetic example SL₂(Z[1/6]) illustrates that this by itself is possible. NIU has not been converted into a contrary edge-homology constraint.

If a fixed mixed p×q closure of actual H is discrete and such a stage J is locally dense in both factors, its p-vertex subgroup is q-discrete. If it were finitely generated nonelementary, commensuration by q-dense J makes its q-limit set full (a commensurated discrete subgroup has the same limit set as each conjugate), and finite generation makes it a cocompact lattice on that full q-tree. Then diagonal J would be a cocompact irreducible lattice in the product of the two local factors, and higher-rank superrigidity contradicts its noncompact Zariski-dense rational real representation, since continuous maps from the nonarchimedean simple factors to real SL₂ have trivial connected image. In such a branch the available vertex groups must therefore be infinitely generated, so finite-rank Euler/abelianization arguments are not automatic. (This constraint was previously noted in the mixed-tree geometry route.)

## 3. Perfectness of H does not give a finitely generated perfect core by compactness

The actual H is perfect because it has no nontrivial one-dimensional complex character. For every finite subset E⊂H and every fixed depth k, one can find a finitely generated subgroup J with E contained in J^(k) (kth derived subgroup): express each of the finitely many elements as a product of commutators in H and recursively choose finite witnesses to depth k. This is a useful finite-witness assertion and is consistent with all dimensions of representation pinning.

It does NOT make J perfect. The witnesses added at the final depth need not themselves lie in J', and repeating the process can require infinitely many new elements. Countable perfect locally free groups, for example direct limits of rank-two free groups injected into successive commutator subgroups by independent commutator generators, have no nontrivial finitely generated perfect subgroup at all. The full-Springer hypothesis excludes locally free groups by the trace-variation argument (aae73fe64...), but the exclusion does not imply existence of a finitely generated perfect subgroup. The missing implication would be a genuinely stronger finite-generation/relative-pinning theorem, not merely the fact that H=[H,H].

Likewise the finite polynomial compactness used for trace pinning forces characters of sufficiently late stages to vanish on a fixed old finite core, not on all newly introduced generators of that stage. One cannot infer J_ab=0: new generators may carry all remaining abelianization. Even finite-stage pinning in arbitrarily many fixed dimensions is not a uniform finite self-pinning presentation.

## Conclusion

The perfect-core route would need at least two further implications: existence of a nontrivial fg perfect subgroup from the full hypotheses, and a theorem excluding real/2-adic/3-adic dense fg perfect NIU rational subgroups with at least those two denominator primes. The latter is not obtained from the elementary Bass–Serre abelianization rank constraints. No finitely generated perfect core or unipotent has been constructed.
