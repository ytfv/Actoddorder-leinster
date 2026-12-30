# Finite-stage exclusion of representations into division algebras

Partial result for Springer 19.79. This does not assume that the irreducible decomposition of an arbitrary representation splits.

Let H ≤ SL₂(Q) be the rational image satisfying Springer's hypothesis. Its irreducible complex representations are Sym^j of the inclusion, j≥0, by Zariski density and uniqueness.

**Proposition.** For every integer N≥1 and finite subset F⊂H, there exists a finitely generated K⊂H containing F with the following property. For every characteristic-zero field k and every finite-dimensional central division algebra D over k of degree d≤N, every homomorphism s:K→D× is trivial on F.

The field, division algebra and its ramified places are unrestricted. This is stronger than excluding bounded-dimensional unitary representations. The unresolved bridge is whether a unipotent-free H must have finite-stage representations of this kind in uniformly bounded degree surviving a fixed element.

## Proof

Choose h∈H with rational trace t>2 by real density. Enlarge F to contain h and four elements b₁=I,b₂,b₃,b₄∈H forming a Q-basis of M₂(Q). Such a basis exists by density. Write the multiplication table b_i b_j=Σ_l c_ijl b_l with rational coefficients.

Fix d≤N. For each multiset τ of nonnegative integers j satisfying Σ(j+1)=d, let P_τ be the characteristic polynomial at h of the direct sum of Sym^j, with j ranging over τ. Every d-dimensional complex representation of H has one of these polynomials, by a composition series.

Write λ>1 for the larger eigenvalue of h. The eigenvalues in Sym^j(h) are λ^j,λ^(j−2),…,λ^(−j); they are distinct for fixed j, and λ^r are distinct for distinct integers r. The multiplicity distribution of exponents uniquely determines τ, by successively subtracting the character of the largest remaining exponent. Thus the P_τ are distinct.

For r>0 the quadratic

    q_r(X) = X² − (λ^r+λ^(−r))X + 1

belongs to Q[X], and different r give coprime polynomials. They are also coprime to X−1. If λ^r is rational the quadratic can split further, which only strengthens the argument.

Every P_τ is a product of factors q_r and X−1. If τ includes any j≥2, it contains at least two distinct coprime nonconstant factors (j and j−2 exponents; the latter is 0 for j=2). If τ contains both 0 and 1, it likewise has distinct coprime factors. Hence P_τ can be a power of a single irreducible polynomial over any extension of Q only in the two cases:

* τ consists only of trivial factors (j=0);
* τ consists only of standard factors (j=1), so d is even.

In the first case, any representation of H with that polynomial has all composition factors trivial. Every s(f)−I is then nilpotent of index at most d. In the second case, every factor is the natural two-dimensional representation; hence for all i,j the matrix

    E_ij = s(b_i)s(b_j) − Σ_l c_ijl s(b_l)

acts as zero on every composition factor, and is nilpotent of index at most d. This uses only a composition series, not complete reducibility: in a basis adapted to a series, the indicated operators are strictly block upper triangular.

## Finite polynomial certificates

Use d×d variables X_g for g∈H, with relations X_1=I and X_gX_l=X_gl. Invertibility follows by using inverse indices. These are countably many equations over Q.

1. The requirement that the characteristic polynomial of X_h differ from every P_τ is a finite disjunction of polynomial inequations. For each disjunct encode the inequations by adjoining a variable times their product equal to 1. No such system has a complex solution.
2. For each possible pure-trivial type, impose that characteristic polynomial and the nonvanishing of any entry of (X_f−I)^d, f∈F. Again there is no solution.
3. For the pure-standard type (when d is even), impose that characteristic polynomial and the nonvanishing of any entry of E_ij^d. Again there is no solution.

There are finitely many systems for each d. Each inconsistent countable polynomial system has a finite inconsistent subsystem certified over Q by a polynomial identity 1 in its ideal: otherwise a maximal-ideal quotient is a countable characteristic-zero field embeddable in C. Collect all the group indices involved in these certificates for d≤N, add F, and let K be their generated subgroup. All certificates remain valid over every characteristic-zero field extension.

## Specialization to a division algebra

Given s:K→D×, extend scalars to an algebraic closure of k, over which D becomes M_d. The resulting d-dimensional representation satisfies the finite certificates. The reduced characteristic polynomial of s(h) is therefore one of the P_τ.

For an element x of a central division algebra, k[x] is a field, so its minimal polynomial is irreducible. Its reduced characteristic polynomial is a power of that irreducible polynomial. (Over an algebraic closure all embeddings of k[x] occur with equal multiplicity.) Hence only the two pure types above are possible.

If the type is pure-trivial, the certificates force (s(f)−1)^d=0 in D for each f∈F. Division algebras have no nonzero nilpotents; thus s(f)=1.

If the type is pure-standard, the certificates force E_ij^d=0 in D, hence the multiplication table of the b_i holds exactly for their images. The k-linear map M₂(k)→D sending b_i to s(b_i) is then a unital algebra homomorphism. It is injective by simplicity of M₂(k). But M₂(k) has nontrivial idempotents, which cannot embed in a division algebra. Contradiction. This leaves the pure-trivial case and proves the proposition. ∎

## Consequence and missing bridge

No cofinal exhaustion of H by finitely generated subgroups admitting faithful embeddings into multiplicative groups of characteristic-zero central division algebras of uniformly bounded degree can exist. More generally, any such representation of sufficiently large stages kills each prescribed finite set, even if the field and division algebra change with the stage.

This excludes, in particular, any exhaustion by groups admitting faithful quaternion division realizations. It does not establish that arbitrary unipotent-free rational matrix groups have such realizations. Free and certain geometric groups permit them, but a general theorem is needed; one cannot simply identify absence of unipotents in a subgroup with nonsplitting of the ambient quaternion algebra.
