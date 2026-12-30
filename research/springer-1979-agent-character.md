# Character-variety approaches to Springer 19.79

Partial research, 30 December 2026. No proof or counterexample to 19.79 is claimed. Assume H is the rational image of the two-dimensional representation already constructed in the main reduction, dense in SL₂(R), perfect, and with Sym^j of the inclusion the unique irreducible of dimension j+1.

## 1. Finite-stage rigidity in all bounded degrees excludes discrete semisimple models

Choose h∈H with t=tr(h) rational and 0<t<1, possible by real density. Its eigenvalues λ,λ⁻¹ are distinct, on the complex unit circle, and not roots of unity: otherwise t would be a rational algebraic integer.

**Proposition.** For every finite F⊂H and integer d≥1 there exists a finitely generated K⊂H containing F,h such that every homomorphism s:K→GL_d(C) whose image is discrete and for which s(h) is diagonalizable satisfies s(f)=I for every f∈F.

For any representation of H in dimension d, its composition factors are the known symmetric powers. Therefore the characteristic polynomial at h belongs to the finite set

    P_m(X) = ∏_{j=0}^{d-1} ∏_{i=0}^{j}(X−λ^{j−2i})^{m_j},
    m_j≥0, ∑_{j=0}^{d-1}(j+1)m_j=d.

These polynomials have rational coefficients (they are products of characteristic polynomials of rational symmetric-power matrices). They all have roots on the unit circle. A polynomial in this family with all roots of unity must be (X−1)^d, because every j≥1 gives the root λ^j, not a root of unity.

For each possible choice of one coefficient discrepancy from each member of the finite family, append to the group relations a polynomial asserting that the product of discrepancies is nonzero, using an auxiliary inverse variable. There are finitely many choices; each system is inconsistent over C. The countable polynomial Nullstellensatz (proper ideal gives countable characteristic-zero residue field embedding into C) provides a finite certificate for each choice. Select a finitely generated subgroup containing their group indices. Every d-dimensional representation of the subgroup therefore has its characteristic polynomial at h in the same finite list.

If s(h) is diagonalizable with characteristic polynomial in this family, then its powers have compact closure. If the image is discrete, it follows that s(h) has finite order. The preceding observation implies its characteristic polynomial is (X−1)^d; diagonalizability now gives s(h)=I.

Finally, for a representation of H killing h, every composition factor must be trivial: every nontrivial Sym^j detects h. The representation has unitriangular image, which is solvable; perfectness forces the image to be trivial. A second finite polynomial test, adjoining s(h)=I and a nonzero matrix-entry discrepancy at each f∈F, proves that on a sufficiently large finitely generated subgroup s(h)=I implies s(f)=I for all f∈F. Combining the two certificates proves the proposition.

**Consequence.** A prospective counterexample cannot admit an exhaustion by groups admitting faithful discrete complex linear embeddings of one uniformly bounded degree, in which the distinguished elliptic h is sent to a diagonalizable matrix. In particular this excludes bounded-degree discrete complex models with every element diagonalizable. The diagonalizability condition cannot simply be dropped: an element with eigenvalues on the unit circle and nontrivial Jordan blocks can generate a discrete unbounded cyclic group.

The analogous polynomial certificates also show that for any fixed noncentral g∈H, F finite and d, sufficiently large finitely generated stages have no d-dimensional representation killing g but nontrivial on F, even in all but finitely many positive characteristics. Because Sym^j(g)=I would force g central for j>0, any representation of H killing g has only trivial composition factors. Clearing denominators in the finite certificates proves the modular assertion. This targets bounded-rank linear models of normal-closure quotients, but does not establish they exist.

## 2. Generic division quaternion criterion

For an absolutely irreducible pair A,B∈SL₂(L) over a characteristic-zero field extension L/F, assume x=tr(A), y=tr(B), z=tr(AB) lie in F. Write

    a = x²−4,    Δ = x²+y²+z²−xyz−4 = tr([A,B])−2.

If a≠0 and Δ≠0, the F-algebra spanned by I,A,B,AB is the quaternion algebra (a,Δ). Here (a,Δ) has generators u,v with u²=a, v²=Δ, uv=−vu.

To check this explicitly, let

    i = A−(x/2)I,
    j = B−(y/2)I−((2z−xy)/a)i.

The Cayley–Hamilton identities give i²=a/4, ij+ji=0, and

    j² = (y²−4)/4−(2z−xy)²/(4a) = −Δ/a.

Thus u=2i and v=2ij satisfy the claimed relations, and u,v span the same four-dimensional algebra. Since both parameters are nonzero, the symbol algebra is central simple of degree two and hence the unital homomorphism it defines is injective.

**Valuation criterion.** Suppose F carries a discrete valuation v with residue characteristic different from 2, such that a is a v-unit with nonsquare residue and v(Δ) is odd. Then (a,Δ) is division. Indeed F(√a) is quadratic, and one may complete F at v, where that extension is unramified quadratic. Norms from the extension have even valuation. Since Δ has odd valuation it is not a norm; the norm criterion for quaternion splitting gives a division quaternion over the completion, and consequently also over F.

Now let K be finitely generated and C a Q-defined irreducible component of its SL₂ character variety containing the character of its faithful rational inclusion. Work over F=Q(C). There is a representation over an algebraic closure of F realizing its generic irreducible character (on the irreducible locus, the usual trace quotient parametrizes conjugacy classes). Assume a pair A,B corresponding to elements of K has nonzero a and Δ at the generic point. The trace Gram matrix of I,A,B,AB is invertible by central simplicity. Since all generic word traces lie in F, pairing with these four elements shows that every generic representation matrix belongs to their F-span. Thus the generic representation lands in SL₁((a,Δ)). It is faithful and unipotent-free if the rational inclusion is: for every nonidentity w, the regular trace function tr(w)−2 is nonzero at the rational point and therefore nonzero at the generic point. This certifies the claimed membership for each w, without requiring a simultaneous generic complex specialization.

In particular, if the component has a discrete valuation with the preceding odd-valuation and nonsquare-residue conditions, the generic representation embeds K in a norm-one division quaternion group. This gives a competing degree-two character over a characteristic-zero extension even if there is no compact real representation.

## 3. Precise missing geometric assertion

Fix a finite Zariski-dense core F₀ of H. Finite-stage matrix rigidity already established elsewhere shows that for sufficiently large finitely generated K containing F₀ every complex representation into SL₂ is either trivial or agrees with the inclusion up to conjugation on F₀. The same finite certificates hold over every characteristic-zero field. No competing representation into SL₁(D) for a division quaternion D is possible nontrivially on F₀: split D over an algebraic closure, apply the certificates, and use the four core matrices spanning M₂ with their multiplication trace tests to identify D with a split quaternion algebra.

Therefore a route to 19.79 would be to prove that for every unipotent-free prospective counterexample and every sufficiently large stage K above the core there exists a component of the character variety with a quaternion class satisfying the valuation criterion in Section 2, nontrivially on the core. A simple reducibility divisor on an irreducible component, where Δ vanishes to odd order and x²−4 is a unit with nonsquare residue, would provide this. Nothing proved here establishes the existence of such a divisor, or even positive dimension of the restriction of the character component to the core. Unipotent-free inclusion only says the trace-two function of each nonidentity word is nonzero at the inclusion point; it does not imply variation of any trace parameter.

The related literature on unipotent-free matrix groups gives proper semisimple CAT(0) actions on products of symmetric spaces and buildings, not bounded-degree discrete complex models or division quaternion embeddings. See S. Douba, *Unipotents and Graph Manifold Groups*, Theorem 2.0.2 and Corollary 2.0.3, https://www.ihes.fr/~/douba/Thesis.pdf.
