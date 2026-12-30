# Integral-trace target: exact local commutator arithmetic and crossed-support obstruction

Status: new exact arithmetic obstruction to the direct integral-trace route, plus conditional positive criterion; no proof actual H has infinite-order integral trace. H is faithful rational NIU Springer candidate. Construct note 791bf4d4 establishes equivalence: infinite integral section Γ=H∩SL₂Z iff some infinite-order h has tr(h)∈Z (integral trace gives invariant lattice via Cayley–Hamilton, commensurable integral conjugates). Work here on the hard opposite branch Γ finite.

## 1. Hyperbolic versus nonsplit elliptic: exact trace obstruction

At odd prime p suppose a is hyperbolic, eigenvalues λ^±1 in Q_p with v_p(λ)=−k<0 (a nonintegral trace implies split distinct eigenvalues by Hensel). In eigenbasis write b=[[u,v],[w,z]]. Direct calculation gives
    tr([a,b])−2 = −(λ−λ⁻¹)² vw,
    4vw = Δ_b−(u−z)²,   Δ_b=(tr b)²−4.

If b is nonsplit elliptic at p (Δ_b nonsquare), then for every r∈Q_p,
    v_p(Δ_b−r²)≤v_p(Δ_b).
Indeed unequal valuations give minimum; if equal, Δ_b has even valuation and unit part nonsquare (odd p), so no leading cancellation with a square. Thus
    v_p(tr([a,b])−2) ≤ −2k+ v_p(Δ_b).
This is independent of conjugating b, and already shows that when Δ_b a nonsquare unit, the commutator can never have integral trace at p. More generally power b^n can increase Δ valuation only logarithmically in n (local LTE in its quadratic field), whereas hyperbolic a^m increases depth linearly in |m|. This invalidates choosing cross-congruence powers independently at disjoint support primes.

## 2. Explicit rational crossed-prime pair excluding every power commutator and every conjugator

Take a,b companion matrices in SL₂Q with traces
    x=29/9,    y=78/25.
Both real hyperbolic. a has p=3 depth 2 and is integral at other finite places; b has q=5 depth 2 and integral at other finite places.

At 5, x≡6 mod25 so x²−4 nonsquare unit (x≡1 mod5), and
    Δ_(a³)=Δ_a (x²−1)²,
giving valuation exactly 2. At 3, v₃(y)=1 and Δ_b nonsquare unit, with
    Δ_(b²)=Δ_b y²,
again valuation exactly2. Their nonsplit local eigenvalues lie in unramified quadratic extensions. Mod respective primes, eigenvalue square of a has order3, that of b order2. LTE:
    v_5 Δ_(a^m) ≤ 2+2v_5(m),
    v_3 Δ_(b^n) ≤ 2+2v_3(n)
for nonzero integers m,n (if not divisible by indicated residue order the valuation is zero; otherwise apply v(μ^k−1)=v(μ−1)+v_p(k) for μ∈1+pO, odd p). All nonzero powers remain nonsplit at these primes: conjugate eigenvalues could become equal only at root of unity, impossible due hyperbolicity at the other prime.

For ANY g∈SL₂Q, if tr([a^m,g b^n g⁻¹]) integral globally, section 1 at p=3 forces
    4|m| ≤ 2+2v_3(n),
and section 1 at p=5 with roles swapped (commutator inverse/conjugate same trace) forces
    4|n| ≤ 2+2v_5(m).
Since v_p(r)≤|r|−1, these imply 2|m|≤|n| and 2|n|≤|m|, contradiction.

Therefore no such power commutator has globally integral trace, even allowing arbitrary ambient rational conjugator. This pair can be made an exact rational NIU free Schottky pair: first rationally conjugate b to have real endpoints distinct from a's endpoints, then take sufficiently large positive powers for disjoint real ping-pong. All nonidentity cyclically reduced words hyperbolic (standard strict Schottky contraction), hence NIU. Their noncompact trace supports remain disjoint {3},{5}; the obstruction above survives all further powers and conjugation. This is an actual free subgroup model (not perfect), refuting the inference from disjoint noncompact supports to integral power commutator. No claim every other word of the free subgroup lacks integral trace.

## 3. Both elliptic local elements: additional parity obstruction

For two elliptic tree automorphisms a,b preserving vertex types, [a,b] elliptic iff Fix(a)∩Fix(b) nonempty. If shared vertex, obvious. If disjoint convex fixed subtrees, bridge endpoint x in Fix(a) and first edge toward Y=Fix(b) is moved by a (otherwise fixed subtree extends toward Y). Thus Y and aY are in distinct branches at x, disjoint. The commutator (aba⁻¹)b⁻¹ is product of elliptics with disjoint fixed sets, hence hyperbolic.

In SL₂(Q_p), elliptic b can be conjugated to make [a,b] elliptic by an SL₂ conjugator precisely when the fixed subtrees have some common vertex type (even/odd). If so align vertices using SL₂ transitivity on each type; otherwise disjoint for all conjugates. The obstruction occurs for two unramified nonsplit elliptics whose unique fixed vertices have opposite type. For odd p a nonsquare-unit discriminant gives this singleton fixed vertex (integral with irreducible reduction, so no adjacent edge fixed). Thus even traces integral at both elements do not automatically supply a locally integral commutator.

## 4. Positive arithmetic criterion in the ambient rational group, but not H

Suppose rational infinite-order semisimple a,b have disjoint noncompact trace supports S_a,S_b, and b is split over Q_p at every p∈S_a, and a split at every p∈S_b. Then some nontrivial ambient rational conjugated power commutator has globally integral trace.

At all finite primes outside the union of supports, a,b have bounded cyclic closures, so at the finitely many where matrices not already standard integral take powers making both principal-compact near I. This does not change noncompact supports or split property. At p∈S_a, both split and can conjugate b locally to a's torus (SL₂ conjugator exists by adjusting GL₂ determinant with split centralizer), and similarly at p∈S_b can conjugate b's split torus to a's. The commutator is identity at these exact local alignments, and trace-integrality open yields nonempty local conjugator opens. At other primes any standard-integral conjugator preserves integrality. Finite adelic strong approximation gives rational g in these opens and integral elsewhere. Make commutator nontrivial by varying g within integer principal-congruence elementary shears preserving all finite conditions; cannot have all such variations commute with noncentral a, since unipotent conjugation orbit of noncentral semisimple b cannot be contained in a torus. Thus choose nontrivial commutator. Integral trace may be torsion; to ensure infinite-order one can also vary shears so real trace arbitrarily large if a is real hyperbolic and choose a rational shear direction giving unbounded trace of commutator (polynomial in shear, nonconstant for generic direction). For a real elliptic semisimple of infinite order, conjugating b far from common fixed center similarly yields arbitrarily large trace via determinant formula over C or hyperbolic-plane displacement. In either case a,b noncentral, one can choose a nilpotent rational shear direction avoiding both eigenlines and obtain nonzero highest trace coefficient; indeed g(s)b g(s)⁻¹ has quadratic rank-one leading term −N b N, and in a eigenbasis both off-diagonal leading coefficients nonzero. Product of offdiagonals quartic, commutator trace unbounded.

This criterion identifies actual local compatibility but cannot put g in H. In finite-Γ branch H is discrete in finite adeles; local density at individual primes or any fixed proper subset does not imply simultaneous adelic access with all other coordinates integral. Even the crossed nonsplit obstruction of section 2 shows local compatibility is itself nonautomatic. No ambient conjugator substitution permitted for the target.

## 5. Symmetric-power trace and higher representation integrality

The full Springer irreps do not generate new individual trace-integrality possibilities by symmetric powers: χ_n(h)=P_n(tr h), P_n monic integral Chebyshev polynomial of degree n. For v_p(tr h)<0,
    v_p χ_n(h) = n v_p(tr h)
exactly, because leading monomial has strictly smallest valuation. Powers multiply noncompact depth by absolute exponent, so cannot remove any noncompact trace prime. At primes where tr h integral, all χ_n(h) integral. Thus every nontrivial simple has exactly same trace denominator support on each h.

For any finite-dimensional nontrivial H-representation W with a nontrivial simple composition factor, p-adic eigenvalues of W(h) include nonunit eigenvalues precisely at primes where natural trace nonintegral (triangular composition factors, weights ±n include nonzero exponents). Hence existence of global invariant lattice for h in W is equivalent to natural trace integrality. Direct-sum trace cancellation at a particular h is possible via multiplicities, but for h^r and sufficiently large r at a given noncompact prime, largest symmetric degree n with multiplicity m dominates, valuation n r v_p(tr h)+v_p(m). Consequently no higher character passes to uniform integral powers at that prime.

Trace-skein identities alone cannot force global integral word; the exact local valuation and parity obstructions above show why naive cancellations fail. Full uniqueness restricts traces but does not presently provide a simultaneous adelic conjugator or a mechanism choosing cross-split support elements with sufficient reachability.

**Remaining actual gap:** prove H contains one infinite-order globally integral trace, rather than construct ambient rational commutators or prove local integral possibilities. None of these exact lemmas yields it without further arithmetic from full Springer/no finite quotients.
