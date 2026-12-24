import Mathlib
import Leinster.Basic
import Leinster.GoursatKernel

/-!
# Multiplicativity of the normal-subgroup order sum under Goursat splitting

If every normal subgroup of G×A is a product of its two axis kernels, then
the normal-subgroup order sum factors. This is the exact bridge needed for
the kernel-prime Frobenius correction route, where |G| and |A| may share
module primes even though their Goursat common quotients are trivial.
-/

namespace Leinster

/-- The finite type of normal subgroups of a finite group. -/
abbrev NormalSubgroups (G : Type*) [Group G] :=
  {N : Subgroup G // N.Normal}

/-- The normal-subgroup order sum, expressed over the normal-subgroup subtype. -/
noncomputable def normalSubgroupOrderSumSubtype
    (G : Type*) [Group G] [Fintype G] : ℕ := by
  classical
  exact ∑ N : NormalSubgroups G, Fintype.card N.1

/-- The existing indicator-sum definition equals the subtype sum. -/
theorem normalSubgroupOrderSum_eq_subtype
    (G : Type*) [Group G] [Fintype G] :
    normalSubgroupOrderSum G = normalSubgroupOrderSumSubtype G := by
  classical
  unfold normalSubgroupOrderSum normalSubgroupOrderSumSubtype normalSubgroupOrderTerm
  rw [Fintype.sum_subtype_add_sum_subtype
    (p := fun N : Subgroup G => N.Normal)
    (f := fun N => if N.Normal then Fintype.card N else 0)]
  simp

private theorem map_fst_normal
    {G A : Type*} [Group G] [Group A]
    (N : Subgroup (G × A)) (hN : N.Normal) :
    (Subgroup.map (MonoidHom.fst G A) N).Normal := by
  constructor
  intro x hx g
  rcases (Subgroup.mem_map).1 hx with ⟨z, hz, rfl⟩
  have hconj : (g, 1) * z * (g, 1)⁻¹ ∈ N :=
    hN.conj_mem z hz (g, 1)
  apply (Subgroup.mem_map).2
  refine ⟨(g, 1) * z * (g, 1)⁻¹, hconj, ?_⟩
  simp

private theorem map_snd_normal
    {G A : Type*} [Group G] [Group A]
    (N : Subgroup (G × A)) (hN : N.Normal) :
    (Subgroup.map (MonoidHom.snd G A) N).Normal := by
  constructor
  intro x hx a
  rcases (Subgroup.mem_map).1 hx with ⟨z, hz, rfl⟩
  have hconj : (1, a) * z * (1, a)⁻¹ ∈ N :=
    hN.conj_mem z hz (1, a)
  apply (Subgroup.mem_map).2
  refine ⟨(1, a) * z * (1, a)⁻¹, hconj, ?_⟩
  simp

private theorem prod_normal
    {G A : Type*} [Group G] [Group A]
    (H : Subgroup G) (hH : H.Normal)
    (K : Subgroup A) (hK : K.Normal) :
    (H.prod K).Normal := by
  constructor
  intro z hz g
  rcases z with ⟨x, a⟩
  rcases g with ⟨y, b⟩
  rcases (Subgroup.mem_prod).1 hz with ⟨hx, ha⟩
  apply (Subgroup.mem_prod).2
  constructor
  · exact hH.conj_mem x hx y
  · exact hK.conj_mem a ha b

private theorem map_fst_prod
    {G A : Type*} [Group G] [Group A]
    (H : Subgroup G) (K : Subgroup A) :
    Subgroup.map (MonoidHom.fst G A) (H.prod K) = H := by
  ext x
  constructor
  · intro hx
    rcases (Subgroup.mem_map).1 hx with ⟨z, hz, hzx⟩
    rcases z with ⟨g, a⟩
    have hz' := (Subgroup.mem_prod).1 hz
    have hgx : g = x := by simpa using hzx
    subst x
    exact hz'.1
  · intro hx
    apply (Subgroup.mem_map).2
    refine ⟨(x, 1), (Subgroup.mem_prod).2 ⟨hx, one_mem K⟩, rfl⟩

private theorem map_snd_prod
    {G A : Type*} [Group G] [Group A]
    (H : Subgroup G) (K : Subgroup A) :
    Subgroup.map (MonoidHom.snd G A) (H.prod K) = K := by
  ext x
  constructor
  · intro hx
    rcases (Subgroup.mem_map).1 hx with ⟨z, hz, hzx⟩
    rcases z with ⟨g, a⟩
    have hz' := (Subgroup.mem_prod).1 hz
    have hay : a = x := by simpa using hzx
    subst x
    exact hz'.2
  · intro hx
    apply (Subgroup.mem_map).2
    refine ⟨(1, x), (Subgroup.mem_prod).2 ⟨one_mem H, hx⟩, rfl⟩

private def prodSubtypeEquiv
    {G A : Type*} [Group G] [Group A]
    (H : Subgroup G) (K : Subgroup A) :
    H.prod K ≃ H × K where
  toFun x :=
    (⟨x.1.1, (Subgroup.mem_prod).1 x.2 |>.1⟩,
      ⟨x.1.2, (Subgroup.mem_prod).1 x.2 |>.2⟩)
  invFun x :=
    ⟨(x.1.1, x.2.1), (Subgroup.mem_prod).2 ⟨x.1.2, x.2.2⟩⟩
  left_inv := by
    intro x
    apply Subtype.ext
    rfl
  right_inv := by
    intro x
    cases x with
    | mk h k =>
      cases h
      cases k
      rfl

private theorem card_prod_subgroup
    {G A : Type*} [Group G] [Group A] [Fintype G] [Fintype A]
    (H : Subgroup G) (K : Subgroup A) :
    Fintype.card (H.prod K) = Fintype.card H * Fintype.card K := by
  rw [Fintype.card_congr (prodSubtypeEquiv H K), Fintype.card_prod]

/-- Normal subgroups of G×A are equivalent to pairs of normal subgroups
when every normal subgroup splits into its axis kernels. -/
def normalSubgroupProdEquiv
    {G A : Type*} [Group G] [Group A]
    (hSplit : ∀ N : NormalSubgroups (G × A),
      N.1 =
        (Subgroup.map (MonoidHom.fst G A) N.1).prod
          (Subgroup.map (MonoidHom.snd G A) N.1)) :
    NormalSubgroups (G × A) ≃ NormalSubgroups G × NormalSubgroups A where
  toFun N :=
    (⟨Subgroup.map (MonoidHom.fst G A) N.1, map_fst_normal N.1 N.2⟩,
      ⟨Subgroup.map (MonoidHom.snd G A) N.1, map_snd_normal N.1 N.2⟩)
  invFun P :=
    ⟨P.1.1.prod P.2.1, prod_normal P.1.1 P.1.2 P.2.1 P.2.2⟩
  left_inv := by
    intro N
    apply Subtype.ext
    exact hSplit N
  right_inv := by
    intro P
    apply Prod.ext
    · apply Subtype.ext
      exact map_fst_prod P.1.1 P.2.1
    · apply Subtype.ext
      exact map_snd_prod P.1.1 P.2.1

/-- Normal-subgroup order sums multiply whenever all normal subgroups split. -/
theorem normalSubgroupOrderSumSubtype_mul_of_split
    {G A : Type*} [Group G] [Group A] [Fintype G] [Fintype A]
    (hSplit : ∀ N : NormalSubgroups (G × A),
      N.1 =
        (Subgroup.map (MonoidHom.fst G A) N.1).prod
          (Subgroup.map (MonoidHom.snd G A) N.1)) :
    normalSubgroupOrderSumSubtype (G × A) =
      normalSubgroupOrderSumSubtype G * normalSubgroupOrderSumSubtype A := by
  classical
  let e := normalSubgroupProdEquiv hSplit
  unfold normalSubgroupOrderSumSubtype
  calc
    (∑ N : NormalSubgroups (G × A), Fintype.card N.1) =
        ∑ P : NormalSubgroups G × NormalSubgroups A,
          Fintype.card (P.1.1.prod P.2.1) := by
            exact Fintype.sum_equiv e
              (fun N => Fintype.card N.1)
              (fun P => Fintype.card (P.1.1.prod P.2.1))
              (fun N => by
                rw [hSplit N]
                exact card_prod_subgroup _ _)
    _ = ∑ P : NormalSubgroups G × NormalSubgroups A,
          Fintype.card P.1.1 * Fintype.card P.2.1 := by
            apply Fintype.sum_congr
            intro P
            exact card_prod_subgroup P.1.1 P.2.1
    _ =
        (∑ H : NormalSubgroups G, Fintype.card H.1) *
          (∑ K : NormalSubgroups A, Fintype.card K.1) := by
            rw [Fintype.sum_prod_type]
            rw [← Finset.mul_sum, ← Finset.sum_mul]

/-- Multiplicativity for the original normal-subgroup order sum. -/
theorem normalSubgroupOrderSum_mul_of_split
    {G A : Type*} [Group G] [Group A] [Fintype G] [Fintype A]
    (hSplit : ∀ N : NormalSubgroups (G × A),
      N.1 =
        (Subgroup.map (MonoidHom.fst G A) N.1).prod
          (Subgroup.map (MonoidHom.snd G A) N.1)) :
    normalSubgroupOrderSum (G × A) =
      normalSubgroupOrderSum G * normalSubgroupOrderSum A := by
  rw [normalSubgroupOrderSum_eq_subtype,
    normalSubgroupOrderSum_eq_subtype,
    normalSubgroupOrderSum_eq_subtype]
  exact normalSubgroupOrderSumSubtype_mul_of_split hSplit


/--
Normal-subgroup order sums multiply when the central Goursat quotient is
killed by m and the second factor has a coprime exponent n. This permits
shared primes in the group orders, provided they do not survive in the
common abelian quotient.
-/
theorem normalSubgroupOrderSum_mul_of_coprime_exponents
    {G A : Type*} [Group G] [Group A] [Fintype G] [Fintype A]
    (m n : ℕ) (hcop : Nat.Coprime m n)
    (hexp : ∀ a : A, a ^ n = 1)
    (hcenter : ∀ N : Subgroup (G × A), N.Normal →
      ∀ g : G, g ∈ firstProjection N →
        g ^ m ∈ firstAxisKernel N) :
    normalSubgroupOrderSum (G × A) =
      normalSubgroupOrderSum G * normalSubgroupOrderSum A := by
  apply normalSubgroupOrderSum_mul_of_split
  intro N
  exact normal_subgroup_splits_of_coprime_powers
    N.1 N.2 m n hcop hexp (hcenter N.1 N.2)

end Leinster
