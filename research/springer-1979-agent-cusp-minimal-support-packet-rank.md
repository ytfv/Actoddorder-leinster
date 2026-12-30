# Minimal arithmetic support and the exact centralizer-packet rank obstruction

**Status:** a small strengthening of the known centralizer-packet criterion, not a proof of Springer 19.79. It explains a concrete additional obstruction to upgrading packet finiteness in a genuinely multi-prime stage. No example of an actual proposed H is constructed.

Use the notation G=SL₂(Q), Γ_S=SL₂(Z[1/S]), A=H∩Γ_S. Assume the root's hypotheses on H and assume H has no nonidentity unipotents. Suppose H∩SL₂(Z) is finite. Choose S inclusion-minimal with A infinite; such an S exists by clearing denominators of a finite Zariski-dense core. By commensuration, A is Zariski dense (connected Zariski closure is normalized by H). The complementary-prime factorization gives G=HΓ_S=Γ_SH.

## 1. Minimal arithmetic support gives simultaneous single-place discreteness

For each q∈S,

    A∩SL₂(Z_q)=H∩Γ_{S\{q}}

is finite by minimality. Since SL₂(Z_q) is open, A is discrete in SL₂(Q_q): remove the finitely many nonidentity points of the displayed intersection by a smaller identity neighborhood.

More strongly, **every** infinite-order a∈A has v_q(tr a)<0 for every q∈S. Indeed, if a had integral trace at q then its cyclic subgroup would be q-adically bounded, by Cayley–Hamilton (or both local eigenvalues having unit absolute value). Its compact closure then has finite image in the coset space of the open subgroup SL₂(Z_q), so there is a positive n with a^n∈SL₂(Z_q). This infinite-order element belongs to H∩Γ_{S\{q}}, contrary to minimality. In particular S is exactly the set of trace denominator primes of every infinite-order a of A, and the quadratic discriminant of a splits in Q_q at each q∈S (scale its quadratic polynomial by the nonintegral trace and apply Hensel to y²−y+t⁻²).

## 2. Rank formula from an exact, single packet

Fix any infinite-order a∈A. It is regular semisimple, since the nonidentity trace-2 case and the noncentral trace-minus-2 case are excluded by NIU. Put T=C_G(a), W=T∩H, C=T∩Γ_S. The exact double-coset correspondence in [springer-1979-nonsplit-torus.md](springer-1979-nonsplit-torus.md), §7 gives

    (T/WC)  ↔  {A-conjugacy classes in (Γ_S⋅a)∩(H⋅a)},

where the dots are conjugacy orbits, not products. For clarity, one can see the exact orbit geometry on G/H≅Γ_S/A. The centralizer T acts on the fixed set of a, and its orbit of H has stabilizer W. The C-orbits within that particular orbit correspond precisely to the indicated A-conjugacy classes: if δH=tH with δ∈Γ_S,t∈T, then δ⁻¹aδ∈A and is H-conjugate to a, and changing δ by A gives A-conjugacy; conversely equality up to A-conjugacy gives the C-orbit relation. Since T is abelian, the double cosets are T/WC.

Assume this packet has finite cardinality. Then T/W is a finitely generated abelian group, since the image of C is finite index and C is finitely generated. It has **exact** rank

    rank(T/W) = rank(C) − 1.

Indeed C∩W=C_A(a) is virtually cyclic: at any q∈S the local centralizer of the q-hyperbolic a is the split torus Q_q^×, whose valuation map has compact kernel. The subgroup C_A(a) is discrete there, so its intersection with the compact kernel is finite; its valuation image is a subgroup of Z containing a nonzero integer (from a itself). Therefore its rank is one, and the image of C in T/W has rank rank(C)−1.

The rank of C is:
* |S| for rational split T;
* |S|+ε for nonsplit T, where ε=1 for the real quadratic eigenfield and ε=0 for the imaginary quadratic eigenfield.

For the split case use a fixed rational eigenbasis: the torus integral outside S is commensurable with the S-unit group of Q, since only finitely many primes have lattice constraints beyond eigenvalue integrality, and these impose finite-index compact-unit congruences. For the quadratic case use the norm-one group of localized order units; changing the order to the maximal order changes the arithmetic unit group only by finite index. All q∈S split in the quadratic field by §1, so ordinary S-unit rank is ε+2|S|, and the norm image in Q's S-unit group has rank |S| (the rational q itself has norm q²). This proves the claimed norm-one rank.

Consequently finite packet multiplicity in a minimal-support stage forces

    rank(T/W) = |S|−1       (split),
    rank(T/W) = |S|+ε−1     (nonsplit).

In rank zero, W has finite index in T and the previously established split or nonsplit finite-index torus criterion forces H=G, contrary to NIU. Thus every such packet is infinite when |S|=1 and a is rationally split or has imaginary quadratic eigenfield. In higher rank the rank formula does NOT force finiteness of T/W.

## 3. An explicit finite-corank model for the remaining torus-only obstruction

There is a simple arithmetic model showing why “finite packet multiplicity” plus the lattice rank calculation does not alone imply finite-index torus intersection in the multi-prime case. This is a model only inside the rational split torus, not an actual H, nor an example of a discrete group with dense commensurator.

Identify T with Q^× and define the surjective additive homomorphism

    Ω(x)=Σ_p v_p(x),    W₀=ker Ω.

Take any distinct primes p,q and S={p,q}. The S-unit group C₀=±p^Z q^Z has Ω(C₀)=Z, hence T=W₀ C₀ and T/W₀C₀ is a singleton. Yet T/W₀≅Z, and W₀∩C₀=±(p/q)^Z is virtually cyclic, discrete at p, q and the real place. These are precisely the rank data of §2 (in this case rank(C₀)−1=1). For every finite F of primes, the subgroup of rational torus elements with unit eigenvalues at every place in F still maps onto Z under Ω, since a prime outside F has Ω=1. Thus W₀ does not have finite index even in any such cofinite-prime unit subgroup.

In fact W₀ is jointly dense at any finite set of local split-torus factors, including a real factor if desired. To see the finite-prime density, choose a rational x approximating the target nonzero local coordinates. Choose a fresh prime r congruent to 1 modulo a sufficiently large product of powers of these primes (Dirichlet's theorem). Replacing x by x r^(−Ω(x)) gives Ω=0 and does not change the required local neighborhood, because r lies in the prescribed principal-unit groups and all its integer powers remain there. For a simultaneous real neighborhood, use four distinct additional fresh primes congruent to 1 modulo the same modulus. The ratios r₁/r₂ and r₃/r₄ lie in W₀, preserve those local neighborhoods under all integer powers, and their real logarithms have irrational ratio by unique prime factorization. Their multiplicative subgroup is dense in positive real numbers. A sign, if needed, can be built into the initial rational approximation (−1 has Ω=0). This gives the joint finite-coordinate density.

This model satisfies the centralizer rank and local torus conditions while failing the requisite finite-index conclusion. It is not a counterexample to any cusp existence lemma, because it supplies only an abelian torus subgroup. In particular it says nothing about whether adjoining a conjugate torus to W₀ in SL₂(Q) forces a unipotent.

## Remaining gap

One could try to upgrade the arithmetic theorem from finite-index torus intersections to finitely generated torus quotients T/(T∩H). The model above shows such an upgrade cannot just replace finite rank by finite index or cofinite-prime finite index. It must use actual noncommutative products involving at least two H-conjugate tori, or the full representation uniqueness. Even this stronger theorem would still require proving finite packet multiplicity somewhere. Neither bridge is obtained here.
