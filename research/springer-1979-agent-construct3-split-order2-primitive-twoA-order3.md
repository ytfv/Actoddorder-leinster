# Split primitive order-two plus two-A primitive order-three relation

**Theorem.** Let H=<A,B>≤SL₂(Q) be perfect and NIU, with tr A=0 and tr([A,B])-2 a nonzero rational square. Then for no m≥1 can the primitive word A B^m A B^(m+1) have projective order three. The same assertion allows simultaneous signs/inversions and conjugating the primitive word; the displayed family is the essential Christoffel form with two A letters and odd positive B-count.

This extends the preceding one-A power relation exclusion. It is still not a proof for primitive order-three words with an arbitrary number of A letters.

## Integer numerator divisibility

Use the necessary conditions of springer-1979-agent-construct3-split-two-primitive-torsion-denominators.md: y=tr B=a/b, z=tr AB=c/e in lowest terms with b,e>0, gcd(b,e)=1; d²=tr([A,B])-2=1/(b²e²); and |y|,|z|<2. B is infinite-order elliptic, since two finite-order rational generators cannot give a perfect group. In particular y is noninteger and b>1.

Let u_k(y) be the monic Chebyshev recurrence u_0=0,u_1=1,u_(k+1)=y u_k-u_(k-1), and P_k(y)=tr(B^k). Put ℓ=2m+1. The trace of the displayed word is z² u_m u_(m+1)-y, so order three gives

 z² u_m u_(m+1)=y+ε,  ε∈{+1,-1}.

Replacing B by -B (allowed since A²=-I) changes y sign, z sign and the sign of u_m u_(m+1), so allows normalization ε=-1. The absolute trace of the word remains 1. Also the identity

 (y²-4)u_m u_(m+1)=P_ℓ(y)-y

gives d² u_m u_(m+1)=P_ℓ(y)-1 using the split Fricke relation.

Write α,β for roots of X²-aX+b², A_k=α^k+β^k=b^k P_k(y), L_k=b^(k-1)u_k(y), integers with gcd(L_k,b)=1 for k≥1. Multiplying the first relation by denominators gives

 c² L_m L_(m+1)=(a-b)b^(2m-2)e².

Since gcd(a-b,b)=gcd(e,b)=gcd(L_m L_(m+1),b)=1, the exact valuation at every prime of b forces c=b^(m-1)c0 for some integer c0. After canceling,

 c0² L_m L_(m+1)=(a-b)e².

The second relation, with d²=1/(b²e²), similarly gives L_m L_(m+1)=(A_ℓ-b^ℓ)e². Hence

 **c0²(A_ℓ-b^ℓ)=a-b.**

Thus the numerator of the sign-specific order-six trace factor P_ℓ(y)-1 divides a-b.

## Sign-specific Lehmer primitive divisors

Choose square roots γ,δ of α,β with γδ=b. They are algebraic integers and form a Lehmer pair: (γ+δ)²=a+2b and γδ=b are coprime nonzero integers, and γ/δ=α/b is an eigenvalue of B, not a root of unity (B infinite order). The other Lehmer parameter is (γ-δ)²=a-2b.

Suppose a prime q is a primitive divisor of the Lehmer term of index 6ℓ. By definition it does not divide the squared discriminant (γ²-δ²)² or any earlier Lehmer term; nor does it divide the product b. In reduction at a prime ideal above q the ratio λ=γ/δ therefore has exact multiplicative order 6ℓ: a smaller order would divide an earlier term, since its appropriate denominator γ-δ or γ²-δ² is a unit. In particular q∤6.

Then λ^ℓ has order six, so λ^ℓ+λ^-ℓ=1 in the residue field. This means q divides A_ℓ-b^ℓ, because α/b=λ, β/b=λ^-1 and b is a unit. The boxed numerator divisibility forces q|a-b as well, so λ+λ^-1=1 and λ itself has order six. Contradiction since ℓ≥3.

Thus this Lehmer pair is 6ℓ-defective. Bilu–Hanrot–Voutier Theorem 1.4 (index >30 always has primitive divisor) gives 6ℓ≤30, i.e. ℓ=3 or5. Theorem C/Table 2 of the same paper gives the complete defects for these indices. Reference: Y. Bilu, G. Hanrot, P. M. Voutier, J. reine angew. Math. 539 (2001), 75–122, https://doi.org/10.1515/CRLL.2001.080 ; author report https://hal.inria.fr/inria-00072867 . Later Abouzaid corrections concern the omitted/corrected small Lehmer cases, not indices 18,30.

## Remaining exact cases

The Table 2 parameters are ((γ+δ)²,(γ-δ)²)=(a+2b,a-2b). Simultaneous ±i equivalence changes sign of the product b, so is excluded for the positive-product representatives used below.

* ℓ=3, m=1, index 18: the parameter pairs (1,-7),(3,-5),(5,-7) give y=-3/2,-1/2,-1/3. Since u_1 u_2=y, the relation requires z²=1-1/y, respectively 5/3,3,4. Only the last is a rational square, and then z=±2 gives a nonidentity unipotent up to sign. AB cannot be scalar because d≠0.
* ℓ=5, m=2, index 30: the parameter pairs (1,-7),(2,-10) give y=-3/2,-4/3. Since u_2 u_3=y(y²-1), the relation requires z²=1/[y(y+1)], respectively 4/3,9/4. Only the last is a rational square, with z=±3/2. Then tr(AB²)=yz=±2 using tr A=0. AB² cannot be scalar because this would express A as a power of B and force d=0. Again a nonidentity unipotent (or its sign/square) contradicts NIU.

Thus all possible defects either fail the rational-square condition or exhibit an actual trace-two unipotent. The primitive two-A order-three family is excluded exactly.

The use of the square-root Lehmer pair, rather than the Lucas pair (α,β), is essential for retaining the sign of the trace factor: the ratio γ/δ is λ itself, not λ². No finite word testing is used.
