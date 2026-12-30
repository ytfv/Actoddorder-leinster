# Finite congruence-depth obstruction to exotic representations

30 December 2026. Partial result for Springer 19.79, extending the finite-stage matrix-rigidity lemma on the quotient branch (7fad21f6). This is not a solution.

Let H ≤ SL₂(Q) be the rational degree-two image in the Springer reduction. Assume H inherits complex irrep uniqueness. Every homomorphism H → SL₂(C) is conjugate to the inclusion or trivial: irreducible case is uniqueness and reducible case has solvable image of a perfect group.

## A. Uniform integer nilpotence identities on a finite stage

Fix a finite matrix test set F⊂H containing four matrices b_i forming a Q-basis of M₂(Q). Include in the finite set W the basis double and triple products b_i b_j, b_i b_j b_l and all f b_i. Write the rational trace of each w∈W as a_w/d_w in lowest terms, d_w>0, and put

  e_(f,i,j) = (X_f−I)_(i,j),    t_w = d_w tr(X_w)−a_w.

All products e t vanish on each complex-valued solution of the polynomial equations det(X_g)=1, X_identity=I, X_g X_h = X_gh for g,h∈H. In the standard case every t vanishes; in trivial case every e vanishes.

For each of finitely many (e,t) add z et−1 to the equations over Q. The augmented ideal is the unit ideal in the polynomial ring over Q on the matrix entries (countably many variables) and z, since otherwise a maximal ideal has a countable residue field of characteristic zero embeddable in C, contradicting complex uniqueness. A finite polynomial combination giving 1 uses finitely many variables and relations. Substituting z=1/(et) and clearing powers shows (et)^M lies in the original relation ideal over Q. Clearing rational denominators gives A(et)^M in the ideal over Z. Take common nonzero integer A and maximum M≥1 for all finitely many pairs (multiply each certificate by the missing factors).

Let K be the finitely generated subgroup of H containing F, W and all group elements in the finitely many certificates. Every homomorphism s:K→SL₂(R), for an arbitrary commutative ring R, satisfies

    A · e(s)^M · t(s)^M = 0       for every e,t.

This identity, not a field-only assertion, allows finite congruence lifting bounds. It does not generally imply et=0 on nonreduced rings.

## B. Good prime approximate matrix conjugacy at arbitrary depth

Enlarge A by nonzero factors covering all trace denominators and matrix entry denominators of F, and the numerator and denominator of det[tr(b_i b_j)]. For p∤A, consider s:K→SL₂(Z/p^n). Set m=ceil(n/M), k=ceil(m/2). Each pair of discrepancies satisfies v_p(e)+v_p(t)≥m, with the usual capped valuation on Z/p^n. If all e have valuation at least k then s|F is trivial modulo p^k. Otherwise some e has valuation <k, forcing every t to valuation at least m−(k−1)≥k. Thus traces of the double and triple basis products and f b_i are exactly the standard ones modulo p^k.

Over the local ring R=Z/p^k the trace Gram matrix is invertible; the matrices s(b_i) are a basis by the nondegenerate pairing. Define the R-linear bijection T:M₂(R)→M₂(R) sending b_i to s(b_i). The trace tests show T(f)=s(f) for f∈F and T(b_i b_j)=s(b_i)s(b_j), hence T is multiplicative. A bijective multiplicative map is unital. Every R-algebra automorphism of M₂(R) is inner: the images of the diagonal matrix units define complementary rank-one free submodules of R² (projective over local R and rank-one modulo the maximal ideal); choose a generator v₁ in the first and take v₂=T(E₂₁)v₁ in the second, which is a generator since T(E₁₂)v₂=v₁. In this basis all four images are the usual matrix units.

Consequently every SL₂(Z/p^n) representation of this fixed finite stage is either trivial or conjugate to the specialized standard representation on F after reducing to Z/p^k, where k≥n/(2M). Constants are uniform across all good p. The trivial and standard cases need not be disjoint when F specializes to identity, though the basis test prevents the entire F from doing so here.

## C. Fixed bad prime finite lift-depth exclusion

For any specified p (including exceptional primes dividing A), choose h∈H with v_p(tr h)<0, available from p-adic density. Add h to F and to the trace tests W; the same certificate argument applies (trace of h is among the trace discrepancies, regardless of Gram test). The discrepancy t_h=d_h tr(s(h))−a_h is a unit in Z/p^n, since p|d_h and p∤a_h. The identities now imply for every e on F,

    A · e^M=0 in Z/p^n,
    v_p(e)≥max(0,ceil((n−v_p(A))/M)).

In particular if n>v_p(A) then s|F is trivial modulo p. Thus for any finite core and a fixed prime one can find a finite stage K and a finite integer depth bound N=v_p(A), such that **no homomorphism K→SL₂(Z/p^n) nontrivial modulo p on the core can exist for n>N**. The identical argument works over any unramified coefficient valuation ring mod p^n. Over a ramified coefficient ring mod uniformizer power n, replace v_p(A) by the normalized uniformizer valuation of A, so the obstruction scales with ramification.

This strengthens merely excluding a compatible characteristic-zero integral lifting: the lifting depth of every exotic residual representation detecting the core is uniformly bounded even for incompatible finite lifts at that stage. It supplies a concrete research target. If one could show that for a fixed core in every finitely generated unipotent-free overgroup there are integral congruence representations detecting that core with arbitrarily large lift depth at some fixed prime, this would contradict the bound. No such liftability statement is known or proved here. Strong approximation at primes outside the denominator set does not establish it, and elementary finite quotient representations can fail to lift already modulo p².

The endpoint remains the existence of a nonidentity unipotent or another exact quotient witness; these finite identities do not produce one.