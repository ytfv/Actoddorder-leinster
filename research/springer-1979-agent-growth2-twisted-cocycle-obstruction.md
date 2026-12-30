# Nontrivial coefficient cocycles: direct extension and exact topology/kernel obstructions

2026-12-30. This complements rank's smooth-cohomology reduction and 235798b (ordinary invariant virtual characters). It does not re-derive the tree spectral sequence. It gives an independent direct H¹ extension check, two obstructions to repeating the trivial-coefficient Schlichting proof, and an exact abstract uniqueness countermodel for the desired vanishing.

Let H be the faithful Zariski-dense rational Springer candidate, A its commensurated Zariski-dense residual subgroup, with full complementary density in G^S and A dense in its compact open K^S. Let V=Sym^n(C²), n≥1, with the natural H-action via rational inclusion. Every finite-index subgroup of A is Zariski dense in SL₂, so has no nonzero V-invariant. The same arguments apply to an arbitrary finite-dimensional irreducible nontrivial rational algebraic SL₂-module.

## 1. Direct invariant virtual-cocycle extension, independent of complementary topology

Write cocycles with convention f(ab)=f(a)+a f(b). Let f be a cocycle on a finite-index A₀≤A, whose virtual cohomology class is fixed by H. Explicitly, for each h∈H there is a finite-index subgroup of A₀∩h⁻¹A₀h on which

f(h a h⁻¹)=h f(a)+(1−h a h⁻¹)v_h

for some v_h∈V (sign chosen to match cocycle conjugation). Such v_h is unique: the difference of two choices is fixed by a finite-index common overlap, hence zero. One may shrink the overlap as needed without changing v_h.

For g,h choose a finite-index common subgroup in A₀ on which the formulas for h, gh, and for g applied to h a h⁻¹ all hold. This exists by commensuration and finitely many intersections of finite-index subgroups. Substitute the formulas successively. It follows that (1−gh a (gh)⁻¹)(v_{gh}−v_g−g v_h)=0 throughout this finite-index subgroup. Again no invariants implies

v_{gh}=v_g+g v_h.

Thus F(h)=v_h is a cocycle on H. For h∈A₀, the elementary cocycle conjugation identity with f(h) as correcting vector forces v_h=f(h), so F extends the prescribed cocycle. Changing f by a coboundary changes F by that same coboundary, by uniqueness of the correcting vectors. Shrinking the domain likewise does not change F, using common finite-index overlaps.

Conversely an H-cocycle has invariant virtual class by its conjugation identity. If its virtual restriction is zero, subtract a coboundary so it vanishes on some finite-index A₀; the same formula then forces it to vanish on H by no invariants on overlaps. Therefore

**H¹(H,V) ≅ (lim_{A₀≤_fi A} H¹(A₀,V))^H.**

This requires neither complementary continuity nor no finite quotients, and verifies the H¹ edge of rank's more general smooth-cohomology computation directly. In contrast to trivial coefficients, there is no ambiguity in the correction vector and no central extension to split.

## 2. Genuine discontinuity obstruction: every nonzero cocycle is unbounded on every complementary identity neighborhood

Let f:A→V be any nonzero cocycle, not necessarily extending to H. The vector span of f(A) is A-invariant because

a·f(b)=f(ab)−f(a).

By irreducibility it is all V. Choose finitely many b₁,...,b_m∈A whose f(b_i) form a basis. For a∈A,

a·f(b_i)
 = f(ab_i)−f(a)
 = f(b_i)+b_i·f(b_i⁻¹ a b_i)−f(a).

Fix norms on V and its endomorphisms. The basis identity gives a constant C_f depending only on f and the selected basis with

**||ρ(a)|| ≤ C_f(1+||f(a)||+max_i||f(b_i⁻¹ a b_i)||).**

Take any normal principal congruence-open subgroup B of A in the complementary topology. All b_i-conjugates of a∈B stay B. B is finite-index and Zariski dense. Its real matrix image cannot be bounded: a bounded subgroup has compact closure in SL₂(R), conjugate to a subgroup of SO(2), contrary to Zariski density. The norm of the nontrivial symmetric power ρ(a) is unbounded with ||a||_∞ (for the Euclidean symmetric tensor norm, largest singular value of Sym^n(a) equals largest singular value of a raised to n). Hence the displayed inequality proves f(B) is unbounded. In fact for each a∈B, at least one of a and its finitely many fixed b_i-conjugates has cocycle norm ≥c_f||a||_∞^n−C'_f.

Every complementary identity neighborhood in A contains a normal congruence-open B. Thus **every nonzero cocycle is unbounded on every such neighborhood**. This even applies to nonzero coboundaries; only the zero representative can be locally bounded. For f defined on finite-index A₀, use its compact congruence closure and take B=A₀∩U for U a normal congruence-open of K; same proof.

An equivalent structural explanation is that if f were locally bounded and nonzero, the basis inequality would make ρ locally bounded on A's complementary topology; finite index of an identity congruence neighborhood would make ρ(A) bounded, contradiction. If f were continuous, the cocycle identity would similarly force continuity of ρ on the span of f(A), hence on all V.

Therefore an attempt to extend nontrivial twisted cocycles through a continuous Schlichting representation cannot succeed by merely improving compact averaging estimates: their very coefficient action is discontinuous in the complementary topology. This statement does not prove the cocycle classes vanish; nonzero discontinuous representatives are allowed.

## 3. Genuine kernel obstruction: an infinite commensurated origin stabilizer is impossible

Now let nonzero f:H→V be a cocycle (for example the extension in §1). Put B={a∈A:f(a)=0}; this is a subgroup, the stabilizer of zero for the associated affine action. Unlike the kernel of a character, it need not be normal in A or commensurated by H.

Suppose it is commensurated by H and infinite. The identity component of its Zariski closure is positive-dimensional and invariant under H-conjugation (finite-index intersections have the same Zariski identity component), hence normal in SL₂ by Zariski density. Simplicity forces B Zariski dense. Then for any h∈H and x∈B∩hBh⁻¹, write x=h b h⁻¹ with b∈B. The cocycle identity gives

0=f(x)=f(h)+h f(b)−x f(h)=(1−x)f(h).

This holds on a finite-index subgroup of B, which is Zariski dense. Hence f(h) is invariant under that subgroup and must be zero. This for every h contradicts f nonzero.

Thus:

**For any nonzero twisted cocycle on H, its zero stabilizer in A, if commensurated by H at all, is finite.**

A coset Schlichting completion relative to such a finite subgroup is discrete (its finite base stabilizer closure is finite open, so identity is open), not the nontrivial compact-kernel completion from the ordinary-character proof. The trivial-coefficient argument relied fundamentally on the character kernel being commensurated by virtual invariance. In twisted coefficients, virtual invariance only holds up to translation of the affine origin by f(h), and that distinction cannot be discarded.

## 4. Abstract unique-irrep/perfect/no-finite-quotient hypotheses do not imply twisted H¹ vanishing

For each n≥1 define the rational abstract group

G_n=V_Q ⋊ SL₂(Q), where V_Q=Sym^n(Q²) additively.

This is perfect and has no nontrivial finite quotient. The additive V_Q and the elementary root groups of SL₂(Q) are divisible abelian, so every map to a finite group kills them (a divisible finite abelian image is trivial), and they generate. Perfectness of the base follows by diagonal commutators generating both root groups; the additive span of differences (h−1)v is all V_Q by nontrivial irreducibility (it is a nonzero rational invariant subspace), so the semidirect product is also perfect.

Every finite-dimensional irreducible complex representation of G_n kills V_Q. Indeed the commuting image of V_Q decomposes the vector space into finitely many simultaneous generalized weight spaces for characters λ:V_Q→C^× (simultaneous triangularization). Normality means the base permutes this finite weight set. It has no finite quotient, so each weight is invariant under SL₂(Q). Consequently λ((h−1)v)=1 for every h,v, and the differences generate V_Q additively (their rational span equals additive span since rational scaling can be absorbed into v). Every weight is thus trivial. The commuting V_Q-image is unipotent, so has a nonzero common fixed vector by triangularization. The V_Q-fixed subspace is G_n-invariant by normality; irreducibility forces all V_Q to act trivially.

For completeness the base SL₂(Q) itself has exactly one finite-dimensional complex irreducible of each dimension. To verify algebraicity of **any** finite-dimensional complex representation ρ of the base, the commuting upper root images ρ(E(t)), t∈Q, have finitely many generalized weights. Conjugation by diag(2,1/2) permutes them, so a positive power fixes every weight. Each weight satisfies λ(2^(2k)t)=λ(t), hence λ((2^(2k)−1)t)=1 for all rational t, which makes λ trivial. Thus the root images are commuting unipotents. Their finite polynomial matrix logarithms are additive, so log ρ(E(t))=tX for fixed nilpotent X; likewise log ρ(F(t))=tY. On the open chart c≠0 of SL₂ the Gauss formula E((a−1)/c)F(c)E((d−1)/c) expresses ρ as a regular matrix function via exp of these nilpotents. On the other chart a+c≠0 pre-multiply by F(1), use the Gauss chart, and undo F(1). The charts cover SL₂; regular functions agree on the overlap since they agree on the Zariski-dense rational points there. The resulting regular map is a group homomorphism by equality on the dense rational pairs in SL₂×SL₂ and takes invertible values (inverse identity likewise extends). Thus ρ is the restriction of an algebraic SL₂(C) representation. The elementary highest-weight classification gives the unique irreducibles Sym^m(C²) of dimension m+1, all irreducible upon rational restriction by Zariski density.

Therefore G_n satisfies full irreducible uniqueness, not merely rigidity in degree two. Nevertheless for the natural V-module via projection to SL₂(Q),

c(v,h)=v∈V_C

is a cocycle and not a coboundary, since the additive normal subgroup acts trivially on coefficients but c there is nonzero. In particular H¹(G_n,V_C)≠0.

The model fails faithful rational two-dimensional inclusion: the additive subgroup is killed by its unique two-dimensional irreducible. It is not a Springer counterexample. It shows precisely why abstract irreducible uniqueness (even with perfectness and no finite quotients) cannot by itself complete a vanishing proof for the extended twisted cocycles. A proof for the actual faithful rational H would need additional use of that embedding.

## Status

Rank's smooth-cohomology reduction identifies the relevant invariant virtual H¹ space; §1 supplies an independent direct construction of the global class. §§2–3 prove that the kernel and continuity mechanisms available for trivial real characters are genuinely unavailable for nonzero nontrivial-module cocycles. §4 shows that full abstract irreducible uniqueness does not imply their vanishing in general.

No nonzero invariant virtual cocycle for the hypothetical faithful rational H is produced, and no theorem excludes one. This is a rigorous boundary for the extension route, not closure of the central NIU gap.
