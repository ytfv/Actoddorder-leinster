# Dual local supports and the sign-gluing obstruction

For the s=6 odd-relation candidate put a=216/46655, F=diag(-1/6,-6), A=[[a,-1],[1+a²,-a]], B=[[0,1],[-1,0]], M=AB=[[1,a],[a,1+a²]].

## Complementary local hyperbolicity

F has trace -37/6 and hence is hyperbolic exactly at finite primes 2,3. D1=AF has trace a(6-1/6)=36/1333, so is hyperbolic exactly at 31,43. Both have infinite projective order. Indeed D1 has rational trace unequal to 0,±1,±2, hence cannot be finite order.

The relation can be rewritten A=D1 F^-1 and T=D1 F², with A²=T³=1 projectively. Thus the root-adjunction candidate has two generators with disjoint finite-place hyperbolic supports, together with compact products. This does not imply a commuting pair (they do not commute) or properness of the product action.

## Exact p=2 and p=3 congruence-sign mismatch

At p=2,3, a has valuation 3. Put N=FMF^-1=[[1,a/36],[36a,1+a²]]. Then N lies in SL₂(Z_p), reduces to identity mod p, and fixes both the standard lattice vertex and the adjacent vertex represented by diag(p,1)Z_p². In the latter lattice basis its matrix is

 [[1,a/(36p)],[36pa,1+a²]],

whose upper-right entry is a p-adic unit. Thus reduction at the second vertex is a nontrivial upper unipotent.

At p=2 the permutation of the three incident directions has sign -1 at the second vertex, while the reduction at the first vertex has sign +1. At p=3 reduction in PSL₂(F3)≅A4 has nontrivial image in its C3 abelianization at the second vertex, while the first reduction has trivial image.

Therefore the simple adjacent-vertex local-sign gluing method cannot define a global character for this concrete candidate: the very same group element N belongs to the common edge stabilizer and has incompatible local characters. This is an exact obstruction, not just failure of a numerical test. It does not exclude a different noncongruence abelian quotient.

## The abstract amalgam and the remaining issue

The prospective presentation <A,F,B | A²=B²=1, BFB=F^-1,(AF³)³=1> has abelianization C2×C2, since F and A represent the same order-two class and B is independent. Thus if it embeds in the actual rational group, that group is not perfect. No such presentation theorem is known: additional relations may kill either class. The local product-tree immersion in the preceding note does not prove faithfulness precisely because it lacks full links.

The displayed trace/support identities and local sign mismatch are rigorous. They neither establish abstract perfectness nor exhibit a nontrivial unipotent.
