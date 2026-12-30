# Finite-index arbitrary rational torus criterion

This is a conditional overgroup criterion, not a proof that such a torus intersection follows from Springer rigidity. It extends the split-torus result to nonsplit rational tori as well.

Assume H≤SL₂(Q) is Zariski dense, with all finite local projections dense and the previously established noncyclic-root criterion. Then every rational-line stabilizer of a proper H is abelian (the existing rational-stabilizer dichotomy). Suppose that for one maximal Q-torus T≤SL₂ the intersection W=T(Q)∩H has finite index in T(Q). We prove H=SL₂(Q), without Wang.

## 1. The genus-one cover for two tori

Choose A∈H such that T'=ATA⁻¹ has disjoint eigenline pairs from T over C. This is a nonempty Zariski-open condition, so density suffices. Write W'=AWA⁻¹. Let q,q' be nondegenerate rational binary quadratic forms whose special orthogonal groups are T,T'. Such forms exist for every rational maximal torus: over the splitting quadratic extension the product of the two eigenline coordinates is invariant, and the invariant line of quadratic forms descends to Q. The roots of q and q' in P¹ are exactly the two disjoint eigenline pairs.

For a rational nonzero vector x with q(x)q'(x)≠0, let C_x be the projective curve in coordinates (y₁:y₂:u:v) defined by

    q(y)=q(x)u²,   q'(y)=q'(x)v².

Its point P_x=(x:1:1) is rational. Over C, rescaling u,v identifies every C_x with the fixed curve C defined by q(y)=U² and q'(y)=V². The projection to y∈P¹ is a connected degree-four cover: the two quadratic extensions of C(P¹) given by square roots of the two binary forms (in an affine chart) are independent since their simple root sets are disjoint. At each of the four roots, there are two simply ramified points, so Riemann–Hurwitz gives genus one. The intersection of quadrics is smooth: away from roots both U,V are nonzero; over a root of q, U=0,V≠0, and the q-gradient does not vanish there since q has simple projective roots (and similarly for q'). There is no point with y=0. Thus C_x is a smooth rational-pointed genus-one curve.

The involution σ negating u is an involution with fixed points on each C_x. On a fixed genus-one curve over C, with any chosen origin, σ has the form z↦c−z. Consequently the difference D_x=σ(P_x)−P_x is  c−2P_x in the fixed complex Jacobian. As the rational line x varies, only finitely many can have D_x torsion: the rational elliptic curve Jac(C_x) has bounded torsion order by Mazur, and under the complex identifications all such bounded-order points lie in a finite set in Jac(C). The map z↦c−2z has finite fibers. The dependence of the square-root coordinate choices changes P_x only among points lying above x, so this argument still excludes only finitely many x-lines.

## 2. Infinitely many rational lines

Choose any rational x outside the finite torsion exceptional set. Then D_x has infinite order, so P_x+nD_x gives infinitely many distinct rational points. The projection to P¹ has finite fibers, and the zero loci of u and v consist of finitely many branch points. Discard these exceptional points and choose a subsequence of infinitely many distinct projective lines y_j. No local prime argument is needed.

## 3. Extract a nonabelian rational stabilizer

For each such rational point, there is a unique t_j∈T(Q) sending x to y_j/u_j, since q(x)=q(y_j/u_j)≠0. Similarly t'_j∈T'(Q) sends x to y_j/v_j. This transitivity on equal nonzero norm values is elementary: identify the binary quadratic plane with its quadratic Q-étale algebra, q a scalar multiple of the norm, and multiply by the ratio of the two vectors, of norm one. Both transformations thus send the line x to y_j.

Pass to an infinite subsequence for which t_j W and t'_j W' are constant (finite-index coset pigeonhole). Fix one index 0 in this subsequence. Let a_j=t_j t_0⁻¹∈W and a'_j=t'_j (t'_0)⁻¹∈W'. They take y_0 projectively to y_j. Thus b_j=a_j⁻¹a'_j∈H fixes the rational line y_0. In the chosen vector representatives, a_j acts on y_0 by y_0↦(u_0/u_j)y_j, and a'_j by y_0↦(v_0/v_j)y_j, so the eigenvalue of b_j on y_0 equals (v_0/u_0)(u_j/v_j). Its square is q'(y_0)q(y_j)/(q(y_0)q'(y_j)). Since q,q' are nonproportional, equality of this square to 1 holds for at most two projective lines (a nonzero binary quadratic equation). Thus choose one b_j with eigenvalue not ±1; it has a distinct rational second eigenline Z.

If H were proper, its line stabilizer is abelian, hence all b_j commute with this chosen b_j and fix the same Z. Therefore a_j(Z)=a'_j(Z) for infinitely many distinct y_j. Over C, the projective torus of T acts freely and transitively on P¹ minus its two eigenlines. Since y_0 lies outside both pairs, there are two cases.

* If Z is a T-eigenline, then a_j(Z)=Z for all j. The infinitely many a'_j are pairwise distinct projectively (they take y_0 to distinct y_j); if they all fix Z, Z is necessarily a T'-eigenline. This contradicts disjoint eigenline pairs. The symmetric case is identical.
* Otherwise there is a unique projective transformation c in the projective torus of T taking y_0 to Z, and similarly c' for T'. These commute with a_j and a'_j respectively. Thus c(y_j)=a_j(Z)=a'_j(Z)=c'(y_j) at infinitely many distinct points, forcing c=c' by elementary uniqueness of Möbius maps. But disjoint eigenline pairs imply the projective tori intersect trivially: any nonidentity element in either fixes exactly its own pair. This implies Z=y_0, a contradiction.

Hence the stabilizer is not abelian. By the existing proper-H dichotomy H=SL₂(Q) (equivalently, its nonabelian rational stabilizer contains a noncyclic unipotent root group and the known unconditional root criterion applies).

## Scope

This adds nonsplit tori to the already known finite-index split-torus sufficient criterion. The only new assumption needed in a proper candidate to close the proof would be a finite-index intersection with any maximal rational torus, split or anisotropic; existence of that intersection has not been proved from the irreducible representation hypothesis. No claim of a complete solution.