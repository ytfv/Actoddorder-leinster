# Dual archimedean / 31,43-adic obstruction for the odd candidate

Continue 367a06c0. With a=216/46655, b=1+a², D_n=diag(6^-n,6^n), A=[[a,-1],[b,-a]], B=[[0,1],[-1,0]], take W=∏ A D_{n_i} B^{ε_i} with m≥1. The real cone theorem forces an unflipped n=±1,±2 in a minimal-A unipotent witness. Here is a complementary p-adic condition, allowing arbitrary other gaps.

## 1. All unflipped gaps nonmultiples of three implies NIU

For p=31 or 43, v_p(a)=-1, 6 is a unit and 6² has order 3 mod p (6³≡-1 or1 respectively, 6²≠1). Conjugate by P=diag(1,a). Then

   P⁻¹AP = a [[1,-1],[1+a^-2,-1]],
   P⁻¹BP = a [[0,1],[-a^-2,0]].

Let v=(1,1)^T. For an unflipped factor the matrix normalized by a reduces to v (6^-n,-6^n); for a flipped factor the matrix normalized by a² reduces to v (0,6^-n). These rank-one matrices have the same image line. The trace of their product is the product of their row evaluations on v. All flipped row evaluations are nonzero. An unflipped row evaluation vanishes precisely for 3|n.

Thus if every unflipped n is nondivisible by 3, the normalized trace is a p-unit at both 31 and 43, giving

  v_p(tr W)=−m−∑ ε_i <0.

No nonidentity unipotent exists in that whole sector.

Combine with the real cone and projective relations: n=0 and n=±3 unflipped shorten a minimal-A cyclic witness as in 367a06c0. Therefore **a minimal-A nonidentity unipotent must contain BOTH an unflipped n=±1,±2 and an unflipped 3|n with |n|≥6.** This is not a bound on m, but isolates a mandatory interaction between distinct specific gap regimes.

## 2. Isolated bad-gap refinement

Call an index bad when ε_i=0 and 3|n_i; other indices good. Suppose for a fixed p∈{31,43} every bad n_i is not divisible by p, and the bad indices are pairwise nonadjacent in the cyclic index graph. Then W is NIU.

Indeed in the above normalized factors write M_i=v r_i + R_i where r_i is the exact row (6^-n,-6^n) or (0,6^-n), as appropriate, and every entry of R_i lies in p² Z_p. This follows by multiplying the two displayed normalized matrices; their only corrections involve a^-2, of valuation 2. For bad i, v_p(r_i v)=1 exactly: since v_p(6^6−1)=1 and n_i/3 is a p-adic unit, the elementary LTE or geometric sum identity gives v_p(6^{2n_i}−1)=1. For good factors v_p(r_i v)=0.

Expand tr(∏ M_i) multilinearly over locations of R_i. The all-rank-one term has valuation k=#bad. In a term with t≥1 corrections, each remaining adjacent rank-one pair contributes its exact scalar r_i v. A bad scalar is lost only when one of the two adjacent factors is corrected. Because the cyclic bad indices are pairwise nonadjacent, any corrected index can remove at most one bad scalar. Therefore at least max(0,k−t) bad scalars remain. The other matrix entries are integral, while the t corrections each have a factor p². Thus the valuation of any correction term is at least 2t+max(0,k−t)≥k+t>k. (When all factors are corrected, there are no scalar factors, and the same bound applies.) The leading term cannot cancel, so

  v_p(tr W)=−m−∑ε_i+k.

This is strictly negative if there is any good factor, which necessarily holds in a minimal witness by the first short-gap condition. If m=1 the assertion is direct from tr(A D_n) and is not needed for minimal witnesses (m≤2 already excluded).

Hence any remaining minimal-A witness with isolated bad gaps must have some bad exponent divisible by 31 and some bad exponent divisible by 43 (not necessarily the same index). Otherwise there must be adjacent bad gaps. These are exact obstructions, not a proof that such patterns cannot occur.
