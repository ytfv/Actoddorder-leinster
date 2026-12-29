# Uniform annulus exclusion for hypothetical Casas–Alvero roots

**Proved genuine all-degree geometric restriction, with arbitrary distinct root count.** Let f nontrivial CA, maximal root alpha of multiplicity M, deficiency delta=n-M. Assume M>=delta. Let R=max_{a_j!=alpha}|a_j-alpha|, rho=min_{a_j!=alpha}|a_j-alpha|>0. Then necessarily
```
R/rho >= 1+(M-delta+1)/[(delta-1)delta]
```
when delta>=2 (delta=1 is impossible already). Thus sufficiently thin annular nonmaximal roots cannot form counterexamples, independently of how many labels they occupy.

Proof. For any other root a_i of multiplicity m_i, set b=a_i-alpha, e=delta-m_i. Its translated coefficient polynomial G_i(t) has M factors (1+bt) and e other factors (1+b(1+c_j)t), with c_j=−(a_j-alpha)/b indexed by multiplicity occurrences other than alpha,a_i. Then |c_j|<=R/rho. The coefficient g_{k,i}/b^k is symmetric multiaffine in these e occurrences. By the Grace–Walsh–Szego coincidence theorem on the closed disk, if this coefficient vanishes then it also vanishes at a common c with |c|<=R/rho. The resulting univariate expression, y=1+c, is
```
sum_{j=0}^{min(e,k)} binom(e,j) binom(M,k-j) y^j.
```
For 1<=k<=M, all displayed coefficients positive, including constant. Its roots are strictly negative real: this is elementary symmetric e_k in M variables specialized to1 and e variables specialized to y, which is real stable, hence diagonal avoids upper half-plane (real coefficients and positive constant imply strictly negative real roots). For e=0 coefficient nonzero. Otherwise Enestrom-Kakeya lower modulus bound for roots in y is min A_j/A_(j+1)=(M-k+1)/(e k), as ratios (j+1)(M-k+j+1)/[(e-j)(k-j)] increase. Therefore |c|=1+|y|>=1+(M-k+1)/(e k). If R/rho is smaller no such witness a_i can cover k. At k=delta<=M, the maximal root has top g_{delta,alpha} nonzero by exact multiplicity, hence some other root must witness. Since e<=delta-1 this gives the asserted lower annulus ratio. Same calculation gives witness-specific radial depth constraints at each k<=M.

No uniform contradiction when R/rho is large or M<delta. Classical theorem use, restricted exclusion, no general proof or novelty claim.


## Directional sharpening and M>=r−1 instead of M>=delta
For k<=M, eligible witness a_i necessarily has an outward point alpha+t(a_i-alpha), t>=1+(M-k+1)/(e k), in the convex hull of other nonmax roots. Indeed common c from GWS must be in a fixed finite negative-real set given by the hypergeometric polynomial. For any disk containing the other nonmax roots, coincidence puts one of those ray points in it. If their convex hull misses the entire closed outward ray, strict separation by a line exists; approximate the hull-containing half-plane by a sufficiently large disk containing the finite root set while excluding all finite candidate ray points. Contradiction. Thus witnesses must lie within a multiplicatively shrunken radial hull. No assertion that every such point is a witness.

Further, if M>=r−1 (where r distinct roots) and
```
R/rho < 1+(M-r+2)/[(delta-1)(r-1)],
```
all nonmax labels are excluded as witnesses for k=1,...,r−1 by previous threshold. Then maximal alpha must witness every such k. But g_(1..r−1,alpha)=0 implies weighted power sums of the r−1 distinct nonzero root differences vanish for powers1..r−1 by Newton identities. The Vandermonde matrix times diagonal of distinct nonzero differences is invertible, so multiplicities would all be zero. Contradiction. More precisely first nonzero g_(s,alpha) has s<=r−1, and if s<=M, required nonmax witness must satisfy s>=(M+1)/(1+(delta−1)(R/rho−1)). This strengthens the annulus family even when M<delta. No general CA closure.
