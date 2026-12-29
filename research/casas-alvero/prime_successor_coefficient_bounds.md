# Prime-successor coefficient valuation bounds

Assume the normalization in prime_successor_cluster_obstruction.md, n=p+1, p odd, v(p)=1. Write f=x^(p+1)+sum a_i x^i, a_p=a_0=0, a_1 unit, a_i in the maximal ideal for 2<=i<=p-1.

Claim: v(a_i)>=1 for all 2<=i<=p-1 (v(0)=infinity).
Proof by descending induction. If a_i is nonzero, its Hasse derivative witness r cannot be zero, hence is a unit by the cluster lemma. The equation is
a_i=-binom(p+1,i)r^(p+1-i)-sum_{j=i+1}^{p-1}binom(j,i)a_j r^(j-i).
The leading binomial has valuation 1 for 2<=i<=p-1, and every summand has valuation >=1 by induction. The zero case is automatic. QED.

Consequently the polynomial is congruent to x^(p+1)+a_1 x modulo the ideal (p), not merely modulo the maximal ideal. This distinction matters in ramified fields.

More precisely, let h be the largest nonzero coefficient index in [2,p-1], if one exists. Then v(a_h)=1, since the sum is empty. Such an h must exist: otherwise f=x^(p+1)+a_1 x and at each nonzero root f'=-p a_1 !=0, while f'(0)=a_1 !=0.

Define c_i=a_i/p for 2<=i<=p-1, c_p=0. For every i in [2,p-1] with a_i !=0, reduction of the divided witness equation gives
bar c_i + sum_{j=i+1}^{p-1} binom(j,i) bar c_j b^(j-i) + overline(binom(p+1,i)/p) b^(p+1-i)=0.
All nonzero witnesses reduce to the same b. This is a triangular finite-field system with optional zero rows corresponding to a_i=0. Do not assume that bar c_i=0 implies a_i=0.

Open: combine this divided system with the first derivative witness and higher precision. No full proof or novelty claim; not Lean checked.
