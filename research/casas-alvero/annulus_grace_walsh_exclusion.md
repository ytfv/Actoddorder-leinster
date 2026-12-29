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


## Genuine central-cluster exclusion (not a single multiple root)
Choose any cluster C of M root occurrences in disk radius epsilon about alpha. Remaining delta=n−M occurrences in annulus rho<=|a_j-alpha|<=R, rho>epsilon, M>=delta>=2. Let eta=(M−delta+1)/[(delta−1)delta]. Then **both**
```
R < rho + eta(rho−epsilon),
2 M delta epsilon/(rho−epsilon) < log 2
```
exclude every nontrivial CA configuration, with no bound on distinct root count.

For an outside root a_i normalize by b=a_i-alpha. Cluster differences divided by b in disk(1,epsilon/|b|), other outside differences in disk(1,R/|b|). Apply Grace-Walsh-Szego successively to the two groups of symmetric multiaffine variables: a zero coefficient at k=delta would give common x,y lying in the respective disks with sum binom(M,delta−j)binom(e,j)x^(delta−j)y^j=0, e=delta−m_i. x!=0, so y/x<=−eta by same hypergeometric real-root/Enestrom analysis (e0 gives nonzero). Hence |y−1|>=1+eta Re(x)>=1+eta(1−epsilon/|b|), giving R>=|b|+eta(|b|−epsilon)>=rho+eta(rho−epsilon), contrary to first condition.

For any inside cluster root z, factor f=P_C Q (both monic). Hasse product at order M, divided by Q(z)!=0, is 1+sum_{l>=1} H_(M−l)P_C(z) H_l Q(z)/Q(z). Tail absolute bound sum binom(M,l)binom(delta,l)[2epsilon/(rho−epsilon)]^l <= exp(2Mdelta epsilon/(rho−epsilon))−1 <1. Thus no inside witness of order M=n−delta either. Contradiction.

For M<delta, pick any k<=min(M,delta) with q_k=H_(delta−k)Q(alpha)!=0 and set eta_k=(M−k+1)/(k(delta−1)). First condition R<rho+eta_k(rho−epsilon) excludes outside k witnesses. At inside z the leading H_(n−k)f(z) term differs from q_k by at most
```
binom(delta,k)[(R+epsilon)^k−R^k]
+ sum_{l=1}^{min(M,k)} binom(M,l)(2epsilon)^l binom(delta,k−l)(R+epsilon)^(k−l).
```
This follows by expanding products of root differences for translation and the Hasse product. If absolute q_k exceeds this bound, no inside witness. In particular M>=number of distinct outer roots ensures some k<=that count has nonzero q_k by Newton/Vandermonde; sufficiently tight central cluster and thin outer annulus exclude given configuration. This is an arbitrary-root-count geometric class, not a proof that all CA candidates have such cluster geometry.
