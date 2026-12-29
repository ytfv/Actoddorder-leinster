# Prime-successor cluster obstruction

Status: elementary proved necessary conditions, not a proof of CA; novelty and Lean verification pending.

Suppose n=p+1 for a prime p and f is a nontrivial CA polynomial. By algebraic specialization of the normalized resultant equations (localizing at a nonzero coefficient), work over algebraic numbers. Translate centroid to zero and scale so all roots are integral at a chosen extension of the p-adic valuation and some root is a unit. The polynomial is monic, a_0=a_p=0.

For any unit coefficient a_i with 0<i<n, its Hasse derivative witness must be a unit, and cancellation requires a larger unit coefficient a_j with binom(j,i) a unit. Iteration and Lucas imply i is a digit subindex of n. Thus the only possible interior unit coefficient is a_1, which must be a unit because some root is a unit. Reduction is x(x-b)^p with b nonzero. The centroid is simple; all p other roots reduce to b.

Write f=x g, g monic of degree p, and let r be any nonzero root. For every k, D^[k] f(r)=r D^[k]g(r)+D^[k-1]g(r). Hence a nonzero witness imposes D^[k]g(r)=-r^(-1)D^[k-1]g(r). At the centroid the condition instead is a_k=0.

A further exact constraint: the p roots of g sum to zero (centroid normalization). For any root r of g, their differences from r sum to -p r, which has valuation exactly v(p). Therefore at least one difference has valuation <=v(p), while all have positive valuation unless zero. This excludes a cluster whose every pairwise difference has valuation strictly greater than v(p), without assuming an unramified splitting field.

Open: use intermediate derivative witnesses to force a contradiction with this cluster-width bound, or construct a different invariant. The existing residue equations alone do not establish the needed bound. No full conjecture or degree-p+1 proof claimed.
