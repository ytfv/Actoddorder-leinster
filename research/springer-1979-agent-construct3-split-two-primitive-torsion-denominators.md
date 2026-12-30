# Two primitive torsion classes: split perfect pairs must have elliptic companions

**Theorem.** Let H=<A,B>≤SL₂(Q) be perfect, with tr A=0, d²=tr([A,B])-2 a nonzero rational square, and suppose some primitive word in the abstract free group on A,B, not conjugate to A or A^-1, evaluates to a finite-projective-order element. Then y=tr B and z=tr AB have coprime denominators, their absolute values are at most two, and if H is NIU and projectively non-elementary then both absolute values are strictly less than two. This is a restricted necessary condition, not exclusion of all such groups.

## Step 1: denominator-disjointness using the primitive sign condition

Suppose y,z both have negative valuation at p.

If their valuations differ, by replacing B with AB (a Nielsen change, projectively) choose the shorter hyperbolic generator so that its product with A has strictly greater translation length. The fixed subtree of A is disjoint from the B-axis, since otherwise displacement at a common point bounds translation length of the product by that of B. Let v be the closest point of Fix(A) to B-axis, and E the half-tree from v toward the axis. The first edge toward the axis is not fixed by A, so A(E) is disjoint from E. Every B^j, j≠0, sends the complement of E into E, because each such point projects to the same nearest point on B-axis and B^j shifts that projection. Ping-pong gives projective free product C₂*Z, incompatible with perfectness. This argument works even when Fix(A) is an infinite apartment (split local involution).

Suppose instead y,z have the same negative valuation -k in the original pair. If Fix(A) is disjoint from the B-axis, the same bridge exclusion applies without using translation comparison. Otherwise take a vertex v on their intersection; if the intersection involves an edge interior its endpoints also belong to both subtrees (type-preserving action). Conjugate locally so v is the standard vertex. A is integral. Since v is on B-axis, the Cartan valuation of B equals its trace valuation weight k: displacement is 2k, so p^k B and p^k B^-1 are integral rank-one modulo p with nonzero traces. Let I,K be the image and kernel directions of the scaled B^ε for ε∈{±1}. Since tr(AB^-1)=-tr(AB), both signs have tr(A B^ε) valuation -k. Equivalently A sends I outside K. Moreover I≠K because the scaled trace is a unit.

A primitive cyclic word in the free pair has consistent sign of occurrences of each generator (classical Nielsen/Osborne–Zieschang theorem, see preceding primitive valuation notes). Since it is not conjugate to A^±1, it contains some B-letters. Reduce all even A-blocks using A²=-I, absorbing scalar signs. Remaining B-blocks all have the same sign, so no cancellation of B-powers occurs. Every cyclic pairing of the scaled rank-one B-letter with itself or with intervening A is nonzero modulo p, by I≠K and A(I) not contained in K. Thus the resulting trace has strictly negative valuation, proportional to the number of B-letters. This is impossible for a finite-projective-order rational matrix.

Therefore no prime can divide both denominators. Notice this local step does not use split squareclass.

## Step 2: perfectness forces tiny split discriminant numerator

Write y=a/b,z=c/e in lowest terms, b,e>0, gcd(b,e)=1. The split Fricke identity is d²=y²+z²-4. At any prime dividing b or e, precisely one of y,z has negative valuation, so valuation of d is that same negative valuation. At other primes d is integral. Thus d=D/(be) in lowest terms for some nonzero integer D with gcd(D,be)=1.

If any odd prime q divides D, both y,z are integral there. By length-two trace boundedness conjugate the pair to an invariant Z_q-lattice. The reduction is absolutely reducible because A has distinct eigenvalues over the algebraic closure and the determinant of AB-BA is -d²≡0; in an A-eigenbasis this forces a zero off-diagonal entry of B. The finite reduction group is nontrivial (A noncentral at odd q) and solvable, contradicting perfectness.

Hence D=±2^k. Perfectness forces p=2 unbounded (the compact local group has only solvable congruence quotients), so length-two trace boundedness implies either y or z is nonintegral at 2, equivalently be is even. Since gcd(D,be)=1 we get D=±1.

This proves the exact arithmetic condition

 d²=1/(b²e²),  a²e²+c²b²=4b²e²+1.

In particular if |y|>2, then |a|≥2b+1 and y²-4≥(4b+1)/b²>1/b²≥d², contradicting d²=y²+z²-4. Identically |z|>2 impossible. For NIU H non-elementary, trace ±2 would imply a noncentral unipotent up to sign (B scalar or AB scalar would force elementary), so both |y|,|z|<2.

## Consequences and limits

This excludes perfectness of every split primitive-order2 pair with a second primitive torsion word whenever either B or AB is real hyperbolic, not just the earlier family AB^n of projective order three. For primitive w=A B^{m+1} A B^m of order three its trace relation z² u_m u_{m+1}=y+ε already directly makes denominators disjoint; the general proof covers arbitrary primitive slopes.

The remaining case has both real companion traces elliptic, disjoint prime denominators and discriminant numerator one. There is no proof here that it is impossible for a second primitive torsion word of arbitrary slope. The previous Lucas-primitive-divisor argument excludes the special power family AB^n of order three even in this elliptic regime.
