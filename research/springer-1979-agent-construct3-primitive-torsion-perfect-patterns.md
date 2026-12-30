# Primitive torsion in rational rank-two perfect groups: exact local exclusions

This note gives necessary conditions, not examples of perfect NIU groups.

Suppose H=<A,B>≤SL₂(Q) is nontrivial perfect and projectively non-elementary. We work with projective order of A. At p=2 and3 H must be unbounded: if bounded, conjugate into SL₂(Z_p), whose finite congruence quotients are solvable (SL₂(F₂),SL₂(F₃) solvable and higher kernels p-groups). Perfectness makes every congruence image trivial, forcing H=1. The length-two trace boundedness criterion implies that tr(A),tr(B),tr(AB) cannot all be p-integral.

## A tree bridge exclusion

Let A have finite projective order m∈{2,3}, B hyperbolic at a finite prime p, with fixed subtree of A a single vertex or a single edge. Suppose some tr(A^kB) has strictly lower valuation than tr(B), so that translation length of A^kB exceeds that of B.

Then A's fixed subtree is disjoint from B's axis: otherwise at a shared vertex v, displacement d(v,A^kBv)=d(v,Bv)=translation length of B, contradicting the asserted length of A^kB. Suppose furthermore every nonidentity power of A moves the outgoing direction from the closest fixed vertex of A toward B's axis. This holds when the fixed set is a unique vertex and m prime, or a fixed edge with no further fixed vertices and m prime.

Let E be the half-tree in that direction, excluding the fixed vertex. A^k(E) is disjoint from E for every nonidentity power. B^j, j≠0, sends the complement of E into E: every point of the complement projects to the same nearest point on B's axis, and B^j shifts that projection nontrivially. Ping-pong therefore gives <A,B> projectively C_m*Z. (Both factors embed, B infinite by hyperbolicity.) Its abelianization is nontrivial, contradicting perfectness.

For order two, at p=3 A fixes exactly one vertex (unramified quadratic order Z₃[i]) and at p=2 exactly one edge (ramified DVR Z₂[i]); the invariant lattices are fractional ideals of the indicated ring, yielding one or two homothety classes respectively. For order three at p=2, A fixes a unique vertex by the analogous unramified quadratic polynomial X²±X+1. These give the required outgoing-direction condition.

## Order two, split inversion squareclass

Assume tr(A)=0, y=tr(B), z=tr(AB), and tr commutator minus two is a nonzero rational square d² (split inverter). The Fricke identity gives d²=y²+z²-4.

At p=2 or3, y,z cannot both have the same negative valuation -k: scale by p^k. At 3 the right side is 2 modulo 3, a nonsquare; at 2 the right side is 2 modulo 8 (k≥1), also nonsquare. If both are nonintegral and their valuations differ, replace B by AB if necessary so B has the shorter hyperbolic translation length. The pair still generates the same projective group; its other product with A is longer, so the tree bridge exclusion applies at both p=2,3.

Since boundedness at either prime is impossible for H, we conclude:

**For a perfect rank-two split-inverted rational pair with a primitive order-two generator, exactly one of tr(B),tr(AB) is nonintegral at p=2, and exactly one is nonintegral at p=3.**

The integral choice need not be the same at both primes purely from trace arithmetic: y=13/4, z=1/3, d=31/12 satisfy d²=y²+z²-4. These are realized by A=[[0,-1],[1,0]], B=[[35/12,1/6],[-1/6,1/3]]. This pair is merely a realized trace countermodel to a same-choice inference, not asserted perfect or NIU.

## Order three at p=2 (no squareclass hypothesis)

Choose tr(A)=x=±1. Then the three traces y=tr(B), z=tr(AB), w=tr(A²B)=xz-y exhaust the cyclic coset (up to signs on lifts). Unboundedness at p=2 implies at least one nonintegral and hence by the linear relation at least two nonintegral.

If all three are nonintegral and their valuations differ, choose the cyclic translate A^kB of shortest hyperbolic translation length; some other translate has larger length. The bridge exclusion applies. If all three have the same negative valuation, scaling y,z gives two odd residues and xz-y is even at that scale, contradiction. Therefore:

**For any perfect rank-two rational pair with a primitive order-three generator, exactly two of y,z,w are nonintegral at p=2, and the third is integral.**

No claim is made at p=3 where equal valuations may occur and the ramified fixed edge poses additional issues.

## A second local no-cancellation criterion

At a place where A fixes a unique vertex and its nontrivial powers have no fixed residue direction (the nonsplit unramified cases), suppose B's hyperbolic axis contains that vertex. Scale B^±1 by their valuation weight to get leading rank-one reductions. If tr(A^kB) and tr(A^kB^-1) have the same negative valuation as tr B for every nontrivial power A^k, then the interposed residue A^k cannot map the image direction of either B-sign into its corresponding kernel. Nor can it fix either image direction, by nonsplit irreducibility of A^k mod p. These two exclusions cover all choices of signs of consecutive B-blocks. The cyclic rank-one pairing argument yields nonzero leading trace for every cyclically reduced mixed word in C_m*Z, proving free product and excluding perfectness. Pure-factor words are already nontrivial. This criterion is exact but additional; the elliptic/integral generator cases left above are not settled.

The two primitive torsion patterns are rigorous constraints on potential perfect groups, but fall short of showing no such group exists. The remaining possibility involves a generator elliptic at the small prime, potentially of infinite order, where ordinary finite-factor tree ping-pong need not apply.
