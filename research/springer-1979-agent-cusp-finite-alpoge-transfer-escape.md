# Effective arithmetic estimates and a fixed p-discrete power-transport escape model

Status: no proof of cusp existence or counterexample to the commensurator lemma. The construction below shows a precise weakness of reducing commensuration to the transport of powers of just one fixed element. The ambient denominator set, the subgroup, and the transported element can all be held fixed.

## 1. Statements audited

The formal statements in [Sernau, Statements.lean](https://github.com/lsernau/abc-lean/blob/main/Statements.lean) and the [Sutherland edition's further statements](https://github.com/AndrewVSutherland/alpoge-anon-claude#further-theorems-in-the-source), not merely theorem titles, give the following:

* `abc_many_terms` (lines 194–205): a primitive nondegenerate zero sum of n+1 integers has each term's absolute value at most C times the radical of their product to exponent binomial(n,2)+epsilon. `abc_many_terms_explicit` has an explicit error. The terms of a determinant or transport identity are not automatically S-units: S-integrality restricts denominators, not primes in numerators.
* `ridout_effective` (lines 851–866): given a real root alpha of an irreducible integer polynomial of degree d≥2, coefficient sum L, t≥0, and a finite prime set S, a threshold log y≥C(d,t)(1+log L+sum_{p in S}log p) implies that every nonzero rational u with denominator ≤y satisfies |alpha-u| times the product of p-adic norms of numerator and denominator for p in S > y^{−2−1/(t+1)}. This stated theorem is NOT approximation to a p-adic algebraic number or a rational alpha.
* `schmidt_subspace_effective` (lines 924–954): for fixed number field, coefficient forms of absolute height ≤eta, and finite place set, the product of the normalized independent linear forms must be at most H^{−n−1/(t+1)}, and log H/d must meet its explicit threshold; the conclusion is a hyperplane through x of height ≤4^n(n+1)^2(1+eta). This neither bounds all rational conjugator heights nor makes that stringent approximation hypothesis automatic.
* [FourTermMixedExponents](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/main/further/statements/FourTermMixedExponents.lean): a four-term nondegenerate zero sum of terms c_i x_i^{k_i} with integer primitive bases and all k_i≥7 has each absolute term at most (3|product c_i|)^{ack(13,29)}. Arbitrary numerator factors have to enter coefficients, so no uniform bound follows.
* [SevenFullHeights](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/main/further/statements/SevenFullHeights.lean): the nondegenerate zero sum of four terms must satisfy `IsSevenFullOutside S`: after scaling by a term of minimal local order, every valuation difference is zero or ≥7 at every place outside S. The conclusion is a specific three-octic exceptional locus or the stated explicit height bound. Denominator support alone is weaker.
* [ExplicitAbcConsequences](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/main/further/statements/ExplicitAbcConsequences.lean), `NatAbsCondition_3`: for a≥2, integer b≠0 and n beyond the explicit N(a,|b|), n≤8 P⁺(|a^n+b|), where P⁺ denotes largest prime factor. This supplies a concrete estimate in the model below, but on a numerator, not a forbidden denominator.

No claim is made here that every one of the hundreds of ancillary arithmetic results could never be involved in a new proof.

## 2. A fixed p-discrete Zariski-dense example

Let p be any prime and q an odd prime distinct from p. Write D(t)=diag(t,t⁻¹), U(r)=[[1,r],[0,1]], L(r)=[[1,0],[r,1]], and fix a=D(p).

**Proposition.** There is a fixed subgroup Λ≤SL₂(Z[1/p]), free of infinite rank and discrete in SL₂(Q_p), and a sequence g_j→I in SL₂(Z[1/q]) such that for every j a positive power of a is transported back into Λ by g_j. Any positive exponent m with g_j a^m g_j⁻¹∈Λ is at least an explicit exponential in the q-denominator depth of g_j.

Choose f>0 with q^f≡1 mod p (mod 4 if p=2); let c=v_p(q^f−1), and k_j=f p^j. The elementary lifting-the-exponent identity gives v_p(q^{k_j}−1)=j+c. Start at j large enough that 4j>j+c. Put

    r_j=p^{2j}/q^{k_j},    g_j=U(r_j)L(r_j) = [[1+r_j²,r_j],[r_j,1]].

Then g_j→I at p. The fixed points of g_j a g_j⁻¹ in the affine projective coordinate z=x/y are r_j and (1+r_j²)/r_j. Since a acts by z↦p²z, their respective translates by a^(−j) and a^j are

    u_j=q^(−k_j),      w_j=q^{k_j}+p^{4j}q^(−k_j).

Both are p-adic units satisfying v_p(u_j−1)=v_p(w_j−1)=j+c. They are distinct: equality would give 1=q^{2k_j}+p^{4j}. Therefore one can choose two small disjoint p-adic clopen balls around u_j,w_j inside the annulus v_p(z−1)=j+c. For distinct j these annuli are disjoint. All translates by the powers of a of all these normalized balls are also pairwise disjoint (different powers have distinct even valuation). Translate the balls around u_j and w_j by a^j and a^(−j), respectively, to produce balls B_j^+,B_j^- about the actual fixed points.

For any positive integer m,
    
    g_j a^m g_j⁻¹
      = p^(−m)I +(p^m−p^(−m)) [[1+r_j²,−r_j(1+r_j²)],[r_j,−r_j²]].

For shortness write k=k_j. The maximum q-denominator depth of the displayed coefficient matrix is exactly 3k, attained by its upper-right entry. Thus

    g_j a^m g_j⁻¹∈SL₂(Z[1/p])  iff  q^{3k} divides p^{2m}−1.

Choose m_j arbitrarily large subject to this divisibility (take multiples of the order of p² modulo q^{3k_j}). By taking it sufficiently large, y_j=g_j a^{m_j} g_j⁻¹ maps the complement of B_j^- into B_j^+, and y_j⁻¹ maps the complement of B_j^+ into B_j^-: this follows from uniform convergence of the powers of the diagonal projective map away from its repelling fixed point, transported by g_j. Both also hold for all positive powers of y_j and y_j⁻¹, since B_j^± are disjoint.

Set Λ=<a,y_j : all j>. It is a subgroup of SL₂(Z[1/p]). The preceding disjoint-ball argument proves freeness and discreteness at once. Let z0=p, of odd p-adic valuation. Every reduced word involving at least one y_j, written in nonzero power blocks, sends z0 into an a-translate of one of the B_j^±. Indeed, a-powers leave the odd-valuation set invariant; a y_j-power sends the complement of its repelling ball into its attracting ball. Any subsequent different y_i-power sees a disjoint repelling ball; any nonzero intervening a-power moves the preceding ball to a translate disjoint from all original balls. Adjacent powers of the same generator have been combined. Induction proves the claim. The resulting point has even valuation and hence differs from z0. Nonzero powers of a likewise move z0. This proves freeness on the displayed countable generating set. In fact all these images of z0 have chordal distance at least p⁻¹ from z0: a point of even valuation is at least this far, as is p^{2l+1} for l≠0. By continuity of the projective action the identity is isolated in Λ. The free nonabelian group is Zariski dense (proper algebraic subgroups of SL₂ are virtually solvable). This proves the claimed properties.

Finally let f'=ord_q(p²), c'=v_q(p^{2f'}−1). For 3k_j>c', the same lifting-the-exponent identity (q odd) gives the necessary bound

    m≥f' q^{3k_j−c'}

for every m>0 with g_j a^m g_j⁻¹∈Λ. This is exponential in the denominator depth k_j=f p^j, although the p-adic proximity depth of g_j is just 2j. ∎

## 3. Concrete consequences and limits

For sufficiently large m, the precise largest-prime-factor consequence in section 1 implies

    P⁺(p^{2m}−1)≥m/4≥f' q^{3k_j−c'}/4.

In the off-diagonal entry of the transported matrix this prime is in the numerator, not the denominator, since for large j it differs from p,q. Its size entails no contradiction. The effective subspace condition also does not hold automatically for the rational approximation r_j: use the primitive vector x=(q^{k_j},p^{2j}) with coordinate forms at the real place and p,q. The product of normalized absolute values is exactly H(x)^−2 by the product formula, not ≤H(x)^−2−epsilon. Clearing the determinant of g_j gives a primitive three-term sum with positive terms q^{2k_j} and p^{4j}, whose sum has unrestricted numerator primes; the abc radical is not bounded by pq.

**Crucial limit:** this model does not assert that g_j commensurates Λ. It shows that the existence, for arbitrarily close rational g_j, of a power of a single fixed a transported into a fixed discrete Λ with a fixed denominator set is compatible with explosive power escape. Full commensuration of finite-index subgroups is strictly stronger, and an argument using it remains necessary. The theorem statements checked above do not provide such an argument.
