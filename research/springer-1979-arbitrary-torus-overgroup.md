# Finite-index arbitrary rational torus criterion

This is a conditional overgroup criterion, not a proof that such a torus intersection follows from Springer rigidity. It extends the split-torus result to nonsplit rational tori as well.

Assume H≤SL₂(Q) is Zariski dense, with all finite local projections dense and the previously established noncyclic-root criterion. Then every rational-line stabilizer of a proper H is abelian (the existing rational-stabilizer dichotomy). Suppose that for one maximal Q-torus T≤SL₂ the intersection W=T(Q)∩H has finite index in T(Q). We prove H=SL₂(Q), without Wang.

## 1. The genus-one cover for two tori

Choose A∈H such that T'=ATA⁻¹ has disjoint eigenline pairs from T over C. This is a nonempty Zariski-open condition, so density suffices. Write W'=AWA⁻¹. Let q,q' be nondegenerate rational binary quadratic forms whose special orthogonal groups are T,T'. Such forms exist for every rational maximal torus: over the splitting quadratic extension the product of the two eigenline coordinates is invariant, and the invariant line of quadratic forms descends to Q. The roots of q and q' in P¹ are exactly the two disjoint eigenline pairs.

For a rational nonzero vector x with q(x)q'(x)≠0, let C_x be the projective curve in coordinates (y₁:y₂:u:v) defined by

    q(y)=q(x)u²,   q'(y)=q'(x)v².

Its point P_x=(x:1:1) is rational. Over C, rescaling u,v identifies every C_x with the fixed curve C defined by q(y)=U² and q'(y)=V². The projection to y∈P¹ is a connected degree-four cover: the two quadratic extensions of C(P¹) given by square roots of the two binary forms (in an affine chart) are independent since their simple root sets are disjoint. At each of the four roots, there are two simply ramified points, so Riemann–Hurwitz gives genus one. The intersection of quadrics is smooth: away from roots both U,V are nonzero; over a root of q, U=0,V≠0, and the q-gradient does not vanish there since q has simple projective roots (and similarly for q'). There is no point with y=0. Thus C_x is a smooth rational-pointed genus-one curve.

The involution σ negating u is an involution with fixed points on each C_x. On a fixed genus-one curve over C, with any chosen origin, σ has the form z↦c−z. Consequently the difference D_x=σ(P_x)−P_x is  c−2P_x in the fixed complex Jacobian. As the rational line x varies, only finitely many can have D_x torsion: the rational elliptic curve Jac(C_x) has bounded torsion order by Mazur, and under the complex identifications all such bounded-order points lie in a finite set in Jac(C). The map z↦c−2z has finite fibers. The dependence of the square-root coordinate choices changes P_x only among points lying above x, so this argument still excludes only finitely many x-lines.

## 2. Choose a p-adic branch sequence with varying scalar

Choose an odd prime p of good reduction for both binary forms, splitting a number field containing an affine root α of q and a square root of q'(α). Such primes exist by Chebotarev (take completely split primes, avoiding finitely many bad primes). Select the affine chart so α is finite. Then q(α)=0, q'(α) nonzero square in Q_p, and q has simple root. Work in the fixed local curve C, with branch point B=(α:1:0:√q'(α)) fixed by σ.

There are infinitely many rational lines represented by x=(r,1) with r very close to α p-adically, q(x) a nonzero square in Q_p, and q'(x) a square in Q_p. Indeed the derivative of q(r,1) at α is nonzero, hence its local image contains arbitrarily small square values, and these nonzero square conditions are open; q'(x) remains square near α. By density of Q and excluding the finite torsion exceptional set, choose x among these lines such that D_x is infinite order. Choose square roots identifying C_x over Q_p with C so that P_x maps into an arbitrarily small formal-group neighborhood of B; this follows from r→α, √q(x)→0, and the choice √q'(x)→√q'(α). Choose the neighborhood with p-adic logarithm injective and additive. Use B as origin locally; σ then is negation, hence D_x maps to −2P_x.

For integers n_j tending p-adically to 1/2 and with unbounded ordinary magnitude, the rational points P_x+n_jD_x approach B locally, by the formal-group logarithm. They are distinct since D_x infinite order. Their projected lines y_j admit an infinite distinct subsequence (degree-four projection), and discarding finitely many exceptional points we have u_jv_j≠0. In the affine normalization near B, the local ratios u_j/v_j tend to zero with unbounded positive valuation, because u_j→0 and v_j→nonzero under the fixed coordinate rescaling.

## 3. Extract a nonabelian rational stabilizer

For each such rational point, there is a unique t_j∈T(Q) sending x to y_j/u_j, since q(x)=q(y_j/u_j)≠0. Similarly t'_j∈T'(Q) sends x to y_j/v_j. This transitivity on equal nonzero norm values is elementary: identify the binary quadratic plane with its quadratic Q-étale algebra, q a scalar multiple of the norm, and multiply by the ratio of the two vectors, of norm one. Both transformations thus send the line x to y_j.

Pass to an infinite subsequence for which t_j W and t'_j W' are constant (finite-index coset pigeonhole). Fix one index 0 in this subsequence. Let a_j=t_j t_0⁻¹∈W and a'_j=t'_j (t'_0)⁻¹∈W'. They take y_0 projectively to y_j. Thus b_j=a_j⁻¹a'_j∈H fixes the rational line y_0. In the chosen vector representatives, a_j acts on y_0 by y_0↦(u_0/u_j)y_j, and a'_j by y_0↦(v_0/v_j)y_j, so the eigenvalue of b_j on y_0 equals (v_0/u_0)(u_j/v_j). Its p-valuation is unbounded. Choose one b_j with eigenvalue not ±1; it has a distinct rational second eigenline Z.

If H were proper, its line stabilizer is abelian, hence all b_j commute with this chosen b_j and fix the same Z. Therefore a_j(Z)=a'_j(Z) for infinitely many distinct y_j. Over C, the projective torus of T acts freely and transitively on P¹ minus its two eigenlines. Since y_0 lies outside both pairs, there are two cases.

* If Z is a T-eigenline, then a_j(Z)=Z for all j. The infinitely many a'_j are pairwise distinct projectively (they take y_0 to distinct y_j); if they all fix Z, Z is necessarily a T'-eigenline. This contradicts disjoint eigenline pairs. The symmetric case is identical.
* Otherwise there is a unique projective transformation c in the projective torus of T taking y_0 to Z, and similarly c' for T'. These commute with a_j and a'_j respectively. Thus c(y_j)=a_j(Z)=a'_j(Z)=c'(y_j) at infinitely many distinct points, forcing c=c' by elementary uniqueness of Möbius maps. But disjoint eigenline pairs imply the projective tori intersect trivially: any nonidentity element in either fixes exactly its own pair. This implies Z=y_0, a contradiction.

Hence the stabilizer is not abelian. By the existing proper-H dichotomy H=SL₂(Q) (equivalently, its nonabelian rational stabilizer contains a noncyclic unipotent root group and the known unconditional root criterion applies).

## Scope

This adds nonsplit tori to the already known finite-index split-torus sufficient criterion. The only new assumption needed in a proper candidate to close the proof would be a finite-index intersection with any maximal rational torus, split or anisotropic; existence of that intersection has not been proved from the irreducible representation hypothesis. No claim of a complete solution.