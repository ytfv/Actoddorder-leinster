# Finite Euler covers of free-vertex amalgams: detection criterion and an arithmetic countermodel

Status: partial. This addresses whether the graph-of-groups/proper-action structure alone forces finite-dimensional detection of a finite central cover. It complements the projective lifting and Euler parity note (research/springer-1979-agent-euler-K2-central-covers.md), without repeating those results.

For hypothetical perfect H, the earlier projective-lifting result says every finite-dimensional irreducible of a perfect central extension of H factors through H; and perfectness/no finite quotients of H also precludes nontrivial finite quotients of such a perfect cover. Therefore a finite-dimensional or finite-quotient detection argument must exploit additional structure to contradict existence of that cover. Finite-stage residual finiteness by itself does not give a uniform dimension bound.

## 1. Exact positive detection criterion for a free-vertex amalgam

Let K=A *_E B with A,B free (possibly infinite rank) and let a finite central extension by C=μ_n be given. Its restrictions to A and B split (free groups have cohomological dimension one). Choosing sections, the two restrictions on E differ by a homomorphism

    φ:E→C.

The whole cover is the amalgam of A×C and B×C over E×C, with one edge embedding twisted by φ. This follows directly from the amalgam presentation or the action on its Bass–Serre tree (center acts trivially).

Suppose finite quotient maps A→F_A and B→F_B satisfy

    ker(A→F_A)∩E = ker(B→F_B)∩E = N  ≤ ker φ.

Then the cover maps onto the finite-vertex amalgam

    (F_A×C) *_{(E/N)×C} (F_B×C),

with the same now well-defined edge twist. Its center C injects by normal form. This amalgam is virtually free and residually finite, so C is detected by finite quotients. Explicitly act with each finite vertex group freely on a common finite set of size divisible by both vertex group orders (copies of regular actions). The two restrictions to the common edge group are conjugate free actions, so adjust by a permutation and glue to a symmetric group. This map is injective on each vertex group and on C, with permutation-representation degree bounded in terms of |F_A|, |F_B|, n.

For an actual p-saturated nonabelian edge whose complementary compact closures of A and B agree and contain dense E, the criterion would follow if φ factored through a common finite complementary congruence quotient (same kernels on E by construction). Thus noncongruence behavior of the twist is a precise obstruction, not removed by edge index p+1.

A positive special case is a single infinite cyclic edge E=<c>: choose an integer m≥2 divisible by the order of φ(c); free groups are potent, so both embeddings of c can be made to have order exactly m in finite quotients of their vertices. One justification of potency for this use is the one-relator torsion theorem and residual finiteness of one-relator torsion groups (the quotient by c^m has c of order m, with the primitive root convention if c is a proper power, and a finite quotient separates its proper powers). The two kernels on E are mZ and satisfy the criterion. This does not provide uniform orders of the vertex quotients, nor does it apply to the actual finite-index nonabelian edge.

For any residually finite base K and finite central cover, center separability is equivalent to virtual splitting. If a finite quotient is injective on the finite center, its kernel projects isomorphically to a finite-index subgroup of K, giving a section. Conversely if a restriction to finite-index subgroup splits, its section has finite index in the whole cover and avoids nonidentity central elements; take its core. For prime-order center, detection of one nonidentity element is equivalent to full center separation. This also shows why proving residual finiteness separately at each fg stage does not alone yield a bounded-degree representation of the whole cover.

## 2. Explicit non-residually-finite Euler cover of an arithmetic free-vertex amalgam

Here is a counterexample to a general claim that rational SL₂ embeddings, p-tree saturated finite-index amalgams, even torsion-free free vertex stabilizers and proper product actions, force finite central covers to be linear or residually finite. The base contains unipotents, so the example is **not NIU**, and is not a Springer counterexample.

Fix any prime p≥5 and Γ=SL₂(Z[1/p]). Let Ê be the inverse image of Γ in the universal covering group of SL₂(R), and write z for the central positive winding generator. Define

    Γ̃_p = Ê / <z^p>,

a central extension by Z/p with class e mod p, where e is the real integral Euler class. We prove that EVERY finite-dimensional complex representation of Γ̃_p kills its central Z/p.

### (a) Nonzero extension class by explicit amalgam twist

Serre's tree decomposition gives

    Γ = A *_E B,
    A=SL₂(Z),  B=DAD⁻¹,  D=diag(1,p),
    E=Γ₀(p).

The indices of E in both vertices are p+1. Although D has determinant p, conjugation is the same as by D/√p∈SL₂(R), hence lifts to an inner automorphism of the real covering group preserving z.

Let

    S=[[0,-1],[1,0]],     T=[[1,1],[0,1]].

Lift S by the positive π/2 rotation, and T by the continuous unipotent path from the identity. Their lifts s,t satisfy

    s⁴ = z,      (s t)³ = s².

For the second relation, track the lift of the oriented-vector angle starting at e₁: ST sends e₁ to e₂, then to (-1,1), then to (-1,0), with lifted angles 0, π/2, 3π/4, π. Along the chosen T path (upper shear) and S rotation these angles are the continuous lifts; hence (st)³ and s², both lying over −I, agree on the lifted angle and are equal. In the abelianization of the lifted group over A the relations imply

    4[s]=[z],   [s]+3[t]=0,   12[t]=−[z].

The restriction of the finite Euler class to A vanishes in H²(A,F_p): A acts on its Bass–Serre tree with finite stabilizers of orders dividing 4 or 6, prime to p, so cohomological dimension over F_p is at most one. Thus there is a homomorphism λ_A from the lifted A to F_p with λ_A(z)=1, and necessarily λ_A(t)=−1/12. This holds for any such homomorphism by the displayed relations; similarly for the lift over B.

But T∈E, and D⁻¹TD=T^p. Conjugation by a lift of D/√p sends the canonical unipotent lift t to the canonical lift t^p under inverse conjugation (the one-parameter paths match). Hence any λ_B on the lifted B sending z to 1 satisfies λ_B(t)=p(−1/12)=0 in F_p. The two values on the common lifted T disagree. A globally split central extension would supply a homomorphism from Γ̃_p to F_p restricting to identity on the center, equivalently such a homomorphism from Ê, impossible. Therefore e mod p is nonzero.

### (b) No finite quotient can detect the center

Suppose a finite quotient of Γ̃_p is nontrivial on its central Z/p. Since p is prime, its kernel N has trivial intersection with the center. Then Γ̃_p is the pullback of the finite central extension Γ̃_p/N of Γ/π(N): to see this, map into the fiber product over Γ/π(N); injectivity follows from N∩center=1, and for surjectivity adjust any lift by a central element to match the specified finite image. Hence e mod p would be inflated from a class on a finite quotient of Γ.

By Serre's congruence subgroup theorem for SL₂(Z[1/p]), every finite quotient of Γ factors through SL₂(Z/m) for some m prime to p (the profinite completion is precisely ∏_{ℓ≠p}SL₂(Z_ℓ)). See the explicit statement in A. Lubotzky, *Finiteness properties and profinite completions*, §3, https://www.ma.huji.ac.il/~alexlub/PAPERS/Finiteness%20Properties%20and%20Profinite%20Completions.pdf. Reduction is surjective already on SL₂(Z).

However

    H²(SL₂(Z/m),F_p)=0   whenever (m,p)=1.

Indeed use CRT to split the finite group into SL₂(Z/ℓ^r) factors. The kernel of reduction to SL₂(F_ℓ) is a finite ℓ-group, whose positive cohomology over F_p vanishes by averaging. For ℓ=2,3 the remaining group order is prime to p. For prime ℓ≥5, SL₂(F_ℓ) is the universal central extension of PSL₂(F_ℓ) (classical Schur multiplier theorem; small exceptions q=4,9 are not prime fields here), hence superperfect. Its H¹ and H² with trivial F_p coefficients vanish by the usual universal coefficient sequence. The finite-product cohomology formula (or Hochschild–Serre over the field) gives H²=0 for the CRT product since H¹ and H² vanish factorwise.

Thus any inflated class from a finite quotient of Γ becomes zero on SL₂(Z/m), hence also zero on Γ. This contradicts (a). No finite quotient detects the center.

### (c) No finite-dimensional detector, even with free vertex groups after finite index

Γ̃_p is finitely generated (base finitely generated and kernel finite). If it admits a finite-dimensional characteristic-zero representation nontrivial on its central Z/p, the image is a finitely generated linear group, residually finite by Malcev. Composing with a finite quotient of that image would detect the center, contradiction.

Take a principal congruence finite-index subgroup Γ' at an odd prime ℓ≠p, so Γ' is torsion-free (it embeds in the torsion-free principal pro-ℓ kernel). Its action on the p-tree has finite quotient graph, and all vertex stabilizers are finite-index torsion-free subgroups of conjugates of SL₂(Z), hence finitely generated free; edge stabilizers have finite index in the adjacent vertices. Its action on the real hyperbolic plane times p-tree is also proper.

The pullback Γ̃'_p of Γ̃_p still has no finite quotient detecting the center: any such kernel is finite index in the full Γ̃_p, and its core in Γ̃_p still avoids the same nontrivial central element (centrality makes this immediate). Since it is finitely generated, no finite-dimensional representation detects the center either.

Thus even a genuine finite graph-of-FREE-groups with finite-index edges, faithfully embedded in SL₂(Q), has a particular finite Euler central cover with invisible center in all finite-dimensional representations. This is a concrete non-residually-finite arithmetic countermodel using only classical Serre CSP, finite-group homology, and the explicit real lifts; no unverified extension of Deligne's theorem is invoked. Γ' contains unipotents (e.g. T^ℓ), so it does not disprove a new theorem using the NIU hypothesis essentially.

## 3. Consequences for the proposed approach

The countermodel shows the following proposed general inference is false: finite central extension of a residually finite rational graph group, with split lifts over its torsion-free free vertices and finite-index edge maps, must be residually finite or have a finite-dimensional representation detecting center. Split on vertices is not enough; the matching finite quotient condition on edges can fail permanently.

Moreover if each stage's cover happens to be residually finite, this only gives finite quotients/representations with possibly unbounded dimension. A perfect central cover of the full H has no finite quotients, so the earlier uniform bounded-degree virtually-solvable stage-killing lemma applies to it as well: for any fixed degree, eventually no such finite-image representation detects a fixed central generator. A successful global construction would need a bounded-degree non-virtually-solvable detector (e.g. projective irreducible deformation), not merely residual finiteness of each stage.

The remaining possible difference to exploit in actual NIU H is absence of unipotents. The arithmetic non-detection proof uses the special unipotent T in the common edge and the scaling relation by D; it does not show the same obstruction in an unipotent-free edge, nor does absence of T prove detection. No compatible finite-quotient system or projective bounded-degree family has been constructed for the actual nonabelian edges. Springer 19.79 remains unresolved.
