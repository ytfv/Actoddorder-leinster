import Mathlib
import Leinster.Basic
import Leinster.GoursatKernel
import Leinster.CoprimeProduct

/-!
# Multiplicativity of the normal-subgroup order sum under Goursat splitting

If every normal subgroup of G×A is the product of its two axis kernels,
then the normal-subgroup order sum factors. This is the bridge needed for
the kernel-prime correction route.
-/

namespace Leinster

abbrev NormalSubgroups (G : Type*) [Group G] :=
  {N : Subgroup G // N.Normal}

noncomputable def normalSubgroupOrderSumSubtype
    (G : Type*) [Group G] [Fintype G] : ℕ := by
  classical
  letI : Fintype (NormalSubgroups G) :=
    Fintype.ofInjective (fun N : NormalSubgroups G => (N.1 : Subgroup G))
      (fun _ _ h => Subtype.ext h)
  exact ∑ N : NormalSubgroups G, Nat.card N.1

theorem normalSubgroupOrderSum_eq_subtype
    (G : Type*) [Group G] [Fintype G] :
    normalSubgroupOrderSum G = normalSubgroupOrderSumSubtype G := by
  classical
  letI : Fintype (Subgroup G) := Fintype.ofFinite _
  letI : Fintype (NormalSubgroups G) :=
    Fintype.ofInjective (fun N : NormalSubgroups G => (N.1 : Subgroup G))
      (fun _ _ h => Subtype.ext h)
  unfold normalSubgroupOrderSum normalSubgroupOrderTerm
  simpa [normalSubgroupOrderSumSubtype] using
    (Fintype.sum_subtype_add_sum_subtype
      (p := fun N : Subgroup G => N.Normal)
      (f := fun N => if N.Normal then Nat.card N else 0)).symm

private theorem secondAxisKernel_normal
    {G A : Type*} [Group G] [Group A]
    (N : Subgroup (G × A)) (hN : N.Normal) :
    (secondAxisKernel N).Normal := by
  constructor
  intro x hx a
  change (1, x) ∈ N at hx
  change (1, a * x * a⁻¹) ∈ N
  have h := hN.conj_mem (1, x) hx (1, a)
  simpa using h

private theorem prod_normal
    {G A : Type*} [Group G] [Group A]
    (H : Subgroup G) (hH : H.Normal)
    (K : Subgroup A) (hK : K.Normal) :
    (H.prod K).Normal := by
  constructor
  intro z hz g
  rcases z with ⟨x, a⟩
  rcases g with ⟨y, b⟩
  change x ∈ H ∧ a ∈ K at hz
  apply (Subgroup.mem_prod).2
  exact ⟨hH.conj_mem x hz.1 y, hK.conj_mem a hz.2 b⟩

private theorem firstAxisKernel_prod
    {G A : Type*} [Group G] [Group A]
    (H : Subgroup G) (K : Subgroup A) :
    firstAxisKernel (H.prod K) = H := by
  ext x
  change (x ∈ H ∧ (1 : A) ∈ K) ↔ x ∈ H
  simp

private theorem secondAxisKernel_prod
    {G A : Type*} [Group G] [Group A]
    (H : Subgroup G) (K : Subgroup A) :
    secondAxisKernel (H.prod K) = K := by
  ext x
  change ((1 : G) ∈ H ∧ x ∈ K) ↔ x ∈ K
  simp

private def prodSubtypeEquiv
    {G A : Type*} [Group G] [Group A]
    (H : Subgroup G) (K : Subgroup A) :
    H.prod K ≃ H × K where
  toFun x := ⟨⟨x.1.1, x.2.1⟩, ⟨x.1.2, x.2.2⟩⟩
  invFun x := ⟨(x.1.1, x.2.1), ⟨x.1.2, x.2.2⟩⟩
  left_inv x := by
    apply Subtype.ext
    rfl
  right_inv x := by
    cases x
    rfl

private theorem natCard_prod_subgroup
    {G A : Type*} [Group G] [Group A]
    (H : Subgroup G) (K : Subgroup A) :
    Nat.card (H.prod K) = Nat.card H * Nat.card K := by
  rw [Nat.card_congr (prodSubtypeEquiv H K), Nat.card_prod]

/-- Normal subgroups of G×A are equivalent to pairs of normal subgroups
when every normal subgroup splits into its axis kernels. -/
def normalSubgroupProdEquiv
    {G A : Type*} [Group G] [Group A]
    (hSplit : ∀ N : NormalSubgroups (G × A),
      N.1 = (firstAxisKernel N.1).prod (secondAxisKernel N.1)) :
    NormalSubgroups (G × A) ≃ NormalSubgroups G × NormalSubgroups A where
  toFun N :=
    (⟨firstAxisKernel N.1, firstAxisKernel_normal N.1 N.2⟩,
      ⟨secondAxisKernel N.1, secondAxisKernel_normal N.1 N.2⟩)
  invFun P :=
    ⟨P.1.1.prod P.2.1, prod_normal P.1.1 P.1.2 P.2.1 P.2.2⟩
  left_inv := by
    intro N
    apply Subtype.ext
    exact (hSplit N).symm
  right_inv := by
    intro P
    apply Prod.ext
    · apply Subtype.ext
      exact firstAxisKernel_prod P.1.1 P.2.1
    · apply Subtype.ext
      exact secondAxisKernel_prod P.1.1 P.2.1

theorem normalSubgroupOrderSumSubtype_mul_of_split
    {G A : Type*} [Group G] [Group A] [Fintype G] [Fintype A]
    (hSplit : ∀ N : NormalSubgroups (G × A),
      N.1 = (firstAxisKernel N.1).prod (secondAxisKernel N.1)) :
    normalSubgroupOrderSumSubtype (G × A) =
      normalSubgroupOrderSumSubtype G * normalSubgroupOrderSumSubtype A := by
  classical
  letI : Fintype (NormalSubgroups (G × A)) :=
    Fintype.ofInjective (fun N : NormalSubgroups (G × A) => (N.1 : Subgroup (G × A)))
      (fun _ _ h => Subtype.ext h)
  letI : Fintype (NormalSubgroups G) :=
    Fintype.ofInjective (fun N : NormalSubgroups G => (N.1 : Subgroup G))
      (fun _ _ h => Subtype.ext h)
  letI : Fintype (NormalSubgroups A) :=
    Fintype.ofInjective (fun N : NormalSubgroups A => (N.1 : Subgroup A))
      (fun _ _ h => Subtype.ext h)
  let e := normalSubgroupProdEquiv hSplit
  unfold normalSubgroupOrderSumSubtype
  calc
    (∑ N : NormalSubgroups (G × A), Nat.card N.1) =
        ∑ P : NormalSubgroups G × NormalSubgroups A,
          Nat.card (P.1.1.prod P.2.1) := by
      exact Fintype.sum_equiv e
        (fun N => Nat.card N.1)
        (fun P => Nat.card (P.1.1.prod P.2.1))
        (fun _ => rfl)
    _ = ∑ P : NormalSubgroups G × NormalSubgroups A,
          Nat.card P.1.1 * Nat.card P.2.1 := by
      apply Fintype.sum_congr
      intro P
      exact natCard_prod_subgroup P.1.1 P.2.1
    _ =
        (∑ H : NormalSubgroups G, Nat.card H.1) *
          (∑ K : NormalSubgroups A, Nat.card K.1) := by
            rw [Fintype.sum_prod_type]
            exact (Finset.sum_mul_sum
              (s := Finset.univ) (t := Finset.univ)
              (f := fun H : NormalSubgroups G => Nat.card H.1)
              (g := fun K : NormalSubgroups A => Nat.card K.1)).symm

theorem normalSubgroupOrderSum_mul_of_split
    {G A : Type*} [Group G] [Group A] [Fintype G] [Fintype A]
    (hSplit : ∀ N : NormalSubgroups (G × A),
      N.1 = (firstAxisKernel N.1).prod (secondAxisKernel N.1)) :
    normalSubgroupOrderSum (G × A) =
      normalSubgroupOrderSum G * normalSubgroupOrderSum A := by
  rw [normalSubgroupOrderSum_eq_subtype,
    normalSubgroupOrderSum_eq_subtype,
    normalSubgroupOrderSum_eq_subtype]
  exact normalSubgroupOrderSumSubtype_mul_of_split hSplit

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


private theorem axisKernels_eq_projections_of_prod
    {G A : Type*} [Group G] [Group A]
    (N : Subgroup (G × A))
    (h : N =
      (Subgroup.map (MonoidHom.fst G A) N).prod
        (Subgroup.map (MonoidHom.snd G A) N)) :
    firstAxisKernel N = Subgroup.map (MonoidHom.fst G A) N ∧
      secondAxisKernel N = Subgroup.map (MonoidHom.snd G A) N := by
  constructor
  · apply le_antisymm
    · exact firstAxisKernel_le_firstProjection N
    · intro g hg
      have hmem : (g, 1) ∈ N := by
        rw [h]
        exact (Subgroup.mem_prod).2 ⟨hg, one_mem _⟩
      exact hmem
  · apply le_antisymm
    · intro a ha
      apply (Subgroup.mem_map).2
      exact ⟨(1, a), ha, rfl⟩
    · intro a ha
      have hmem : (1, a) ∈ N := by
        rw [h]
        exact (Subgroup.mem_prod).2 ⟨one_mem _, ha⟩
      exact hmem

/-- Coprime factor orders force every subgroup, hence every normal subgroup,
to split into its two axis kernels. -/
theorem normalSubgroupOrderSum_mul_of_coprime_card
    {G A : Type*} [Group G] [Group A] [Fintype G] [Fintype A]
    (hcop : Nat.Coprime (Fintype.card G) (Fintype.card A)) :
    normalSubgroupOrderSum (G × A) =
      normalSubgroupOrderSum G * normalSubgroupOrderSum A := by
  apply normalSubgroupOrderSum_mul_of_split
  intro N
  have hprod := subgroup_eq_prod_of_coprime_card N.1 hcop
  have heq := axisKernels_eq_projections_of_prod N.1 hprod
  simpa [heq.1, heq.2] using hprod

end Leinster
